from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


CATEGORY_CHOICES = [
    ('cardio', 'Cardio'),
    ('strength', 'Strength'),
    ('yoga', 'Yoga'),
    ('hiit', 'HIIT'),
    ('pilates', 'Pilates'),
    ('crossfit', 'Crossfit'),
    ('stretching', 'Stretching'),
]

LEVEL_CHOICES = [
    ('beginner', 'Beginner'),
    ('intermediate', 'Intermediate'),
    ('advanced', 'Advanced'),
]
# Create your models here.
class Trainer(models.Model):
    name= models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    years_of_experience = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(60)])
    official_website = models.URLField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.name #кога Django/Python треба да го прикаже објектот како текст, да го прикаже неговото name


class Training(models.Model):
    name= models.CharField(max_length=100)
    image = models.ImageField(upload_to='products/')
    # Тука едноставно ги доделуваме листите погоре преку 'choices'
    category=models.CharField(max_length=20,choices=CATEGORY_CHOICES,default='cardio')
    level=models.CharField(max_length=20,choices=LEVEL_CHOICES,default='advanced')

    duration = models.IntegerField(validators=[MinValueValidator(1)])
    capacity = models.IntegerField(validators=[MinValueValidator(1)])
    price = models.DecimalField(max_digits=8, decimal_places=2)

    # Врската со тренерот
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE, related_name='trainings')
    def __str__(self):
        return self.name #кога Django/Python треба да го прикаже објектот како текст, да го прикаже неговото name
