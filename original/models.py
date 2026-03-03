from django.db import models

# Create your models here.
class Cars(models.Model):
    nomi = models.CharField(max_length=100)
    ranggi = models.CharField(max_length=100)
    narxi = models.IntegerField()

    def __str__(self):
        return self.nomi

class Books(models.Model):
    nomi = models.CharField(max_length=100)
    sahifalar = models.IntegerField()
    author = models.CharField(max_length=100)
    narxi = models.IntegerField()

    def __str__(self):
        return self.nomi

class Films(models.Model):
    nomi = models.CharField(max_length=100)
    muallifi = models.CharField(max_length=100)
    yil = models.IntegerField()
    aktiyor = models.CharField(max_length=100)

    def __str__(self):
        return self.nomi

class Fruits(models.Model):
    nomi = models.CharField(max_length=100)
    ranggi = models.CharField(max_length=100)
    foydasi = models.CharField(max_length=100)

    def __str__(self):
        return self.nomi

class Persons(models.Model):
    ismi = models.CharField(max_length=100)
    familyasi = models.CharField(max_length=100)
    ochestvasi = models.CharField(max_length=100)
    ranggi = models.CharField(max_length=100)

    def __str__(self):
        return self.ismi