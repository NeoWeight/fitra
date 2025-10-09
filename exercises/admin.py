from django.contrib import admin
from .models import Muscle, Exercise

# Register your models here.
@admin.register(Muscle)
class MuscleAdmin(admin.ModelAdmin):
    pass

# ----------------------------
# Exercise Admin
# ----------------------------
@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    filter_horizontal = ("secondary_muscles",)