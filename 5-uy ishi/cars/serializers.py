from rest_framework import serializers

from .models import Cars, CarBrand


class CarBrandSerializers(serializers.ModelSerializer):
    class Meta:
        model = CarBrand
        fields = '__all__'


class CarsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Cars
        fields = '__all__'
