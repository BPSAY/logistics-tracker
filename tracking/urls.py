from django.urls import path
from .views import (
    IndexView, CustomRegisterView, CustomLoginView, CustomLogoutView,
    DashboardView, PackageCreateView, PackageDetailView,
    PackageUpdateView, PackageDeleteView
)

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('register/', CustomRegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('package/create/', PackageCreateView.as_view(), name='package_create'),
    path('package/<int:pk>/', PackageDetailView.as_view(), name='package_detail'),
    path('package/<int:pk>/edit/', PackageUpdateView.as_view(), name='package_edit'),
    path('package/<int:pk>/delete/', PackageDeleteView.as_view(), name='package_delete'),
]