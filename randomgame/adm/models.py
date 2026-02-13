from django.db import models

# Create your models here.

class UserDetails(models.Model):
    user_name = models.CharField(max_length=120)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    age = models.IntegerField()
    coins = models.IntegerField(default=500)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_name


class UserGameRecord(models.Model):
    user = models.ForeignKey(UserDetails, on_delete=models.CASCADE)
    input = models.CharField(max_length=10)
    output = models.CharField(max_length=10)
    time = models.DateTimeField(auto_now_add=True)


class UserGameHistory(models.Model):
    user = models.ForeignKey(UserDetails, on_delete=models.CASCADE)
    input = models.CharField(max_length=10)
    output = models.CharField(max_length=10)
    time = models.DateTimeField(auto_now_add=True)
