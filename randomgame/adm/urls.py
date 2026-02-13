from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view),
    path('signup/', views.signup),
    path('dashboard/', views.dashboard),
    path('game/', views.game),
    path('tournament/', views.tournament),
    # path('logout/', views.logout_view),
    path('dashboard/', views.dashboard),

]
