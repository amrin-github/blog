from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
# login
class Login(AbstractUser):
    is_user = models.BooleanField(default=False)

# blog user
class User(models.Model):
    user = models.OneToOneField(Login, on_delete=models.CASCADE, related_name='user')
    name = models.CharField(max_length=20)
    image = models.ImageField(upload_to='user_image/')

# blog post
class BlogPost(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='blog_post')
    title = models.CharField(max_length=20)
    content = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)

