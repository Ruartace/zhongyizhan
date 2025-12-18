# craftwork/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'craftwork-types', views.CraftWorkTypeViewSet, basename='craftwork-type')
router.register(r'craftwork-categories', views.CraftWorkCategoryViewSet, basename='craftwork-category')
router.register(r'user-craftworks', views.UserCraftworkViewSet, basename='user-craftwork')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由 - 作品类型
    path('add-craftwork-type/', views.add_craftwork_type, name='add-craftwork-type'),
    path('delete-craftwork-type/', views.delete_craftwork_type, name='delete-craftwork-type'),
    path('update-craftwork-type/', views.update_craftwork_type, name='update-craftwork-type'),
    path('get-craftwork-types/', views.get_craftwork_types, name='get-craftwork-types'),
    
    # JSON API 路由 - 作品分类
    path('add-craftwork-category/', views.add_craftwork_category, name='add-craftwork-category'),
    path('delete-craftwork-category/', views.delete_craftwork_category, name='delete-craftwork-category'),
    path('update-craftwork-category/', views.update_craftwork_category, name='update-craftwork-category'),
    path('get-craftwork-categories/', views.get_craftwork_categories, name='get-craftwork-categories'),

    # 报名主表相关
    path('applications/', views.submission_craftwork_list, name='submission-craftwork-list'),
    path('applications/<int:pk>/', views.submission_craftwork_detail, name='submission-craftwork-detail'),
    path('applications/<int:pk>/submit/', views.submit_craftwork, name='submit-craftwork'),
    
    # 参赛人员相关
    path('participant/<int:submission_id>/add-student/', views.add_student_participant, name='add-student-participant'),
    path('participants/student/<int:student_id>/', views.delete_student_participant, name='delete-student-participant'),
    path('participants/students/batch-delete/', views.batch_delete_students, name='batch-delete-students'),
]