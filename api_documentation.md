# 中艺展项目API文档

## 1. 用户模块接口

### 登录接口
- **URL**: `http://127.0.0.1:8000/users/login/`
- **方法**: POST
- **需要填写的字段**:
  - `account`: 用户名/账号
  - `password`: 密码
- **返回**: 登录成功后返回token和用户信息

### 登出接口
- **URL**: `http://127.0.0.1:8000/users/logout/`
- **方法**: POST
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`

### 获取用户信息接口
- **URL**: `http://127.0.0.1:8000/users/info/`
- **方法**: GET
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`

### 密码重置接口
- **URL**: `http://127.0.0.1:8000/users/password/reset/`
- **方法**: POST
- **需要填写的字段**:
  - `account`: 账号
  - `modifier_name`: 联系人姓名
  - `modifier_contact`: 联系人联系方式
  - `new_password`: 新密码
  - `confirm_password`: 确认新密码

## 2. 声乐报名模块接口

### 创建声乐报名（支持暂存）
- **URL**: `http://127.0.0.1:8000/submissions/vocal/create/`
- **方法**: POST
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`
- **功能说明**: 支持空表保存，实现暂存功能
- **需要填写的字段**:
  - **所有字段都是可选的**，可以提交空表进行暂存
  - `performance_form_id`: 表演形式ID（可选）- 请先调用竞赛配置模块中的表演形式接口获取可用的表演形式ID
  - `group_id`: 组别ID（可选）- 请先调用竞赛配置模块中的组别接口获取可用的组别ID
  - `title`: 作品标题（可选）
  - `description`: 作品描述（可选）
  - `duration_minutes`: 时长(分钟)（可选）
  - `duration_seconds`: 时长(秒)（可选）
  - `contact_name`: 联系人姓名（可选）
  - `contact_phone`: 联系人电话（可选）
  - `contact_address`: 联系人地址（可选）
  - `performer_count`: 表演者数量（可选）
  - `has_read_terms`: 是否同意条款（可选）
  - `participants`: 参赛人员数组（可选），每个参赛人员包含:
    - `role`: 角色
    - `name`: 姓名
    - `id_card`: 身份证号
    - `ethnicity`: 民族
    - `age`: 年龄
    - `gender`: 性别
    - `grade`: 年级
    - `student_id`: 学号
    - `contact`: 联系方式

### 获取声乐报名列表
- **URL**: `http://127.0.0.1:8000/submissions/vocal/list/`
- **方法**: GET
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`

### 获取声乐报名详情
- **URL**: `http://127.0.0.1:8000/submissions/vocal/detail/<submission_id>/`
- **方法**: GET
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`

### 更新声乐报名（用于继续编辑暂存数据）
- **URL**: `http://127.0.0.1:8000/submissions/vocal/update/<submission_id>/`
- **方法**: PUT
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`
- **功能说明**: 可以更新之前暂存的报名数据，逐步完善表单内容

### 删除报名
- **URL**: `http://127.0.0.1:8000/submissions/vocal/delete/<submission_id>/`
- **方法**: DELETE
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`

### 提交审核
- **URL**: `http://127.0.0.1:8000/submissions/vocal/submit/<submission_id>/`
- **方法**: POST
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`
- **功能说明**: 将草稿状态的报名提交为待审核状态，相当于更新了一次该ID对应的数据

### 上传文件
- **URL**: `http://127.0.0.1:8000/submissions/vocal/upload/<submission_id>/`
- **方法**: POST
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`
- **请求类型**: multipart/form-data

### 删除文件
- **URL**: `http://127.0.0.1:8000/submissions/vocal/delete-file/<submission_id>/`
- **方法**: POST
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`

### 导出数据
- **URL**: `http://127.0.0.1:8000/submissions/vocal/export/`
- **方法**: GET
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`

### 导入数据
- **URL**: `http://127.0.0.1:8000/submissions/vocal/import/`
- **方法**: POST
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`
- **请求类型**: multipart/form-data

### 生成模板
- **URL**: `http://127.0.0.1:8000/submissions/vocal/template/`
- **方法**: GET
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`

## 3. 竞赛配置模块接口

### 获取声乐表演形式配置
- **URL**: `http://127.0.0.1:8000/competition-configs/vocal/performance-forms/`
- **方法**: GET

### 获取组别配置
- **URL**: `http://127.0.0.1:8000/competition-configs/group-categories/`
- **方法**: GET

### 获取声乐相关所有配置
- **URL**: `http://127.0.0.1:8000/competition-configs/vocal/configs/`
- **方法**: GET

## 4. 管理员组别管理接口

### 获取所有组别（包括未启用的）
- **URL**: `http://127.0.0.1:8000/competition-configs/admin/group-categories/`
- **方法**: GET
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`
- **权限**: 仅管理员（is_staff=True）可访问
- **返回**: 所有组别列表，包括已启用和未启用的

### 创建组别
- **URL**: `http://127.0.0.1:8000/competition-configs/admin/group-categories/create/`
- **方法**: POST
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`
- **权限**: 仅管理员（is_staff=True）可访问
- **需要填写的字段**:
  - `code`: 编码（必填，唯一）
  - `name`: 名称（必填）
  - `is_active`: 是否启用（可选，默认True）
  - `order`: 排序（可选，默认0）

### 更新组别
- **URL**: `http://127.0.0.1:8000/competition-configs/admin/group-categories/update/`
- **方法**: PUT
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`
- **权限**: 仅管理员（is_staff=True）可访问
- **需要填写的字段**:
  - `code`: 编码（可选，唯一）
  - `name`: 名称（可选）
  - `is_active`: 是否启用（可选）
  - `order`: 排序（可选）

### 删除组别
- **URL**: `http://127.0.0.1:8000/competition-configs/admin/group-categories/delete/`
- **方法**: DELETE
- **认证**: 需要在请求头中添加 `Authorization: Token <your_token>`
- **权限**: 仅管理员（is_staff=True）可访问
- **注意**: 如果该组别已被报名使用，则无法删除，需先禁用该组别

### 下拉选项接口
- 表演形式下拉: `GET /competition-configs/dropdown/vocal-forms/`
- 组别下拉: `GET /competition-configs/dropdown/vocal-groups/`

## 暂存功能说明

### 实现原理
1. **空表保存**: 所有报名表单字段都设置为可选（blank=True），即使用户提交空表也能成功保存，系统会创建一个只有ID的记录
2. **逐步完善**: 用户可以通过update接口逐步补充和修改表单内容
3. **状态流转**: 
   - 初始创建时状态为'draft'（草稿）
   - 提交审核时状态变为'pending'（待审核）

### 使用建议
1. **首次进入页面**: 可以立即调用create接口创建一个空的草稿记录，获取submission_id
2. **自动保存**: 前端可以定时调用update接口，将当前表单内容保存到服务器
3. **提交审核**: 用户填写完成后，调用submit接口将草稿提交为待审核状态

## 测试建议
1. 首先测试登录接口获取token
2. 将获取的token添加到其他需要认证接口的请求头中
3. 测试配置接口获取必要的ID值
4. 测试暂存功能：
   - 创建空的报名记录
   - 查看详情
   - 更新部分字段
   - 再次查看详情确认更新成功
   - 提交审核
5. 测试完整的CRUD操作