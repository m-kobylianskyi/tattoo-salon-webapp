from django.contrib import admin
from django.utils.html import format_html
from .models import GalerieItem ,SliderItem


@admin.register(SliderItem)
class SliderItemAdmin(admin.ModelAdmin):
    list_display = ('image_thumbnail', 'created_at')
    list_display_links = ('image_thumbnail',)
    list_filter = ('created_at', )
    search_fields = ('name',)
    readonly_fields = ('image_preview', 'created_at', 'updated_at')
    fields = ('name', 'image', 'image_preview', 'created_at', 'updated_at')

    def image_thumbnail(self, obj):
        """Small thumbnail for list view"""
        if obj.image:
            return format_html(
                '<img src="{}" height="80" style="object-fit: cover; border-radius: 4px; display: block;" />',
                obj.image.url
            )
        return format_html('<div style="max-width: 500px; max-height: 200px; background:#ddd; border-radius:4px; display:flex; align-items:center; justify-content:center;">No image</div>')
    image_thumbnail.short_description = 'Preview'
    
    def image_preview(self, obj):
        """Larger preview for detail view"""
        if obj.image:
            return format_html('<img src="{}" style="max-width: 500px; max-height: 500px; border-radius: 8px; margin-top: 10px;" />', obj.image.url)
        return "No image uploaded yet"
    image_preview.short_description = 'Current Image'


@admin.register(GalerieItem)
class GalerieItemAdmin(admin.ModelAdmin):
    list_display = ('image_thumbnail', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('name',)
    readonly_fields = ('image_preview', 'created_at', 'updated_at')

    def image_thumbnail(self, obj):
        """Thumbnail with better styling for list view"""
        if obj.image:
            return format_html(
                '<img src="{}" width="80" height="80" style="object-fit: cover; border-radius: 4px; display: block;" />',
                obj.image.url
            )
        return format_html('<div style="width:80px; height:80px; background:#ddd; border-radius:4px; display:flex; align-items:center; justify-content:center; font-size:10px; color:#666;">No image</div>')
    image_thumbnail.short_description = 'Preview'
    
    def image_preview(self, obj):
        """Larger preview for detail view"""
        if obj.image:
            return format_html('<img src="{}" style="max-width: 500px; max-height: 500px; border-radius: 8px; margin-top: 10px;" />', obj.image.url)
        return "No image uploaded yet"
    image_preview.short_description = 'Current Image'