from django.shortcuts import render, redirect
from .models import Authors,Genre,BookFiles,Books
from django.http import HttpResponseRedirect, HttpResponseNotFound
from django_q.tasks import async_task, schedule
from django.http import HttpResponse

def index(request):
    all_books = Books.objects.all()
    async_task("books.tasks.save_books")
    return render(request,"index.html", {"all_books":all_books})

def book(request, id):
    book = Books.objects.get(id=id)
    return render(request, "book.html",{"book":book})