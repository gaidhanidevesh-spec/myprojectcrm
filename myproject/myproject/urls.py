"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from myapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Home, name='homepage'),
    path('about/', views.About, name='aboutpage'),
    path('contact/', views.Contact, name='contactpage'),
    path('student/', views.Student_page, name='studentpage'),
    path('sadmin/', views.s_adminpage, name="s_adminpage"),
    path('update/<int:id>/', views.update_student, name='update'),
    path('delete/<int:id>/', views.delete_student, name='delete'),
    path('teacher/', views.Teacher_page, name='teacherpage'),
    path('tadmin/', views.t_adminpage, name='t_adminpage'),
    path('t_delete/<int:id>/', views.delete_teacher, name='t_delete'),
    path('t_update/<int:id>/', views.update_teacher, name='t_update'),
    path('collage/', views.Collage_page, name='collage'),
    path('cadmin/', views.C_adminpage, name='cadmin'),
    path('c_delete/<int:id>/', views.delete_collage, name='c_delete'),
    path('c_update/<int:id>/', views.update_collage, name='c_update'),
    path("login/", views.user_login, name="login"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("logout/", views.user_logout, name="logout"),
    

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
