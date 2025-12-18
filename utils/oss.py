# utils/oss.py
import os
import uuid
from datetime import datetime
from django.conf import settings
import oss2
from django.core.files.storage import Storage

# OSS配置
OSS_CONFIG = {
    'ACCESS_KEY_ID': os.environ.get('OSS_ACCESS_KEY_ID', 'your_access_key_id'),
    'ACCESS_KEY_SECRET': os.environ.get('OSS_ACCESS_KEY_SECRET', 'your_access_key_secret'),
    'ENDPOINT': os.environ.get('OSS_ENDPOINT', 'https://oss-cn-hangzhou.aliyuncs.com'),
    'BUCKET_NAME': os.environ.get('OSS_BUCKET_NAME', 'your_bucket_name'),
    'CDN_DOMAIN': os.environ.get('OSS_CDN_DOMAIN', '')
}

class OSSClient:
    """OSS客户端封装"""
    
    def __init__(self):
        self.auth = oss2.Auth(OSS_CONFIG['ACCESS_KEY_ID'], OSS_CONFIG['ACCESS_KEY_SECRET'])
        self.bucket = oss2.Bucket(self.auth, OSS_CONFIG['ENDPOINT'], OSS_CONFIG['BUCKET_NAME'])
        self.cdn_domain = OSS_CONFIG['CDN_DOMAIN']
    
    def upload_file(self, file_obj, folder='', filename=None):
        """
        上传文件到OSS
        
        Args:
            file_obj: 文件对象
            folder: 存储文件夹
            filename: 自定义文件名，默认使用uuid生成
            
        Returns:
            str: 文件的访问URL
        """
        try:
            # 生成文件名
            if not filename:
                # 获取文件扩展名
                ext = os.path.splitext(file_obj.name)[1] if hasattr(file_obj, 'name') else ''
                filename = f"{uuid.uuid4().hex}{ext}"
            
            # 生成存储路径
            timestamp = datetime.now().strftime('%Y%m%d')
            key = f"{folder}/{timestamp}/{filename}"
            
            # 上传文件
            file_obj.seek(0)  # 确保从文件开头读取
            result = self.bucket.put_object(key, file_obj)
            
            if result.status == 200:
                # 返回文件URL
                if self.cdn_domain:
                    return f"https://{self.cdn_domain}/{key}"
                else:
                    return f"https://{OSS_CONFIG['BUCKET_NAME']}.{OSS_CONFIG['ENDPOINT']}/{key}"
            else:
                raise Exception(f"OSS上传失败: {result.status}")
                
        except Exception as e:
            # 如果OSS上传失败，返回None，让系统使用默认存储
            print(f"OSS上传错误: {str(e)}")
            return None
    
    def delete_file(self, file_url):
        """
        删除OSS文件
        
        Args:
            file_url: 文件URL
        """
        try:
            # 从URL中提取文件键
            if self.cdn_domain and file_url.startswith(f"https://{self.cdn_domain}/"):
                key = file_url[len(f"https://{self.cdn_domain}/"):]
            elif file_url.startswith(f"https://{OSS_CONFIG['BUCKET_NAME']}.{OSS_CONFIG['ENDPOINT']}/"):
                key = file_url[len(f"https://{OSS_CONFIG['BUCKET_NAME']}.{OSS_CONFIG['ENDPOINT']}/"):]
            else:
                return False
            
            # 删除文件
            result = self.bucket.delete_object(key)
            return result.status == 204
        except Exception as e:
            print(f"OSS删除错误: {str(e)}")
            return False

# 创建全局OSS客户端实例
oss_client = OSSClient()

# 自定义存储后端（可选，如果需要Django的FileField直接使用OSS）
class OSSStorage(Storage):
    """Django存储后端，用于直接支持FileField上传到OSS"""
    
    def __init__(self):
        self.client = oss_client
    
    def _open(self, name, mode='rb'):
        # 不实现打开文件功能，因为我们不支持从OSS直接打开文件对象
        raise NotImplementedError("不支持直接打开OSS文件")
    
    def _save(self, name, content):
        # 上传文件到OSS
        folder = os.path.dirname(name)
        filename = os.path.basename(name)
        url = self.client.upload_file(content, folder=folder, filename=filename)
        # 返回相对路径，用于数据库存储
        return name
    
    def exists(self, name):
        # 简单检查文件是否存在
        return False  # 总是返回False，让Django认为文件不存在，从而总是上传新文件
    
    def url(self, name):
        # 返回文件的完整URL
        # 注意：这里需要根据实际情况构建URL
        # 由于我们在_save方法中没有存储URL，所以这里简化处理
        if self.client.cdn_domain:
            return f"https://{self.client.cdn_domain}/{name}"
        else:
            return f"https://{OSS_CONFIG['BUCKET_NAME']}.{OSS_CONFIG['ENDPOINT']}/{name}"

# 上传装饰器，用于简化视图中的文件上传
class OSSUploader:
    """OSS上传器，提供更便捷的文件上传接口"""
    
    @staticmethod
    def upload_image(file_obj, category='common'):
        """上传图片"""
        return oss_client.upload_file(file_obj, folder=f'images/{category}')
    
    @staticmethod
    def upload_video(file_obj, category='common'):
        """上传视频"""
        return oss_client.upload_file(file_obj, folder=f'videos/{category}')
    
    @staticmethod
    def upload_document(file_obj, category='common'):
        """上传文档"""
        return oss_client.upload_file(file_obj, folder=f'documents/{category}')
    
    @staticmethod
    def upload_vocal_file(file_obj, file_type='video'):
        """上传声乐相关文件"""
        if file_type == 'video':
            return oss_client.upload_file(file_obj, folder='vocal/videos')
        elif file_type == 'score':
            return oss_client.upload_file(file_obj, folder='vocal/scores')
        else:
            return oss_client.upload_file(file_obj, folder='vocal/other')

# 导出上传器实例
uploader = OSSUploader()