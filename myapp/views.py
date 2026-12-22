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


@api_view(["GET"])
def single_category(request,id):
    category_data=Category.objects.get(id=id)
    serializer_obj=CategorySerializer(category_data,many=False)
    json_data=serializer_obj.data
    return Response(json_data)


@api_view(["POST"])
def add_category(request):
    serializer_obj=CategorySerializer(data=request.data)
    if serializer_obj.is_valid():
        serializer_obj.save()
        return Response("Category Added")
    return Response(serializer_obj.errors)


@api_view(["POST"])
def delete_category(request,id):
    data=Category.objects.get(id=id)
    data.delete()
    return Response("Category deleted")


@api_view(["PUT"])
def update_category(request,id):
    category_data=Category.objects.get(id=id)
    serializer_obj=CategorySerializer(data=request.data,instance=category_data,partial=True)
    if serializer_obj.is_valid():
            serializer_obj.save()
            return Response("Category updated")
    return Response(serializer_obj.errors)


@api_view(["GET"])
def all_food(request):
    food_data=Food.objects.all()
    serializer_obj=FoodSerializer(food_data,many=True)
    json_data=serializer_obj.data
    return Response(json_data)


@api_view(["GET"])
def single_food(request,id):
    food_data=Food.objects.get(id=id)
    serializer_obj=FoodSerializer(food_data,many=False)
    json_data=serializer_obj.data
    return Response(json_data)


@api_view(["POST"])
def add_food(request):
    serializer_obj=FoodSerializer(data=request.data)
    if serializer_obj.is_valid():
        serializer_obj.save()
        return Response("Food Added")
    return Response(serializer_obj.errors)


@api_view(["POST"])
def delete_food(request,id):
    data=Food.objects.get(id=id)
    data.delete()
    return Response("Food deleted")



@api_view(["PUT"])
def update_food(request,id):
    food_data=Category.objects.get(id=id)
    serializer_obj=CategorySerializer(data=request.data,instance=food_data,partial=True)
    if serializer_obj.is_valid():
            serializer_obj.save()
            return Response("Category updated")
    return Response(serializer_obj.errors)

