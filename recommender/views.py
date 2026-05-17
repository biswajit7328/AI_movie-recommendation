from django.shortcuts import render
from .models import Movie

def home(request):

    recommendations = []
    genre = ""

    if request.method == 'POST':

        genre = request.POST.get('genre')

        recommendations = Movie.objects.filter(
            genre__icontains=genre
        )

        print(recommendations)

    return render(request, 'index.html', {
        'recommendations': recommendations,
        'genre': genre
    })