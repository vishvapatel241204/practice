from django.db import models
from django import forms
class ContactForm(forms.Form):
    address=forms.CharField(label="Emial")
    subject=forms.CharField(required=False)
    message=forms.CharField(max_length=1000)

class contact_us(models.Model):
    name = models.CharField(max_length=100, blank=True)
    email = models.EmailField()
    comment = models.TextField()
class Registration(models.Model):
    name = models.CharField(max_length=100, blank=False)
    user_name = models.CharField(max_length=10, blank=False)
    mobile_no = models.IntegerField(blank=False)
    password = models.CharField(blank=False, max_length=100)
    re_password = models.CharField(blank=False, max_length=100)
class Post(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    slug = models.TextField()
    content = models.TimeField()
    author = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=True)
class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField()