from django.shortcuts import get_object_or_404, render
from django.views import generic
from .models import Projeto
from .forms import ProjetoForm
from django.urls import reverse_lazy, reverse
from .mixins import IntegranteFormSetMixin, AuthorMixin
from django.contrib.auth.mixins import LoginRequiredMixin




class ProjetoListView(generic.ListView):
    template_name = 'projetos/index.html'
    context_object_name = 'projetos'

    def get_queryset(self):
        return Projeto.objects.all()

class ProjetoDetailView(generic.DetailView):
    model = Projeto
    template_name = 'projetos/projeto_detail.html'
    context_object_name = 'projeto'
    
class ProjetoCreateView(LoginRequiredMixin,IntegranteFormSetMixin,generic.CreateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = 'projetos/projeto_form.html'
    
    def get_success_url(self):
            return reverse('projetos:detalhe', kwargs={'pk': self.object.pk})
        
    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)
    
    
    
class ProjetoUpdateView(LoginRequiredMixin,AuthorMixin,IntegranteFormSetMixin,generic.UpdateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = 'projetos/projeto_form.html'

    
    def get_success_url(self):
        return reverse('projetos:detalhe', kwargs={'pk': self.object.pk})
    
    
class ProjetoDeleteView(LoginRequiredMixin,AuthorMixin,generic.DeleteView):
    model = Projeto
    template_name = 'projetos/projeto_confirm_delete.html'
    success_url = reverse_lazy('projetos:index')