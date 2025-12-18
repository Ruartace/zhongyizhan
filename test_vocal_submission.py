import requests
import json

# 登录获取token
def login():
    url = 'http://127.0.0.1:8000/users/login/'
    data = {
        'account': 'admin2',
        'password': 'admin2'
    }
    response = requests.post(url, json=data)
    print(f'登录请求状态码: {response.status_code}')
    print(f'登录请求响应: {response.text}')
    if response.status_code == 200:
        try:
            json_response = response.json()
            print(f'登录响应JSON: {json.dumps(json_response, ensure_ascii=False, indent=2)}')
            return json_response.get('data', {}).get('token')
        except json.JSONDecodeError:
            print('登录响应不是有效的JSON')
    return None

# 测试创建声乐报名
def test_create_vocal_submission():
    token = login()
    if not token:
        print('登录失败')
        return
    
    print(f'获取到token: {token}')
    
    url = 'http://127.0.0.1:8000/submissions/vocal/create/'
    headers = {
        'Authorization': f'Token {token}',
        'Content-Type': 'application/json'
    }
    
    # 使用示例数据
    data = {
        'title': '测试声乐作品',
        'performance_form_id': 1,
        'group_id': 1,
        'description': '这是一个测试作品',
        'duration_minutes': 3,
        'duration_seconds': 30,
        'contact_name': '测试联系人',
        'contact_phone': '13800138000',
        'contact_address': '测试地址',
        'performer_count': 4,
        'has_read_terms': True,
        'participants': [
            {
                'role': 'student',
                'name': '张三',
                'id_card': '110101199001011234',
                'ethnicity': '汉族',
                'age': 20,
                'gender': 'male',
                'grade': '一年级',
                'student_id': '2024001',
                'contact': '13800138000'
            }
        ]
    }
    
    try:
        print(f'发送请求数据: {json.dumps(data, ensure_ascii=False)}')
        response = requests.post(url, headers=headers, data=json.dumps(data, ensure_ascii=False))
        print(f'状态码: {response.status_code}')
        print(f'响应内容: {response.text}')
        
        # 尝试解析JSON响应
        try:
            response_json = response.json()
            print(f'解析后的响应: {json.dumps(response_json, ensure_ascii=False, indent=2)}')
        except json.JSONDecodeError:
            print('无法解析JSON响应')
            
    except Exception as e:
        print(f'请求发送失败: {str(e)}')

if __name__ == '__main__':
    print('开始测试创建声乐报名接口...')
    test_create_vocal_submission()