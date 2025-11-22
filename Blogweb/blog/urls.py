from django.urls import path
from . views import *

urlpatterns=[
    path('', Home,name='home'),
    path('create/', CreatePost.as_view(),name='create-Post'),
    path('post/',listPost.as_view(),name='list-Post'),
    path('post/<int:pk>/details',postDetails.as_view(),name='post-detail'),
    path('post/<int:pk>/update',updatePost.as_view(),name='update-Post'),
    path('post/<int:pk>/delete',deletePost.as_view(),name='delete-Post')
]