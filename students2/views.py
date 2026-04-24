from django.shortcuts import render

def student_list(request):
    studentss = [
        {"name": "Alice", "grade": 85, "passed": True},
        {"name": "Bob", "grade": 45, "passed": False},
        {"name": "Charlie", "grade": 72, "passed": True},
    ]

    return render(request, 'students.html', {"studentss": studentss})
   