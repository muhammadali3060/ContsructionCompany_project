from django.db import models
from django.contrib.auth.models import User

class ConstructionCompany(models.Model):
    name=models.CharField(max_length=255,unique=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering=['-pk']


class Building(models.Model):
    name=models.CharField(max_length=255)
    text=models.TextField(null=True,blank=True)
    address=models.CharField(max_length=255,null=True,blank=True)
    created=models.DateTimeField(auto_now_add=True)
    company=models.ForeignKey(ConstructionCompany,on_delete=models.SET_NULL,null=True,)


    def __str__(self):
        return self.name



class Comment(models.Model):
    text=models.TextField(max_length=100)
    create=models.DateTimeField(auto_now_add=True)
    building=models.ForeignKey(Building,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return self.text



