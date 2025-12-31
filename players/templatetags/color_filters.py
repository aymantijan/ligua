from django import template

register = template.Library()


@register.filter
def get_color(value):
    """Retourne la couleur RGB basée sur la valeur"""
    try:
        value = int(value)
    except (ValueError, TypeError):
        return 'rgb(100, 100, 100)'  # Couleur par défaut

    if value <= 69:
        return 'rgb(253, 55, 48)'  # Rouge
    elif value <= 79:
        return 'rgb(251, 178, 6)'  # Orange
    elif value <= 89:
        return 'rgb(168, 254, 2)'  # Vert clair
    else:  # > 90
        return 'rgb(2, 254, 197)'  # Cyan
