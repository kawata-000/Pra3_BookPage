from django.shortcuts import render,redirect,get_object_or_404
from django.core.paginator import Paginator
from django.contrib.auth.models import User
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST,require_GET 
from .forms import LoginForm,UserRegisterForm
from .models import Book

def loginView(request):

    if request.method == "POST":
        form = LoginForm(request,data=request.POST or None)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect("book:boolList_view")
        context = {
            "title":"ログイン画面",
            "form":form
        }
    else:
        form = LoginForm()
        context = {
            "title":"ログイン画面",
            "form":form
        }

    return render(request,"book/login.html",context)

def UserCreationView(request):

    if request.method == "POST":
        form = UserRegisterForm(request.POST or None)
        if form.is_valid():
            form.save()
            return redirect("book:login_view")
        else:
            context ={
            "title":"ユーザー登録",
            "form":form
            }
        
    else:
        form = UserRegisterForm()
        context ={
            "title":"ユーザー登録",
            "form":form
        }
    return render(request,"book/usreRegister.html",context)

@login_required
def bookList(request):

    if request.method == "POST":
        pass
    else:
        book = Book.objects.all()
        for a in book:
            print(a.book_title + a.author)
        pagination = Paginator(book,10)
        page_number = request.GET.get("page")
        page_objs = pagination.get_page(page_number)

        context = {
            "title":"一覧ページ",
            "page_objs":page_objs,
        } 

        return render(request,"book/booklist.html",context)
