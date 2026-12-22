from django.db import models

class Category(models.Model):
    category_name=models.CharField(max_length=200)

class Food(models.Model):
    food_name=models.CharField(max_length=200)
    food_price=models.IntegerField()
    food_category=models.ForeignKey(Category,on_delete=models.CASCADE)
