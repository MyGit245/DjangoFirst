from django.shortcuts import render,redirect,get_object_or_404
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

def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm(instance=post)
    return render(request, 'main/edit_post.html', {'form': form, 'post': post})

def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        post.delete()
        return redirect('home')
    return render(request, 'main/delete_post.html', {'post': post})
