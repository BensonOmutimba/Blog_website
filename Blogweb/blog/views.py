from django.shortcuts import render
from . models import *
from django.views.generic import CreateView,DetailView,DeleteView,UpdateView,ListView
from django.urls import reverse_lazy
from blog.models import *

# Create your views here.
def Home(request):
    return render(request,'blog/index.html')

class CreatePost(CreateView):
    model=blogPost
    fields=['tittle','content']
    template_name='blog/create-Post.html'
    success_url=reverse_lazy('home')

class listPost(ListView):
    model=blogPost
    context_object_name='posts'
    template_name='blog/list-Post.html'

class postDetails(DetailView):
    model=blogPost
    template_name='blog/post-detail.html'
    context_object_name='pt'

class updatePost(UpdateView):
    model=blogPost
    template_name='blog/create-Post.html'
    fields=['tittle','content']
    success_url=reverse_lazy('list-Post')

class deletePost(DeleteView):
    model=blogPost
    template_name='blog/delete-Post.html'
    context_object_name='del'
    success_url=reverse_lazy('list-Post')
    
