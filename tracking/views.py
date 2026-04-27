from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView, UpdateView, DeleteView, ListView, DetailView
from django.views.generic.edit import FormView
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.models import User
from django.db.models import Count, Q
from .models import Package, StatusHistory, StatusChoice
from .forms import CustomUserCreationForm, CustomAuthenticationForm, PackageForm

class CustomRegisterView(CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = 'tracking/register.html'
    success_url = reverse_lazy('dashboard')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response

class CustomLoginView(LoginView):
    form_class = CustomAuthenticationForm
    template_name = 'tracking/login.html'
    redirect_authenticated_user = True

class CustomLogoutView(LogoutView):
    next_page = 'login'

class DashboardView(LoginRequiredMixin, ListView):
    model = Package
    template_name = 'tracking/dashboard.html'
    context_object_name = 'packages'
    login_url = 'login'
    
    def get_queryset(self):
        return Package.objects.filter(user=self.request.user).annotate(
            history_count=Count('status_history')
        )
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['stats'] = {
            'total': Package.objects.filter(user=self.request.user).count(),
            'in_transit': Package.objects.filter(user=self.request.user, status=StatusChoice.IN_TRANSIT).count(),
            'delivered': Package.objects.filter(user=self.request.user, status=StatusChoice.DELIVERED).count(),
            'pending': Package.objects.filter(user=self.request.user, status=StatusChoice.PENDING).count(),
        }
        return context

class PackageCreateView(LoginRequiredMixin, CreateView):
    model = Package
    form_class = PackageForm
    template_name = 'tracking/package_form.html'
    success_url = reverse_lazy('dashboard')
    login_url = 'login'
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.tracking_number = f"TRK{self.request.user.id}{Package.objects.count() + 1:05d}"
        response = super().form_valid(form)
        
        # Создаем запись в истории статусов
        StatusHistory.objects.create(
            package=self.object,
            status=StatusChoice.PENDING,
            location=form.cleaned_data.get('origin_city', ''),
            note='Посылка зарегистрирована'
        )
        
        return response

class PackageDetailView(LoginRequiredMixin, DetailView):
    model = Package
    template_name = 'tracking/package_detail.html'
    context_object_name = 'package'
    login_url = 'login'
    
    def get_queryset(self):
        return Package.objects.filter(user=self.request.user)

class PackageUpdateView(LoginRequiredMixin, UpdateView):
    model = Package
    form_class = PackageForm
    template_name = 'tracking/package_form.html'
    success_url = reverse_lazy('dashboard')
    login_url = 'login'
    
    def get_queryset(self):
        return Package.objects.filter(user=self.request.user)

class PackageDeleteView(LoginRequiredMixin, DeleteView):
    model = Package
    success_url = reverse_lazy('dashboard')
    login_url = 'login'
    template_name = 'tracking/package_confirm_delete.html'
    
    def get_queryset(self):
        return Package.objects.filter(user=self.request.user)

class IndexView(ListView):
    model = Package
    template_name = 'tracking/index.html'
    context_object_name = 'recent_packages'
    
    def get_queryset(self):
        return Package.objects.filter(status=StatusChoice.DELIVERED)[:5]