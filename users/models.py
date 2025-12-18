from django.conf import settings  # ✅ 这句必须有！
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models
from django.utils import timezone


# 自定义用户管理器，支持account字段登录
class UserManager(BaseUserManager):
    def create_user(self, account, password=None, **extra_fields):
        if not account:
            raise ValueError("用户必须有账号")
        user = self.model(account=account, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, account, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("超级用户必须设置 is_staff=True")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("超级用户必须设置 is_superuser=True")

        return self.create_user(account, password, **extra_fields)


# 自定义用户模型
class User(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(
        max_length=100, blank=True, null=True, verbose_name="学校/地区名称：仅普通用户需填写"
    )
    account = models.CharField(max_length=150, unique=True, verbose_name="用户登录账号，唯一标识")
    is_active = models.BooleanField(default=True, verbose_name="是否激活：用户账户是否可用")
    modifier_name = models.CharField(
        max_length=50, blank=True, null=True, verbose_name="联系人姓名：学校联系人姓名"
    )
    modifier_contact = models.CharField(
        max_length=20, blank=True, null=True, verbose_name="联系人电话：学校联系人电话"
    )

    # 使用自定义管理器
    objects = UserManager()

    is_staff = models.BooleanField(default=False, verbose_name="是否为管理员：控制是否可访问管理后台")
    last_login = models.DateTimeField(blank=True, null=True, verbose_name="最后登录时间")
    date_joined = models.DateTimeField(default=timezone.now, blank=True, null=True)

    USERNAME_FIELD = "account"
    REQUIRED_FIELDS = []

    class Meta:
        db_table = "users_user"
        verbose_name = "用户"
        verbose_name_plural = "用户"

    def __str__(self):
        return self.account or "未设置账号"


# 自定义认证后端，支持使用account字段登录
class AccountBackend:
    def authenticate(self, request, account=None, password=None, **kwargs):
        if account is None:
            account = kwargs.get("username")

        try:
            user = User.objects.get(account=account)
        except User.DoesNotExist:
            return None

        if user.check_password(password) and user.is_active:
            return user
        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None


# ========================
# 登录尝试记录
# ========================
class LoginAttempt(models.Model):
    # ✅ 正确使用 settings.AUTH_USER_MODEL
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # ← 这里用 settings.AUTH_USER_MODEL
        on_delete=models.CASCADE,
        related_name="login_attempts",
        verbose_name="关联用户",
        null=True,
        blank=True,
    )
    login_identifier = models.CharField(max_length=255, verbose_name="登录标识符")
    ip_address = models.GenericIPAddressField(
        verbose_name="IP地址", null=True, blank=True
    )
    is_successful = models.BooleanField(default=False, verbose_name="是否成功")
    attempt_time = models.DateTimeField(auto_now_add=True, verbose_name="尝试时间")

    class Meta:
        db_table = "users_loginattempt"
        verbose_name = "登录尝试记录"
        verbose_name_plural = "登录尝试记录"
        ordering = ["-attempt_time"]
        indexes = [
            models.Index(fields=["login_identifier", "attempt_time"]),
            models.Index(fields=["ip_address", "attempt_time"]),
            models.Index(fields=["user", "attempt_time"]),
        ]

    def __str__(self):
        status = "成功" if self.is_successful else "失败"
        return f"{self.login_identifier} - {status} - {self.attempt_time.strftime('%Y-%m-%d %H:%M')}"
