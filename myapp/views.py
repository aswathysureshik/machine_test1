from django.shortcuts import render
from .models import Food,Category
from .serializers import FoodSerializer,CategorySerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view


@api_view(["GET"])
def all_category(request):
    category_data=Category.objects.all()
    serializer_obj=CategorySerializer(category_data,many=True)
    json_data=serializer_obj.data
    return Response(json_data)


