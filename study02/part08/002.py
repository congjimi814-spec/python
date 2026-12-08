# streamlit 入门
import streamlit as st

# 标题
st.title("Streamlit 入门示例")
st.header("Streamlit 一级标题")
st.subheader("Streamlit 二级标题")

# 文字
st.write("随便一段文字")
st.write("随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字随便一段文字")

# 图片
st.image("./resources/001.jpg",width = 400, caption = "图片示例1")
st.image("resources/002.png",width = 400, caption = "图片示例2")

# 音频
st.audio("resources/Call You Tonight.mp3")
st.audio("resources/Fallin' Out.mp3")


# logo
st.logo("resources/001.jpg")

# 视频
# st.video()

# 输入框
test = st.text_input("请输入文字：")
# 密码输入框
password = st.text_input("请输入密码：", type="password")

# 单选按钮
gender = st.radio("请输入您的性别", ["男", "女"])
st.write(f"您选择的性别是：{gender}")