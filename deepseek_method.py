import streamlit as st
from openai import OpenAI
import os
import json


def save_data():
    if st.session_state.current_session:
        # 构建新的会话对象
        session_data = {
            "nick_name": st.session_state.nick_name,
            "character": st.session_state.character,
            "disabled0": st.session_state.disabled0,
            "disabled1": st.session_state.disabled1,
            "disabled2": st.session_state.disabled2,
            "disabled3": st.session_state.disabled3,
            "set_up_first": st.session_state.set_up_first,
            "disabled4": st.session_state.disabled4,
            "message": st.session_state.message,
            "new_session": st.session_state.new_session,
            "current_session": st.session_state.current_session,  #当前会话的名字
            "api_key": st.session_state.api_key,
            "address": "https://api.deepseek.com",
            "supply": st.session_state.supply, #select_box选择哪个
            "llm_model": "deepseek-v4-pro",
            "but_name": st.session_state.but_name,
            "but_bool": st.session_state.but_bool,
        }    # 如果session目录不存在，就新建文件夹
    if not os.path.exists("sessions"):
        os.mkdir("sessions")
    # 保存会话数据 - 使用当前会话ID作为文件名和内容
    with open(f"sessions/{st.session_state.current_session}.json", "w", encoding="utf-8") as information:
        json.dump(session_data, information, ensure_ascii=False, indent=4)


def deep_seek_no_client():
    if st.session_state.api_key is None:
        st.error("请先配置模型提供方及API信息")
        if st.button("返回"):
            st.rerun()
        st.stop()

def startset():
    client = OpenAI(
        api_key=st.session_state.api_key,
        base_url="https://api.deepseek.com"
    )
    return client

def run(client):
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[  # 这里是我要给大模型传递的信息，包括系统设置和我的问题
            {"role": "system", "content": "你是%s，请完全带入角色，你的人设是%s" % (st.session_state.nick_name, st.session_state.character)},
            # 字符串的格式问题
            # {"role": "user", "content": prompt},
            *st.session_state.message  # 不用再一个一个写了，把刚刚列表里的东西解包就能得到上面的还有接下来的内容（为了让大模型记忆）
        ],
        stream=True,  # 改成True就变成流式输出，后面的结果封装也要有变化
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )
    st.session_state.response = response





