from django.db import models

# Create your models here.
class Profile(models.Model):
    st_name = models.CharField(max_length=100)
    stu_code = models.IntegerField()

    def __str__(self):
        return self.st_name

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profiles"