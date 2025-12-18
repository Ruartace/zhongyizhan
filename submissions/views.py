import json
import os
from datetime import datetime

from audit_logs.models import LogRecord  # 假设已存在日志模型
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes,
)
from rest_framework.permissions import IsAuthenticated
from submissions.models import (
    ParticipantAuthorCraft,
    ParticipantAuthorFilm,
    ParticipantCalligraphy,
    ParticipantPainting,
    ParticipantStudent,
    ParticipantStudentDance,
    ParticipantStudentDrama,
    ParticipantStudentInstrumental,
    ParticipantStudentRecitation,
    ParticipantTeacher,
    ParticipantTeacherDance,
    ParticipantTeacherDrama,
    ParticipantTeacherInstrumental,
    ParticipantTeacherRecitation,
    ParticipantVocal,
    SubmissionAchievement,
    SubmissionCalligraphy,
    SubmissionCraft,
    SubmissionDance,
    SubmissionDrama,
    SubmissionFilm,
    SubmissionInstrumental,
    SubmissionPainting,
    SubmissionRecitation,
    SubmissionVocal,
    SubmissionWorkshop,
)
from utils.file_utils import (
    validate_document_file,
    validate_image_file,
    validate_video_file,
    validate_vocal_files,
)


def create_audit_log(
    user, operation=None, target_object=None, ip_address=None, **kwargs
):
    """创建审计日志（兼容 action/model_name/object_id/details 参数）"""
    # 兼容旧参数命名
    action = kwargs.get("action")
    model_name = kwargs.get("model_name")
    object_id = kwargs.get("object_id")
    details = kwargs.get("details")

    if operation is None and action is not None:
        operation = action

    if target_object is None:
        parts = []
        if model_name:
            parts.append(str(model_name))
        if object_id is not None:
            parts.append(f"#{object_id}")
        if details:
            parts.append(str(details))
        if parts:
            target_object = " ".join(parts)

    try:
        LogRecord.record(
            operator=user,
            operation=operation or "",
            target_object=target_object or "",
            ip_address=ip_address or "127.0.0.1",
        )
    except Exception as e:
        print(f"创建日志失败: {e}")


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_vocal_files(request, submission_id):
    """上传声乐报名相关文件（视频与乐谱，使用OSS存储）"""
    try:
        # 获取报名信息
        submission = SubmissionVocal.objects.get(id=submission_id, user=request.user)

        # 检查状态是否允许上传文件
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )

        # 获取文件类型
        file_type = request.POST.get("file_type")  # 'video' 或 'score'

        if file_type not in ["video", "score"]:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是video或score"}, status=400
            )

        # 检查文件是否存在
        if file_type == "video" and "video_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "请选择要上传的视频文件"}, status=400
            )

        if file_type == "score" and "score_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "请选择要上传的乐谱文件"}, status=400
            )

        # 上传文件
        # 验证文件
        video_file = request.FILES.get("video_file") if file_type == "video" else None
        score_file = request.FILES.get("score_file") if file_type == "score" else None
        is_valid, errors = validate_vocal_files(
            video_file=video_file, score_file=score_file
        )
        if not is_valid:
            return JsonResponse(
                {"status": "error", "message": "文件验证失败", "errors": errors}, status=400
            )

        # 保存至模型（使用默认OSS存储后端）
        if file_type == "video":
            file = video_file
            submission.video_file = file
            submission.save()
            file_info = {
                "file_type": "video",
                "file_name": file.name,
                "file_size": file.size,
                "file_url": submission.video_file.url,
            }
        else:
            file = score_file
            submission.score_file = file
            submission.save()
            file_info = {
                "file_type": "score",
                "file_name": file.name,
                "file_size": file.size,
                "file_url": submission.score_file.url,
            }

        # 创建审计日志
        create_audit_log(
            user=request.user,
            action=f'上传声乐报名{"视频" if file_type == "video" else "乐谱"}文件',
            model_name="SubmissionVocal",
            object_id=submission.id,
            details=f"作品标题: {submission.title}, 文件名: {file.name}",
        )

        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )

    except SubmissionVocal.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_vocal_file(request, submission_id):
    """删除声乐报名相关文件"""
    try:
        # 获取报名信息
        submission = SubmissionVocal.objects.get(id=submission_id, user=request.user)

        # 检查状态是否允许删除文件
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )

        # 获取文件类型
        data = json.loads(request.body)
        file_type = data.get("file_type")  # 'video' 或 'score'

        if file_type not in ["video", "score"]:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是video或score"}, status=400
            )

        # 删除文件
        if file_type == "video" and submission.video_file:
            # 获取文件名用于日志
            file_name = submission.video_file.name
            # 删除文件
            submission.video_file.delete(save=True)

            # 创建审计日志
            create_audit_log(
                user=request.user,
                action="删除声乐报名视频文件",
                model_name="SubmissionVocal",
                object_id=submission.id,
                details=f"作品标题: {submission.title}, 文件名: {file_name}",
            )

        elif file_type == "score" and submission.score_file:
            # 获取文件名用于日志
            file_name = submission.score_file.name
            # 删除文件
            submission.score_file.delete(save=True)

            # 创建审计日志
            create_audit_log(
                user=request.user,
                action="删除声乐报名乐谱文件",
                model_name="SubmissionVocal",
                object_id=submission.id,
                details=f"作品标题: {submission.title}, 文件名: {file_name}",
            )

        else:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )

        return JsonResponse({"status": "success", "message": "文件删除成功"})

    except SubmissionVocal.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except json.JSONDecodeError:
        return JsonResponse({"status": "error", "message": "无效的JSON数据"}, status=400)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_calligraphy_file(request, submission_id):
    """上传书法作品文件（OSS）"""
    try:
        submission = SubmissionCalligraphy.objects.get(
            id=submission_id, user=request.user
        )
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )

        file_type = request.POST.get("file_type")  # 仅支持 artwork
        if file_type != "artwork" or "artwork_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是artwork并提供artwork_file"},
                status=400,
            )

        file = request.FILES["artwork_file"]
        validate_image_file(file)
        submission.artwork_file = file
        submission.save()
        file_info = {
            "file_type": "artwork",
            "file_name": file.name,
            "file_size": file.size,
            "file_url": submission.artwork_file.url,
        }
        create_audit_log(
            user=request.user,
            action="上传书法作品文件",
            model_name="SubmissionCalligraphy",
            object_id=submission.id,
            details=f"文件名: {file.name}",
        )
        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )
    except SubmissionCalligraphy.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_calligraphy_file(request, submission_id):
    """删除书法作品文件（OSS）"""
    try:
        submission = SubmissionCalligraphy.objects.get(
            id=submission_id, user=request.user
        )
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        if data.get("file_type") != "artwork" or not submission.artwork_file:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        file_name = submission.artwork_file.name
        submission.artwork_file.delete(save=True)
        create_audit_log(
            user=request.user,
            action="删除书法作品文件",
            model_name="SubmissionCalligraphy",
            object_id=submission.id,
            details=f"文件名: {file_name}",
        )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionCalligraphy.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_painting_file(request, submission_id):
    """上传绘画作品文件（OSS）"""
    try:
        submission = SubmissionPainting.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )
        file_type = request.POST.get("file_type")
        if file_type != "artwork" or "artwork_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是artwork并提供artwork_file"},
                status=400,
            )
        file = request.FILES["artwork_file"]
        validate_image_file(file)
        submission.artwork_file = file
        submission.save()
        file_info = {
            "file_type": "artwork",
            "file_name": file.name,
            "file_size": file.size,
            "file_url": submission.artwork_file.url,
        }
        create_audit_log(
            user=request.user,
            action="上传绘画作品文件",
            model_name="SubmissionPainting",
            object_id=submission.id,
            details=f"文件名: {file.name}",
        )
        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )
    except SubmissionPainting.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_painting_file(request, submission_id):
    """删除绘画作品文件（OSS）"""
    try:
        submission = SubmissionPainting.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        if data.get("file_type") != "artwork" or not submission.artwork_file:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        file_name = submission.artwork_file.name
        submission.artwork_file.delete(save=True)
        create_audit_log(
            user=request.user,
            action="删除绘画作品文件",
            model_name="SubmissionPainting",
            object_id=submission.id,
            details=f"文件名: {file_name}",
        )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionPainting.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_craft_file(request, submission_id):
    """上传手工艺作品文件（OSS）"""
    try:
        submission = SubmissionCraft.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )
        file_type = request.POST.get("file_type")
        if file_type != "artwork" or "artwork_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是artwork并提供artwork_file"},
                status=400,
            )
        file = request.FILES["artwork_file"]
        validate_image_file(file)
        submission.artwork_file = file
        submission.save()
        file_info = {
            "file_type": "artwork",
            "file_name": file.name,
            "file_size": file.size,
            "file_url": submission.artwork_file.url,
        }
        create_audit_log(
            user=request.user,
            action="上传手工艺作品文件",
            model_name="SubmissionCraft",
            object_id=submission.id,
            details=f"文件名: {file.name}",
        )
        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )
    except SubmissionCraft.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_craft_file(request, submission_id):
    """删除手工艺作品文件（OSS）"""
    try:
        submission = SubmissionCraft.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        if data.get("file_type") != "artwork" or not submission.artwork_file:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        file_name = submission.artwork_file.name
        submission.artwork_file.delete(save=True)
        create_audit_log(
            user=request.user,
            action="删除手工艺作品文件",
            model_name="SubmissionCraft",
            object_id=submission.id,
            details=f"文件名: {file_name}",
        )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionCraft.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_achievement_material(request, submission_id):
    """上传美育成果材料文件（OSS）"""
    try:
        submission = SubmissionAchievement.objects.get(
            id=submission_id, user=request.user
        )
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )
        file_type = request.POST.get("file_type")
        if file_type != "material" or "material_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是material并提供material_file"},
                status=400,
            )
        file = request.FILES["material_file"]
        validate_document_file(file)
        submission.material_file = file
        submission.save()
        file_info = {
            "file_type": "material",
            "file_name": file.name,
            "file_size": file.size,
            "file_url": submission.material_file.url,
        }
        create_audit_log(
            user=request.user,
            action="上传美育成果材料文件",
            model_name="SubmissionAchievement",
            object_id=submission.id,
            details=f"文件名: {file.name}",
        )
        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )
    except SubmissionAchievement.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_achievement_material(request, submission_id):
    """删除美育成果材料文件（OSS）"""
    try:
        submission = SubmissionAchievement.objects.get(
            id=submission_id, user=request.user
        )
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        if data.get("file_type") != "material" or not submission.material_file:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        file_name = submission.material_file.name
        submission.material_file.delete(save=True)
        create_audit_log(
            user=request.user,
            action="删除美育成果材料文件",
            model_name="SubmissionAchievement",
            object_id=submission.id,
            details=f"文件名: {file_name}",
        )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionAchievement.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_film_video(request, submission_id):
    """上传影视作品视频文件（OSS）"""
    try:
        submission = SubmissionFilm.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )
        file_type = request.POST.get("file_type")
        if file_type != "video" or "video_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是video并提供video_file"},
                status=400,
            )
        file = request.FILES["video_file"]
        validate_video_file(file)
        submission.video_file = file
        submission.save()
        file_info = {
            "file_type": "video",
            "file_name": file.name,
            "file_size": file.size,
            "file_url": submission.video_file.url,
        }
        create_audit_log(
            user=request.user,
            action="上传影视作品视频文件",
            model_name="SubmissionFilm",
            object_id=submission.id,
            details=f"文件名: {file.name}",
        )
        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )
    except SubmissionFilm.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_film_video(request, submission_id):
    """删除影视作品视频文件（OSS）"""
    try:
        submission = SubmissionFilm.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        if data.get("file_type") != "video" or not submission.video_file:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        file_name = submission.video_file.name
        submission.video_file.delete(save=True)
        create_audit_log(
            user=request.user,
            action="删除影视作品视频文件",
            model_name="SubmissionFilm",
            object_id=submission.id,
            details=f"文件名: {file_name}",
        )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionFilm.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_workshop_video(request, submission_id):
    """上传工作坊视频文件（OSS）"""
    try:
        submission = SubmissionWorkshop.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )
        file_type = request.POST.get("file_type")
        if file_type != "video" or "video_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是video并提供video_file"},
                status=400,
            )
        file = request.FILES["video_file"]
        validate_video_file(file)
        submission.video_file = file
        submission.save()
        file_info = {
            "file_type": "video",
            "file_name": file.name,
            "file_size": file.size,
            "file_url": submission.video_file.url,
        }
        create_audit_log(
            user=request.user,
            action="上传工作坊视频文件",
            model_name="SubmissionWorkshop",
            object_id=submission.id,
            details=f"文件名: {file.name}",
        )
        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )
    except SubmissionWorkshop.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_workshop_video(request, submission_id):
    """删除工作坊视频文件（OSS）"""
    try:
        submission = SubmissionWorkshop.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        if data.get("file_type") != "video" or not submission.video_file:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        file_name = submission.video_file.name
        submission.video_file.delete(save=True)
        create_audit_log(
            user=request.user,
            action="删除工作坊视频文件",
            model_name="SubmissionWorkshop",
            object_id=submission.id,
            details=f"文件名: {file_name}",
        )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionWorkshop.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_instrumental_video(request, submission_id):
    """上传器乐视频文件（OSS）"""
    try:
        submission = SubmissionInstrumental.objects.get(
            id=submission_id, user=request.user
        )
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )
        file_type = request.POST.get("file_type")
        if file_type != "video" or "video_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是video并提供video_file"},
                status=400,
            )
        file = request.FILES["video_file"]
        validate_video_file(file)
        submission.video_file = file
        submission.save()
        file_info = {
            "file_type": "video",
            "file_name": file.name,
            "file_size": file.size,
            "file_url": submission.video_file.url,
        }
        create_audit_log(
            user=request.user,
            action="上传器乐视频文件",
            model_name="SubmissionInstrumental",
            object_id=submission.id,
            details=f"文件名: {file.name}",
        )
        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )
    except SubmissionInstrumental.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_instrumental_video(request, submission_id):
    """删除器乐视频文件（OSS）"""
    try:
        submission = SubmissionInstrumental.objects.get(
            id=submission_id, user=request.user
        )
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        if data.get("file_type") != "video" or not submission.video_file:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        file_name = submission.video_file.name
        submission.video_file.delete(save=True)
        create_audit_log(
            user=request.user,
            action="删除器乐视频文件",
            model_name="SubmissionInstrumental",
            object_id=submission.id,
            details=f"文件名: {file_name}",
        )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionInstrumental.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_dance_video(request, submission_id):
    """上传舞蹈视频文件（OSS）"""
    try:
        submission = SubmissionDance.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )
        file_type = request.POST.get("file_type")
        if file_type != "video" or "video_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是video并提供video_file"},
                status=400,
            )
        file = request.FILES["video_file"]
        validate_video_file(file)
        submission.video_file = file
        submission.save()
        file_info = {
            "file_type": "video",
            "file_name": file.name,
            "file_size": file.size,
            "file_url": submission.video_file.url,
        }
        create_audit_log(
            user=request.user,
            action="上传舞蹈视频文件",
            model_name="SubmissionDance",
            object_id=submission.id,
            details=f"文件名: {file.name}",
        )
        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )
    except SubmissionDance.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_dance_video(request, submission_id):
    """删除舞蹈视频文件（OSS）"""
    try:
        submission = SubmissionDance.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        if data.get("file_type") != "video" or not submission.video_file:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        file_name = submission.video_file.name
        submission.video_file.delete(save=True)
        create_audit_log(
            user=request.user,
            action="删除舞蹈视频文件",
            model_name="SubmissionDance",
            object_id=submission.id,
            details=f"文件名: {file_name}",
        )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionDance.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_drama_video(request, submission_id):
    """上传戏曲视频文件（OSS）"""
    try:
        submission = SubmissionDrama.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )
        file_type = request.POST.get("file_type")
        if file_type != "video" or "video_file" not in request.FILES:
            return JsonResponse(
                {"status": "error", "message": "文件类型错误，必须是video并提供video_file"},
                status=400,
            )
        file = request.FILES["video_file"]
        validate_video_file(file)
        submission.video_file = file
        submission.save()
        file_info = {
            "file_type": "video",
            "file_name": file.name,
            "file_size": file.size,
            "file_url": submission.video_file.url,
        }
        create_audit_log(
            user=request.user,
            action="上传戏曲视频文件",
            model_name="SubmissionDrama",
            object_id=submission.id,
            details=f"文件名: {file.name}",
        )
        return JsonResponse(
            {"status": "success", "data": file_info, "message": "文件上传成功"}
        )
    except SubmissionDrama.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_drama_video(request, submission_id):
    """删除戏曲视频文件（OSS）"""
    try:
        submission = SubmissionDrama.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        if data.get("file_type") != "video" or not submission.video_file:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        file_name = submission.video_file.name
        submission.video_file.delete(save=True)
        create_audit_log(
            user=request.user,
            action="删除戏曲视频文件",
            model_name="SubmissionDrama",
            object_id=submission.id,
            details=f"文件名: {file_name}",
        )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionDrama.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def upload_recitation_files(request, submission_id):
    """上传朗诵视频或文稿文件（OSS）"""
    try:
        submission = SubmissionRecitation.objects.get(
            id=submission_id, user=request.user
        )
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可上传文件"}, status=400
            )
        file_type = request.POST.get("file_type")  # 'video' or 'text'
        if file_type == "video" and "video_file" in request.FILES:
            file = request.FILES["video_file"]
            validate_video_file(file)
            submission.video_file = file
            submission.save()
            info = {
                "file_type": "video",
                "file_name": file.name,
                "file_size": file.size,
                "file_url": submission.video_file.url,
            }
            create_audit_log(
                user=request.user,
                action="上传朗诵视频文件",
                model_name="SubmissionRecitation",
                object_id=submission.id,
                details=f"文件名: {file.name}",
            )
            return JsonResponse(
                {"status": "success", "data": info, "message": "文件上传成功"}
            )
        elif file_type == "text" and "recitation_text_file" in request.FILES:
            file = request.FILES["recitation_text_file"]
            validate_document_file(file)
            submission.recitation_text_file = file
            submission.save()
            info = {
                "file_type": "text",
                "file_name": file.name,
                "file_size": file.size,
                "file_url": submission.recitation_text_file.url,
            }
            create_audit_log(
                user=request.user,
                action="上传朗诵文稿文件",
                model_name="SubmissionRecitation",
                object_id=submission.id,
                details=f"文件名: {file.name}",
            )
            return JsonResponse(
                {"status": "success", "data": info, "message": "文件上传成功"}
            )
        else:
            return JsonResponse(
                {
                    "status": "error",
                    "message": "文件类型错误，必须是video并提供video_file或text并提供recitation_text_file",
                },
                status=400,
            )
    except SubmissionRecitation.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件上传失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def delete_recitation_file(request, submission_id):
    """删除朗诵视频或文稿文件（OSS）"""
    try:
        submission = SubmissionRecitation.objects.get(
            id=submission_id, user=request.user
        )
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可删除文件"}, status=400
            )
        data = json.loads(request.body)
        file_type = data.get("file_type")
        if file_type == "video" and submission.video_file:
            file_name = submission.video_file.name
            submission.video_file.delete(save=True)
            create_audit_log(
                user=request.user,
                action="删除朗诵视频文件",
                model_name="SubmissionRecitation",
                object_id=submission.id,
                details=f"文件名: {file_name}",
            )
        elif file_type == "text" and submission.recitation_text_file:
            file_name = submission.recitation_text_file.name
            submission.recitation_text_file.delete(save=True)
            create_audit_log(
                user=request.user,
                action="删除朗诵文稿文件",
                model_name="SubmissionRecitation",
                object_id=submission.id,
                details=f"文件名: {file_name}",
            )
        else:
            return JsonResponse(
                {"status": "error", "message": "没有找到要删除的文件"}, status=404
            )
        return JsonResponse({"status": "success", "message": "文件删除成功"})
    except SubmissionRecitation.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"文件删除失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def export_vocal_submissions(request):
    """导出声乐报名数据"""
    try:
        from io import BytesIO

        import openpyxl
        from django.http import HttpResponse

        # 创建工作簿
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "声乐报名数据"

        # 设置表头
        headers = [
            "报名ID",
            "作品标题",
            "表演形式",
            "组别",
            "联系人",
            "联系电话",
            "联系人地址",
            "参赛人数",
            "作品时长",
            "状态",
            "提交时间",
        ]
        for col, header in enumerate(headers, 1):
            sheet.cell(row=1, column=col, value=header)

        # 获取数据并写入表格
        submissions = SubmissionVocal.objects.filter(user=request.user)
        row = 2
        for submission in submissions:
            sheet.cell(row=row, column=1, value=submission.id)
            sheet.cell(row=row, column=2, value=submission.title)
            sheet.cell(row=row, column=3, value=str(submission.performance_form))
            sheet.cell(row=row, column=4, value=str(submission.group))
            sheet.cell(row=row, column=5, value=submission.contact_name)
            sheet.cell(row=row, column=6, value=submission.contact_phone)
            sheet.cell(row=row, column=7, value=submission.contact_address)
            sheet.cell(row=row, column=8, value=submission.performer_count)
            sheet.cell(
                row=row,
                column=9,
                value=f"{submission.duration_minutes}:{submission.duration_seconds:02d}",
            )
            sheet.cell(row=row, column=10, value=submission.status)
            sheet.cell(row=row, column=11, value=str(submission.created_at))
            row += 1

        # 创建响应
        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response[
            "Content-Disposition"
        ] = 'attachment; filename="vocal_submissions.xlsx"'

        # 保存工作簿到响应
        workbook.save(response)

        # 创建审计日志
        create_audit_log(
            user=request.user,
            action="导出声乐报名数据",
            model_name="SubmissionVocal",
            details=f"导出数据量: {submissions.count()}条",
        )

        return response

    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导出失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def import_vocal_submissions(request):
    """导入声乐报名数据"""
    try:
        from io import BytesIO

        import openpyxl

        # 检查文件是否存在
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)

        file = request.FILES["file"]

        # 验证文件类型
        if not file.name.endswith((".xlsx", ".xls")):
            return JsonResponse(
                {"status": "error", "message": "只支持Excel文件格式"}, status=400
            )

        # 读取Excel文件
        workbook = openpyxl.load_workbook(BytesIO(file.read()))
        sheet = workbook.active

        # 解析数据（这里只是示例，实际需要根据模板格式调整）
        success_count = 0
        error_count = 0

        for row in range(2, sheet.max_row + 1):  # 跳过表头
            try:
                # 这里简化处理，实际需要根据模板格式完整解析
                title = sheet.cell(row=row, column=2).value
                if title:
                    # 创建报名记录（实际需要更多字段）
                    submission = SubmissionVocal.objects.create(
                        user=request.user,
                        title=title or "",
                        status="draft",
                        contact_name=sheet.cell(row=row, column=5).value or "",
                        contact_phone=sheet.cell(row=row, column=6).value or "",
                    )
                    success_count += 1
            except Exception:
                error_count += 1

        # 创建审计日志
        create_audit_log(
            user=request.user,
            action="导入声乐报名数据",
            model_name="SubmissionVocal",
            details=f"成功导入: {success_count}条, 失败: {error_count}条",
        )

        return JsonResponse(
            {
                "status": "success",
                "data": {"success_count": success_count, "error_count": error_count},
                "message": f"导入完成，成功{success_count}条，失败{error_count}条",
            },
            status=200,
        )

    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def generate_vocal_import_template(request):
    """生成声乐报名导入模板"""
    try:
        from io import BytesIO

        import openpyxl
        from django.http import HttpResponse

        # 创建工作簿
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "声乐报名模板"

        # 设置表头
        headers = [
            "报名ID（请留空）",
            "作品标题*",
            "表演形式ID*",
            "组别ID*",
            "联系人*",
            "联系电话*",
            "联系人地址",
            "参赛人数*",
            "作品时长分钟*",
            "作品时长秒*",
        ]
        for col, header in enumerate(headers, 1):
            sheet.cell(row=1, column=col, value=header)

        # 添加示例数据
        sheet.cell(row=2, column=2, value="示例作品标题")
        sheet.cell(row=2, column=3, value="1")
        sheet.cell(row=2, column=4, value="1")
        sheet.cell(row=2, column=5, value="张三")
        sheet.cell(row=2, column=6, value="13800138000")
        sheet.cell(row=2, column=7, value="北京市朝阳区")
        sheet.cell(row=2, column=8, value="3")
        sheet.cell(row=2, column=9, value="5")
        sheet.cell(row=2, column=10, value="30")

        # 创建响应
        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response[
            "Content-Disposition"
        ] = 'attachment; filename="vocal_import_template.xlsx"'

        # 保存工作簿到响应
        workbook.save(response)

        return response

    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_vocal_participants_template(request):
    """下载声乐报名的人员导入模板（指导老师/参展学生）"""
    try:
        import openpyxl
        from django.http import HttpResponse

        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "声乐人员模板"

        headers = [
            "role",
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "grade",
            "student_id",
            "contact",
        ]
        for col, header in enumerate(headers, 1):
            sheet.cell(row=1, column=col, value=header)

        sheet.cell(row=2, column=1, value="teacher")
        sheet.cell(row=2, column=2, value="张指导")
        sheet.cell(row=2, column=3, value="110101199001010011")
        sheet.cell(row=2, column=4, value="汉")
        sheet.cell(row=2, column=5, value="35")
        sheet.cell(row=2, column=6, value="male")
        sheet.cell(row=2, column=9, value="13800138000")

        sheet.cell(row=3, column=1, value="student")
        sheet.cell(row=3, column=2, value="李学生")
        sheet.cell(row=3, column=3, value="110101201001010022")
        sheet.cell(row=3, column=4, value="汉")
        sheet.cell(row=3, column=5, value="15")
        sheet.cell(row=3, column=6, value="female")
        sheet.cell(row=3, column=7, value="九年级")
        sheet.cell(row=3, column=8, value="XG20201234")
        sheet.cell(row=3, column=9, value="13800138001")

        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response[
            "Content-Disposition"
        ] = 'attachment; filename="vocal_participants_template.xlsx"'
        workbook.save(response)
        return response
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_vocal_participants(request, submission_id):
    """批量导入声乐报名的指导老师与参展学生（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        submission = SubmissionVocal.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )

        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)

        file = request.FILES["file"]
        if not file.name.endswith((".xlsx", ".xls")):
            return JsonResponse(
                {"status": "error", "message": "只支持Excel文件格式"}, status=400
            )

        workbook = openpyxl.load_workbook(BytesIO(file.read()))
        sheet = workbook.active

        success_count = 0
        error_rows = []

        def norm_gender(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sheet.max_row + 1):
            try:
                role = str(sheet.cell(row=row, column=1).value or "").strip().lower()
                name = str(sheet.cell(row=row, column=2).value or "").strip()
                id_card = str(sheet.cell(row=row, column=3).value or "").strip()
                ethnicity = str(sheet.cell(row=row, column=4).value or "").strip()
                age = sheet.cell(row=row, column=5).value
                gender = norm_gender(sheet.cell(row=row, column=6).value)
                grade = str(sheet.cell(row=row, column=7).value or "").strip()
                student_id = str(sheet.cell(row=row, column=8).value or "").strip()
                contact = str(sheet.cell(row=row, column=9).value or "").strip()

                if role not in ["teacher", "student"]:
                    raise ValueError("角色必须为 teacher 或 student")
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")

                ParticipantVocal.objects.create(
                    submission=submission,
                    role=role,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    grade=grade,
                    student_id=student_id,
                    contact=contact,
                )
                success_count += 1
            except Exception as ex:
                error_rows.append({"row": row, "error": str(ex)})

        create_audit_log(
            user=request.user,
            action="批量导入声乐人员",
            model_name="ParticipantVocal",
            object_id=submission.id,
            details=f"成功{success_count}条，失败{len(error_rows)}条",
        )

        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success_count,
                    "error_count": len(error_rows),
                    "errors": error_rows,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionVocal.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_vocal_teachers_template(request):
    """下载声乐报名的指导老师导入模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "声乐指导老师模板"

        headers = ["name", "id_card", "ethnicity", "age", "gender", "contact"]
        for col, header in enumerate(headers, 1):
            sheet.cell(row=1, column=col, value=header)

        sheet.cell(row=2, column=1, value="张指导")
        sheet.cell(row=2, column=2, value="110101199001010011")
        sheet.cell(row=2, column=3, value="汉")
        sheet.cell(row=2, column=4, value="35")
        sheet.cell(row=2, column=5, value="male")
        sheet.cell(row=2, column=6, value="13800138000")

        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response[
            "Content-Disposition"
        ] = 'attachment; filename="vocal_teachers_template.xlsx"'
        workbook.save(response)
        return response
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_vocal_teachers(request, submission_id):
    """批量导入声乐报名的指导老师（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        submission = SubmissionVocal.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )

        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)

        file = request.FILES["file"]
        if not file.name.endswith((".xlsx", ".xls")):
            return JsonResponse(
                {"status": "error", "message": "只支持Excel文件格式"}, status=400
            )

        workbook = openpyxl.load_workbook(BytesIO(file.read()))
        sheet = workbook.active

        success_count = 0
        error_rows = []

        def norm_gender(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sheet.max_row + 1):
            try:
                name = str(sheet.cell(row=row, column=1).value or "").strip()
                id_card = str(sheet.cell(row=row, column=2).value or "").strip()
                ethnicity = str(sheet.cell(row=row, column=3).value or "").strip()
                age = sheet.cell(row=row, column=4).value
                gender = norm_gender(sheet.cell(row=row, column=5).value)
                contact = str(sheet.cell(row=row, column=6).value or "").strip()

                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")

                ParticipantVocal.objects.create(
                    submission=submission,
                    role="teacher",
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    contact=contact,
                )
                success_count += 1
            except Exception as ex:
                error_rows.append({"row": row, "error": str(ex)})

        create_audit_log(
            user=request.user,
            action="批量导入声乐指导老师",
            model_name="ParticipantVocal",
            object_id=submission.id,
            details=f"成功{success_count}条，失败{len(error_rows)}条",
        )

        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success_count,
                    "error_count": len(error_rows),
                    "errors": error_rows,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionVocal.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_vocal_students_template(request):
    """下载声乐报名的参展学生导入模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "声乐参展学生模板"

        headers = [
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "grade",
            "student_id",
            "contact",
        ]
        for col, header in enumerate(headers, 1):
            sheet.cell(row=1, column=col, value=header)

        sheet.cell(row=2, column=1, value="李学生")
        sheet.cell(row=2, column=2, value="110101201001010022")
        sheet.cell(row=2, column=3, value="汉")
        sheet.cell(row=2, column=4, value="15")
        sheet.cell(row=2, column=5, value="female")
        sheet.cell(row=2, column=6, value="九年级")
        sheet.cell(row=2, column=7, value="XG20201234")
        sheet.cell(row=2, column=8, value="13800138001")

        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response[
            "Content-Disposition"
        ] = 'attachment; filename="vocal_students_template.xlsx"'
        workbook.save(response)
        return response
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_vocal_students(request, submission_id):
    """批量导入声乐报名的参展学生（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        submission = SubmissionVocal.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )

        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)

        file = request.FILES["file"]
        if not file.name.endswith((".xlsx", ".xls")):
            return JsonResponse(
                {"status": "error", "message": "只支持Excel文件格式"}, status=400
            )

        workbook = openpyxl.load_workbook(BytesIO(file.read()))
        sheet = workbook.active

        success_count = 0
        error_rows = []

        def norm_gender(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sheet.max_row + 1):
            try:
                name = str(sheet.cell(row=row, column=1).value or "").strip()
                id_card = str(sheet.cell(row=row, column=2).value or "").strip()
                ethnicity = str(sheet.cell(row=row, column=3).value or "").strip()
                age = sheet.cell(row=row, column=4).value
                gender = norm_gender(sheet.cell(row=row, column=5).value)
                grade = str(sheet.cell(row=row, column=6).value or "").strip()
                student_id = str(sheet.cell(row=row, column=7).value or "").strip()
                contact = str(sheet.cell(row=row, column=8).value or "").strip()

                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")

                ParticipantVocal.objects.create(
                    submission=submission,
                    role="student",
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    grade=grade,
                    student_id=student_id,
                    contact=contact,
                )
                success_count += 1
            except Exception as ex:
                error_rows.append({"row": row, "error": str(ex)})

        create_audit_log(
            user=request.user,
            action="批量导入声乐参展学生",
            model_name="ParticipantVocal",
            object_id=submission.id,
            details=f"成功{success_count}条，失败{len(error_rows)}条",
        )

        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success_count,
                    "error_count": len(error_rows),
                    "errors": error_rows,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionVocal.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


# ========================
# 书法（作者）
# ========================


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_calligraphy_authors_template(request):
    """下载书法作者导入模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "书法作者模板"
        headers = ["name", "id_card", "gender", "student_id", "contact"]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="王作者")
        sh.cell(row=2, column=2, value="110101201001010033")
        sh.cell(row=2, column=3, value="male")
        sh.cell(row=2, column=4, value="XG20204567")
        sh.cell(row=2, column=5, value="13800138002")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="calligraphy_authors_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_calligraphy_authors(request, submission_id):
    """批量导入书法作者（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        submission = SubmissionCalligraphy.objects.get(
            id=submission_id, user=request.user
        )
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        file = request.FILES["file"]
        if not file.name.endswith((".xlsx", ".xls")):
            return JsonResponse(
                {"status": "error", "message": "只支持Excel文件格式"}, status=400
            )
        wb = openpyxl.load_workbook(BytesIO(file.read()))
        sh = wb.active
        success, errors = 0, []
        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                gender = str(sh.cell(row=row, column=3).value or "").strip().lower()
                student_id = str(sh.cell(row=row, column=4).value or "").strip()
                contact = str(sh.cell(row=row, column=5).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                if gender not in ["", "male", "female", "男", "女"]:
                    raise ValueError("性别仅支持 male/female 或 男/女")
                gender_val = (
                    "male"
                    if gender in ["male", "男"]
                    else ("female" if gender in ["female", "女"] else "")
                )
                ParticipantCalligraphy.objects.create(
                    submission=submission,
                    name=name,
                    id_card=id_card,
                    gender=gender_val,
                    student_id=student_id,
                    contact=contact,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入书法作者",
            model_name="ParticipantCalligraphy",
            object_id=submission.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionCalligraphy.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


# ========================
# 绘画（作者）
# ========================


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_painting_authors_template(request):
    """下载绘画作者导入模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "绘画作者模板"
        headers = ["name", "id_card", "gender", "student_id", "contact"]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="赵作者")
        sh.cell(row=2, column=2, value="110101201501010044")
        sh.cell(row=2, column=3, value="female")
        sh.cell(row=2, column=4, value="XG20207890")
        sh.cell(row=2, column=5, value="13800138003")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="painting_authors_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_painting_authors(request, submission_id):
    """批量导入绘画作者（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        submission = SubmissionPainting.objects.get(id=submission_id, user=request.user)
        if submission.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        file = request.FILES["file"]
        if not file.name.endswith((".xlsx", ".xls")):
            return JsonResponse(
                {"status": "error", "message": "只支持Excel文件格式"}, status=400
            )
        wb = openpyxl.load_workbook(BytesIO(file.read()))
        sh = wb.active
        success, errors = 0, []
        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                gender = str(sh.cell(row=row, column=3).value or "").strip().lower()
                student_id = str(sh.cell(row=row, column=4).value or "").strip()
                contact = str(sh.cell(row=row, column=5).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                gender_val = (
                    "male"
                    if gender in ["male", "男"]
                    else ("female" if gender in ["female", "女"] else "")
                )
                ParticipantPainting.objects.create(
                    submission=submission,
                    name=name,
                    id_card=id_card,
                    gender=gender_val,
                    student_id=student_id,
                    contact=contact,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入绘画作者",
            model_name="ParticipantPainting",
            object_id=submission.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionPainting.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


# ========================
# 工作坊（教师/学生）
# ========================


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_workshop_teachers_template(request):
    """下载工作坊指导老师模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "工作坊指导老师模板"
        headers = [
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "school",
            "contact",
            "batch",
        ]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="张老师")
        sh.cell(row=2, column=2, value="110101199001010055")
        sh.cell(row=2, column=3, value="汉")
        sh.cell(row=2, column=4, value="33")
        sh.cell(row=2, column=5, value="male")
        sh.cell(row=2, column=6, value="第一中学")
        sh.cell(row=2, column=7, value="13800138004")
        sh.cell(row=2, column=8, value="batch1")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="workshop_teachers_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_workshop_teachers(request, submission_id):
    """批量导入工作坊指导老师（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionWorkshop.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=3).value or "").strip()
                age = sh.cell(row=row, column=4).value
                gender = norm(sh.cell(row=row, column=5).value)
                school = str(sh.cell(row=row, column=6).value or "").strip()
                contact = str(sh.cell(row=row, column=7).value or "").strip()
                batch = str(sh.cell(row=row, column=8).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantTeacher.objects.create(
                    submission=s,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    school=school,
                    contact=contact,
                    batch=batch if batch in ["batch1", "batch2"] else "",
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入工作坊指导老师",
            model_name="ParticipantTeacher",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionWorkshop.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_workshop_students_template(request):
    """下载工作坊参展学生模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "工作坊参展学生模板"
        headers = [
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "school",
            "grade",
            "student_id",
            "contact",
            "batch",
        ]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="王学生")
        sh.cell(row=2, column=2, value="110101201201010066")
        sh.cell(row=2, column=3, value="汉")
        sh.cell(row=2, column=4, value="14")
        sh.cell(row=2, column=5, value="male")
        sh.cell(row=2, column=6, value="第一中学")
        sh.cell(row=2, column=7, value="八年级")
        sh.cell(row=2, column=8, value="XG20209999")
        sh.cell(row=2, column=9, value="13800138005")
        sh.cell(row=2, column=10, value="batch2")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="workshop_students_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_workshop_students(request, submission_id):
    """批量导入工作坊参展学生（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionWorkshop.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=3).value or "").strip()
                age = sh.cell(row=row, column=4).value
                gender = norm(sh.cell(row=row, column=5).value)
                school = str(sh.cell(row=row, column=6).value or "").strip()
                grade = str(sh.cell(row=row, column=7).value or "").strip()
                student_id = str(sh.cell(row=row, column=8).value or "").strip()
                contact = str(sh.cell(row=row, column=9).value or "").strip()
                batch = str(sh.cell(row=row, column=10).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantStudent.objects.create(
                    submission=s,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    school=school,
                    grade=grade,
                    student_id=student_id,
                    contact=contact,
                    batch=batch if batch in ["batch1", "batch2"] else "",
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入工作坊参展学生",
            model_name="ParticipantStudent",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionWorkshop.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


# ========================
# 器乐（教师/学生）
# ========================


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_instrumental_teachers_template(request):
    """下载器乐指导老师模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "器乐指导老师模板"
        headers = ["name", "id_card", "ethnicity", "age", "gender", "school", "contact"]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="刘老师")
        sh.cell(row=2, column=2, value="110101199001010077")
        sh.cell(row=2, column=3, value="汉")
        sh.cell(row=2, column=4, value="36")
        sh.cell(row=2, column=5, value="female")
        sh.cell(row=2, column=6, value="艺术学校A")
        sh.cell(row=2, column=7, value="13800138006")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="instrumental_teachers_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_instrumental_teachers(request, submission_id):
    """批量导入器乐指导老师（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionInstrumental.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=3).value or "").strip()
                age = sh.cell(row=row, column=4).value
                gender = norm(sh.cell(row=row, column=5).value)
                school = str(sh.cell(row=row, column=6).value or "").strip()
                contact = str(sh.cell(row=row, column=7).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantTeacherInstrumental.objects.create(
                    submission=s,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    school=school,
                    contact=contact,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入器乐指导老师",
            model_name="ParticipantTeacherInstrumental",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionInstrumental.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_instrumental_students_template(request):
    """下载器乐参展学生模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "器乐参展学生模板"
        headers = [
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "grade",
            "student_id",
            "contact",
            "school",
        ]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="陈学生")
        sh.cell(row=2, column=2, value="110101201401010088")
        sh.cell(row=2, column=3, value="汉")
        sh.cell(row=2, column=4, value="16")
        sh.cell(row=2, column=5, value="male")
        sh.cell(row=2, column=6, value="十年级")
        sh.cell(row=2, column=7, value="XG20201235")
        sh.cell(row=2, column=8, value="13800138007")
        sh.cell(row=2, column=9, value="艺术学校B")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="instrumental_students_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_instrumental_students(request, submission_id):
    """批量导入器乐参展学生（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionInstrumental.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=3).value or "").strip()
                age = sh.cell(row=row, column=4).value
                gender = norm(sh.cell(row=row, column=5).value)
                grade = str(sh.cell(row=row, column=6).value or "").strip()
                student_id = str(sh.cell(row=row, column=7).value or "").strip()
                contact = str(sh.cell(row=row, column=8).value or "").strip()
                school = str(sh.cell(row=row, column=9).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantStudentInstrumental.objects.create(
                    submission=s,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    grade=grade,
                    student_id=student_id,
                    contact=contact,
                    school=school,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入器乐参展学生",
            model_name="ParticipantStudentInstrumental",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionInstrumental.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


# ========================
# 舞蹈（教师/学生）
# ========================


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_dance_teachers_template(request):
    """下载舞蹈指导老师模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "舞蹈指导老师模板"
        headers = ["name", "id_card", "ethnicity", "age", "gender", "school", "contact"]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="周老师")
        sh.cell(row=2, column=2, value="110101199001010099")
        sh.cell(row=2, column=3, value="汉")
        sh.cell(row=2, column=4, value="34")
        sh.cell(row=2, column=5, value="male")
        sh.cell(row=2, column=6, value="艺术学校C")
        sh.cell(row=2, column=7, value="13800138008")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="dance_teachers_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_dance_teachers(request, submission_id):
    """批量导入舞蹈指导老师（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionDance.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=3).value or "").strip()
                age = sh.cell(row=row, column=4).value
                gender = norm(sh.cell(row=row, column=5).value)
                school = str(sh.cell(row=row, column=6).value or "").strip()
                contact = str(sh.cell(row=row, column=7).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantTeacherDance.objects.create(
                    submission=s,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    school=school,
                    contact=contact,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入舞蹈指导老师",
            model_name="ParticipantTeacherDance",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionDance.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_dance_students_template(request):
    """下载舞蹈参展学生模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "舞蹈参展学生模板"
        headers = [
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "grade",
            "student_id",
            "contact",
            "school",
        ]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="吴学生")
        sh.cell(row=2, column=2, value="110101201401010120")
        sh.cell(row=2, column=3, value="汉")
        sh.cell(row=2, column=4, value="16")
        sh.cell(row=2, column=5, value="female")
        sh.cell(row=2, column=6, value="十年级")
        sh.cell(row=2, column=7, value="XG20201236")
        sh.cell(row=2, column=8, value="13800138009")
        sh.cell(row=2, column=9, value="艺术学校C")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="dance_students_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_dance_students(request, submission_id):
    """批量导入舞蹈参展学生（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionDance.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=3).value or "").strip()
                age = sh.cell(row=row, column=4).value
                gender = norm(sh.cell(row=row, column=5).value)
                grade = str(sh.cell(row=row, column=6).value or "").strip()
                student_id = str(sh.cell(row=row, column=7).value or "").strip()
                contact = str(sh.cell(row=row, column=8).value or "").strip()
                school = str(sh.cell(row=row, column=9).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantStudentDance.objects.create(
                    submission=s,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    grade=grade,
                    student_id=student_id,
                    contact=contact,
                    school=school,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入舞蹈参展学生",
            model_name="ParticipantStudentDance",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionDance.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


# ========================
# 戏曲（教师/学生）
# ========================


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_drama_teachers_template(request):
    """下载戏曲指导老师模板（含角色）"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "戏曲指导老师模板"
        headers = [
            "role",
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "school",
            "contact",
        ]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="teacher")
        sh.cell(row=2, column=2, value="高老师")
        sh.cell(row=2, column=3, value="110101199001010121")
        sh.cell(row=2, column=4, value="汉")
        sh.cell(row=2, column=5, value="40")
        sh.cell(row=2, column=6, value="male")
        sh.cell(row=2, column=7, value="戏曲学院")
        sh.cell(row=2, column=8, value="13800138010")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="drama_teachers_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_drama_teachers(request, submission_id):
    """批量导入戏曲指导老师（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionDrama.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                role = (
                    str(sh.cell(row=row, column=1).value or "").strip().lower()
                    or "teacher"
                )
                name = str(sh.cell(row=row, column=2).value or "").strip()
                id_card = str(sh.cell(row=row, column=3).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=4).value or "").strip()
                age = sh.cell(row=row, column=5).value
                gender = norm(sh.cell(row=row, column=6).value)
                school = str(sh.cell(row=row, column=7).value or "").strip()
                contact = str(sh.cell(row=row, column=8).value or "").strip()
                if role not in ["teacher", "accompanist"]:
                    raise ValueError("角色仅支持 teacher 或 accompanist")
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantTeacherDrama.objects.create(
                    submission=s,
                    role=role,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    school=school,
                    contact=contact,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入戏曲指导老师",
            model_name="ParticipantTeacherDrama",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionDrama.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_drama_students_template(request):
    """下载戏曲参展学生模板（含角色）"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "戏曲参展学生模板"
        headers = [
            "role",
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "grade",
            "student_id",
            "contact",
            "school",
        ]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="student")
        sh.cell(row=2, column=2, value="任学生")
        sh.cell(row=2, column=3, value="110101201201010132")
        sh.cell(row=2, column=4, value="汉")
        sh.cell(row=2, column=5, value="15")
        sh.cell(row=2, column=6, value="female")
        sh.cell(row=2, column=7, value="九年级")
        sh.cell(row=2, column=8, value="XG20201237")
        sh.cell(row=2, column=9, value="13800138011")
        sh.cell(row=2, column=10, value="戏曲学院")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="drama_students_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_drama_students(request, submission_id):
    """批量导入戏曲参展学生（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionDrama.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                role = (
                    str(sh.cell(row=row, column=1).value or "").strip().lower()
                    or "student"
                )
                name = str(sh.cell(row=row, column=2).value or "").strip()
                id_card = str(sh.cell(row=row, column=3).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=4).value or "").strip()
                age = sh.cell(row=row, column=5).value
                gender = norm(sh.cell(row=row, column=6).value)
                grade = str(sh.cell(row=row, column=7).value or "").strip()
                student_id = str(sh.cell(row=row, column=8).value or "").strip()
                contact = str(sh.cell(row=row, column=9).value or "").strip()
                school = str(sh.cell(row=row, column=10).value or "").strip()
                if role not in ["student", "accompanist"]:
                    raise ValueError("角色仅支持 student 或 accompanist")
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantStudentDrama.objects.create(
                    submission=s,
                    role=role,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    grade=grade,
                    student_id=student_id,
                    contact=contact,
                    school=school,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入戏曲参展学生",
            model_name="ParticipantStudentDrama",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionDrama.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


# ========================
# 朗诵（教师/学生）
# ========================


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_recitation_teachers_template(request):
    """下载朗诵指导老师模板（含角色）"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "朗诵指导老师模板"
        headers = [
            "role",
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "school",
            "contact",
        ]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="teacher")
        sh.cell(row=2, column=2, value="贾老师")
        sh.cell(row=2, column=3, value="110101199001010143")
        sh.cell(row=2, column=4, value="汉")
        sh.cell(row=2, column=5, value="39")
        sh.cell(row=2, column=6, value="female")
        sh.cell(row=2, column=7, value="朗诵学院")
        sh.cell(row=2, column=8, value="13800138012")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="recitation_teachers_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_recitation_teachers(request, submission_id):
    """批量导入朗诵指导老师（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionRecitation.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                role = (
                    str(sh.cell(row=row, column=1).value or "").strip().lower()
                    or "teacher"
                )
                name = str(sh.cell(row=row, column=2).value or "").strip()
                id_card = str(sh.cell(row=row, column=3).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=4).value or "").strip()
                age = sh.cell(row=row, column=5).value
                gender = norm(sh.cell(row=row, column=6).value)
                school = str(sh.cell(row=row, column=7).value or "").strip()
                contact = str(sh.cell(row=row, column=8).value or "").strip()
                if role not in ["teacher", "accompanist"]:
                    raise ValueError("角色仅支持 teacher 或 accompanist")
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantTeacherRecitation.objects.create(
                    submission=s,
                    role=role,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    school=school,
                    contact=contact,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入朗诵指导老师",
            model_name="ParticipantTeacherRecitation",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionRecitation.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_recitation_students_template(request):
    """下载朗诵参展学生模板（含角色）"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "朗诵参展学生模板"
        headers = [
            "role",
            "name",
            "id_card",
            "ethnicity",
            "age",
            "gender",
            "grade",
            "student_id",
            "contact",
            "school",
        ]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="student")
        sh.cell(row=2, column=2, value="柳学生")
        sh.cell(row=2, column=3, value="110101201201010154")
        sh.cell(row=2, column=4, value="汉")
        sh.cell(row=2, column=5, value="15")
        sh.cell(row=2, column=6, value="male")
        sh.cell(row=2, column=7, value="九年级")
        sh.cell(row=2, column=8, value="XG20201238")
        sh.cell(row=2, column=9, value="13800138013")
        sh.cell(row=2, column=10, value="朗诵学院")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="recitation_students_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_recitation_students(request, submission_id):
    """批量导入朗诵参展学生（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionRecitation.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []

        def norm(val):
            if val is None:
                return ""
            s = str(val).strip().lower()
            if s in ["男", "male", "m"]:
                return "male"
            if s in ["女", "female", "f"]:
                return "female"
            return ""

        for row in range(2, sh.max_row + 1):
            try:
                role = (
                    str(sh.cell(row=row, column=1).value or "").strip().lower()
                    or "student"
                )
                name = str(sh.cell(row=row, column=2).value or "").strip()
                id_card = str(sh.cell(row=row, column=3).value or "").strip()
                ethnicity = str(sh.cell(row=row, column=4).value or "").strip()
                age = sh.cell(row=row, column=5).value
                gender = norm(sh.cell(row=row, column=6).value)
                grade = str(sh.cell(row=row, column=7).value or "").strip()
                student_id = str(sh.cell(row=row, column=8).value or "").strip()
                contact = str(sh.cell(row=row, column=9).value or "").strip()
                school = str(sh.cell(row=row, column=10).value or "").strip()
                if role not in ["student", "accompanist"]:
                    raise ValueError("角色仅支持 student 或 accompanist")
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                ParticipantStudentRecitation.objects.create(
                    submission=s,
                    role=role,
                    name=name,
                    id_card=id_card,
                    ethnicity=ethnicity,
                    age=int(age) if isinstance(age, (int, float)) else None,
                    gender=gender,
                    grade=grade,
                    student_id=student_id,
                    contact=contact,
                    school=school,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入朗诵参展学生",
            model_name="ParticipantStudentRecitation",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionRecitation.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


# ========================
# 影视（作者）
# ========================


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_film_authors_template(request):
    """下载影视作者导入模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "影视作者模板"
        headers = ["name", "id_card", "gender", "student_id", "contact"]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="顾作者")
        sh.cell(row=2, column=2, value="110101201301010165")
        sh.cell(row=2, column=3, value="male")
        sh.cell(row=2, column=4, value="XG20201239")
        sh.cell(row=2, column=5, value="13800138014")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="film_authors_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_film_authors(request, submission_id):
    """批量导入影视作者（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionFilm.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []
        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                gender = str(sh.cell(row=row, column=3).value or "").strip().lower()
                student_id = str(sh.cell(row=row, column=4).value or "").strip()
                contact = str(sh.cell(row=row, column=5).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                gender_val = (
                    "male"
                    if gender in ["male", "男"]
                    else ("female" if gender in ["female", "女"] else "")
                )
                ParticipantAuthorFilm.objects.create(
                    submission=s,
                    name=name,
                    id_card=id_card,
                    gender=gender_val,
                    student_id=student_id,
                    contact=contact,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入影视作者",
            model_name="ParticipantAuthorFilm",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionFilm.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )


# ========================
# 手工艺（作者）
# ========================


@api_view(["GET"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def generate_craft_authors_template(request):
    """下载手工艺作者导入模板"""
    try:
        import openpyxl
        from django.http import HttpResponse

        wb = openpyxl.Workbook()
        sh = wb.active
        sh.title = "手工艺作者模板"
        headers = ["name", "id_card", "gender", "student_id", "contact"]
        for i, h in enumerate(headers, 1):
            sh.cell(row=1, column=i, value=h)
        sh.cell(row=2, column=1, value="钱作者")
        sh.cell(row=2, column=2, value="110101201301010176")
        sh.cell(row=2, column=3, value="female")
        sh.cell(row=2, column=4, value="XG20201240")
        sh.cell(row=2, column=5, value="13800138015")
        resp = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        resp[
            "Content-Disposition"
        ] = 'attachment; filename="craft_authors_template.xlsx"'
        wb.save(resp)
        return resp
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"生成模板失败: {str(e)}"}, status=500
        )


@api_view(["POST"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def import_craft_authors(request, submission_id):
    """批量导入手工艺作者（Excel）"""
    try:
        from io import BytesIO

        import openpyxl

        s = SubmissionCraft.objects.get(id=submission_id, user=request.user)
        if s.status in ["approved", "rejected"]:
            return JsonResponse(
                {"status": "error", "message": "已审核或已驳回的报名不可导入人员"}, status=400
            )
        if "file" not in request.FILES:
            return JsonResponse({"status": "error", "message": "未上传文件"}, status=400)
        wb = openpyxl.load_workbook(BytesIO(request.FILES["file"].read()))
        sh = wb.active
        success, errors = 0, []
        for row in range(2, sh.max_row + 1):
            try:
                name = str(sh.cell(row=row, column=1).value or "").strip()
                id_card = str(sh.cell(row=row, column=2).value or "").strip()
                gender = str(sh.cell(row=row, column=3).value or "").strip().lower()
                student_id = str(sh.cell(row=row, column=4).value or "").strip()
                contact = str(sh.cell(row=row, column=5).value or "").strip()
                if not name or not id_card or not contact:
                    raise ValueError("姓名、身份证号、联系方式为必填")
                gender_val = (
                    "male"
                    if gender in ["male", "男"]
                    else ("female" if gender in ["female", "女"] else "")
                )
                ParticipantAuthorCraft.objects.create(
                    submission=s,
                    name=name,
                    id_card=id_card,
                    gender=gender_val,
                    student_id=student_id,
                    contact=contact,
                )
                success += 1
            except Exception as ex:
                errors.append({"row": row, "error": str(ex)})
        create_audit_log(
            user=request.user,
            action="批量导入手工艺作者",
            model_name="ParticipantAuthorCraft",
            object_id=s.id,
            details=f"成功{success}条，失败{len(errors)}条",
        )
        return JsonResponse(
            {
                "status": "success",
                "data": {
                    "success_count": success,
                    "error_count": len(errors),
                    "errors": errors,
                },
                "message": "人员导入完成",
            }
        )
    except SubmissionCraft.DoesNotExist:
        return JsonResponse({"status": "error", "message": "报名不存在或无权访问"}, status=404)
    except Exception as e:
        return JsonResponse(
            {"status": "error", "message": f"导入失败: {str(e)}"}, status=500
        )
