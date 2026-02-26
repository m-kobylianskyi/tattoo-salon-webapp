from django.db import models
from django.utils.text import slugify
import os

class SliderItem(models.Model):
    name = models.CharField(max_length=255, blank=True)
    image = models.ImageField(upload_to='slider/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.name and self.image:
            self.name = os.path.splitext(os.path.basename(self.image.name))[0]
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Slider Item'
        verbose_name_plural = 'Slider Items'


class GalerieItem(models.Model):
    CATEGORY_CHOICES = [
        ('tattoos', 'Tattoos'),
        ('piercings', 'Piercings'),
        ('haar', 'Haar'),
    ]
    
    name = models.CharField(max_length=255, blank=True)
    image = models.ImageField(upload_to='gallery/')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='tattoos')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.name and self.image:
            self.name = os.path.splitext(os.path.basename(self.image.name))[0]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Galerie Item'
        verbose_name_plural = 'Galerie Items'
        ordering = ['-created_at']