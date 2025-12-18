from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'calligraphy-types', views.CalligraphyTypeViewSet, basename='calligraphy-type')
router.register(r'calligraphy-categories', views.CalligraphyTypeViewSet, basename='calligraphy-category')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-calligraphy-category/', views.add_calligraphy_category, name='add-calligraphy-category'),
    path('delete-calligraphy-category/', views.delete_calligraphy_category, name='delete-calligraphy-category'),
    path('update-calligraphy-category/', views.update_calligraphy_category, name='update-calligraphy-category'),
    path('get-calligraphy-categories/', views.get_calligraphy_categories, name='get-calligraphy-categories'),

    # 报名主表相关
    path('applications/', views.submission_calligraphy_list, name='submission-calligraphy-list'),
    path('applications/<int:pk>/', views.submission_calligraphy_detail, name='submission-calligraphy-detail'),
    path('applications/<int:pk>/submit/', views.submit_calligraphy, name='submit-calligraphy'),
    
    # 参赛人员相关
    path('participant/<int:submission_id>/add-student/', views.add_student_participant, name='add-student-participant'),
    path('participants/student/<int:student_id>/', views.delete_student_participant, name='delete-student-participant'),
    path('participants/students/batch-delete/', views.batch_delete_students, name='batch-delete-students'),
    
    
]