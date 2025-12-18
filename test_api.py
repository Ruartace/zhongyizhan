import requests
import json

# 测试get_group_categories接口
def test_get_group_categories():
    url = 'http://127.0.0.1:8000/competition-configs/group-categories/'
    print(f"测试接口: {url}")
    
    try:
        response = requests.get(url)
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            print("测试成功! 接口可以正常访问，无需token。")
        else:
            print("测试失败! 接口返回错误状态码。")
    except Exception as e:
        print(f"请求异常: {str(e)}")

# 测试登录接口
def test_login():
    url = 'http://127.0.0.1:8000/users/login/'
    print(f"\n测试登录接口: {url}")
    
    # 使用之前创建的admin2用户进行测试
    data = {
        'account': 'admin2',
        'password': 'admin123456'
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            print("登录成功!")
            return response.json().get('data', {}).get('token')
        else:
            print("登录失败!")
            return None
    except Exception as e:
        print(f"请求异常: {str(e)}")
        return None

if __name__ == "__main__":
    print("开始测试API...")
    test_get_group_categories()
    token = test_login()
    
    if token:
        print(f"\n获取到的token: {token}")
        print("\n使用token测试其他接口:")
        url = 'http://127.0.0.1:8000/competition-configs/group-categories/'
        headers = {'Authorization': f'Token {token}'}
        response = requests.get(url, headers=headers)
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
