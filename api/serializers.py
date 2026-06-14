from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Company, KBEntry


class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )
        return user


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ('id', 'company_name', 'api_key', 'role', 'created_at')
        read_only_fields = ('api_key', 'created_at')


class KBEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = KBEntry
        fields = ('id', 'question', 'answer', 'category', 'created_at')
        read_only_fields = ('created_at',)
