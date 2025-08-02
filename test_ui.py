#!/usr/bin/env python3
"""
测试新的黑色主题 UI 样式
"""

import streamlit as st

st.set_page_config(page_title="UI 测试 - 黑色主题", layout="wide")

# 应用相同的 CSS 样式
st.markdown("""
    <style>
        /* 主背景设为黑色 */
        .stApp { 
            background-color: #000000; 
            color: #ffffff;
        }
        
        /* 标题颜色 */
        h1 { 
            color: #00FF99; 
            text-align: center; 
        }
        
        /* 侧边栏背景 */
        .css-1d391kg { 
            background-color: #1a1a1a; 
        }
        
        /* 对话框基础样式 */
        .stChatMessage { 
            border-radius: 15px; 
            padding: 15px; 
            margin: 10px 0; 
            border: 1px solid #333;
        }
        
        /* 用户对话框 - 蓝色主题 */
        .stChatMessage.user { 
            background-color: #1e3a8a; 
            color: #ffffff;
            border-left: 4px solid #3b82f6;
        }
        
        /* 机器人对话框 - 绿色主题 */
        .stChatMessage.assistant { 
            background-color: #064e3b; 
            color: #ffffff;
            border-left: 4px solid #10b981;
        }
        
        /* 按钮样式 */
        .stButton>button { 
            background-color: #00AAFF; 
            color: white; 
            border: none;
            border-radius: 8px;
        }
        
        /* 输入框样式 */
        .stTextInput>div>div>input {
            background-color: #2d2d2d;
            color: #ffffff;
            border: 1px solid #555;
        }
        
        /* 文件上传区域 */
        .stFileUploader>div {
            background-color: #2d2d2d;
            border: 1px solid #555;
        }
        
        /* 滑块样式 */
        .stSlider>div>div>div>div {
            background-color: #00AAFF;
        }
        
        /* 复选框样式 */
        .stCheckbox>label {
            color: #ffffff;
        }
    </style>
""", unsafe_allow_html=True)

# 测试界面
st.title("🤖 UI 测试 - 黑色主题")
st.caption("测试新的对话界面颜色方案")

# 模拟对话消息
with st.chat_message("user"):
    st.markdown("这是用户消息的样式测试。文字应该是白色，背景是蓝色主题。")

with st.chat_message("assistant"):
    st.markdown("这是机器人回复的样式测试。文字应该是白色，背景是绿色主题。")

with st.chat_message("user"):
    st.markdown("再次测试用户消息：现在的颜色对比度如何？文字是否清晰可读？")

with st.chat_message("assistant"):
    st.markdown("机器人回复测试：黑色背景配合这个绿色对话框，文字应该非常清晰易读。")

# 侧边栏测试
with st.sidebar:
    st.header("📁 侧边栏测试")
    st.write("侧边栏背景应该是深灰色")
    
    test_input = st.text_input("测试输入框", "输入框应该是深色背景")
    test_slider = st.slider("测试滑块", 0, 100, 50)
    test_checkbox = st.checkbox("测试复选框")
    
    if st.button("测试按钮"):
        st.success("按钮点击成功！")

st.markdown("---")
st.subheader("🎨 颜色方案说明")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **用户消息 (蓝色主题)**
    - 背景色: 深蓝色 (#1e3a8a)
    - 文字色: 白色 (#ffffff)
    - 左边框: 亮蓝色 (#3b82f6)
    """)

with col2:
    st.markdown("""
    **机器人消息 (绿色主题)**
    - 背景色: 深绿色 (#064e3b)
    - 文字色: 白色 (#ffffff)  
    - 左边框: 亮绿色 (#10b981)
    """)

st.markdown("""
**整体设计特点:**
- 🖤 黑色主背景，护眼且专业
- 🔵 用户消息使用蓝色系，易于区分
- 🟢 机器人消息使用绿色系，符合AI主题
- ⚪ 白色文字确保最佳可读性
- 🎯 高对比度设计，文字清晰锐利
""")
