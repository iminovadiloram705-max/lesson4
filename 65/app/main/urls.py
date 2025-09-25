from django.urls import path
from app.main.views import CategoryLIstView, BookDetailView, BookListView

urlpatterns = [
    path('categories/', CategoryLIstView.as_view(), name='categories'),
    path('categories/<int:pk>/books/', BookListView.as_view(), name='book_list'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book_list'),
]
