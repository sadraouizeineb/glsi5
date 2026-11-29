
from django.contrib.auth.forms import UserCreationForm 
from django.urls import reverse_lazy
from django.views.generic import CreateView,TemplateView
# from .forms import CustomUserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin,PermissionRequiredMixin


class SignUpView(CreateView):

    form_class = UserCreationForm
    success_url = reverse_lazy('login') 
    template_name = 'registration/signup.html'
    



# class ProfileView(LoginRequiredMixin, TemplateView):
#    template_name = 'profile.html'
   
    
class ProfileView(PermissionRequiredMixin, LoginRequiredMixin, TemplateView):
    template_name = 'profile.html'
    permission_required = 'auth.view_user'  
   
    
    
# form_class : Ceci est défini sur UserCreationForm, qui est un formulaire intégré de Django gérant l'enregistrement des utilisateurs, incluant des champs pour le nom d'utilisateur et le mot de passe.

# success_url : Après une inscription réussie, l'utilisateur sera redirigé vers la page de connexion. La fonction reverse_lazy permet d'utiliser le nom du modèle d'URL ('login') au lieu d'une URL codée en dur, ce qui est une bonne pratique.

# template_name : Spécifie le modèle à rendre pour cette vue, qui, dans ce cas, est registration/signup.html