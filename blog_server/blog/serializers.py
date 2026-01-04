from rest_framework import serializers
from .models import Blog

class NewBlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = '__all__'