from django.urls import path

from .views import (
    LoginView,
    LogoutView,
    PasswordResetView,
    UserBatchImportView,
    UserImportTemplateView,
    UserInfoView,
)

urlpatterns = [
    # 登录接口
    path("login/", LoginView.as_view(), name="login"),
    # 登出接口
    path("logout/", LogoutView.as_view(), name="logout"),
    # 获取用户信息接口
    path("info/", UserInfoView.as_view(), name="user_info"),
    # 密码重置接口
    path("password/reset/", PasswordResetView.as_view(), name="password_reset"),
    # 用户导入模板下载
    path(
        "import/template/",
        UserImportTemplateView.as_view(),
        name="user_import_template",
    ),
    # 批量导入用户
    path("import/", UserBatchImportView.as_view(), name="user_batch_import"),
]
