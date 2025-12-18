from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from competition_configs.models import VocalPerformanceForm, GroupCategory, CompetitionConfig, BaseConfig


@api_view(['GET'])
@permission_classes([AllowAny])
def get_vocal_performance_forms(request):
    """获取启用的声乐表演形式列表"""
    try:
        forms = VocalPerformanceForm.objects.filter(is_active=True).order_by('order', 'created_at')
        data = [
            {
                'id': form.id,
                'code': form.code,
                'name': form.name
            }
            for form in forms
        ]
        return JsonResponse({
            'status': 'success',
            'data': data,
            'message': '获取声乐表演形式成功'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'获取声乐表演形式失败: {str(e)}'
        }, status=500)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_group_categories(request):
    """获取启用的组别列表"""
    try:
        categories = GroupCategory.objects.filter(is_active=True).order_by('order', 'created_at')
        data = [
            {
                'id': category.id,
                'code': category.code,
                'name': category.name
            }
            for category in categories
        ]
        return JsonResponse({
            'status': 'success',
            'data': data,
            'message': '获取组别成功'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'获取组别失败: {str(e)}'
        }, status=500)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_get_group_categories(request):
    """管理员获取所有组别（包括未启用的）"""
    try:
        # 检查用户权限
        if not request.user.is_staff:
            return JsonResponse({
                'status': 'error',
                'message': '权限不足，只有管理员可以访问'
            }, status=403)
        
        categories = GroupCategory.objects.order_by('order', 'created_at')
        data = [
            {
                'id': category.id,
                'code': category.code,
                'name': category.name,
                'is_active': category.is_active,
                'order': category.order
            }
            for category in categories
        ]
        return JsonResponse({
            'status': 'success',
            'data': data,
            'message': '获取所有组别成功'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'获取组别失败: {str(e)}'
        }, status=500)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def admin_create_group_category(request):
    """管理员创建组别"""
    try:
        # 检查用户权限
        if not request.user.is_staff:
            return JsonResponse({
                'status': 'error',
                'message': '权限不足，只有管理员可以访问'
            }, status=403)
        
        # 获取请求数据
        data = request.data
        required_fields = ['code', 'name']
        
        # 验证必填字段
        for field in required_fields:
            if field not in data or not data[field].strip():
                return JsonResponse({
                    'status': 'error',
                    'message': f'{field} 字段不能为空'
                }, status=400)
        
        # 检查编码是否已存在
        if GroupCategory.objects.filter(code=data['code']).exists():
            return JsonResponse({
                'status': 'error',
                'message': '该编码已存在'
            }, status=400)
        
        # 创建组别
        group_category = GroupCategory.objects.create(
            code=data['code'],
            name=data['name'],
            is_active=data.get('is_active', True),
            order=data.get('order', 0)
        )
        
        return JsonResponse({
            'status': 'success',
            'data': {
                'id': group_category.id,
                'code': group_category.code,
                'name': group_category.name,
                'is_active': group_category.is_active,
                'order': group_category.order
            },
            'message': '创建组别成功'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'创建组别失败: {str(e)}'
        }, status=500)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def admin_update_group_category(request):
    """管理员更新组别"""
    try:
        # 检查用户权限
        if not request.user.is_staff:
            return JsonResponse({
                'status': 'error',
                'message': '权限不足，只有管理员可以访问'
            }, status=403)
        
        # 获取请求数据
        data = request.data
        
        # 验证id字段
        if 'id' not in data:
            return JsonResponse({
                'status': 'error',
                'message': 'id字段不能为空'
            }, status=400)
        
        # 获取组别
        try:
            group_category = GroupCategory.objects.get(id=data['id'])
        except GroupCategory.DoesNotExist:
            return JsonResponse({
                'status': 'error',
                'message': '组别不存在'
            }, status=404)
        
        # 获取请求数据
        data = request.data
        
        # 更新字段
        if 'code' in data and data['code'].strip():
            # 检查编码是否与其他记录重复
            if GroupCategory.objects.exclude(id=data['id']).filter(code=data['code']).exists():
                return JsonResponse({
                    'status': 'error',
                    'message': '该编码已被其他组别使用'
                }, status=400)
            group_category.code = data['code']
        
        if 'name' in data and data['name'].strip():
            group_category.name = data['name']
        
        if 'is_active' in data:
            group_category.is_active = bool(data['is_active'])
        
        if 'order' in data:
            group_category.order = int(data['order'])
        
        # 保存更新
        group_category.save()
        
        return JsonResponse({
            'status': 'success',
            'data': {
                'id': group_category.id,
                'code': group_category.code,
                'name': group_category.name,
                'is_active': group_category.is_active,
                'order': group_category.order
            },
            'message': '更新组别成功'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'更新组别失败: {str(e)}'
        }, status=500)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def admin_delete_group_category(request):
    """管理员删除组别"""
    try:
        # 检查用户权限
        if not request.user.is_staff:
            return JsonResponse({
                'status': 'error',
                'message': '权限不足，只有管理员可以访问'
            }, status=403)
        
        # 获取请求数据
        data = request.data
        
        # 验证id字段
        if 'id' not in data:
            return JsonResponse({
                'status': 'error',
                'message': 'id字段不能为空'
            }, status=400)
        
        # 获取组别
        try:
            group_category = GroupCategory.objects.get(id=data['id'])
        except GroupCategory.DoesNotExist:
            return JsonResponse({
                'status': 'error',
                'message': '组别不存在'
            }, status=404)
        
        # 检查是否有报名使用该组别
        has_used = False
        # 检查所有关联的报名模型
        try:
            # 导入所有可能使用group_category的报名模型
            from submissions.models import SubmissionVocal, SubmissionPainting, SubmissionCalligraphy, SubmissionCraft
            
            if SubmissionVocal.objects.filter(group=group_category).exists():
                has_used = True
            elif SubmissionPainting.objects.filter(group=group_category).exists():
                has_used = True
            elif SubmissionCalligraphy.objects.filter(group=group_category).exists():
                has_used = True
            elif SubmissionCraft.objects.filter(group=group_category).exists():
                has_used = True
        except Exception:
            pass
        
        if has_used:
            return JsonResponse({
                'status': 'error',
                'message': '该组别已被报名使用，无法删除，请先禁用该组别'
            }, status=400)
        
        # 删除组别
        group_category.delete()
        
        return JsonResponse({
            'status': 'success',
            'message': '删除组别成功'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'删除组别失败: {str(e)}'
        }, status=500)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_vocal_configs(request):
    """获取声乐相关的所有配置（组合接口）"""
    try:
        # 获取表演形式
        performance_forms = VocalPerformanceForm.objects.filter(is_active=True).order_by('order', 'created_at')
        forms_data = [
            {
                'id': form.id,
                'code': form.code,
                'name': form.name
            }
            for form in performance_forms
        ]
        
        # 获取组别
        categories = GroupCategory.objects.filter(is_active=True).order_by('order', 'created_at')
        groups_data = [
            {
                'id': category.id,
                'code': category.code,
                'name': category.name
            }
            for category in categories
        ]
        
        return JsonResponse({
            'status': 'success',
            'data': {
                'performance_forms': forms_data,
                'groups': groups_data
            },
            'message': '获取声乐配置成功'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'获取声乐配置失败: {str(e)}'
        }, status=500)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_vocal_performance_forms_dropdown(request):
    """获取声乐表演形式下拉选项"""
    try:
        # 从VocalPerformanceForm模型中获取表演形式数据
        performance_forms = VocalPerformanceForm.objects.filter(is_active=True).order_by('order')
        
        # 构建响应数据
        data = []
        for form in performance_forms:
            data.append({
                'id': form.id,
                'name': form.name,
                'code': form.code,
                'description': form.name  # 使用name作为描述
            })
        
        return JsonResponse({
            'status': 'success',
            'data': data,
            'total': len(data),
            'message': '获取表演形式成功'
        })
        
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'获取表演形式失败: {str(e)}'
        }, status=500)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_vocal_groups_dropdown(request):
    """获取声乐组别下拉选项"""
    try:
        # 从GroupCategory模型中获取组别数据
        groups = GroupCategory.objects.filter(is_active=True).order_by('order')
        
        # 构建响应数据
        data = []
        for group in groups:
            data.append({
                'id': group.id,
                'name': group.name,
                'code': group.code,
                'description': group.name  # 使用name作为描述
            })
        
        return JsonResponse({
            'status': 'success',
            'data': data,
            'total': len(data),
            'message': '获取组别成功'
        })
        
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'获取组别失败: {str(e)}'
        }, status=500)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_competition_configs(request):
    """获取竞赛通用配置"""
    try:
        configs = CompetitionConfig.objects.all().order_by('created_at')
        data = [
            {
                'key': config.key,
                'value': config.value,
                'description': config.description
            }
            for config in configs
        ]
        return JsonResponse({
            'status': 'success',
            'data': data,
            'message': '获取竞赛配置成功'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'获取竞赛配置失败: {str(e)}'
        }, status=500)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_competition_config_by_key(request, config_key):
    """根据键获取特定的竞赛配置"""
    try:
        config = CompetitionConfig.objects.get(key=config_key)
        data = {
            'key': config.key,
            'value': config.value,
            'description': config.description
        }
        return JsonResponse({
            'status': 'success',
            'data': data,
            'message': f'获取配置项 {config_key} 成功'
        })
    except CompetitionConfig.DoesNotExist:
        return JsonResponse({
            'status': 'error',
            'message': f'配置项 {config_key} 不存在'
        }, status=404)
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'获取配置失败: {str(e)}'
        }, status=500)


@api_view(['GET'])
def get_all_configs(request):
    """获取所有配置信息（组合接口）"""
    try:
        # 获取所有配置数据
        data = {
            'vocal_performance_forms': [],
            'group_categories': [],
            'competition_configs': {}
        }
        
        # 声乐表演形式
        performance_forms = VocalPerformanceForm.objects.filter(is_active=True).order_by('order')
        data['vocal_performance_forms'] = [
            {'id': form.id, 'code': form.code, 'name': form.name}
            for form in performance_forms
        ]
        
        # 组别
        categories = GroupCategory.objects.filter(is_active=True).order_by('order')
        data['group_categories'] = [
            {'id': category.id, 'code': category.code, 'name': category.name}
            for category in categories
        ]
        
        # 竞赛配置
        competition_configs = CompetitionConfig.objects.all()
        for config in competition_configs:
            data['competition_configs'][config.key] = config.value
        
        return JsonResponse({
            'status': 'success',
            'data': data,
            'message': '获取所有配置成功'
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'获取配置失败: {str(e)}'
        }, status=500)
