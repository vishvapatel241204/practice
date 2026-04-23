"""
URL configuration for myblogproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('demo',views.demo),
    path('cur_date',views.cur_date),
    path('path_conv/<int:n>',views.path_conv),
    path('path_conv/<slug:n>',views.path_conv),
    path('path_conv/<str:n>',views.path_conv),
    path('index',views.index),
    path('about',views.about),
    path('home',views.home,name="home"),
    path('post_detail',views.post_detail,name="post_detail"),
    path('base',views.base),
    path('contact',views.contact,name="contact"),
    path('mail',views.send_mail,name="mail"),
    path('registration',views.registration,name="registration"),
    path('login',views.login_view,name="login"),
    path('post',views.post_view,name="post"),
    path('category',views.category_view,name="category"),
    path('feedback',views.feedback_view,name="feedback")
]
