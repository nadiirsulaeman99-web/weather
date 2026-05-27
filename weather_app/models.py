from django.db import models

class weather(models.Model):
     city_name    = models.CharField(max_length=100, blank=True , null=True)
     temperature  = models.FloatField(null=True, blank=True)
     windspeed    = models.IntegerField(null=True, blank=True)
     created_at   = models.DateTimeField( auto_now_add = True)
