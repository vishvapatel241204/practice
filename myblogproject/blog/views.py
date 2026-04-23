from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def demo(request):
    return HttpResponse("Welcome!!!")

import datetime
def cur_date(request):
    now=datetime.datetime.now()
    ans="<html><body>Cur date : %s</body></html>"%now
    return HttpResponse(ans)

def path_conv(request,n):
    return HttpResponse(f"Entered value: {n}")

def index(request):
    return render(request,'index.html')

import datetime
def about(request):
    context = {
        'blog_author':'vishva',
        'post_title':'django',
        'date':datetime.datetime.now()
    }
    return render(request,'about.html',context)

def base(request):
    return render(request,'base.html')
def home(request):
    return render(request,'home.html')
def post_detail(request):
    return render(request,'post_detail.html')

from django.core.mail import send_mail
from django.conf import settings
from .models import ContactForm

def contact(request):
    context={}
    form=ContactForm(None)
    if request.method=='POST':
        address=request.POST.get('address')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        if address and subject and message:
            try:
                send_mail(subject, message, settings.EMAIL_HOST_USER,[address])
                context['result']="Email sent successfully"
            except Exception as e:
                context['result']="Erroe sending email: {e}"
        else:
            context['result']="All fields are required"

    return render(request,'contact.html',{'form':form,'context':context})

from django.core.mail import send_mail
def base(request):
    send_mail(
        subject="hiii",
        message="vishva",
        from_email="vishva@gmail.com",
        recipient_list="priya@gmail.com",
        fail_silently=False
    )
    return render(request,"base.html")


from django.shortcuts import render, redirect

from .forms import RegistrationForm

from .models import Registration

def registration(request):

    context = {}

    form = RegistrationForm(None)

    if request.method == 'POST':

        nm = request.POST.get('name')

        un = request.POST.get('user_name')

        mno = request.POST.get('mobile_no')

        pw = request.POST.get('password')

        repw = request.POST.get('re_password')

        if nm and un and mno and pw and repw:

            dt = Registration(

                Name=nm,

                User_name=un,

                MobileNo=mno,

                Password=pw,

                Re_Password=repw

            )

            dt.save()

            context["result"] = "Data saved Successfully"

            return redirect('registration')

        else:

            context["result"] = "All fields Are Required"

    return render(request, "registration.html", {'form': form, 'context': context})


from django.shortcuts import render, redirect
from .forms import CategoryForm
from .models import Category


def category_view(request):
    context = {}
    form = CategoryForm(request.POST or None)

    if request.method == 'POST':
        nm = request.POST.get('Name')
        des = request.POST.get('Description')

        if nm and des:
            dt = Category(name=nm, description=des)
            dt.save()
            context["result"] = "Category saved successfully"
            return redirect('category_view')
        else:
            context["result"] = "All fields are required"

    return render(request, "category.html", {'form': form, 'context': context})

from django.shortcuts import render, redirect
from .forms import Login
from .models import Registration


def login_view(request):
    context = {}
    form = Login(None)

    if request.method == 'POST':
        un = request.POST.get('User_name')
        pw = request.POST.get('Password')

        if un and pw:
            try:
                user = Registration.objects.get(User_name=un, Password=pw)
                context["result"] = "Login Successful"
                return redirect('home')
            except Registration.DoesNotExist:
                context["result"] = "Invalid Username or Password"
        else:
            context["result"] = "All fields are required"

    return render(request, "login.html", {'form': form, 'context': context})


from django.shortcuts import redirect
from .forms import PostForm
from .models import Post

def post_view(request):
    context={}
    form=PostForm(None)
    if request.method=='POST':
        title=request.POST.get('title')
        slug=request.POST.get('slug')
        content=request.POST.get('content')
        author=request.POST.get('author')
        is_published=request.POST.get('is_published')

        if title and slug and content and author and is_published:
            dt=Post(title=title, slug=slug, content=content, author=author, is_published = True if is_published == 'True' else False)
            context["result"]="Post saved successfully"
            return redirect(post_view)
        else:
            context["result"]="all fields are required"
    return render(request,"post_form.html",{'form':form,'context':context})



from django.shortcuts import render
from .forms import FeedbackForm

def feedback_view(request):
    form = FeedbackForm()
    data = None

    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            form = FeedbackForm()

    return render(request, 'feedback.html', {'form': form, 'data': data})