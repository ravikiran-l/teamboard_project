from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.db import transaction
from django.db.models import Q, Count
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Company, KBEntry, QueryLog
from .serializers import UserRegisterSerializer, CompanySerializer, KBEntrySerializer
from .permissions import IsAdminUser
import secrets


class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        data = request.data
        username = data.get('username')
        password = data.get('password')
        email = data.get('email')
        company_name = data.get('company_name')

        if not username or not password:
            return Response({'detail': 'username and password required'}, status=400)

        if User.objects.filter(username=username).exists():
            return Response({'detail': 'username already exists'}, status=400)

        user = User.objects.create_user(username=username, password=password, email=email)
        # Company is auto-created by signal; update company_name set by view
        company = getattr(user, 'company', None)
        # If signal did not create company for some reason, create one here
        if not company:
            company = Company.objects.create(
                user=user,
                company_name=company_name or (user.email or user.username),
                api_key=secrets.token_urlsafe(32)
            )
        elif company_name:
            company.company_name = company_name
            company.save()

        refresh = RefreshToken.for_user(user)
        access = str(refresh.access_token)
        resp = {
            'username': user.username,
            'company_name': company.company_name if company else '',
            'api_key': company.api_key if company else '',
            'access': access,
            'refresh': str(refresh),
        }
        return Response(resp, status=201)


class CompanyDetailView(generics.RetrieveAPIView):
    serializer_class = CompanySerializer

    def get_object(self):
        return self.request.user.company


class APIKeyView(APIView):
    def get(self, request):
        company = request.user.company
        return Response({'api_key': company.api_key})


class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(request, username=username, password=password)
        if not user:
            return Response({'detail': 'Invalid credentials'}, status=401)
        refresh = RefreshToken.for_user(user)
        access = str(refresh.access_token)
        company = getattr(user, 'company', None)
        if not company:
            company = Company.objects.create(user=user, company_name=user.email or user.username, api_key=secrets.token_urlsafe(32))
        return Response({'access': access, 'refresh': str(refresh), 'company_name': company.company_name if company else '', 'api_key': company.api_key if company else ''})


class KBEntryListCreate(generics.ListCreateAPIView):
    queryset = KBEntry.objects.all()
    serializer_class = KBEntrySerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]


class KBEntryDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = KBEntry.objects.all()
    serializer_class = KBEntrySerializer

    def get_permissions(self):
        if self.request.method in ('PUT', 'PATCH', 'DELETE'):
            return [IsAdminUser()]
        return [permissions.AllowAny()]


class KBQueryView(APIView):
    # protected by default global JWT settings
    def post(self, request):
        search = request.data.get('search', '').strip()
        if not search:
            return Response({'detail': 'search field required'}, status=400)

        company = getattr(request.user, 'company', None)
        if not company:
            return Response({'detail': 'Company profile not found'}, status=401)

        with transaction.atomic():
            qs = KBEntry.objects.filter(Q(question__icontains=search) | Q(answer__icontains=search))
            count = qs.count()
            QueryLog.objects.create(company=company, search_term=search, results_count=count)
            serializer = KBEntrySerializer(qs, many=True)

        return Response({'search': search, 'count': count, 'results': serializer.data})


class UsageSummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        total = QueryLog.objects.aggregate(total=Count('id'))['total'] or 0
        active_companies = QueryLog.objects.values('company').distinct().count()
        top = QueryLog.objects.values('search_term').annotate(count=Count('id')).order_by('-count')[:5]
        top_list = [{'search_term': t['search_term'], 'count': t['count']} for t in top]
        return Response({'total_queries': total, 'active_companies': active_companies, 'top_search_terms': top_list})
