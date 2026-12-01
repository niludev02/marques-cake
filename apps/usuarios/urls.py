from django.contrib.auth import views as auth_views
from django.urls import path, reverse_lazy

app_name = 'usuarios'

urlpatterns = [
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='usuarios/login.html',
            redirect_authenticated_user=True,
        ),
        name='login',
    ),
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page=reverse_lazy('usuarios:login')),
        name='logout',
    ),
]
