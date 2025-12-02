from django.http import HttpResponse
from django.shortcuts import render
from models import Post

def index(request):
    return HttpResponse("Hello, world. You're at the polls page.")



def blogs(request):
    blogs = {
        'posts': Post.objects.all(),
    }

    return render(request, 'index.html', {'blogs': blogs})
