from django.core.management.base import BaseCommand
from routes.models import AirportNode


class Command(BaseCommand):
    help = 'Seed airport tree from the image (skips I and O)'

    def handle(self, *args, **kwargs):
        AirportNode.objects.all().delete()
        A = AirportNode.objects.create(code='A', position='root', distance_from_parent=0)
        B = AirportNode.objects.create(code='B', parent=A, distance_from_parent=20, position='left')
        C = AirportNode.objects.create(code='C', parent=A, distance_from_parent=30, position='right')
        H = AirportNode.objects.create(code='H', parent=B, distance_from_parent=15, position='left')
        J = AirportNode.objects.create(code='J', parent=B, distance_from_parent=25, position='right')
        K = AirportNode.objects.create(code='K', parent=C, distance_from_parent=22, position='left')
        L = AirportNode.objects.create(code='L', parent=C, distance_from_parent=35, position='right')
        AirportNode.objects.create(code='M', parent=H, distance_from_parent=8, position='left')
        AirportNode.objects.create(code='N', parent=H, distance_from_parent=9, position='right')
        AirportNode.objects.create(code='P', parent=J, distance_from_parent=14, position='left')
        AirportNode.objects.create(code='Q', parent=J, distance_from_parent=16, position='right')
        AirportNode.objects.create(code='R', parent=K, distance_from_parent=19, position='left')
        AirportNode.objects.create(code='S', parent=K, distance_from_parent=21, position='right')
        AirportNode.objects.create(code='T', parent=L, distance_from_parent=23, position='right')
        self.stdout.write(self.style.SUCCESS('Tree seeded successfully!'))
