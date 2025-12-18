from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'workshop-types', views.WorkshopTypeViewSet, basename='workshop-type')
router.register(r'workshop-categories', views.WorkshopCategoryViewSet, basename='workshop-category')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-workshop-category/', views.add_workshop_category, name='add-workshop-category'),
    path('delete-workshop-category/', views.delete_workshop_category, name='delete-workshop-category'),
    path('update-workshop-category/', views.update_workshop_category, name='update-workshop-category'),
    path('get-workshop-categories/', views.get_workshop_categories, name='get-workshop-categories'),

    # 报名主表相关
    path('applications/', views.submission_workshop_list, name='submission-workshop-list'),
    path('applications/<int:pk>/', views.submission_workshop_detail, name='submission-workshop-detail'),
    path('applications/<int:pk>/submit/', views.submit_workshop, name='submit-workshop'),
    
    # 参赛人员相关
    path('participant/<int:submission_id>/add-teacher/', views.add_teacher_participant, name='add-teacher-participant'),
    path('participant/<int:submission_id>/add-student/', views.add_student_participant, name='add-student-participant'),
    path('participants/teacher/<int:teacher_id>/', views.delete_teacher_participant, name='delete-teacher-participant'),
    path('participants/student/<int:student_id>/', views.delete_student_participant, name='delete-student-participant'),
    path('participants/teachers/batch-delete/', views.batch_delete_teachers, name='batch-delete-teachers'),
    path('participants/students/batch-delete/', views.batch_delete_students, name='batch-delete-students'),
    
]