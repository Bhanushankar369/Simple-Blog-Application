from django.urls import path

from .views import createBlog, showBlogs, showWrappedBlogs

urlpatterns = [
    path("createBlog/", createBlog.as_view()),
    path('showWrappedBlogs/', showWrappedBlogs.as_view()),
    path("showBlogs/", showBlogs.as_view())
]
