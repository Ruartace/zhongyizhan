import re  # 直接在文件中实现电话号码验证函数，避免导入依赖
import uuid
from datetime import timedelta
from io import BytesIO

from audit_logs.models import LogRecord
from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import Group
from django.http import HttpResponse
from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from openpyxl import Workbook
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import LoginAttempt, User


def validate_phone_number(phone):
    """验证手机号码格式（中国大陆手机号）"""
    pattern = r"^1[3-9]\d{9}$"
    return bool(re.match(pattern, phone))


@method_decorator(csrf_exempt, name="dispatch")
class LoginView(APIView):
    # 登录接口不需要认证，覆盖全局默认设置
    permission_classes = []
    # 禁用SessionAuthentication以避免CSRF验证
    authentication_classes = []

    # 登录限制常量
    MAX_LOGIN_ATTEMPTS = getattr(settings, "MAX_LOGIN_ATTEMPTS", 5)  # 最大失败尝试次数：连续失败5次锁定
    LOCKOUT_DURATION = getattr(settings, "LOCKOUT_DURATION", 24)  # 锁定时长（小时）
    MAX_IP_ATTEMPTS = getattr(settings, "MAX_IP_ATTEMPTS", 10)  # 单IP最大失败尝试次数

    def _get_client_ip(self, request):
        """
        获取客户端IP地址
        """
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
        if x_forwarded_for:
            ip = x_forwarded_for.split(",")[0].strip()
        else:
            ip = request.META.get("REMOTE_ADDR")
        return ip

    def _is_user_locked(self, login_identifier):
        """
        检查用户是否被锁定
        规则：24小时内失败尝试超过MAX_LOGIN_ATTEMPTS次

        Args:
            login_identifier: 登录标识符（账号、用户名或邮箱）

        Returns:
            tuple: (是否被锁定, 剩余锁定时间(分钟))
        """
        # 计算24小时前的时间
        cutoff_time = timezone.now() - timedelta(hours=self.LOCKOUT_DURATION)

        # 获取24小时内的失败尝试次数
        failed_attempts = LoginAttempt.objects.filter(
            login_identifier=login_identifier,
            is_successful=False,
            attempt_time__gte=cutoff_time,
        ).count()

        # 如果失败次数超过限制
        if failed_attempts >= self.MAX_LOGIN_ATTEMPTS:
            # 获取最近一次失败尝试
            last_attempt = (
                LoginAttempt.objects.filter(
                    login_identifier=login_identifier, is_successful=False
                )
                .order_by("-attempt_time")
                .first()
            )

            if last_attempt:
                # 计算剩余锁定时间
                lockout_end = last_attempt.attempt_time + timedelta(
                    hours=self.LOCKOUT_DURATION
                )
                remaining_minutes = int(
                    (lockout_end - timezone.now()).total_seconds() / 60
                )

                if remaining_minutes > 0:
                    return True, remaining_minutes

        return False, 0

    def _is_ip_locked(self, ip_address):
        """
        检查IP地址是否被锁定
        规则：24小时内失败尝试超过MAX_IP_ATTEMPTS次

        Args:
            ip_address: 用户IP地址

        Returns:
            tuple: (是否被锁定, 剩余锁定时间(分钟))
        """
        # 计算24小时前的时间
        cutoff_time = timezone.now() - timedelta(hours=self.LOCKOUT_DURATION)

        # 获取24小时内该IP的失败尝试次数
        failed_attempts = LoginAttempt.objects.filter(
            ip_address=ip_address, is_successful=False, attempt_time__gte=cutoff_time
        ).count()

        # 如果失败次数超过限制
        if failed_attempts >= self.MAX_IP_ATTEMPTS:
            # 获取最近一次失败尝试
            last_attempt = (
                LoginAttempt.objects.filter(ip_address=ip_address, is_successful=False)
                .order_by("-attempt_time")
                .first()
            )

            if last_attempt:
                # 计算剩余锁定时间
                lockout_end = last_attempt.attempt_time + timedelta(
                    hours=self.LOCKOUT_DURATION
                )
                remaining_minutes = int(
                    (lockout_end - timezone.now()).total_seconds() / 60
                )

                if remaining_minutes > 0:
                    return True, remaining_minutes

        return False, 0

    def _clear_ip_failed_attempts(self, ip_address):
        """
        清除IP地址的失败尝试记录
        当使用该IP的任何用户成功登录后调用

        Args:
            ip_address: 用户IP地址
        """
        LoginAttempt.objects.filter(ip_address=ip_address, is_successful=False).delete()

    def _record_login_attempt(self, request, user, login_identifier, is_successful):
        """
        记录登录尝试

        Args:
            request: 请求对象
            user: 用户实例（如果找到）
            login_identifier: 登录标识符
            is_successful: 是否登录成功
        """
        LoginAttempt.objects.create(
            user=user,
            login_identifier=login_identifier,
            ip_address=self._get_client_ip(request),
            is_successful=is_successful,
        )

    def _clear_failed_attempts(self, login_identifier):
        """
        清除登录成功用户的失败尝试记录

        Args:
            login_identifier: 登录标识符
        """
        LoginAttempt.objects.filter(
            login_identifier=login_identifier, is_successful=False
        ).delete()

    def post(self, request):
        # 获取登录凭证
        account = request.data.get("account")
        password = request.data.get("password")

        # 参数验证
        if not account or not password:
            return Response(
                {"code": 400, "message": "账号和密码不能为空"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # 获取客户端IP地址
        client_ip = self._get_client_ip(request)

        # 检查IP是否被锁定
        is_ip_locked, ip_remaining_minutes = self._is_ip_locked(client_ip)
        if is_ip_locked:
            return Response(
                {"code": 403, "message": f"当前IP已被锁定，请{ip_remaining_minutes}分钟后再试"},
                status=status.HTTP_403_FORBIDDEN,
            )

        # 检查用户是否被锁定
        is_user_locked, user_remaining_minutes = self._is_user_locked(account)
        if is_user_locked:
            return Response(
                {"code": 403, "message": f"账户已被锁定，请{user_remaining_minutes}分钟后再试"},
                status=status.HTTP_403_FORBIDDEN,
            )

        # 尝试认证用户
        user = authenticate(request, account=account, password=password)

        # 记录登录尝试
        self._record_login_attempt(request, user, account, user is not None)

        # 记录登录操作日志
        operation = "登录成功" if user else "登录失败"
        target_object = f"账号: {account}"
        LogRecord.record(
            operator=user,  # 如果登录失败，operator为None
            operation=operation,
            target_object=target_object,
            ip_address=client_ip,
        )

        if not user:
            # 登录失败，检查剩余尝试次数
            failed_count = LoginAttempt.objects.filter(
                login_identifier=account,
                is_successful=False,
                attempt_time__gte=timezone.now()
                - timedelta(hours=self.LOCKOUT_DURATION),
            ).count()

            remaining_attempts = self.MAX_LOGIN_ATTEMPTS - failed_count

            message = f"账号或密码错误"
            if remaining_attempts > 0:
                message += f"，还有{remaining_attempts}次尝试机会"
            else:
                message = "账号已被锁定，请24小时后再试"

            return Response(
                {"code": 401, "message": message}, status=status.HTTP_401_UNAUTHORIZED
            )

        # 登录成功
        login(request, user)

        # 清除失败尝试记录
        self._clear_failed_attempts(account)
        self._clear_ip_failed_attempts(client_ip)

        # 创建或更新Token
        token, created = Token.objects.get_or_create(user=user)

        # 更新最后登录时间
        user.last_login = timezone.now()
        user.save(update_fields=["last_login"])

        return Response(
            {
                "code": 200,
                "message": "登录成功",
                "data": {
                    "token": token.key,
                    "user": {
                        "account": user.account,
                        "username": user.username,
                        "modifier_name": user.modifier_name,
                        "modifier_contact": user.modifier_contact,
                    },
                },
            }
        )


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            # 删除当前用户的Token
            Token.objects.filter(user=request.user).delete()

            # 记录登出操作日志
            LogRecord.record(
                operator=request.user,
                operation="登出系统",
                target_object=f"用户: {request.user.account}",
                ip_address=request.META.get("REMOTE_ADDR"),
            )

            # 登出用户
            logout(request)

            return Response({"code": 200, "message": "登出成功"})
        except Exception as e:
            return Response(
                {"code": 500, "message": f"登出失败: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class UserImportTemplateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """生成并下载用户批量导入模板（Excel）
        模板包含字段：username, modifier_name, modifier_contact, groups,
        is_active, is_staff, is_superuser。account 与 password 由后端批量生成。
        需要用户具备 users.bulk_create_users 权限。
        """
        if not request.user.has_perm("users.bulk_create_users"):
            return Response(
                {"code": 403, "message": "无批量创建账户权限"}, status=status.HTTP_403_FORBIDDEN
            )

        wb = Workbook()
        ws = wb.active
        ws.title = "users"
        headers = [
            "username",
            "modifier_name",
            "modifier_contact",
            "groups",
            "is_active",
            "is_staff",
            "is_superuser",
        ]
        ws.append(headers)
        ws.append(["某中学", "张老师", "13800138000", "用户组,管理员组", "true", "true", "false"])

        bio = BytesIO()
        wb.save(bio)
        bio.seek(0)

        response = HttpResponse(
            bio.getvalue(),
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
        response["Content-Disposition"] = 'attachment; filename="用户导入模板.xlsx"'

        LogRecord.record(
            operator=request.user,
            operation="下载用户导入模板",
            target_object="users batch import template",
            ip_address=request.META.get("REMOTE_ADDR"),
        )

        return response


class UserBatchImportView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """批量导入用户（Excel）
        要求multipart/form-data上传字段名为file；仅允许具备 users.bulk_create_users 权限的用户执行。
        支持按组名分配到多个组；会校验手机号格式。account 与初始密码由后端批量生成，密码统一。
        成功导入后返回成功数量与逐行错误详情。
        """
        if not request.user.has_perm("users.bulk_create_users"):
            return Response(
                {"code": 403, "message": "无批量创建账户权限"}, status=status.HTTP_403_FORBIDDEN
            )

        for default_group in ["用户组", "审核员组", "管理员组", "日志员组"]:
            Group.objects.get_or_create(name=default_group)

        upload = request.FILES.get("file")
        if not upload:
            return Response(
                {"code": 400, "message": "未上传文件"}, status=status.HTTP_400_BAD_REQUEST
            )

        try:
            from openpyxl import load_workbook

            wb = load_workbook(upload)
            ws = wb.active
        except Exception as e:
            return Response(
                {"code": 400, "message": f"文件解析失败: {str(e)}"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        def parse_bool(val, default=False):
            s = str(val).strip().lower()
            if s in ["true", "1", "是", "yes", "y"]:
                return True
            if s in ["false", "0", "否", "no", "n"]:
                return False
            return default

        def generate_account(prefix="user"):
            """生成唯一账号，优先使用时间序列+序号，必要时回退到UUID短码"""
            ts = timezone.now().strftime("%Y%m%d%H%M%S")
            for i in range(100):
                candidate = f"{prefix}_{ts}_{i:02d}"
                if not User.objects.filter(account=candidate).exists():
                    return candidate
            return f"{prefix}_{uuid.uuid4().hex[:8]}"

        header = [cell.value for cell in next(ws.iter_rows(min_row=1, max_row=1))]
        required = []
        for r in required:
            if r not in header:
                return Response(
                    {"code": 400, "message": f"模板缺少必填列: {r}"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        col_idx = {name: header.index(name) for name in header}
        success = 0
        errors = []

        for idx, row in enumerate(ws.iter_rows(min_row=2), start=2):
            try:
                account = generate_account("user")
                password = getattr(settings, "DEFAULT_INITIAL_PASSWORD", "Init@2025")
                username = (
                    str(row[col_idx.get("username")].value or "").strip()
                    if "username" in col_idx
                    else ""
                )
                modifier_name = (
                    str(row[col_idx.get("modifier_name")].value or "").strip()
                    if "modifier_name" in col_idx
                    else ""
                )
                modifier_contact = (
                    str(row[col_idx.get("modifier_contact")].value or "").strip()
                    if "modifier_contact" in col_idx
                    else ""
                )
                groups_val = (
                    str(row[col_idx.get("groups")].value or "").strip()
                    if "groups" in col_idx
                    else ""
                )
                is_active = (
                    parse_bool(row[col_idx.get("is_active")].value)
                    if "is_active" in col_idx
                    else True
                )
                is_staff = (
                    parse_bool(row[col_idx.get("is_staff")].value)
                    if "is_staff" in col_idx
                    else False
                )
                is_superuser = (
                    parse_bool(row[col_idx.get("is_superuser")].value)
                    if "is_superuser" in col_idx
                    else False
                )

                if modifier_contact and not validate_phone_number(modifier_contact):
                    raise ValueError("modifier_contact 手机号格式不合法")

                user, created = User.objects.get_or_create(account=account)
                user.username = username or user.username
                user.modifier_name = modifier_name or user.modifier_name
                user.modifier_contact = modifier_contact or user.modifier_contact
                # 仅允许具备批量创建权限的执行者设置管理标志
                user.is_active = is_active
                user.is_staff = (
                    is_staff
                    if request.user.has_perm("users.bulk_create_users")
                    else user.is_staff
                )
                user.is_superuser = (
                    is_superuser
                    if request.user.has_perm("users.bulk_create_users")
                    else user.is_superuser
                )
                user.set_password(password)
                user.save()

                if groups_val:
                    group_names = [
                        g.strip() for g in groups_val.split(",") if g.strip()
                    ]
                    for gname in group_names:
                        group, _ = Group.objects.get_or_create(name=gname)
                        user.groups.add(group)

                success += 1
            except Exception as e:
                errors.append({"row": idx, "error": str(e)})

        LogRecord.record(
            operator=request.user,
            operation="批量创建用户",
            target_object=f"成功: {success}, 失败: {len(errors)}",
            ip_address=request.META.get("REMOTE_ADDR"),
        )

        return Response(
            {
                "code": 200,
                "message": "导入完成",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
            }
        )


class UserInfoView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response(
            {
                "code": 200,
                "message": "获取用户信息成功",
                "data": {
                    "account": user.account,
                    "username": user.username,
                    "modifier_name": user.modifier_name,
                    "modifier_contact": user.modifier_contact,
                    "last_login": user.last_login.isoformat()
                    if user.last_login
                    else None,
                },
            }
        )


class PasswordResetView(APIView):
    # 密码重置接口不需要认证，覆盖全局默认设置
    permission_classes = []

    def post(self, request):
        # 获取请求参数
        account = request.data.get("account")
        modifier_name = request.data.get("modifier_name")
        modifier_contact = request.data.get("modifier_contact")
        new_password = request.data.get("new_password")
        confirm_password = request.data.get("confirm_password")

        # 参数验证
        if not all(
            [account, modifier_name, modifier_contact, new_password, confirm_password]
        ):
            return Response(
                {"code": 400, "message": "所有字段均为必填"}, status=status.HTTP_400_BAD_REQUEST
            )

        # 密码一致性检查
        if new_password != confirm_password:
            return Response(
                {"code": 400, "message": "两次输入的密码不一致"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # 电话号码格式验证
        if not validate_phone_number(modifier_contact):
            return Response(
                {"code": 400, "message": "请输入有效的手机号码（11位，以1开头，第二位应该是3-9之间的数字）"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # 增强密码强度检查
        if len(new_password) < 8:
            return Response(
                {"code": 400, "message": "密码长度至少为8位"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # 检查密码复杂度
        import re

        has_upper = bool(re.search(r"[A-Z]", new_password))
        has_lower = bool(re.search(r"[a-z]", new_password))
        has_digit = bool(re.search(r"[0-9]", new_password))
        has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', new_password))

        # 至少满足3个条件
        if sum([has_upper, has_lower, has_digit, has_special]) < 3:
            return Response(
                {"code": 400, "message": "密码必须包含至少3种类型的字符（大写字母、小写字母、数字、特殊字符）"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            # 查找用户
            user = User.objects.get(account=account)

            # 保存联系人信息作为记录（不再验证是否匹配，而是记录谁修改了密码）
            user.modifier_name = modifier_name
            user.modifier_contact = modifier_contact

            # 设置新密码
            user.set_password(new_password)
            user.save()

            # 删除用户的现有Token，强制重新登录
            Token.objects.filter(user=user).delete()

            # 记录密码重置操作日志
            LogRecord.record(
                operator=None,  # 密码重置可能不是已登录用户操作
                operation="密码重置",
                target_object=f"用户: {user.account} (修改人: {modifier_name})",
                ip_address=request.META.get("REMOTE_ADDR"),
            )

            return Response({"code": 200, "message": "密码重置成功，请使用新密码登录"})

        except User.DoesNotExist:
            return Response(
                {"code": 404, "message": "用户不存在"}, status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {"code": 500, "message": f"密码重置失败: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
