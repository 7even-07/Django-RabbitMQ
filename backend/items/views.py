from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Item
from .serializers import ItemSerializer
from .rabbitmq import publish_item
from rest_framework.parsers import JSONParser, FormParser, MultiPartParser

class ItemViewSet(ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    parser_classes = [JSONParser, FormParser, MultiPartParser]

    def perform_create(self, serializer):
        item = serializer.save()
        publish_item(item)