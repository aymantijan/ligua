from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, TemplateView
from django.db.models import Q, Avg
from .models import Player, Team, Matchday, Match, Season, Standing, PlayerStatistic, SeasonStats, GalleryItem, Tournament, TournamentTeam, TournamentMatch


class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        current_matchday = Matchday.objects.filter(is_current=True).first()

        if current_matchday:
            matches = Match.objects.filter(matchday=current_matchday).select_related('home_team', 'away_team').order_by(
                'match_date')
        else:
            matches = Match.objects.none()

        context['current_matchday'] = current_matchday
        context['matches'] = matches

        # ✅ NOUVEAU : Top 2 joueurs par catégorie de poste
        top_players_by_category = self.get_top_players_by_category()
        context['top_players_by_category'] = top_players_by_category

        return context

    def get_top_players_by_category(self):
        """Récupère les 2 meilleurs joueurs par catégorie de position"""

        categories = {
            'Attaquants': ['ST', 'CF', 'LW', 'RW'],
            'Milieux': ['CM', 'CDM', 'CAM', 'LM', 'RM'],
            'Défenseurs': ['CB', 'LB', 'RB', 'DEF'],
            'Gardiens': ['GK'],
        }

        top_players = {}

        for category_name, positions in categories.items():
            # Récupérer les 2 meilleurs joueurs de cette catégorie
            players = Player.objects.filter(
                position__in=positions
            ).select_related('team').order_by('-overall')[:2]

            top_players[category_name] = {
                'players': list(players),
            }

        return top_players


class MatchdaysView(ListView):
    model = Matchday
    template_name = 'matchdays.html'
    context_object_name = 'matchdays'
    paginate_by = 5

    def get_queryset(self):
        return Matchday.objects.prefetch_related('matches__home_team', 'matches__away_team').order_by('number')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_matchday'] = Matchday.objects.filter(is_current=True).first()
        return context


class StandingsView(TemplateView):
    template_name = 'standings.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        current_season = Season.objects.filter(is_current=True).first()

        if current_season:
            standings = Standing.objects.filter(season=current_season).select_related('team').order_by('-points',
                                                                                                       '-goals_for')
        else:
            standings = Standing.objects.none()

        context['current_season'] = current_season
        context['standings'] = standings
        context['seasons'] = Season.objects.all()

        return context


class StatisticsView(TemplateView):
    template_name = 'statistics.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        current_season = Season.objects.filter(is_current=True).first()

        if current_season:
            # ✅ Top Buteurs (goals >= 1)
            top_scorers = PlayerStatistic.objects.filter(
                season=current_season,
                goals__gte=1  # Au moins 1 but
            ).select_related('player').order_by('-goals')[:10]

            # ✅ Top Passeurs (assists >= 1)
            top_assisters = PlayerStatistic.objects.filter(
                season=current_season,
                assists__gte=1  # Au moins 1 passe décisive
            ).select_related('player').order_by('-assists')[:10]

            # ✅ Top Défenseurs (clean_sheets >= 1)
            top_defenders = PlayerStatistic.objects.filter(
                season=current_season,
                clean_sheets__gte=1  # Au moins 1 clean sheet
            ).select_related('player').order_by('-clean_sheets')[:10]

            # ✅ Top Gardiens (clean_sheets >= 1 ET position=GK)
            top_goalkeepers = PlayerStatistic.objects.filter(
                season=current_season,
                player__position='GK',
                clean_sheets__gte=1  # Au moins 1 clean sheet
            ).select_related('player').order_by('-clean_sheets')[:10]

            # ✅ Cartons Jaunes (yellow_cards >= 1)
            yellow_cards = PlayerStatistic.objects.filter(
                season=current_season,
                yellow_cards__gte=1  # Au moins 1 carton jaune
            ).select_related('player').order_by('-yellow_cards')[:10]

            # ✅ Cartons Rouges (red_cards >= 1)
            red_cards = PlayerStatistic.objects.filter(
                season=current_season,
                red_cards__gte=1  # Au moins 1 carton rouge
            ).select_related('player').order_by('-red_cards')[:10]
        else:
            top_scorers = top_assisters = top_defenders = top_goalkeepers = yellow_cards = red_cards = PlayerStatistic.objects.none()

        context['current_season'] = current_season
        context['top_scorers'] = top_scorers
        context['top_assisters'] = top_assisters
        context['top_defenders'] = top_defenders
        context['top_goalkeepers'] = top_goalkeepers
        context['yellow_cards'] = yellow_cards
        context['red_cards'] = red_cards
        context['seasons'] = Season.objects.all()

        return context


class PlayerListView(ListView):
    model = Player
    template_name = 'player_list.html'
    context_object_name = 'players'
    paginate_by = 20

    def get_queryset(self):
        queryset = Player.objects.select_related('team')

        search = self.request.GET.get('search', '').strip()
        if search:
            queryset = queryset.filter(
                Q(common_name__icontains=search) |
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search)
            )

        team = self.request.GET.get('team', '').strip()
        if team:
            queryset = queryset.filter(team_id=team)

        position = self.request.GET.get('position', '').strip()
        if position:
            queryset = queryset.filter(position=position)

        sort = self.request.GET.get('sort', '-overall')
        if sort in ['-overall', 'common_name', '-attacking', '-passing']:
            queryset = queryset.order_by(sort)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['teams'] = Team.objects.all()
        context['positions'] = Player.POSITION_CHOICES
        return context


class PlayerDetailView(DetailView):
    model = Player
    template_name = 'player_detail.html'
    context_object_name = 'player'
    pk_url_kwarg = 'pk'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        player = self.get_object()

        # Statistiques de saison
        context['season_stats'] = SeasonStats.objects.filter(player=player).order_by('-season')

        # Données du radar
        context['radar_data'] = player.get_radar_data()

        return context


class TeamListView(ListView):
    model = Team
    template_name = 'team_list.html'
    context_object_name = 'teams'
    paginate_by = 12

    def get_queryset(self):
        queryset = Team.objects.all()
        search = self.request.GET.get('search', '').strip()
        if search:
            queryset = queryset.filter(Q(name__icontains=search) | Q(country__icontains=search))
        return queryset.order_by('name')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class TeamDetailView(DetailView):
    model = Team
    template_name = 'team_detail.html'
    context_object_name = 'team'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        team = self.get_object()
        players = team.players.all().order_by('-overall')

        # Trier par position
        goalkeepers = players.filter(position__iexact='GK')
        defenders = players.filter(position__in=['CB', 'LB', 'RB', 'DEF'])
        midfielders = players.filter(position__in=['CM', 'CDM', 'CAM', 'MID', 'LM', 'RM'])
        forwards = players.filter(position__in=['ST', 'CF', 'LW', 'RW', 'FW'])

        context['players'] = players
        context['goalkeepers'] = goalkeepers
        context['defenders'] = defenders
        context['midfielders'] = midfielders
        context['forwards'] = forwards
        context['players_count'] = players.count()
        context['average_overall'] = players.aggregate(Avg('overall'))['overall__avg'] or 0
        context['average_attacking'] = players.aggregate(Avg('attacking'))['attacking__avg'] or 0
        context['average_midfield'] = players.aggregate(Avg('passing'))['passing__avg'] or 0
        context['average_defense'] = players.aggregate(Avg('defending'))['defending__avg'] or 0
        context['average_speed'] = team.get_average_speed()
        context['average_strength'] = team.get_average_strength()

        return context


class GalleryView(TemplateView):
    template_name = 'gallery.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Récupérer la saison actuelle
        current_season = Season.objects.filter(is_current=True).first()

        # Récupérer la saison sélectionnée (par défaut la saison actuelle)
        season_id = self.request.GET.get('season')
        if season_id:
            season = Season.objects.get(id=season_id)
        else:
            season = current_season

        # Récupérer les items de la galerie
        gallery_items = GalleryItem.objects.filter(season=season) if season else GalleryItem.objects.none()

        # Séparer photos et vidéos
        photos = gallery_items.filter(media_type='PHOTO')
        videos = gallery_items.filter(media_type='VIDEO')

        context['current_season'] = current_season
        context['selected_season'] = season
        context['seasons'] = Season.objects.all()
        context['gallery_items'] = gallery_items
        context['photos'] = photos
        context['videos'] = videos

        return context


class TournamentListView(ListView):
    model = Tournament
    template_name = 'tournament_list.html'
    context_object_name = 'tournaments'
    paginate_by = 6

    def get_queryset(self):
        return Tournament.objects.select_related('season').order_by('-start_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_season'] = Season.objects.filter(is_current=True).first()
        return context


class TournamentDetailView(DetailView):
    model = Tournament
    template_name = 'tournament_detail.html'
    context_object_name = 'tournament'
    pk_url_kwarg = 'pk'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tournament = self.get_object()

        # Teams standings
        standings = tournament.teams.all().order_by('-points', '-goals_for')

        # Matches
        matches = tournament.matches.all().select_related(
            'home_team__team',
            'away_team__team'
        ).order_by('-match_date')

        context['standings'] = standings
        context['matches'] = matches
        context['finished_matches'] = matches.filter(status='FINISHED')
        context['upcoming_matches'] = matches.filter(status__in=['SCHEDULED', 'LIVE'])

        return context
