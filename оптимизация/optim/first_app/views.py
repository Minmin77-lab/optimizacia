from django.shortcuts import HttpResponse, render
from django.db.models import Count
from .models import Publisher

def someview(request):
    publishers = Publisher.objects.annotate(
        book_count=Count('book')
    )
    
    context = {
        'publishers': publishers
    }
    return render(request, 'main.html', context)

