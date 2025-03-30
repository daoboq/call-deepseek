import requests
import json
from wxauto import WeChat

# 请替换为你的 DeepSeek API Key
API_KEY = ""

# 设置 DeepSeek API 请求 URL
url = "https://api.deepseek.com/chat/completions"

# 请求头部
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# 设置微信好友列表
list_name = ['倩']  # 发送消息的好友名称

def get_deepseek_response(msg):
    """ 使用 DeepSeek API 获取回复 """
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": msg},  # 传入用户的消息
        ],
        "stream": False
    }

    # 发起 POST 请求
    response = requests.post(url, headers=headers, data=json.dumps(payload))

    # 检查响应并返回内容
    if response.status_code == 200:
        result = response.json()
        return result['choices'][0]['message']['content']
    else:
        return f"Error: {response.status_code}, {response.text}"

def main(wx1, msg):
    """ 获取 DeepSeek 回复并发送到微信 """
    response_msg = get_deepseek_response(msg)

    # 发送 DeepSeek 回复到微信
    wx1.SendMsg(msg=response_msg, who=list_name[0])

if __name__ == '__main__':
    wx = WeChat()

    while True:
        msgs = wx.GetAllMessage()
        if msgs:
            if msgs[-1].type == "friend":  # 确保是好友消息
                main(wx, msgs[-1].content)
