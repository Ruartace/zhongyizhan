import os
import sys

# 首先设置Django环境
def setup_django_environment():
    """设置Django环境"""
    # 添加项目根目录到Python路径
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    
    # 设置Django环境变量
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zhongyizhan.settings')
    
    # 初始化Django应用
    import django
    django.setup()

# 先初始化Django环境
setup_django_environment()

# 现在可以导入Django模型了
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from users.models import User

# 定义用户组配置 - 可扩展
USER_GROUPS = {
    '用户组': 'user_group',
    '审核员组': 'reviewer_group',
    '管理员组': 'admin_group',
    '日志员组': 'logger_group'
}

# 定义权限配置 - 可扩展
# 格式: {模型类: [(权限码, 权限名称, [有权限的组名称列表])]}
# 注意：使用字符串形式的模型名称，这样可以避免在导入时就需要所有模型都存在
PERMISSIONS_CONFIG = {
    # 用户模型相关权限
    'users.User': [
        ('review_application', '审核申报', ['审核员组', '管理员组']),
        ('bulk_create_users', '批量创建账户', ['管理员组']),
        ('reset_any_password', '重置密码', ['管理员组']),
        ('view_all_logs', '查看所有日志', ['日志员组', '管理员组']),
        # 在这里添加更多用户相关权限
    ],
    # 日志模型相关权限
    'audit_logs.LogRecord': [
        ('view_logrecord', '查看日志记录', ['日志员组']),
        ('add_logrecord', '添加日志记录', ['用户组', '审核员组', '管理员组', '日志员组']),
        ('change_logrecord', '修改日志记录', ['管理员组']),
        ('delete_logrecord', '删除日志记录', ['日志员组']),
        ('export_logs', '导出日志', ['日志员组']),
        ('filter_logs', '筛选日志', ['日志员组']),
    ],
    # 竞赛配置模型相关权限
    'competition_configs.Competition': [
        ('view_competition', '查看竞赛配置', ['用户组', '审核员组', '管理员组']),
        ('add_competition', '添加竞赛配置', ['管理员组']),
        ('change_competition', '修改竞赛配置', ['管理员组']),
        ('delete_competition', '删除竞赛配置', ['管理员组']),
    ],
    # 可以根据需要添加更多模型的权限配置
}

def get_or_create_model(name):
    """
    动态获取模型类
    当需要为其他模型添加权限时，可以通过模型名称字符串获取模型类
    """
    from django.apps import apps
    try:
        return apps.get_model(name)
    except LookupError:
        print(f"警告: 模型 {name} 未找到")
        return None

def setup_permissions():
    """
    初始化权限系统：创建用户组并分配权限
    此函数设计为可扩展的，只需在PERMISSIONS_CONFIG中添加新权限即可
    """
    print("开始设置Django权限系统...")
    
    # 创建四个用户组
    created_groups = {}
    
    for group_name, var_name in USER_GROUPS.items():
        group, created = Group.objects.get_or_create(name=group_name)
        created_groups[var_name] = group
        if created:
            print(f"✓ 创建用户组: {group_name}")
        else:
            print(f"✓ 用户组已存在: {group_name}")
    
    # 为各模型创建并分配权限
    try:
        # 处理每个模型的权限
        for model_class_str, permissions_list in PERMISSIONS_CONFIG.items():
            # 获取模型类
            model_class = get_or_create_model(model_class_str)
            if not model_class:
                continue
            
            # 获取模型的ContentType
            content_type = ContentType.objects.get_for_model(model_class)
            
            print(f"\n处理模型 {model_class.__name__} 的权限:")
            
            # 处理该模型的每个权限
            for codename, name, group_names in permissions_list:
                try:
                    # 尝试直接获取权限，如果不存在则创建
                    perm, created = Permission.objects.get_or_create(
                        codename=codename,
                        content_type=content_type,
                        defaults={'name': name}  # 只有在创建新权限时才使用提供的名称
                    )
                    
                    # 如果权限已存在但名称不同，可以选择更新
                    if not created and perm.name != name:
                        perm.name = name
                        perm.save()
                        print(f"✓ 更新权限名称: {name} ({codename})")
                    elif created:
                        print(f"✓ 创建权限: {name} ({codename})")
                    else:
                        print(f"✓ 权限已存在: {perm.name} ({codename})")
                    
                    # 分配权限给相应的组
                    for group_name in group_names:
                        # 获取组对应的变量名
                        group_var_name = USER_GROUPS.get(group_name)
                        if group_var_name and group_var_name in created_groups:
                            group = created_groups[group_var_name]
                            # 检查权限是否已经分配给组
                            if perm not in group.permissions.all():
                                group.permissions.add(perm)
                                print(f"  - 分配给: {group_name}")
                            # else:
                            #     print(f"  - 已分配给: {group_name}")  # 可选：显示已分配的信息
                except Exception as e:
                    print(f"✗ 处理权限 {codename} 时出错: {str(e)}")
                    # 继续处理下一个权限，而不是整个脚本失败
                    continue
        
        print("\n✓ 权限分配完成")
        
    except Exception as e:
        print(f"\n✗ 权限创建失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    
    print("\n权限系统设置完成！")
    print("\n使用说明：")
    print("1. 登录Django Admin后台")
    print("2. 进入 '认证和授权' -> '用户'")
    print("3. 编辑用户，在 '用户组' 部分选择相应的组来分配权限")
    print("\n代码中检查权限的方式:")
    print("- 用户是否为审核员: user.groups.filter(name='审核员组').exists()")
    print("- 用户是否有审核权限: user.has_perm('users.review_application')")
    print("- 用户是否为管理员: user.is_staff (控制后台访问权限)")
    print("\n扩展说明：")
    print("- 要添加新用户组: 在USER_GROUPS字典中添加")
    print("- 要添加新权限: 在PERMISSIONS_CONFIG中为相应模型添加权限配置")
    
    return True

# 辅助函数：检查用户是否有特定权限
def check_user_permission(user, perm_codename, model_class=User):
    """
    检查用户是否拥有指定权限
    """
    if isinstance(model_class, str):
        model_class = get_or_create_model(model_class)
        if not model_class:
            return False
    
    # 获取app_label和模型名
    app_label = model_class._meta.app_label
    # 构建完整权限代码
    full_perm = f"{app_label}.{perm_codename}"
    return user.has_perm(full_perm)

# 辅助函数：添加新权限
def add_new_permission(model_class, codename, name, group_names):
    """
    动态添加新权限
    """
    from django.apps import apps
    
    if isinstance(model_class, str):
        model_class = get_or_create_model(model_class)
        if not model_class:
            return False
    
    try:
        content_type = ContentType.objects.get_for_model(model_class)
        perm, created = Permission.objects.get_or_create(
            codename=codename,
            name=name,
            content_type=content_type
        )
        
        # 分配权限给组
        for group_name in group_names:
            try:
                group = Group.objects.get(name=group_name)
                group.permissions.add(perm)
            except Group.DoesNotExist:
                print(f"警告: 组 {group_name} 不存在")
        
        return True
    except Exception as e:
        print(f"添加权限失败: {str(e)}")
        return False

if __name__ == '__main__':
    # Django环境已经在文件开头设置好了
    setup_permissions()