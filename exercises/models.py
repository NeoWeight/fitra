from django.db import models

# Create your models here.
    
class MuscleGroup(models.TextChoices):
    LEGS = "legs", "Legs"
    ARMS = "arms", "Arms"
    SHOULDERS = "shoulders", "Shoulders"
    BACK = "back", "Back"
    CORE = "core", "Core"
    CHEST = "chest", "Chest"
    
class Muscle(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    group = models.CharField(
        max_length=20,
        choices=MuscleGroup.choices,
    )

    def __str__(self):
        return f"{self.name} ({self.get_group_display()})"
    
class EquipmentType(models.TextChoices):
    NONE = "none", "None"
    BARBELL = "barbell", "Barbell"
    DUMBBELL = "dumbbell", "Dumbbell"
    KETTLEBELL = "kettlebell", "Kettlebell"
    MACHINE = "machine", "Machine"
    PLATE = "plate", "Plate"
    RESISTANCE_BAND = "resistance_band", "Resistance Band"
    
class Exercise(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='exercise_images/', null=True, blank=True)
    primary_muscle = models.ForeignKey(Muscle, related_name='primary_exercises', on_delete=models.CASCADE)
    secondary_muscles = models.ManyToManyField(Muscle, related_name='secondary_exercises', blank=True)
    equipment_type = models.CharField(
        max_length=20,
        choices=EquipmentType.choices,
        default=EquipmentType.NONE)

    def __str__(self):
        return self.name