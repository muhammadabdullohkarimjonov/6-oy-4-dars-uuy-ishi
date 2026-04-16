from django.db import models

class Category(models.Model):
    name= models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"

class News(models.Model):
    name = models.CharField(max_length=255)
    text = models.TextField(blank=True, null=True)
    views = models.IntegerField(default=0)
    image = models.ImageField(upload_to='images/', blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_created=True)
    updated = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"

