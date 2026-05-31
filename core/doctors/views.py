from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Doctor
from .forms import DoctorForm
from django.views.generic import TemplateView

# Create your views here.


class HomeView(TemplateView):
    template_name = 'home.html'

class DoctorListView(ListView):
    model = Doctor
    template_name = 'doctors/list.html'
    context_object_name = 'doctors'
    ordering = ['-created_at']

class DoctorCreateView(CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/form.html'
    success_url = reverse_lazy('doctors:list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Add Doctor'
        return context

class DoctorUpdateView(UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/form.html'
    success_url = reverse_lazy('doctors:list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Edit Doctor'
        return context

class DoctorDeleteView(DeleteView):
    model = Doctor
    template_name = 'doctors/confirm_delete.html'
    success_url = reverse_lazy('doctors:list')