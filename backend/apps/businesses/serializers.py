from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

from rest_framework import serializers

from .models import Business, Product


class UserRegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password]
    )

    confirm_password = serializers.CharField(
        write_only=True,
        required=True
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'password',
            'confirm_password'
        ]

        read_only_fields = ['id']

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "An account with this email already exists."
            )
        return value

    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({
                'confirm_password': 'Passwords do not match.'
            })

        return data

    def create(self, validated_data):
        validated_data.pop('confirm_password')

        return User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )


class BusinessSerializer(serializers.ModelSerializer):

    class Meta:
        model = Business

        fields = [
            'id',
            'name',
            'industry',
            'description',
            'email',
            'phone',
            'address',
            'created_at'
        ]

        read_only_fields = ['id', 'created_at']


class ProductSerializer(serializers.ModelSerializer):

    profit_per_unit = serializers.ReadOnlyField()

    class Meta:
        model = Product

        fields = [
            'id',
            'business',
            'name',
            'sku',
            'category',
            'description',
            'selling_price',
            'cost_price',
            'profit_per_unit',
            'stock_quantity',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'business',
            'profit_per_unit',
            'created_at',
        ]