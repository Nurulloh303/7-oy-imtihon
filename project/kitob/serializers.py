from rest_framework import serializers

from .models import Genre, Author, Publishment, Book


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'

class PublishmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publishment
        fields = '__all__'


class BookSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.name', read_only=True)
    publishment = serializers.CharField(source='publishment.name', read_only=True)
    genre = serializers.CharField(source='genre.name', read_only=True)
    class Meta:
        model = Book
        fields = '__all__'
