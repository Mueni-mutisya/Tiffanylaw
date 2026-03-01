from django.db import models

# Create your models here.
class Law(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone_number = models.IntegerField()
    email_address = models.EmailField()
    message = models.TextField()
    def __str__(self):
        return self.first_name
