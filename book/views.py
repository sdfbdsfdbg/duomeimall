from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

from book.models import Book


def index(request):
    book_list=Book.objects.all()
    context={'books':book_list}

    return render(request,'book/index.html',context)