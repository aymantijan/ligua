from django.db import models
from datetime import date


class Season(models.Model):
    name = models.CharField(max_length=100, unique=True)
    start_year = models.IntegerField()
    end_year = models.IntegerField()
    is_current = models.BooleanField(default=False)

    class Meta:
        ordering = ['-start_year']
        verbose_name_plural = 'Seasons'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.is_current:
            Season.objects.exclude(pk=self.pk).update(is_current=False)
        super().save(*args, **kwargs)


class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)
    logo = models.ImageField(upload_to='team_logos/', blank=True, null=True)
    logo_url = models.URLField(blank=True, null=True)
    country = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True, default='')

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Teams'

    def __str__(self):
        return self.name

    def get_logo_url(self):
        if self.logo:
            return self.logo.url
        return self.logo_url or '/static/images/default_logo.png'

    def get_average_attacking(self):
        avg = self.players.aggregate(models.Avg('attacking'))['attacking__avg']
        return round(avg, 1) if avg else 0

    def get_average_midfield(self):
        avg = self.players.aggregate(models.Avg('passing'))['passing__avg']
        return round(avg, 1) if avg else 0

    def get_average_defense(self):
        avg = self.players.aggregate(models.Avg('defending'))['defending__avg']
        return round(avg, 1) if avg else 0

    def get_average_speed(self):
        """Calcule la moyenne de vitesse (SPD) de l'équipe"""
        avg = self.players.aggregate(models.Avg('speed'))['speed__avg']
        return round(avg, 1) if avg else 0

    def get_average_strength(self):
        """Calcule la moyenne de force physique (STR) de l'équipe"""
        avg = self.players.aggregate(models.Avg('physical_contact'))['physical_contact__avg']
        return round(avg, 1) if avg else 0

    def get_players_count(self):
        return self.players.count()


class Player(models.Model):
    POSITION_CHOICES = [
        ('GK', 'Goalkeeper'),
        ('CB', 'Center Back'),
        ('LB', 'Left Back'),
        ('RB', 'Right Back'),
        ('CDM', 'Defensive Midfield'),
        ('CM', 'Central Midfield'),
        ('CAM', 'Attacking Midfield'),
        ('LM', 'Left Midfield'),
        ('RM', 'Right Midfield'),
        ('LW', 'Left Wing'),
        ('RW', 'Right Wing'),
        ('ST', 'Striker'),
        ('CF', 'Center Forward'),
    ]

    FOOT_CHOICES = [
        ('LEFT', 'Left'),
        ('RIGHT', 'Right'),
        ('BOTH', 'Both'),
    ]

    FORM_CHOICES = [
        ('UNWAVERING', 'Unwavering'),
        ('GOOD', 'Good'),
        ('AVERAGE', 'Average'),
        ('POOR', 'Poor'),
    ]

    INJURY_CHOICES = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
    ]

    WEAK_FOOT_USAGE = [
        ('ALMOST_NEVER', 'Almost Never'),
        ('RARELY', 'Rarely'),
        ('SOMETIMES', 'Sometimes'),
        ('OFTEN', 'Often'),
        ('VERY_OFTEN', 'Very Often'),
    ]

    # Basic Info
    common_name = models.CharField(max_length=150)
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')
    shirt_number = models.IntegerField()
    position = models.CharField(max_length=10, choices=POSITION_CHOICES)

    # Personal Info
    date_of_birth = models.DateField()
    nationality = models.CharField(max_length=100)
    height_cm = models.IntegerField(null=True, blank=True)
    weight_kg = models.IntegerField(null=True, blank=True)
    preferred_foot = models.CharField(max_length=10, choices=FOOT_CHOICES, default='RIGHT')
    image = models.ImageField(upload_to='player_images/', blank=True, null=True)
    image_url = models.URLField(blank=True, null=True)

    # Main Attributes (0-100)
    overall = models.IntegerField(default=40)
    attacking = models.IntegerField(default=40)
    dribbling = models.IntegerField(default=40)
    defending = models.IntegerField(default=40)
    passing = models.IntegerField(default=40)
    physicality = models.IntegerField(default=40)
    goalkeeping = models.IntegerField(default=40)

    # Attacking Details
    offensive_awareness = models.IntegerField(default=40)
    finishing = models.IntegerField(default=40)
    kicking_power = models.IntegerField(default=40)

    # Dribbling Details
    ball_control = models.IntegerField(default=40)
    tight_possession = models.IntegerField(default=40)
    balance = models.IntegerField(default=40)

    # Defending Details
    heading = models.IntegerField(default=40)
    jumping = models.IntegerField(default=40)
    defensive_awareness = models.IntegerField(default=40)
    tackling = models.IntegerField(default=40)
    defensive_engagement = models.IntegerField(default=40)
    aggression = models.IntegerField(default=40)

    # Passing Details
    low_pass = models.IntegerField(default=40)
    lofted_pass = models.IntegerField(default=40)
    set_piece_taking = models.IntegerField(default=40)
    curl = models.IntegerField(default=40)

    # Physicality Details
    speed = models.IntegerField(default=65)
    acceleration = models.IntegerField(default=40)
    physical_contact = models.IntegerField(default=40)
    stamina = models.IntegerField(default=40)

    # Goalkeeper Details
    gk_awareness = models.IntegerField(default=40)
    gk_catching = models.IntegerField(default=40)
    gk_parrying = models.IntegerField(default=40)
    gk_reflexes = models.IntegerField(default=40)
    gk_reach = models.IntegerField(default=40)

    # Characteristics
    weak_foot_usage = models.CharField(max_length=20, choices=WEAK_FOOT_USAGE, default='SOMETIMES')
    weak_foot_acc = models.CharField(max_length=20, choices=[('LOW', 'Low'), ('MEDIUM', 'Medium'), ('HIGH', 'High')],
                                     default='MEDIUM')
    form = models.CharField(max_length=20, choices=FORM_CHOICES, default='GOOD')
    injury_resistance = models.CharField(max_length=20, choices=INJURY_CHOICES, default='MEDIUM')

    # Playing Style
    playing_style = models.CharField(max_length=100, blank=True, default='')

    # Skills
    skills = models.TextField(default='', blank=True, help_text='Comma-separated skills')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-overall', 'common_name']
        indexes = [
            models.Index(fields=['common_name']),
            models.Index(fields=['team']),
            models.Index(fields=['position']),
        ]

    def __str__(self):
        return f"{self.common_name} ({self.team.name})"

    @property
    def age(self):
        today = date.today()
        return today.year - self.date_of_birth.year - (
                (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )

    def get_position_display_full(self):
        return dict(self.POSITION_CHOICES).get(self.position, self.position)

    def get_preferred_foot_display(self):
        return dict(self.FOOT_CHOICES).get(self.preferred_foot, self.preferred_foot)

    def get_skills_list(self):
        return [s.strip() for s in self.skills.split(',') if s.strip()]

    def get_radar_data(self):
        return {
            'shooting': self.attacking,
            'passing': self.passing,
            'dribbling': self.dribbling,
            'defense': self.defending,
            'physical': self.physicality,
            'goalkeeping': self.goalkeeping,
        }

    def get_image_url(self):
        if self.image:
            return self.image.url
        return self.image_url or '/static/images/default_player.png'


class Matchday(models.Model):
    number = models.IntegerField(unique=True)
    name = models.CharField(max_length=100, blank=True, default='')
    description = models.TextField(blank=True, default='')
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)

    class Meta:
        ordering = ['number']
        verbose_name_plural = 'Matchdays'

    def __str__(self):
        return f'Matchday {self.number}'

    def save(self, *args, **kwargs):
        if self.is_current:
            Matchday.objects.exclude(pk=self.pk).update(is_current=False)
        super().save(*args, **kwargs)


class Match(models.Model):
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('LIVE', 'Live'),
        ('FINISHED', 'Finished'),
        ('POSTPONED', 'Postponed'),
    ]

    matchday = models.ForeignKey(Matchday, on_delete=models.CASCADE, related_name='matches')
    home_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='home_matches')
    away_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='away_matches')

    match_date = models.DateTimeField()

    home_team_goals = models.IntegerField(default=0)
    away_team_goals = models.IntegerField(default=0)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED')

    notes = models.TextField(blank=True, default='')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['match_date']
        verbose_name_plural = 'Matches'
        unique_together = ('matchday', 'home_team', 'away_team')

    def __str__(self):
        return f"{self.home_team.name} vs {self.away_team.name}"

    def get_status_display_nice(self):
        if self.status == 'SCHEDULED':
            return 'Scheduled'
        elif self.status == 'LIVE':
            return 'Live'
        elif self.status == 'FINISHED':
            return 'Finished'
        elif self.status == 'POSTPONED':
            return 'Postponed'

    def get_result_text(self):
        if self.status == 'FINISHED':
            return f"{self.home_team_goals} - {self.away_team_goals}"
        return "-"


class Standing(models.Model):
    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name='standings')
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='standings')

    played = models.IntegerField(default=0)
    won = models.IntegerField(default=0)
    drawn = models.IntegerField(default=0)
    lost = models.IntegerField(default=0)
    goals_for = models.IntegerField(default=0)
    goals_against = models.IntegerField(default=0)
    points = models.IntegerField(default=0)

    class Meta:
        unique_together = ('season', 'team')
        ordering = ['-points', '-goals_for']
        verbose_name_plural = 'Standings'

    def __str__(self):
        return f"{self.team.name} - {self.season.name}"

    @property
    def goal_difference(self):
        return self.goals_for - self.goals_against

    @property
    def goal_average(self):
        if self.goals_for == 0:
            return 0
        return round(self.goals_for / self.goals_against, 2) if self.goals_against > 0 else self.goals_for


class PlayerStatistic(models.Model):
    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name='player_stats')
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='season_statistics')

    appearances = models.IntegerField(default=0)
    goals = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    minutes_played = models.IntegerField(default=0)
    yellow_cards = models.IntegerField(default=0)
    red_cards = models.IntegerField(default=0)
    shots = models.IntegerField(default=0)
    shots_on_target = models.IntegerField(default=0)
    pass_accuracy = models.FloatField(default=0)
    dribble_success = models.IntegerField(default=0)
    clean_sheets = models.IntegerField(default=0)

    class Meta:
        unique_together = ('season', 'player')
        ordering = ['-goals']
        verbose_name_plural = 'Player Statistics'

    def __str__(self):
        return f"{self.player.common_name} - {self.season.name}"


class SeasonStats(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='season_stats')
    season = models.CharField(max_length=9)

    appearances = models.IntegerField(default=0)
    goals = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    minutes_played = models.IntegerField(default=0)
    shots = models.IntegerField(default=0)
    shots_on_target = models.IntegerField(default=0)
    pass_accuracy = models.FloatField(default=0)
    dribble_success = models.IntegerField(default=0)

    class Meta:
        unique_together = ('player', 'season')
        ordering = ['-season']
        verbose_name_plural = 'Season Stats'

    def __str__(self):
        return f"{self.player.common_name} - {self.season}"


class SubAttribute(models.Model):
    """Sous-attributs organisés par catégorie"""

    CATEGORY_CHOICES = [
        ('ATT', 'Attacking'),
        ('DRI', 'Dribbling'),
        ('DEF', 'Defending'),
        ('PAS', 'Passing'),
        ('PHY', 'Physicality'),
        ('GK', 'Goalkeeping'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=3, choices=CATEGORY_CHOICES)

    class Meta:
        unique_together = ('name', 'category')
        ordering = ['category', 'name']

    def __str__(self):
        return f"{self.get_category_display()} - {self.name}"


class PlayerSubAttributeValue(models.Model):
    """Valeurs des sous-attributs pour chaque joueur"""
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='sub_attribute_values')
    sub_attribute = models.ForeignKey(SubAttribute, on_delete=models.CASCADE)
    value = models.IntegerField(default=50)  # De 0 à 100

    class Meta:
        unique_together = ('player', 'sub_attribute')

    def __str__(self):
        return f"{self.player.common_name} - {self.sub_attribute.name}: {self.value}"


class GalleryItem(models.Model):
    MEDIA_TYPE_CHOICES = [
        ('PHOTO', 'Photo'),
        ('VIDEO', 'Video'),
    ]

    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name='gallery_items')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')

    media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES)

    # Pour les photos
    image = models.ImageField(upload_to='gallery/%Y/%m/', blank=True, null=True)

    # Pour les vidéos (URL YouTube, Vimeo, etc.)
    video_url = models.URLField(blank=True, null=True, help_text="Collez l'URL de la vidéo (YouTube, Vimeo, etc.)")

    # Métadonnées
    uploaded_at = models.DateTimeField(auto_now_add=True)
    order = models.IntegerField(default=0, help_text="Pour trier l'ordre d'affichage")

    class Meta:
        ordering = ['-order', '-uploaded_at']
        verbose_name_plural = 'Gallery Items'

    def __str__(self):
        return f"{self.title} - {self.season.name}"

    def get_thumbnail(self):
        """Récupère la miniature de la vidéo YouTube"""
        if self.media_type == 'VIDEO' and self.video_url:
            if 'youtube.com' in self.video_url or 'youtu.be' in self.video_url:
                # Extraire l'ID de la vidéo YouTube
                if 'youtu.be' in self.video_url:
                    video_id = self.video_url.split('/')[-1]
                else:
                    video_id = self.video_url.split('v=')[1].split('&')[0]
                return f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
        return None

    def get_video_embed_url(self):
        """Convertit l'URL YouTube en URL d'embed"""
        if 'youtube.com' in self.video_url or 'youtu.be' in self.video_url:
            if 'youtu.be' in self.video_url:
                video_id = self.video_url.split('/')[-1]
            else:
                video_id = self.video_url.split('v=')[1].split('&')[0]
            return f"https://www.youtube.com/embed/{video_id}"
        return self.video_url


class Tournament(models.Model):
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('ONGOING', 'Ongoing'),
        ('FINISHED', 'Finished'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name='tournaments')

    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED')

    # Type de tournoi
    format = models.CharField(
        max_length=20,
        choices=[
            ('KNOCKOUT', 'Knockout (Élimination directe)'),
            ('GROUP', 'Group Stage (Poules)'),
            ('ROUND_ROBIN', 'Round Robin (Tous contre tous)'),
        ],
        default='KNOCKOUT'
    )

    # Nombre d'équipes
    max_teams = models.IntegerField(default=8)

    # Image/Logo
    logo = models.ImageField(upload_to='tournament_logos/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']
        verbose_name_plural = 'Tournaments'

    def __str__(self):
        return self.name

    def get_teams_count(self):
        return self.teams.count()

    def get_logo_url(self):
        if self.logo:
            return self.logo.url
        return '/static/images/default_tournament.jpeg'


class TournamentTeam(models.Model):
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE, related_name='teams')
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    # Stats du tournoi
    matches_played = models.IntegerField(default=0)
    wins = models.IntegerField(default=0)
    draws = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    goals_for = models.IntegerField(default=0)
    goals_against = models.IntegerField(default=0)
    points = models.IntegerField(default=0)

    # Pour knockout
    eliminated = models.BooleanField(default=False)

    # Pour group stage
    group = models.CharField(max_length=10, blank=True, default='', help_text="Ex: Group A, Group B")

    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('tournament', 'team')
        ordering = ['-points', '-goals_for']
        verbose_name_plural = 'Tournament Teams'

    def __str__(self):
        return f"{self.team.name} - {self.tournament.name}"

    @property
    def goal_difference(self):
        return self.goals_for - self.goals_against


class TournamentMatch(models.Model):
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('LIVE', 'Live'),
        ('FINISHED', 'Finished'),
        ('POSTPONED', 'Postponed'),
    ]

    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE, related_name='matches')

    # Teams
    home_team = models.ForeignKey(
        TournamentTeam,
        on_delete=models.CASCADE,
        related_name='home_matches'
    )
    away_team = models.ForeignKey(
        TournamentTeam,
        on_delete=models.CASCADE,
        related_name='away_matches'
    )

    # Résultat
    home_team_goals = models.IntegerField(default=0)
    away_team_goals = models.IntegerField(default=0)

    # Détails
    match_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED')

    # Pour knockout
    round_number = models.IntegerField(null=True, blank=True, help_text="1=Quarts, 2=Demi, 3=Finale")

    # Pour group stage
    matchday = models.IntegerField(null=True, blank=True)
    group = models.CharField(max_length=10, blank=True, default='')

    notes = models.TextField(blank=True, default='')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['match_date']
        verbose_name_plural = 'Tournament Matches'
        unique_together = ('tournament', 'home_team', 'away_team')

    def __str__(self):
        return f"{self.home_team.team.name} vs {self.away_team.team.name} ({self.tournament.name})"

    def get_status_display_nice(self):
        status_map = {
            'SCHEDULED': 'À venir',
            'LIVE': 'En direct',
            'FINISHED': 'Terminé',
            'POSTPONED': 'Reporté',
        }
        return status_map.get(self.status, self.status)


class TournamentStandings(models.Model):
    """Classement par groupe ou général"""
    tournament = models.OneToOneField(
        Tournament,
        on_delete=models.CASCADE,
        related_name='standings'
    )

    # Sera mis à jour automatiquement après chaque match
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Tournament Standings'

    def __str__(self):
        return f"Standings - {self.tournament.name}"
