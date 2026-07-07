from rest_framework import serializers
from datetime import date
from app.settings.models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'

 
    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError("Название задачи должно содержать минимум 5 символов.")
        return value

    def validate_description(self, value):
        if len(value) < 10:
            raise serializers.ValidationError("Описание задачи должно содержать минимум 10 символов.")
        return value


    def validate_priority(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Приоритет должен быть числом от 1 до 5.")
        return value

   
    def validate_deadline(self, value):
        if value < date.today():
            raise serializers.ValidationError("Дедлайн не может быть в прошлом.")
        return value


















































# from rest_framework import serializers

# from app.settings.models import Category, Product, ProductImage

# class CategorySerializers(serializers.ModelSerializer):
#     class Meta:
#         model = Category
#         fields = (
#             "name", "image"
#         )

# class ProductImageSerializers(serializers.ModelSerializer):
#     class Meta:
#         model = ProductImage
#         fields = (
#             "id", "image"
#         )

# class ProductSerializer(serializers.ModelSerializer):
#     images = ProductImageSerializers(
#         source="product_image",
#         many=True,
#         read_only=True
#     )
#     category = serializers.PrimaryKeyRelatedField(
#         queryset=Category.objects.all()
#     )

#     class Meta:
#         model = Product
#         fields = (
#             "id", "name", "description","price",
#             "created_at", "category", "images"
#         )

#     def validate_name(self, value):
#         if len(value) < 3:
#             raise serializers.ValidationError("Название продукта должно быть не менее 3 символов.")
#         return value 

#     def validate_price(self, value):
#         if value < 0:
#             raise serializers.ValidationError("Цена продукта должна быть положительным числом.")
#         return value

#     def validate_category(self, value):
#         if not Category.objects.filter(id=value.id).exists():
#             raise serializers.ValidationError("Выбранная категория не существует.")
#         return value

#     def validate(self, attrs):
#         name = attrs.get("name")
#         description = attrs.get("description")

#         if name and description:
#             if name.lower() in description.lower():
#                 raise serializers.ValidationError(
#                     "Описание продукта не должно содержать его название."
#                 )
#         return attrs