from django.contrib import admin
from .models import Dataset, ImageClass, GeneratedImage

@admin.register(Dataset)
class DatasetAdmin(admin.ModelAdmin):
    list_display = ['name', 'base_prompt', 'num_classes', 'images_per_class', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'base_prompt']

@admin.register(ImageClass)
class ImageClassAdmin(admin.ModelAdmin):
    list_display = ['name', 'dataset', 'prompt']
    list_filter = ['dataset']
    search_fields = ['name', 'prompt']

@admin.register(GeneratedImage)
class GeneratedImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'image_class', 'created_at']
    list_filter = ['image_class__dataset', 'created_at']

