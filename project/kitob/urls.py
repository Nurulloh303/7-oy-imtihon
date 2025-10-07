from django.urls import path
from .views import GenreDetailAPIView, AuthorDetailAPIView, PublishmentDetailAPIView, BookDetailAPIView, BookAPIView

urlpatterns = [
    path('book/', BookAPIView.as_view(), name='book'),
    path('book/<int:pk>', BookDetailAPIView.as_view(), name='book_pk'),
    path('author/', AuthorDetailAPIView.as_view(), name='author'),
    path('genre/', GenreDetailAPIView.as_view(), name='genre'),
    path('publishment/', PublishmentDetailAPIView.as_view(), name='publishment'),
]