from django.urls import path
from . import views

urlpatterns = [
    path("create-classroom/", views.create_classroom),
    path("create-student/", views.create_student),
    path("students/", views.student_list),
    path("classroom-students/", views.classroom_students),
    path("update-student/<int:id>/", views.update_student),
    path("delete-student/<int:id>/", views.delete_student),
    path("delete-classroom/", views.delete_classroom),
]
