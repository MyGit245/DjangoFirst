from django.shortcuts import render,redirect
from .models import Post
from .forms import PostForm
def home(request):
    posts = Post.objects.all().order_by('-created_at')  # newest first
    return render(request, 'main/home.html', {'posts': posts})

def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()  # saves new Post to DB
            return redirect('home')  # redirects to homepage after saving
    else:
        form = PostForm()
    return render(request, 'main/create_post.html', {'form': form})