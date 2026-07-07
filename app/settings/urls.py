from django.urls import path
from .views import TaskListAPIView, TaskDetailAPIView

urlpatterns = [
    path('tasks/', TaskListAPIView.as_view(), name='task-list'),
    path('tasks/<int:id>/', TaskDetailAPIView.as_view(), name='task-detail'),
]



































# from django.urls import path

# from app.settings.views import CategoryAPIView, ProductListAPIView, ProductCreateAPIView, ProductReadAPIView, ProductUpdateAPIView, ProductDeleteAPIView

# urlpatterns = [
#     path("category-list", CategoryAPIView.as_view(), name="category-list"),
#     path("product-list", ProductListAPIView.as_view(), name="product-list"),
#     path("product-create", ProductCreateAPIView.as_view(), name="create"),
#     path("product-read/<int:pk>/", ProductReadAPIView.as_view(), name="read"),
#     path("product-update/<int:pk>/", ProductUpdateAPIView.as_view(), name="update"),
#     path("product-delete/<int:pk>/", ProductDeleteAPIView.as_view(), name="delete"),
# ]