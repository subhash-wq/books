from django.urls import path
from .views import book_list,create_book,update_book,delete_book

urlpatterns=[
    path("",book_list,name="books"),
    path("create/book",create_book,name="create_book"),
    path("update/<int:id>/book",update_book,name="update_book"),
    path("delete/<int:id>/book",delete_book,name="delete_book")
]