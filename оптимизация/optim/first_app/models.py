from django.db import models

class Author(models.Model):
    name = models.CharField('Имя')
    
    def __str__(self):
        return self.name

class Publisher(models.Model):
    name = models.CharField('Имя')
    
    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField('Название')
    authors = models.ForeignKey(Author, on_delete=models.CASCADE)
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title




