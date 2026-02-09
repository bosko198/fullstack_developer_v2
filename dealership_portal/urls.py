from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views 
from dealers import views as dealer_views
from reviews import views as review_views

urlpatterns = [
    # Admin site
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),


    # Dealer list and filtering
    path('get_dealers/', dealer_views.get_dealers, name='dealer_list'),

    # Dealer detail page (shows reviews)
    path('dealer/<str:dealer_id>/', review_views.dealer_detail, name='dealer_detail'),

    # Add review (authorized users only)
    path('dealer/<int:dealer_id>/add_review/', review_views.add_review, name='add_review'),

    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]