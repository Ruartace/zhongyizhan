import requests
import json

# 测试更新组别的接口
def test_update_group():
    print("测试更新组别的接口...")
    
    # 首先登录获取token
    login_url = "http://127.0.0.1:8000/users/login/"
    login_data = {
        "account": "admin2",
        "password": "password"  # 假设密码是password
    }
    
    print(f"登录请求: POST {login_url}")
    login_response = requests.post(login_url, json=login_data)
    print(f"登录状态码: {login_response.status_code}")
    
    if login_response.status_code != 200:
        print(f"登录失败: {login_response.text}")
        return
    
    login_result = login_response.json()
    token = login_result.get("data", {}).get("token")
    if not token:
        print("获取token失败")
        return
    
    print(f"获取到的token: {token}")
    
    # 测试更新组别的接口 - 使用正确的URL格式（带破折号）
    update_url = "http://127.0.0.1:8000/competition-configs/admin/group-categories/update/"
    headers = {
        "Authorization": f"Token {token}",
        "Content-Type": "application/json"
    }
    
    # 更新数据
    update_data = {
        "id": 1,
        "name": "甲组（已更新）"
    }
    
    print(f"更新组别请求: PUT {update_url}")
    print(f"请求数据: {json.dumps(update_data, ensure_ascii=False)}")
    
    response = requests.put(update_url, headers=headers, json=update_data)
    print(f"更新状态码: {response.status_code}")
    print(f"响应内容: {response.text}")
    
    if response.status_code == 200:
        print("更新组别成功!")
    else:
        print(f"更新组别失败，状态码: {response.status_code}")

if __name__ == "__main__":
    test_update_group()