from django.shortcuts import render
from app.models import Book , Author

# Create your views here.



def home(request):
    # without Select related
    books = Book.objects.select_related('author').all()
    
    for bookdavaiable in books:
        print(bookdavaiable.title, bookdavaiable.author.name)
        
    
    
    return render(request,'app/home.html')