from django.urls import path

from .views import createBlog, showBlogs

urlpatterns = [
    path("createBlog/", createBlog.as_view()),
    path("showBlogs/", showBlogs.as_view())
]
