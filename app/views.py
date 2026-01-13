from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import DisasterType
from django.urls import reverse_lazy

class HomePageView(TemplateView):
    template_name = 'app/home.html'

class AboutPageView(TemplateView):
    template_name = 'app/about.html'


class DisasterListView(ListView):
    model = DisasterType
    context_object_name = 'disasters'
    template_name = 'app/disaster_list.html'


class DisasterDetailView(DetailView):
    model = DisasterType
    context_object_name = 'disaster'
    template_name = 'app/disaster_detail.html'


class DisasterCreateView(CreateView):
    model = DisasterType
    fields = ['disaster_name', 'description']
    template_name = 'app/disaster_create.html'


class DisasterUpdateView(UpdateView):
    model = DisasterType
    fields = ['disaster_name', 'description']
    template_name = 'app/disaster_update.html'


class DisasterDeleteView(DeleteView):
    model = DisasterType
    template_name = 'app/disaster_delete.html'
    success_url = reverse_lazy('home')
