from django.shortcuts import render
from django.views import View
from .models import Student
from .forms import AddStudentForm 
from django.shortcuts import render, redirect, get_object_or_404 
from .forms import AddStudentForm
from .forms import StudentForm
from django.views.generic import TemplateView


# Create your views here.
class HomePageView(TemplateView):
    template_name = "myapp/home.html"
    
class Home(View):
    def get(self, request):
        stu_data = Student.objects.all()
        return render(request, 'enroll/home.html', {'studata': stu_data})
    
class Add_Student(View):
    def get(self, request):
        fm = AddStudentForm()
        return render(request, 'enroll/addstudent.html', {'form': fm})
    
    def post(self, request):
        fm = AddStudentForm(request.POST)
        if fm.is_valid():
            fm.save()
            return redirect('/')
        else:
            return render(request, 'enroll/addstudent.html', {'form': fm})
        
class Delete_Student(View):
    def post(self, request, *args, **kwargs):
        student_id = kwargs.get('id')  # ✅ get the id from URL
        student = get_object_or_404(Student, pk=student_id)
        student.delete()
        return redirect('/')
class EditStudent(View):
    def get(self, request, id):
        student = get_object_or_404(Student, id=id)
        form = StudentForm(instance=student)
        return render(request, 'enroll/editstudent.html', {'form': form})

    def post(self, request, id):
        student = get_object_or_404(Student, id=id)
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('home')
        return render(request, 'enroll/editstudent.html', {'form': form})
class EditStudent(View):
    def get(self, request, id):
        student = get_object_or_404(Student, id=id)
        form = StudentForm(instance=student)
        return render(request, 'enroll/editstudent.html', {'form': form})

    def post(self, request, id):
        student = get_object_or_404(Student, id=id)
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('/')  # or redirect('home') if you have a named URL
        return render(request, 'enroll/editstudent.html', {'form': form})