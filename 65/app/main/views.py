from django.shortcuts import render
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView
from app.main.models import Category, Book, Author
from django.views import reverse_lazy

class CategoryLIstView(ListView):
    model = Category
    template_name = 'category_list.html'
    context_object_name = 'cotegory'

class BookListView(ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'book'

    def get_queryset(self):
        category_id = self.kwrgs['pk']
        return Book.objects.filter(category_id=category_id)
    
class BookDetailView(DetailView):
    model = Book
    template_name = 'book_detail.html'
    context_object_name = 'book_detail'

class BoolCreateView(CreateView):
    model = Book
    template_name = 'book-from.html'
    fields = ['title', 'author', 'cover']
    success_url = reverse_lazy('book-list')

class BoolUpdateView(UpdateView):
    model = Book
    template_name = 'book-from.html'
    fields = ['title', 'author', 'cover']
    success_url = reverse_lazy('book-list')

class Bookdetailview(DeleteView):
    model = Book
    template_name = 'book-delete.html'
    sucess_url = reverse_lazy('book-list')

class CreateAuthorView(CreateView):
    model = Author
    template_name = 'create_author.html'
    success_url = reverse_lazy('author_list')

class Authordetailview(DetailView):
    model = Author
    template_name = 'detail.html'
    success_url = reverse_lazy('author_list')

class UpdateAuthorView(UpdateView):
    model = Author
    template_name = 'update_author.html'
    success_url = reverse_lazy('author_list')

class DeleteAuthorView(DeleteView):
    model = Author
    template_name = 'delete_author.html'
    success_url = reverse_lazy('author_list')
