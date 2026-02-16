from django.shortcuts import render
from .models import Book,Author,BookInstance,Genre
from django.views import generic
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django import forms
import os

def index(request):
    num_books = Book.objects.all().count() #Book is imported from models
    num_instances = BookInstance.objects.all().count()
    num_instances_available = BookInstance.objects.filter(status__exact='a').count()
    num_authors = Author.objects.count()
    num_visits = request.session.get('num_visits',0)
    num_visits += 1
    request.session['num_visits'] = num_visits
    context = {
        "num_books" : num_books,
        "num_instances" : num_instances,
        "num_instances_available" : num_instances_available,
        "num_authors" : num_authors,
        "num_visits" : num_visits
                }
    #print(num_authors)
    print(num_visits)
    return render(request,'index.html',context=context)

class BookListView(generic.ListView):
    model = Book
    context_object_name = 'book_list'
    queryset = Book.objects.all()
    template_name = 'book_list.html'

class BookDetailView(generic.DetailView):
    model = Book
    paginate_by = 10

class AuthorListView(generic.ListView):
    model = Author
    context_object_name = 'author_list'
    queryset = Author.objects.all()
    template_name = 'author_list.html'

class AuthorDetailView(generic.DetailView):
    model = Author
    paginate_by = 10

# class SignupView(CreateView):
#     email = forms.EmailField()
#     first_name = forms.CharField()
#     last_name = forms.CharField()
#     fields = ["username","first_name","last_name","email"]
#     queryset = User.objects.all()
#     model = User
#     context_object_name = 'user_list'
#     template = 'signup.html'
        
