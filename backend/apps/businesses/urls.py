from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_user, name='register'),

    path('create/', views.create_business, name='create-business'),

    path(
        '<int:business_id>/analytics/sales/',
        views.sales_overview,
        name='sales-overview'
    ),
    path(
    '<int:business_id>/products/create/',
    views.create_product,
    name='create-product'
),
]