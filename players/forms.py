from django import forms
from .models import Player, Team, Match, PlayerStatistic, Standing


class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = [
            'common_name', 'first_name', 'last_name', 'team', 'shirt_number',
            'position', 'date_of_birth', 'nationality', 'height_cm', 'weight_kg',
            'preferred_foot', 'image', 'overall', 'attacking', 'dribbling',
            'defending', 'passing', 'physicality', 'goalkeeping', 'playing_style', 'skills'
        ]
        widgets = {
            'common_name': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'team': forms.Select(attrs={'class': 'form-select'}),
            'shirt_number': forms.NumberInput(attrs={'class': 'form-control'}),
            'position': forms.Select(attrs={'class': 'form-select'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'nationality': forms.TextInput(attrs={'class': 'form-control'}),
            'height_cm': forms.NumberInput(attrs={'class': 'form-control'}),
            'weight_kg': forms.NumberInput(attrs={'class': 'form-control'}),
            'preferred_foot': forms.Select(attrs={'class': 'form-select'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'overall': forms.NumberInput(attrs={'class': 'form-control'}),
            'attacking': forms.NumberInput(attrs={'class': 'form-control'}),
            'dribbling': forms.NumberInput(attrs={'class': 'form-control'}),
            'defending': forms.NumberInput(attrs={'class': 'form-control'}),
            'passing': forms.NumberInput(attrs={'class': 'form-control'}),
            'physicality': forms.NumberInput(attrs={'class': 'form-control'}),
            'goalkeeping': forms.NumberInput(attrs={'class': 'form-control'}),
            'playing_style': forms.TextInput(attrs={'class': 'form-control'}),
            'skills': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name', 'country', 'logo', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'logo': forms.FileInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class MatchForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ['matchday', 'home_team', 'away_team', 'match_date', 'home_team_goals', 'away_team_goals', 'status', 'notes']
        widgets = {
            'matchday': forms.Select(attrs={'class': 'form-select'}),
            'home_team': forms.Select(attrs={'class': 'form-select'}),
            'away_team': forms.Select(attrs={'class': 'form-select'}),
            'match_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'home_team_goals': forms.NumberInput(attrs={'class': 'form-control'}),
            'away_team_goals': forms.NumberInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
