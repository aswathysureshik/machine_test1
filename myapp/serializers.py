from .models import Food,Category
from rest_framework import serializers

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="__all__"


class FoodSerializer(serializers.ModelSerializer):

    food_category=CategorySerializer()

    class Meta:
        model=Food
        fields="__all__"

