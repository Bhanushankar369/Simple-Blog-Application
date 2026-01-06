from django.urls import path

from .views import createBlog, showBlogs, showWrappedBlogs, patchBlogs, deleteBlog

urlpatterns = [
    path("createBlog/", createBlog.as_view()),
    path('showWrappedBlogs/', showWrappedBlogs.as_view()),
    path("showBlogs/", showBlogs.as_view()),
    path("updateBlog/<int:blog_id>/", patchBlogs.as_view()),
    path("deleteBlog/<int:blog_id>/", deleteBlog.as_view())
]
