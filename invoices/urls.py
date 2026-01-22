from django.urls import path

from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('offline/', views.offline, name='offline'),
    path('pelanggan/', views.customer_list, name='customer_list'),
    path('pelanggan/tambah/', views.customer_create, name='customer_create'),
    path('pelanggan/<int:pk>/edit/', views.customer_update, name='customer_update'),
    path('produk/', views.product_list, name='product_list'),
    path('produk/tambah/', views.product_create, name='product_create'),
    path('produk/<int:pk>/edit/', views.product_update, name='product_update'),
    path('invoice/tambah/', views.invoice_create, name='invoice_create'),
    path('invoice/<int:pk>/', views.invoice_detail, name='invoice_detail'),
    path('invoice/<int:pk>/edit/', views.invoice_update, name='invoice_update'),
    path('invoice/<int:pk>/pdf/', views.invoice_pdf, name='invoice_pdf'),
    path('profil-usaha/', views.business_profile_edit, name='business_profile'),
]
