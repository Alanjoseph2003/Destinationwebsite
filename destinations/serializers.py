from rest_framework import serializers
from .models import *



class DestinationImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = DestinationImage
        fields = ["id", "image"]

class DestinationSerializer(serializers.ModelSerializer):
    images = DestinationImageSerializer(many=True, read_only=True)  # remove source

    class Meta:
        model = Destination
        fields = [
            "id",
            "name",
            "weather",
            "state",
            "district",
            "google_map_link",
            "description",
            "images",
        ]
