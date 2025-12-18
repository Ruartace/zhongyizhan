from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'artwork-types', views.ArtWorkViewSet, basename='artwork-type')
router.register(r'artwork-categories', views.ArtWorkCategoryViewSet, basename='artwork-category')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-artwork-category/', views.add_artwork_category, name='add-artwork-category'),
    path('delete-artwork-category/', views.delete_artwork_category, name='delete-artwork-category'),
    path('update-artwork-category/', views.update_artwork_category, name='update-artwork-category'),
    path('get-artwork-categories/', views.get_artwork_categories, name='get-artwork-categories'),

    # 报名主表相关
    path('applications/', views.submission_painting_list, name='submission-painting-list'),
    path('applications/<int:pk>/', views.submission_painting_detail, name='submission-painting-detail'),
    path('applications/<int:pk>/submit/', views.submit_painting, name='submit-painting'),
    
    # 参赛人员相关
    path('participant/<int:submission_id>/add-student/', views.add_student_participant, name='add-student-participant'),
    path('participants/student/<int:student_id>/', views.delete_student_participant, name='delete-student-participant'),
    path('participants/students/batch-delete/', views.batch_delete_students, name='batch-delete-students'),
    
]