# 中艺展技术学习与难点记录

## 一.数据库篇



### 1.数据库设计

11个报名主表，

#### 1.1用户表（User）

##### 1.1.1关于user表的选择

如果要创建**自定义的 用户表**，**绝对不要直接继承 `AbstractUser`**，**除非需要 Django 的权限系统。**

原因：**`AbstractUser` 会强制你使用 Django 内置的 10+ 个用户字段和权限逻辑**，这样导致设计的数据库和预想的情况不一致，会出现严重错误。例如会出现以下字段：👇

| 字段名         | 字段类型      | 注释           | 手动创建有？ |
| -------------- | ------------- | -------------- | ------------ |
| first_name     | CharField     | 名             | ❌ 没有       |
| `last_name`    | CharField     | 姓             | ❌ 没有       |
| `is_staff`     | BooleanField  | 能否登录 admin | ❌ 没有       |
| `is_active`    | BooleanField  | 账号是否激活   | ❌ 没有       |
| `is_superuser` | BooleanField  | 超级管理员     | ❌ 没有       |
| `last_login`   | DateTimeField | 最后登录时间   | ❌ 没有       |
| `date_joined`  | DateTimeField | 注册时间       | ❌ 没有       |

##### 1.1.2自定义表和继承 AbstractUser的区别

**使用 AbstractUser的好处**：权限=数据，不是代码。

只需要在模型中定义一次权限，然后通过 Django Admin 动态分配权限（完全不用代码），除非有新的功能权限出现。

人员权限分配时注意：

普通用户数量大 → 用 SQL 或脚本批量处理

特殊角色数量少 → 手动在 Admin 后台操作

 对比：方案 A（role 字段） vs 方案 B（组）

| 操作               | 方案A                                  | 方案B                            |
| ------------------ | -------------------------------------- | -------------------------------- |
| 给 1 万人分配权限  | UPDATE users SET role='user' WHERE ... | INSERT INTO auth_user_groups ... |
| 新增一个权限       | 改所有相关代码 + 重新部署              | Admin 后台勾选权限 → 立即生效    |
| 临时提升某用户权限 | 改 role 字段为 'admin'                 | 临时加入“管理员组”               |
| 权限回收           | 改 role 字段回 'user'                  | 从组中移除用户                   |



**总结：四个角色如何存储？**

| 权限         | 存在表       | 字段实例            |
| ------------ | ------------ | ------------------- |
| **用户组**   | `auth_group` | `name = '用户组'`   |
| **审核员组** | `auth_group` | `name = '审核员组'` |
| **管理员组** | `auth_group` | `name = '管理员组'` |
| **日志员组** | `auth_group` | `name = '日志员组'` |

| 权限         | 存在表            | 字段实例                          |
| ------------ | ----------------- | --------------------------------- |
| 审核申报     | `auth_permission` | `codename = 'review_application'` |
| 批量创建账户 | `auth_permission` | `codename = 'bulk_create_users'`  |
| 查看日志     | `auth_permission` | `codename = 'view_all_logs'`      |
| 重置密码     | `auth_permission` | `codename = 'reset_any_password'` |

| 用户归属        | 存在表             | 字段实例                  |
| --------------- | ------------------ | ------------------------- |
| 张三 → 审核员组 | `auth_user_groups` | `(user_id=1, group_id=2)` |



##### 1.1.3手动使用sql文件导入数据库出现的问题和解决方案

Django 的迁移系统是**基于迁移文件的依赖图**来决定执行顺序的，而不是直接查看数据库结构。即使数据库里已经有 `auth_user` 或 `users_user` 表，**Django 并不知道这个表是“合法的自定义用户模型”**，除非：

 1.**对应的迁移文件（如 `users/migrations/0001_initial.py`）存在；**

 2.**并且该迁移已经被记录在 `django_migrations` 表中（即已“应用”）。**

而直接用 SQL 导入表，**跳过了 Django 的迁移流程**，所以：

 1.Django 认为 `users` 应用**还没有任何迁移被应用**；

 2.当其他应用（如 `donations`）的迁移尝试引用 `User` 模型时，Django 发现 `users.0001_initial` 这个节点“不存在于已应用的迁移图中”，于是报错。



**解决方案**：补全 migration 文件并“假装已应用”

1. **确保 `users/models.py` 中定义了和 SQL 表结构完全一致的 `User` 模型**（字段名、类型、是否为空等必须匹配）。

2. 在 `users/migrations/` 目录下**创建或还原**对应的初始迁移文件，比如 `0001_initial.py`（可以临时用 `makemigrations` 生成，再手动调整以匹配 SQL 结构）。

3. **不要实际运行这个迁移**（因为表已存在），而是告诉 Django：“我已经应用了它”：

   ```django
   python manage.py migrate --fake users 0001_initial
   ```

4. 之后，其他应用的迁移就能正常依赖 `('users', '0001_initial')`，Django 也能正确解析依赖关系。

  **这种情况创建表的迁移文件必须带：**

('users', '0001_initial'),     而且是第一位。因为 Django 迁移系统**需要逻辑依赖**，而直接导入 SQL 只提供了**物理表**，没有提供**迁移历史**。通过 `--fake` 补上迁移记录，就能让 Django “相信”这个模型已经存在，从而正常解析依赖。

但如果你在例如 `donations/migrations/0002_add_user.py` 中**没有写** `('users', '0001_initial')`，而这个迁移又用到了 `User` 模型（比如加了外键），Django 在**生成或执行迁移时**就会：

- 无法确定 `User` 模型是否存在；
- 无法保证表创建顺序；
- 报错或行为未定义

**总结**

| 问题                         | 原因                                                         |
| ---------------------------- | ------------------------------------------------------------ |
| 为什么`--fake`了还要加依赖？ | 因为`dependencies`是迁移执行顺序的**逻辑契约**，`--fake`只影响数据库记录，不影响依赖解析。 |
| 其他应用是否需要加？         | **是的，只要引用了 `users.User`，就必须依赖 `('users', '0001_initial')`。** |
| 能不能不加？                 | **不能**，除非 Django 自动加了（但你要验证）。否则迁移可能失败或产生不一致。 |
| 这是 Django 的缺陷吗？       | **不是**，这是它保证数据一致性和迁移可重放性的核心机制。     |

### 💡 最后提醒

- **不要手动修改这些表**（如 `auth_group`），应该通过 Django Admin 或代码操作；
- **`django_migrations` 表记录了迁移历史**，导入时请确保目标环境没有冲突；
- **`logs_records` 是自定义的日志表**，可以按需保留或清除。



#### 

## 🛠️ 最终方案：**按项目建表 + 共享配置表**

### 🗃️ 数据库表结构

|              |                                                |                                |                |
| ------------ | ---------------------------------------------- | ------------------------------ | -------------- |
| **共享配置** | `competition_configs`,`categories`             | 管理员配置（提示词、下拉选项） | `competitions` |
| **项目1**    | `submissions_vocal`,`participants_vocal`       | 声乐作品报名                   | `submissions`  |
| **项目2**    | `submissions_dance`,`participants_dance`       | 舞蹈作品报名                   | `submissions`  |
| ...          | ...                                            | ...                            | ...            |
| **项目11**   | `submissions_painting`,`participants_painting` | 绘画作品报名                   | `submissions`  |

> ✅ **为什么这样设计？** 
>
> - 每个项目有独立的表结构，避免字段冲突；
> - 共享配置表（`categories`）用于动态下拉选项；
> - 人员表统一命名规则（`participants_项目名`），便于管理。





## 二.常用指令

### 1.查看迁移记录

```django
python manage.py showmigrations submissions（最后这个是应用名）

python manage.py showmigrations（看全部）
```

### 2.django终端进入数据库

```django
python manage.py dbshell
```

### 3.迁移

```django
自动生成数据库迁移文件：
1.全部app：
 python manage.py makemigrations 
2.对应app：
 python manage.py makemigrations users

假应用迁移，只是做记录：
python manage.py migrate --fake 迁移文件名  会在 django_migrations 表中记录：该迁移文件已应用，但不执行 SQL（因为表已存在）

应用迁移，会修改数据库：
python manage.py migrate

查看应用迁移：
1.全部app：
python manage.py showmigrations
2.对应app
python manage.py showmigrations users
```





遗留问题：日志的admin还没有配置



## 三.应用分层逻辑

### `users` —用户管理模块

> 这是 Django 默认的用户系统，你可能已自定义了 `User` 模型。 

功能：

- 管理用户账号、权限、角色；

- 与 `submissions` 关联，记录“谁提交了报名”；

- 与 `audit` 关联，记录“谁执行了操作”。

  

### `system_logs` — 系统日志（建议重命名为 `logs`）

> 你当前的 `LogRecord` 模型放在这里，但文件夹名是 `system_logs`，而你又有一个 `audit` 文件夹，容易混淆。 

功能：

- 记录系统级日志（非业务操作）；
- 如：服务器错误、定时任务执行、数据库连接异常等；
- 与 `audit` 的“用户操作日志”不同，它是“系统运行日志”。



### `submissions` — 报名主模块（核心业务）

> 这是你当前最核心的模块，包含所有报名类型的数据模型。 

功能：

- 存储所有报名表数据（声乐、书法、绘画、器乐…）；
- 每个报名类型有独立的主表 + 人员表；
- 负责接收用户提交的报名信息；
- 与 `competitions` 关联，获取动态下拉选项；
- 与 `users` 关联，记录提交者；
- 与 `audit` 关联，记录操作日志。



### `competitions` — 竞赛/项目配置中心（建议重命名为 `config` 或 `competition_configs`）

> 你提到“管理员可以修改下拉框”，这部分应该放在这里。 

功能：

- 存储所有

  动态配置项

  ，如：

  - 作品形式（国画、水彩、剪纸…）
  - 组别（甲组、乙组…）
  - 类别（教学案例、艺术实践…）

- 供前端下拉框动态加载；

- 管理员在后台可增删改这些选项。



### `audit` — 审计/日志系统（建议重命名为 `logs` 或 `audit_logs`）

> ❗ 你当前的 `LogRecord` 模型放在 `system_logs` 中，但文件夹名是 `audit`，建议统一命名。 

功能：

- 记录用户操作日志（谁、何时、做了什么、对哪个对象）；
- 用于安全审计、问题追踪、行为分析；
- 可记录：登录、提交报名、修改配置等关键事件。





# 后端会议记录：









日志ip

密码次数记录




# Django核心
Django==3.2.24

# REST API框架
djangorestframework==3.14.0

# JWT认证
PyJWT==2.6.0
djangorestframework-simplejwt==5.2.2

# Excel处理
openpyxl==3.0.10
xlrd==2.0.1
pandas==1.5.3

# PDF处理
reportlab==3.6.12
PyPDF2==2.10.6
WeasyPrint==52.5

# Markdown处理
markdown==3.4.1
mistune==2.0.4

# 数据库相关
psycopg2-binary==2.9.5  # PostgreSQL
mysqlclient==2.1.1       # MySQL
SQLAlchemy==1.4.46       # ORM

# 缓存
redis==4.4.4
python-memcached==1.59

# 图像处理
Pillow==9.4.0

# 文件上传
boto3==1.26.100          # AWS S3

# 日志
python-json-logger==2.0.4

# 安全
bleach==5.0.1            # XSS防护
django-cors-headers==3.13.0

# 测试
pytest==7.2.1
pytest-django==4.5.2
coverage==6.5.0

# 工具包
requests==2.28.2
python-dateutil==2.8.2
python-dotenv==0.21.1    # 环境变量管理

# 代码质量
black==23.1.0
flake8==6.0.0
isort==5.12.0

# 异步支持
channels==3.0.5         # WebSocket支持
celery==5.2.7           # 异步任务队列
uvicorn==0.20.0         # ASGI服务器

# 表单处理和验证
django-crispy-forms==1.14.0
crispy-bootstrap5==0.7
django-filter==22.1
marshmallow==3.19.0

# API文档
drf-yasg==1.21.4        # Swagger/OpenAPI文档生成
django-rest-swagger==2.2.0

# 定时任务
django-celery-beat==2.4.0
APScheduler==3.9.1

# 数据导入导出扩展
django-import-export==3.1.0

# 搜索功能
elasticsearch==7.17.9
django-haystack==3.2.1

# 性能监控和分析
raven==6.10.0           # Sentry错误跟踪
django-debug-toolbar==3.8.1
psutil==5.9.4

# 安全增强
django-axes==5.20.0     # 登录尝试限制
django-ratelimit==3.0.1 # API速率限制

# 国际化和本地化
django-modeltranslation==0.18.1

# 文件处理扩展
django-storages==1.13.2
python-magic==0.4.27    # MIME类型检测

# 内容管理
django-ckeditor==6.5.1

# 认证扩展
django-allauth==0.54.0  # 社交认证
django-oauth-toolkit==1.7.0

# 数据库优化
django-dbbackup==3.3.0  # 数据库备份
django-extensions==3.2.1

# 健康检查
django-health-check==3.17.0


















