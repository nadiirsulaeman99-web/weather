from django.db import models
from django.contrib.auth.models import User, AbstractUser

# class Login(AbstractUser):
    # phone = models.IntegerField(max_length=12)

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone= models.CharField(max_length=15)
    


    def __str__(self):
        return self.user.username