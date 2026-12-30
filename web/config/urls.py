from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from monitoring.views import detail

urlpatterns = [
    path('login/', LoginView.as_view(template_name='login.html')),
    path('logout/', LogoutView.as_view()),
    path('soc/events/<int:event_id>', detail),
]
