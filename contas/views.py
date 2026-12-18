from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy

class SingUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'contas/signup.html'
    success_url = reverse_lazy('login')