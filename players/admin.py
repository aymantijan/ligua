from django.contrib import admin
from .models import Team, Player, Matchday, Match, Season, Standing, PlayerStatistic, SeasonStats, SubAttribute, \
    PlayerSubAttributeValue, GalleryItem, Tournament, TournamentTeam, TournamentMatch, TournamentStandings


@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_year', 'end_year', 'is_current')
    list_filter = ('is_current', 'start_year')
    search_fields = ('name',)
    fields = ('name', 'start_year', 'end_year', 'is_current')


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'get_players_count')
    search_fields = ('name', 'country')
    list_filter = ('country',)
    fields = ('name', 'country', 'logo', 'logo_url', 'description')

    def get_players_count(self, obj):
        return obj.players.count()

    get_players_count.short_description = 'Players'


class PlayerSubAttributeValueInline(admin.TabularInline):
    model = PlayerSubAttributeValue
    extra = 1
    fields = ('sub_attribute', 'value')

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'sub_attribute':
            kwargs['queryset'] = SubAttribute.objects.order_by('category', 'name')
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    inlines = [PlayerSubAttributeValueInline]

    list_display = ('common_name', 'team', 'position', 'overall', 'age')
    list_filter = ('team', 'position', 'overall', 'form')
    search_fields = ('common_name', 'first_name', 'last_name')
    readonly_fields = ('created_at', 'updated_at', 'age')

    fieldsets = (
        ('General Information', {
            'fields': ('common_name', 'first_name', 'last_name', 'image', 'image_url')
        }),
        ('Team and Position', {
            'fields': ('team', 'shirt_number', 'position', 'preferred_foot')
        }),
        ('Personal Details', {
            'fields': ('date_of_birth', 'age', 'nationality', 'height_cm', 'weight_kg')
        }),
        ('Main Attributes', {
            'fields': ('overall', 'attacking', 'dribbling', 'defending', 'passing', 'physicality', 'goalkeeping'),
            'classes': ('wide',)
        }),
        ('Attacking Details', {
            'fields': ('offensive_awareness', 'finishing', 'kicking_power'),
            'classes': ('collapse',)
        }),
        ('Dribbling Details', {
            'fields': ('ball_control', 'tight_possession', 'balance'),
            'classes': ('collapse',)
        }),
        ('Defending Details', {
            'fields': ('heading', 'jumping', 'defensive_awareness', 'tackling', 'defensive_engagement', 'aggression'),
            'classes': ('collapse',)
        }),
        ('Passing Details', {
            'fields': ('low_pass', 'lofted_pass', 'set_piece_taking', 'curl'),
            'classes': ('collapse',)
        }),
        ('Physicality Details', {
            'fields': ('speed', 'acceleration', 'physical_contact', 'stamina'),
            'classes': ('collapse',)
        }),
        ('Goalkeeper Details', {
            'fields': ('gk_awareness', 'gk_catching', 'gk_parrying', 'gk_reflexes', 'gk_reach'),
            'classes': ('collapse',)
        }),
        ('Characteristics', {
            'fields': ('weak_foot_usage', 'weak_foot_acc', 'form', 'injury_resistance'),
            'classes': ('collapse',)
        }),
        ('Playing Style', {
            'fields': ('playing_style', 'skills'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Matchday)
class MatchdayAdmin(admin.ModelAdmin):
    list_display = ('number', 'name', 'start_date', 'end_date', 'is_current', 'get_matches_count')
    list_filter = ('is_current', 'start_date')
    search_fields = ('number', 'name')
    fields = ('number', 'name', 'description', 'start_date', 'end_date', 'is_current')

    def get_matches_count(self, obj):
        return obj.matches.count()

    get_matches_count.short_description = 'Matches'


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('matchday', 'home_team', 'away_team', 'match_date', 'get_result', 'status')
    list_filter = ('matchday', 'status', 'match_date')
    search_fields = ('home_team__name', 'away_team__name')
    fields = ('matchday', 'home_team', 'away_team', 'match_date', 'home_team_goals', 'away_team_goals', 'status',
              'notes')
    date_hierarchy = 'match_date'

    def get_result(self, obj):
        return f"{obj.home_team_goals} - {obj.away_team_goals}"

    get_result.short_description = 'Result'


@admin.register(Standing)
class StandingAdmin(admin.ModelAdmin):
    list_display = ('team', 'season', 'played', 'won', 'drawn', 'lost', 'points')
    list_filter = ('season', 'points')
    search_fields = ('team__name', 'season__name')
    fields = ('season', 'team', 'played', 'won', 'drawn', 'lost', 'goals_for', 'goals_against', 'points')
    readonly_fields = ('season', 'team')


@admin.register(PlayerStatistic)
class PlayerStatisticAdmin(admin.ModelAdmin):
    list_display = ('player', 'season', 'appearances', 'goals', 'assists', 'yellow_cards', 'red_cards')
    list_filter = ('season', 'goals', 'assists')
    search_fields = ('player__common_name', 'season__name')
    fields = ('season', 'player', 'appearances', 'goals', 'assists', 'minutes_played', 'yellow_cards', 'red_cards',
              'shots', 'shots_on_target', 'pass_accuracy', 'dribble_success', 'clean_sheets')


@admin.register(SeasonStats)
class SeasonStatsAdmin(admin.ModelAdmin):
    list_display = ('player', 'season', 'appearances', 'goals', 'assists')
    list_filter = ('season', 'player__team')
    search_fields = ('player__common_name', 'season')


@admin.register(SubAttribute)
class SubAttributeAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')
    list_filter = ('category',)
    search_fields = ('name',)
    ordering = ('category', 'name')


@admin.register(PlayerSubAttributeValue)
class PlayerSubAttributeValueAdmin(admin.ModelAdmin):
    list_display = ('player', 'sub_attribute', 'value')
    list_filter = ('sub_attribute__category',)
    search_fields = ('player__common_name',)


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'season', 'media_type', 'uploaded_at', 'order']
    list_filter = ['season', 'media_type', 'uploaded_at']
    search_fields = ['title', 'description']
    ordering = ['-order', '-uploaded_at']

    fieldsets = (
        ('Informations', {
            'fields': ('season', 'title', 'description', 'media_type')
        }),
        ('Média', {
            'fields': ('image', 'video_url'),
            'description': 'Uploadez une image OU collez l\'URL d\'une vidéo YouTube'
        }),
        ('Options', {
            'fields': ('order',)
        }),
    )


@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
    list_display = ['name', 'season', 'format', 'status', 'get_teams_count', 'start_date']
    list_filter = ['season', 'format', 'status', 'start_date']
    search_fields = ['name', 'description']
    fieldsets = (
        ('Informations', {
            'fields': ('name', 'description', 'season', 'logo')
        }),
        ('Dates', {
            'fields': ('start_date', 'end_date')
        }),
        ('Configuration', {
            'fields': ('format', 'status', 'max_teams')
        }),
    )


@admin.register(TournamentTeam)
class TournamentTeamAdmin(admin.ModelAdmin):
    list_display = ['team', 'tournament', 'points', 'matches_played', 'group']
    list_filter = ['tournament', 'group', 'eliminated']
    search_fields = ['team__name', 'tournament__name']
    readonly_fields = ['matches_played', 'wins', 'draws', 'losses', 'goals_for', 'goals_against', 'points']


@admin.register(TournamentMatch)
class TournamentMatchAdmin(admin.ModelAdmin):
    list_display = ['get_match_display', 'tournament', 'match_date', 'status', 'round_number']
    list_filter = ['tournament', 'status', 'match_date']
    search_fields = ['home_team__team__name', 'away_team__team__name']
    fieldsets = (
        ('Match', {
            'fields': ('tournament', 'home_team', 'away_team')
        }),
        ('Résultat', {
            'fields': ('home_team_goals', 'away_team_goals', 'status')
        }),
        ('Détails', {
            'fields': ('match_date', 'round_number', 'group', 'matchday', 'notes')
        }),
    )

    def get_match_display(self, obj):
        return f"{obj.home_team.team.name} vs {obj.away_team.team.name}"
    get_match_display.short_description = "Match"


@admin.register(TournamentStandings)
class TournamentStandingsAdmin(admin.ModelAdmin):
    list_display = ['tournament', 'updated_at']
    readonly_fields = ['updated_at']