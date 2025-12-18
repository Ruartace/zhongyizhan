from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'achievement-types', views.AchievementTypeViewSet, basename='achievement-type')
router.register(r'achievement-categories', views.AchievementCategoryViewSet, basename='achievement-category')
router.register(r'group-categories', views.GroupCategoryViewSet, basename='group-category')
router.register(r'group-options', views.GroupOptionViewSet, basename='group-option')

urlpatterns = [
    path('', include(router.urls)),
    
    # JSON API 路由
    path('add-achievement-category/', views.add_achievement_category, name='add-achievement-category'),
    path('delete-achievement-category/', views.delete_achievement_category, name='delete-achievement-category'),
    path('update-achievement-category/', views.update_achievement_category, name='update-achievement-category'),
    path('get-achievement-categories/', views.get_achievement_categories, name='get-achievement-categories'),
    
]