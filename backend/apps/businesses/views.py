from django.http import JsonResponse
from django.utils.dateparse import parse_date
from django.db import transaction

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status

from apps.businesses.models import BusinessMembership, Product
from apps.businesses.services.analytics import get_sales_overview

from .serializers import (
    UserRegistrationSerializer,
    BusinessSerializer,
    ProductSerializer,

)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def sales_overview(request, business_id):

    membership_exists = BusinessMembership.objects.filter(
        user=request.user,
        business_id=business_id,
        is_active=True
    ).exists()

    if not membership_exists:
        return JsonResponse(
            {'error': 'You do not have access to this business.'},
            status=status.HTTP_403_FORBIDDEN
        )

    start_date = request.query_params.get('start_date')
    end_date = request.query_params.get('end_date')

    if start_date:
        start_date = parse_date(start_date)

        if not start_date:
            return JsonResponse(
                {'error': 'Invalid start_date. Use YYYY-MM-DD.'},
                status=status.HTTP_400_BAD_REQUEST
            )

    if end_date:
        end_date = parse_date(end_date)

        if not end_date:
            return JsonResponse(
                {'error': 'Invalid end_date. Use YYYY-MM-DD.'},
                status=status.HTTP_400_BAD_REQUEST
            )

    if start_date and end_date and start_date > end_date:
        return JsonResponse(
            {'error': 'start_date cannot be later than end_date.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    analytics = get_sales_overview(
        business_id=business_id,
        start_date=start_date,
        end_date=end_date
    )

    return JsonResponse({
        'success': True,
        'data': analytics
    })


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):

    serializer = UserRegistrationSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()

        return Response(
            {
                'success': True,
                'message': 'Account created successfully.',
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email
                }
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        {
            'success': False,
            'errors': serializer.errors
        },
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_business(request):

    serializer = BusinessSerializer(data=request.data)

    if serializer.is_valid():

        with transaction.atomic():

            business = serializer.save()

            BusinessMembership.objects.create(
                user=request.user,
                business=business,
                role='owner',
                is_active=True
            )

        return Response(
            {
                'success': True,
                'message': 'Business created successfully.',
                'business': serializer.data
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        {
            'success': False,
            'errors': serializer.errors
        },
        status=status.HTTP_400_BAD_REQUEST
    )
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_product(request, business_id):

    # Check business membership
    membership = BusinessMembership.objects.filter(
        user=request.user,
        business_id=business_id,
        is_active=True
    ).first()

    if not membership:
        return Response(
            {'error': 'You do not have access to this business.'},
            status=status.HTTP_403_FORBIDDEN
        )

    # Only owners and admins can add products
    if membership.role not in ['owner', 'admin']:
        return Response(
            {'error': 'You do not have permission to add products.'},
            status=status.HTTP_403_FORBIDDEN
        )

    # Validate product information
    serializer = ProductSerializer(data=request.data)

    if serializer.is_valid():

        product = serializer.save(business_id=business_id)

        return Response(
            {
                'success': True,
                'message': 'Product created successfully.',
                'product': ProductSerializer(product).data
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        {
            'success': False,
            'errors': serializer.errors
        },
        status=status.HTTP_400_BAD_REQUEST
    )