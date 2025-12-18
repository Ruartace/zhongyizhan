import os
import sys

# 设置Django环境
def setup_django():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zhongyizhan.settings')
    import django
    django.setup()

setup_django()

from users.models import User
from django.contrib.auth.models import Group

def create_superuser():
    # 创建超级用户
    account = 'admin2'
    password = 'admin123456'
    
    try:
        # 检查用户是否已存在
        user, created = User.objects.get_or_create(account=account)
        if created:
            user.set_password(password)
            user.is_staff = True
            user.is_superuser = True
            user.is_active = True
            user.save()
            print(f'超级用户 {account} 创建成功!')
        else:
            print(f'超级用户 {account} 已存在!')
        
        # 检查并确保用户在管理员组中
        admin_group, _ = Group.objects.get_or_create(name='管理员组')
        if admin_group not in user.groups.all():
            user.groups.add(admin_group)
            print(f'用户 {account} 已添加到管理员组!')
        else:
            print(f'用户 {account} 已在管理员组中!')
            
    except Exception as e:
        print(f'操作失败: {str(e)}')

if __name__ == '__main__':
    create_superuser()