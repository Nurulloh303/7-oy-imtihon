from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny

from .models import Genre, Author, Publishment, Book
from .serializers import GenreSerializer, AuthorSerializer, BookSerializer, PublishmentSerializer
from rest_framework import generics
from .permissions import MyPermission
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

class GenreDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = (MyPermission,)
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filter_fields = ('name',)
    search_fields = ('name',)
    ordering_fields = ('name',)



class AuthorDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author
    serializer_class = AuthorSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filter_fields = ('name',)
    search_fields = ('name', 'description', )
    ordering_fields = ('description',)


class PublishmentDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Publishment
    serializer_class = PublishmentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filter_fields = ('name',)
    search_fields = ('name',)
    ordering_fields = ('name',)


class BookAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.order_by('-id')
    serializer_class = BookSerializer
    permission_classes = [MyPermission]
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter,)
    filter_fields = ('name',  'price', 'genre', )
    search_fields = ('name', 'genre__name', )
    ordering_fields = ('name', 'price', 'publishment__name', )





class BookDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filter_fields = ('name', 'price', 'created_at')
    search_fields = ('name', 'price', 'genre__name')
    ordering_fields = ('name', 'price', 'updated_at', 'publishment__name')