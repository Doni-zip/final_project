from django.shortcuts import redirect, get_object_or_404, render
from django.views import View
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import *


class PostListView(ListView):
    model = Post
    template_name = 'index.html'
    context_object_name = 'posts'
    ordering = ['-created_at']

class PostDetailView(DetailView):
    model = Post
    template_name = 'detail.html'
    context_object_name = 'post'
    pk_url_kwarg = 'post_id'

class LikePostView(LoginRequiredMixin, View):
    def get(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)

        if request.user in post.likes.all():
            post.likes.remove(request.user)
        else:
            post.likes.add(request.user)

        return redirect(request.META.get('HTTP_REFERER', '/'))

class AddCommentView(LoginRequiredMixin, View):
    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)

        Comment.objects.create(
            post=post,
            author=request.user,
            text=request.POST.get('text')
        )

        return redirect('post_detail', post_id=post.id)

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = 'create_post.html'
    fields = ['content']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('index')

class RegisterView(View):
    template_name = 'register.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            password=password1
        )

class UserLoginView(LoginView):
    context = {
        'error': []
    }
    def get(self, request):
        return render(request, 'login.html', self.context)

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username and password:
            user_from_db = authenticate(request, username=username, password=password)
            if user_from_db is not None:
                login(request, user_from_db)
                return redirect('index')
            else:
                self.context['error'].append('Ошибка! Пользователь с таким логином не существует')
        else:
            self.context['error'].append('Ошибка! Введите данные правильно')
    
class UserLogoutView(LogoutView):
    next_page = reverse_lazy('index')
    def get(self, request):
        logout(request)
        return redirect('login')