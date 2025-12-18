from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'filmwork-types', views.FilmWorkViewSet, basename='filmwork-type')
router.register(r'filmwork-categories', views.FilmWorkCategoryViewSet, basename='filmwork-category')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-filmwork-category/', views.add_filmwork_category, name='add-filmwork-category'),
    path('delete-filmwork-category/', views.delete_filmwork_category, name='delete-filmwork-category'),
    path('update-filmwork-category/', views.update_filmwork_category, name='update-filmwork-category'),
    path('get-filmwork-categories/', views.get_filmwork_categories, name='get-filmwork-categories'),

    # 报名主表相关
    path('applications/', views.submission_filmwork_list, name='submission-filmwork-list'),
    path('applications/<int:pk>/', views.submission_film_detail, name='submission-filmwork-detail'),
    path('applications/<int:pk>/submit/', views.submit_filmwork, name='submit-filmwork'),
    
    # 参赛人员相关
    path('participant/<int:submission_id>/add-student/', views.add_student_participant, name='add-student-participant'),
    path('participants/student/<int:student_id>/', views.delete_student_participant, name='delete-student-participant'),
    path('participants/students/batch-delete/', views.batch_delete_students, name='batch-delete-students'),
    
]