from django.db import models

# Create your models here.
class TransportDetail(models.Model):
    st_name = models.CharField(max_length=100)
    route = models.CharField(max_length=100)
    fees = models.PositiveBigIntegerField()

    def __str__(self):
        return self.st_name

    class Meta:
        verbose_name = "TransportDetail"
        verbose_name_plural = "TransportDetails"

class RouteDetail(models.Model):
    route_name = models.CharField(max_length=100)
    distance = models.PositiveBigIntegerField()
    price = models.PositiveBigIntegerField()

    def __str__(self):
        return self.route_name

    class Meta:
        verbose_name = "RouteDetail"
        verbose_name_plural = "RouteDetails"    