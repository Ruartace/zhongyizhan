"""zhongyizhan URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.authtoken import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # 包含users应用的URL
    path('users/', include('users.urls')),
    # 包含workshop应用的URL
    path('workshop/', include('workshop.urls')),
    # 包含vocalperformance应用的URL
    path('vocalperformance/', include('vocalperformance.urls')),
    # 包含calligraphy应用的URL
    path('calligraphy/', include('calligraphy.urls')),
    # 包含craftwork应用的URL
    path('craftwork/', include('craftwork.urls')),
    # 包含dramaperformance应用的URL
    path('dramaperformance/', include('dramaperformance.urls')),
    # 包含filmwork应用的URL
    path('filmwork/', include('filmwork.urls')),
    # 包含competition_configs应用的URL
    path('competition-configs/', include('competition_configs.urls')),
    # 包含instrumentalperformance应用的URL
    path('instrumentalperformance/', include('instrumentalperformance.urls')),
    # 包含danceperformance应用的URL
    path('danceperformance/', include('danceperformance.urls')),
    # 包含recitationperformance应用的URL
    path('recitationperformance/', include('recitationperformance.urls')),
    # 包含artwork应用的URL
    path('artwork/', include('artwork.urls')),
    # 包含achievement应用的URL
    path('achievement/', include('achievement.urls')),
    # 包含audit_logs应用的URL
    path('audit-logs/', include('audit_logs.urls')),
    # Token认证视图
    path('api-token-auth/', views.obtain_auth_token),
]

# 在开发环境中，添加media文件的URL映射
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
