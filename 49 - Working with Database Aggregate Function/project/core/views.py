from django.shortcuts import render
from core.models import Student
from django.db.models import Avg, Sum, Min, Max, Count

def home(req):
    students = Student.objects.all()

    # Aggregate statistics
    stats = Student.objects.aggregate(
        avg_marks=Avg('marks'),
        total_marks=Sum('marks'),
        min_marks=Min('marks'),
        max_marks=Max('marks'),
        count_marks=Count('marks')
    )

    context = {
        'student_data': students,
        'stats': stats
    }
    return render(req, 'core/home.html', context)
