from django.db import models

# Create your models here.

class Settings(models.Model):
    title = models.CharField(max_length=150,verbose_name="Название")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Настройки сайта"
        verbose_name_plural = "Настройки сайта"