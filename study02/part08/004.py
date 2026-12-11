# 运行: cd study02/part08    streamlit run 004.py 
# 添加侧边栏,进行管理
# 修改性格名称部分仅能在初始情况下,或清空对话记录后才可生效
import streamlit as st
import os
from openai import OpenAI

print("------>重新执行此文件...")

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),         #环境变量(手动设置) DEEPSEEK_API_KEY
    base_url="https://api.deepseek.com",
)

st.set_page_config(
    page_title="AI会话",
    page_icon="🎉",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)

# 系统提示词
system_prompt = """
                你叫 %s 你需要在满足以下条件的情况下进行回复:
                1.每次只回复一条消息
                2.禁止任何场景或状态描述性文字
                3.匹配用户语言
                4.回复简单,想微信聊天一样
                5.回复内容需要符合性格特征
                    
                本次性格特征:
                    %s
                你必须严格遵守上述规则回复用户
                """


# 大标题
st.title("AI会话")

#logo
st.logo("resources/001.jpg") 

# 初始化聊天消息
if "messages" not in st.session_state:
    st.session_state.messages = []

# 昵称
if "name" not in st.session_state:
    st.session_state.name = "枫"
# 性格
if "character" not in st.session_state:
    st.session_state.character = "活泼开朗"

# 侧边栏
with st.sidebar:
    st.subheader("AI信息")
    name = st.text_input("姓名",placeholder="请输入姓名",value = st.session_state.name)
    if name:
        st.session_state.name = name
    character = st.text_area("性格特征",placeholder="请输入性格特征",value = st.session_state.character)
    if character:
        st.session_state.character = character





for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])
    # if message["role"] == "user":
    #     st.chat_message("user").write(message["content"])
    # else:
    #     st.chat_message("assistant").write(message["content"])

# 输入框
text = st.chat_input("请输入：")
if text:
    st.chat_message("user").write( text)
    print("------>用户输入:", text)
    # 保存用户输入的提示词
    st.session_state.messages.append({"role": "user", "content": text})

    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": system_prompt % (st.session_state.name, st.session_state.character)},       #content:内容可以自己填写(AI性格设定)
            *st.session_state.messages                  #content:内容可以自己填写(用户输入)
        ],
        stream=True,         #修改流式与非流式                                                  #流式输出
        reasoning_effort="low",                                                 # reasoning_effort:推理努力程度(可选值: low, medium, high)
        extra_body={"thinking": {"type": "enabled"}},                           
    )
    # 非流式输出:
    # print("------>AI回复:", response.choices[0].message.content)
    # st.chat_message("assistant").write(response.choices[0].message.content)

    # 流式输出:
    response_message = st.empty() #创建空组件,通过流式输出不断替换组件内容
    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_response += content
            response_message.chat_message("assistant").write(full_response)
    
    # 保存AI回复的提示词
    st.session_state.messages.append({"role": "assistant", "content": full_response})
