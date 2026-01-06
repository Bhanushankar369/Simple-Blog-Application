from django.shortcuts import get_object_or_404, render
import rest_framework
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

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
    

class showWrappedBlogs(APIView):
    def get(self, request):
        blogs = Blog.objects.all()
        
        return Response({
            "blogs":[
                {
                    "title": b.title,
                    "description": b.description[:120]+ '....'
                }
                for b in blogs
            ]
        })

    
class showBlogs(APIView):
    def get(self, request):
        blogs = Blog.objects.all()
        
        return Response({
            "blogs":[
                {
                    "title": b.title,
                    "description": b.description,
                    "summary": b.summary
                }
                for b in blogs
            ]
        })
        

class patchBlogs(APIView):
    def patch(self, request, blog_id):
        blog = get_object_or_404(Blog, id=blog_id)
        
        serializer = NewBlogSerializer(
            blog,
            data=request.data,
            partial = True
        )
        
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return Response(serializer.data)
    

class deleteBlog(APIView):
    def delete(self, request, blog_id):
        blog = get_object_or_404(Blog, id=blog_id)
        
        blog.delete()
        
        return Response(
            {
                "message": f"Blog with id {blog_id} is succefully deleted"},
                status=status.HTTP_204_NO_CONTENT
            )