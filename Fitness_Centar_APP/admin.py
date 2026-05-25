from django.contrib import admin
from .models import Trainer, Training

# Стандардно регистрирање на моделите
# admin.site.register(Trainer)
# admin.site.register(Training)

@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'city', 'years_of_experience')
    search_fields = ('name', 'city')

@admin.register(Training)
class TrainingAdmin(admin.ModelAdmin):
    # Кои колони да се гледаат во табелата во Admin
    list_display = ('name', 'category', 'level', 'price', 'trainer')
    # Филтри од десната страна за брзо селектирање
    list_filter = ('category', 'level', 'trainer')
    # Опција за пребарување по име на тренингот
    search_fields = ('name',)