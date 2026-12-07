# AI大模型 LLM 使用API调用deepseek
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),         #环境变量(手动设置) DEEPSEEK_API_KEY
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},       #content:内容可以自己填写(AI性格设定)
        {"role": "user", "content": "为什么我使用api调用模型需要花费token,与单纯的网页免费版本有什么不同"},                       #content:内容可以自己填写(用户输入)
    ],
    stream=False,                                                           #流式输出
    reasoning_effort="low",                                                 # reasoning_effort:推理努力程度(可选值: low, medium, high)
    extra_body={"thinking": {"type": "enabled"}},                           
)

print(response.choices[0].message.content)