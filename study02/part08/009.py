# 运行: cd study02/part08    streamlit run 009.py 
# 优化: 1.会话顺序(倒序排序)
#       2.侧边栏中 会话管理与性格名称进行分隔处理

import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
import json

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

# 保存会话信息的函数
def save_session():
    if st.session_state.current_session:
        # 构建新的会话对象
        session_data = {
            "name": st.session_state.name,
            "character": st.session_state.character,
            "current_session": st.session_state.current_session,
            "messages": st.session_state.messages
        }
    
        # 将会话信息保存到文件中
        if not os.path.exists("sessions"):
            os.makedirs("sessions")

        # 保存会话信息到文件
        with open(f"sessions/{st.session_state.current_session}.json", "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=2)


#生成会话标识的函数
def generate_session_name():
    now = datetime.now().strftime("%Y-%m-%d --%H-%M-%S")
    return now

# 加载所有会话的函数
def load_sessions():
    session_list = []
    # 加载sessions目录下的文件
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename[0:-5:1])   #切片处理
    session_list.sort(reverse = True)        #倒序排序
    return session_list

# 加载指定会话信息
def load_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            # 读取会话信息
            with open(f"sessions/{session_name}.json","r",encoding = "utf-8") as f:
                session_data = json.load(f)
                st.session_state.messages = session_data["messages"]
                st.session_state.name = session_data["name"]
                st.session_state.character = session_data["character"]
                st.session_state.current_session = session_name
    except Exception as e:
        st.error(f"加载会话失败: {e}")

def delet_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            os.remove(f"sessions/{session_name}.json")
            # 删除当前会话 重置页面
            if session_name == st.session_state.current_session:
                st.session_state.messages = []
                st.session_state.current_session = generate_session_name()
    except Exception as e:
        st.error(f"删除会话失败: {e}")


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

#  会话信息 (以当前系统时间为名称)
if "current_session" not in st.session_state:
    st.session_state.current_session = generate_session_name()

# 侧边栏
with st.sidebar:
    # 会话信息
    st.subheader("AI控制面板")
    # 新建会话按钮
    if st.button("新建会话",width = "stretch",icon = "✍️"):
        # 保存当前会话信息
        save_session()

        # 创建新会话
        if st.session_state.messages:    #不保存空会话
            st.session_state.messages = []
            st.session_state.current_session = generate_session_name()
            save_session()  # 保存新会话信息

    # 会话历史
    st.text("会话历史")
    session_list = load_sessions()
    for session in session_list:
        col1,col2 = st.columns([4,1])
        with col1:
            # 加载会话信息
            # 三元运算符进行条件判断,选中的会话进行高亮显示: 值1 if 条件 else 值2 (true前false后)
            if st.button(session,width = "stretch",icon = "💬", key = f"load_{session}",type = "primary" if session == st.session_state.current_session else "secondary") :
                load_session(session)
                st.rerun()
        with col2:
            if st.button("",width = "stretch",icon = "❌️", key = f"delet_{session}"):
                delet_session(session)
                st.rerun()
        # st.button(session,width = "stretch",icon = "💬")
        # st.button("",width=)

    # 分割线
    st.divider()

    # AI信息
    st.subheader("AI信息")
    # AI名称
    name = st.text_input("姓名",placeholder="请输入姓名",value = st.session_state.name)
    if name:
        st.session_state.name = name
    # AI性格特征
    character = st.text_area("性格特征",placeholder="请输入性格特征",value = st.session_state.character)
    if character:
        st.session_state.character = character




# 展示会话消息
st.text(f"会话名称:{st.session_state.current_session}")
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

    # 包婚会话信息
    save_session()