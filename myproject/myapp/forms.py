from django import forms
from .models import Student
from .models import Teacher
from .models import collage


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = "__all__"


class CollageForm(forms.ModelForm):
    class Meta:
        model = collage
        fields = "__all__"