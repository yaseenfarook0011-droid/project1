from django.shortcuts import render
from django.shortcuts import render,get_list_or_404
from.models import books
# Create your views here.
def book_list(request):
    books=books.object.all()
    return render(request,'library/book_list.html',{'books':books})

def book_create(request):
    if request.method=='POST':
        title=request.POST['title']
        author=request.POST['author']
        published_date=request.POST['published_date']
        book.object.create(title=title,author=author,published_date=published_date)
        return redirect('book_list')
    return render(request,'library/book_form.html')

def book_update(request,pk):
    book=get_object_or404(book,pk=pk)
    if request.method=='POST':
        book.title=request.POST[published]