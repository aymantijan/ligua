from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from players.views import HomeView, MatchdaysView, StandingsView, StatisticsView, GalleryView, TournamentListView, TournamentDetailView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('journees/', MatchdaysView.as_view(), name='matchdays'),
    path('classement/', StandingsView.as_view(), name='standings'),
    path('statistiques/', StatisticsView.as_view(), name='statistics'),
    path('galerie/', GalleryView.as_view(), name='gallery'),  # ← AJOUTÉE
    path('admin/', admin.site.urls),
    path('joueurs/', include('players.urls')),
    path('tournois/', TournamentListView.as_view(), name='tournament-list'),
    path('tournois/<int:pk>/', TournamentDetailView.as_view(), name='tournament-detail'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
