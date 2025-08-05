
# Create your views here.
from django.shortcuts import render,redirect,get_object_or_404
from .models import Book

from .form import BookForm

def book_list(request):
    books_list= Book.objects.all()
    return render(request,"bookhome.html",{'book':books_list})



def create_book(request):
    if request.method=="POST":
        form=BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("books")
    else:
        form=BookForm()
    
    return render (request,"bookform.html",{'form':form})



def update_book(request,id):
    book=get_object_or_404(Book,id=id)
    if request.method=="POST":
        form=BookForm(request.POST,instance=book)
        if form.is_valid():
            form.save()
            return redirect("books")
            
    else:
        form=BookForm(instance=book)
        
    return render (request,"bookform.html",{'form':form})



def delete_book(request,id):
    book=get_object_or_404(Book,id=id)
    if request.method=="POST":
        book.delete()
        return redirect("books")
    return render(request,"confirm_delete.html",{"book": book})