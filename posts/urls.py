from django.urls import path
from .views import *

urlpatterns = [
    path('', PostListView.as_view(), name='index'),
    path('post/<int:post_id>/', PostDetailView.as_view(), name='post_detail'),
    path('post/<int:post_id>/comment/', AddCommentView.as_view(), name='add_comment'),
    path('like/<int:post_id>/', LikePostView.as_view(), name='like_post'),
    path('create/', PostCreateView.as_view(), name='create_post'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
]
