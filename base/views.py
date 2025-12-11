from django.shortcuts import render

# Create your views here.
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import PostSerializer
from django.shortcuts import render
from .models import Post

@api_view(['GET'])
def index(request):
    data = [1, 2, 3, 4, 5, 6]
    return Response(data)

@api_view(['GET'])
def index2(request):
    data = Post.objects.all()
    print(data)
    serializer = PostSerializer(data, many=True)
    return Response(serializer.data)
@api_view(['GET'])
def index3(request):
    data = Post.objects.all()
    return Response(PostSerializer(data, many=True).data)

@api_view(['POST'])
def save_post_data(request):
    serializer = PostSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()  # Saves the new Post instance
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST