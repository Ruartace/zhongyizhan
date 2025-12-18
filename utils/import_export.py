# utils/import_export.py
import pandas as pd
import io
from datetime import datetime
from typing import Dict, List, Type, Optional, Any
from django.db import models
from django.http import HttpResponse

class BaseImporterExporter:
    """导入导出基类"""
    
    def __init__(self, model_class: Type[models.Model], participant_model_class: Optional[Type[models.Model]] = None):
        self.model_class = model_class
        self.participant_model_class = participant_model_class
        self.model_fields = [f.name for f in model_class._meta.fields if f.name not in ['id', 'created_at', 'updated_at']]
        if participant_model_class:
            self.participant_fields = [f.name for f in participant_model_class._meta.fields 
                                     if f.name not in ['id', 'submission']]
    
    def get_field_mapping(self) -> Dict[str, str]:
        """获取字段映射（Excel列名 -> 模型字段名）"""
        # 子类应该重写这个方法以提供具体的映射
        return {}
    
    def export_data(self, queryset=None) -> List[Dict]:
        """
        导出数据为字典列表
        
        Args:
            queryset: 查询集，如果为None则导出所有数据
            
        Returns:
            List[Dict]: 导出的数据列表
        """
        if queryset is None:
            queryset = self.model_class.objects.all()
        
        data = []
        for instance in queryset:
            item = self._export_instance(instance)
            # 如果有参与人员模型，添加参与人员信息
            if self.participant_model_class:
                participants = self.participant_model_class.objects.filter(submission=instance)
                for i, participant in enumerate(participants):
                    participant_data = self._export_participant(participant)
                    # 为每个参与人员添加序号前缀
                    for key, value in participant_data.items():
                        item[f"{key}_{i+1}"] = value
            data.append(item)
        
        return data
    
    def _export_instance(self, instance: models.Model) -> Dict[str, Any]:
        """导出单个实例"""
        item = {}
        field_mapping = self.get_field_mapping()
        
        # 反转映射（模型字段 -> Excel列名）
        reverse_mapping = {v: k for k, v in field_mapping.items()}
        
        for field in self.model_fields:
            # 获取字段的友好名称
            column_name = reverse_mapping.get(field, field)
            # 获取字段值
            value = getattr(instance, field)
            
            # 处理特殊类型
            if isinstance(value, models.Model):
                # 对于外键，获取其__str__()表示
                value = str(value)
            elif isinstance(value, datetime):
                # 对于日期时间，格式化
                value = value.strftime('%Y-%m-%d %H:%M:%S')
            
            item[column_name] = value
        
        return item
    
    def _export_participant(self, participant: models.Model) -> Dict[str, Any]:
        """导出参与人员信息"""
        item = {}
        
        for field in self.participant_fields:
            value = getattr(participant, field)
            
            # 处理特殊类型
            if isinstance(value, models.Model):
                value = str(value)
            
            item[field] = value
        
        return item
    
    def export_to_excel(self, queryset=None, filename: str = None) -> HttpResponse:
        """
        导出数据到Excel文件
        
        Args:
            queryset: 查询集
            filename: 文件名
            
        Returns:
            HttpResponse: Excel文件响应
        """
        # 获取导出数据
        data = self.export_data(queryset)
        
        # 创建DataFrame
        df = pd.DataFrame(data)
        
        # 创建内存中的Excel文件
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='导出数据')
        output.seek(0)
        
        # 创建响应
        if not filename:
            filename = f"{self.model_class.__name__}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        response = HttpResponse(output, content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = f'attachment; filename={filename}'
        
        return response
    
    def import_from_excel(self, file_obj, user=None) -> Dict[str, Any]:
        """
        从Excel文件导入数据
        
        Args:
            file_obj: 文件对象
            user: 当前用户
            
        Returns:
            Dict: 导入结果，包含成功数、失败数和错误信息
        """
        try:
            # 读取Excel文件
            df = pd.read_excel(file_obj)
            
            success_count = 0
            error_count = 0
            errors = []
            
            # 处理每一行数据
            for index, row in df.iterrows():
                try:
                    # 导入单行数据
                    self._import_row(row, user, index)
                    success_count += 1
                except Exception as e:
                    error_count += 1
                    errors.append(f"第{index+2}行导入失败: {str(e)}")
            
            return {
                'success': True,
                'success_count': success_count,
                'error_count': error_count,
                'errors': errors
            }
        
        except Exception as e:
            return {
                'success': False,
                'error_count': 1,
                'errors': [f"文件解析失败: {str(e)}"]
            }
    
    def _import_row(self, row: pd.Series, user=None, row_index: int = 0):
        """
        导入单行数据
        子类应该重写这个方法以提供具体的导入逻辑
        """
        raise NotImplementedError("子类必须实现_import_row方法")
    
    def generate_template(self) -> HttpResponse:
        """
        生成导入模板
        
        Returns:
            HttpResponse: 模板文件响应
        """
        # 获取字段映射
        field_mapping = self.get_field_mapping()
        
        # 创建模板数据（只包含列名）
        template_data = [field_mapping]
        
        # 添加一行示例数据
        sample_data = {}
        for column_name, field_name in field_mapping.items():
            field = self.model_class._meta.get_field(field_name)
            # 根据字段类型生成示例值
            if field.get_internal_type() == 'CharField':
                sample_data[column_name] = f"示例{column_name}"
            elif field.get_internal_type() == 'IntegerField':
                sample_data[column_name] = 0
            elif field.get_internal_type() == 'BooleanField':
                sample_data[column_name] = '是/否'
            else:
                sample_data[column_name] = ''
        
        # 如果有参与人员，添加参与人员示例字段
        if self.participant_model_class:
            for field in self.participant_fields:
                sample_data[f"{field}_1"] = f"示例{field}_1"
        
        template_data.append(sample_data)
        
        # 创建DataFrame
        df = pd.DataFrame(template_data)
        
        # 创建内存中的Excel文件
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='导入模板')
        output.seek(0)
        
        # 创建响应
        filename = f"{self.model_class.__name__}_导入模板.xlsx"
        
        response = HttpResponse(output, content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = f'attachment; filename={filename}'
        
        return response

# 针对声乐报名的特定导入导出类
class VocalImporterExporter(BaseImporterExporter):
    """声乐报名导入导出类"""
    
    def get_field_mapping(self) -> Dict[str, str]:
        """获取声乐报名的字段映射"""
        return {
            '用户': 'user',
            '表演形式': 'performance_form',
            '组别': 'group',
            '作品标题': 'title',
            '作品描述': 'description',
            '作品时长（分）': 'duration_minutes',
            '作品时长（秒）': 'duration_seconds',
            '联系人姓名': 'contact_name',
            '联系人电话': 'contact_phone',
            '联系地址': 'contact_address',
            '表演人数': 'performer_count',
            '视频文件': 'video_file',
            '合唱谱': 'score_file',
            '状态': 'status',
            '已阅读须知': 'has_read_terms'
        }
    
    def _import_row(self, row: pd.Series, user=None, row_index: int = 0):
        """导入单行声乐报名数据"""
        from competition_configs.models import VocalPerformanceForm, GroupCategory
        
        # 创建报名数据
        data = {}
        field_mapping = self.get_field_mapping()
        
        # 处理主表数据
        for column_name, field_name in field_mapping.items():
            if column_name in row and pd.notna(row[column_name]):
                # 处理特殊字段
                if field_name == 'user':
                    data[field_name] = user if user else None
                elif field_name == 'performance_form':
                    # 查找对应的表演形式
                    try:
                        form = VocalPerformanceForm.objects.get(name=row[column_name])
                        data[field_name] = form
                    except VocalPerformanceForm.DoesNotExist:
                        raise ValueError(f"表演形式 '{row[column_name]}' 不存在")
                elif field_name == 'group':
                    # 查找对应的组别
                    try:
                        group = GroupCategory.objects.get(name=row[column_name])
                        data[field_name] = group
                    except GroupCategory.DoesNotExist:
                        raise ValueError(f"组别 '{row[column_name]}' 不存在")
                elif field_name == 'has_read_terms':
                    # 处理布尔字段
                    value = row[column_name]
                    if isinstance(value, str):
                        data[field_name] = value in ['是', 'Y', 'y', 'Yes', 'yes', '1', 'true', 'True']
                    else:
                        data[field_name] = bool(value)
                else:
                    data[field_name] = row[column_name]
        
        # 设置默认值
        data.setdefault('status', 'draft')
        if user and 'user' not in data:
            data['user'] = user
        
        # 创建报名记录
        submission = self.model_class.objects.create(**data)
        
        # 处理参与人员数据（如果有）
        if self.participant_model_class:
            # 查找所有以参与人员字段开头的数据
            participant_data = {}
            for field in self.participant_fields:
                # 查找第一个参与人员的数据
                key = f"{field}_1"
                if key in row and pd.notna(row[key]):
                    # 处理角色字段的特殊映射
                    if field == 'role':
                        role_map = {
                            '指导教师': 'teacher',
                            '参展学生': 'student',
                            '老师指挥': 'conductor',
                            '老师伴奏': 'accompanist'
                        }
                        value = row[key]
                        participant_data[field] = role_map.get(value, value)
                    else:
                        participant_data[field] = row[key]
            
            # 如果有参与人员数据，创建参与人员记录
            if participant_data:
                participant_data['submission'] = submission
                self.participant_model_class.objects.create(**participant_data)

# 创建通用的导入导出工厂函数
def create_importer_exporter(model_class, participant_model_class=None):
    """
    创建导入导出器实例
    
    Args:
        model_class: 主模型类
        participant_model_class: 参与人员模型类（可选）
        
    Returns:
        BaseImporterExporter: 导入导出器实例
    """
    # 为声乐类型返回特定的导入导出器
    if model_class.__name__ == 'SubmissionVocal' and participant_model_class and participant_model_class.__name__ == 'ParticipantVocal':
        return VocalImporterExporter(model_class, participant_model_class)
    
    # 其他类型返回通用的导入导出器
    return BaseImporterExporter(model_class, participant_model_class)