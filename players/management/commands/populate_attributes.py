from django.core.management.base import BaseCommand
from players.models import SubAttribute, Player, PlayerSubAttributeValue


class Command(BaseCommand):
    help = 'Link player attributes to sub attributes'

    def handle(self, *args, **options):
        ATTRIBUTE_MAPPING = {
            'offensive_awareness': ('ATT', 'Offensive Awareness'),
            'finishing': ('ATT', 'Finishing'),
            'kicking_power': ('ATT', 'Kicking Power'),
            'ball_control': ('DRI', 'Ball Control'),
            'dribbling': ('DRI', 'Dribbling'),
            'tight_possession': ('DRI', 'Tight Possession'),
            'balance': ('DRI', 'Balance'),
            'heading': ('DEF', 'Heading'),
            'jumping': ('DEF', 'Jumping'),
            'defensive_awareness': ('DEF', 'Defensive Awareness'),
            'tackling': ('DEF', 'Tackling'),
            'defensive_engagement': ('DEF', 'Defensive Engagement'),
            'aggression': ('DEF', 'Aggression'),
            'low_pass': ('PAS', 'Low Pass'),
            'lofted_pass': ('PAS', 'Lofted Pass'),
            'set_piece_taking': ('PAS', 'Set Piece Taking'),
            'curl': ('PAS', 'Curl'),
            'speed': ('PHY', 'Speed'),
            'acceleration': ('PHY', 'Acceleration'),
            'physical_contact': ('PHY', 'Physical Contact'),
            'stamina': ('PHY', 'Stamina'),
            'gk_awareness': ('GK', 'GK Awareness'),
            'gk_catching': ('GK', 'GK Catching'),
            'gk_parrying': ('GK', 'GK Parrying'),
            'gk_reflexes': ('GK', 'GK Reflexes'),
            'gk_reach': ('GK', 'GK Reach'),
        }

        self.stdout.write(self.style.SUCCESS('Creating SubAttributes...'))
        for field_name, (category, attr_name) in ATTRIBUTE_MAPPING.items():
            sub_attr, created = SubAttribute.objects.get_or_create(
                name=attr_name,
                category=category
            )
            if created:
                self.stdout.write(f"✅ Created: {category} - {attr_name}")

        self.stdout.write(self.style.SUCCESS('\n✅ All SubAttributes created!'))
        self.stdout.write(self.style.SUCCESS('\nLinking player attributes...'))

        players = Player.objects.all()
        count = 0

        for player in players:
            for field_name, (category, attr_name) in ATTRIBUTE_MAPPING.items():
                value = getattr(player, field_name, None)

                if value is not None:
                    sub_attr = SubAttribute.objects.get(name=attr_name, category=category)
                    _, created = PlayerSubAttributeValue.objects.get_or_create(
                        player=player,
                        sub_attribute=sub_attr,
                        defaults={'value': value}
                    )
                    if created:
                        count += 1

        self.stdout.write(self.style.SUCCESS(f'✅ Created {count} attribute values!'))
