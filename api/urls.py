from django.urls import path
from .views import (
    RegisterView,
    LoginView,
    CompanyDetailView,
    APIKeyView,
    KBEntryListCreate,
    KBEntryDetail,
    KBQueryView,
    UsageSummaryView,
)

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('company/', CompanyDetailView.as_view(), name='company-detail'),
    path('apikey/', APIKeyView.as_view(), name='apikey'),
    path('kb/', KBEntryListCreate.as_view(), name='kb-list-create'),
    path('kb/<int:pk>/', KBEntryDetail.as_view(), name='kb-detail'),
    path('kb/query/', KBQueryView.as_view(), name='kb-query'),
    path('admin/usage-summary/', UsageSummaryView.as_view(), name='usage-summary'),
]
