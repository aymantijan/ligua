from django.urls import path
from . import views

app_name = 'players'

urlpatterns = [
    path('', views.PlayerListView.as_view(), name='player-list'),
    path('<int:pk>/', views.PlayerDetailView.as_view(), name='player-detail'),
    path('equipes/', views.TeamListView.as_view(), name='team-list'),
    path('equipes/<int:pk>/', views.TeamDetailView.as_view(), name='team-detail'),
    path('gallery/', views.GalleryView.as_view(), name='gallery'),
    path('tournaments/', views.TournamentListView.as_view(), name='tournament-list'),
    path('tournaments/<int:pk>/', views.TournamentDetailView.as_view(), name='tournament-detail'),
]
