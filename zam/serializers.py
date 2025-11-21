from rest_framework import serializers
from .models import Zam

class ZamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Zam
        fields = '__all__'