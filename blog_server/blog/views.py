from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

from datetime import datetime
from .serializers import NewBlogSerializer

from .models import Blog

# Create your views here.
class createBlog(APIView):
    def post(self, request):
        serializer = NewBlogSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        
        serializer.save()
        
        return Response({"message": "Blog added"})
    
class showBlogs(APIView):
    def get(self, request):
        blogs = Blog.objects.get_queryset()
        
        print(blogs)
        return Response({"message": "Nothing"})