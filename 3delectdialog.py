import streamlit as st
from openai import OpenAI
import os
import datetime
import json
import time
import deepseek_method as ds
import ollama_mothod as ola
# from streamlit import text_input
# from streamlit.runtime.state import session_state


# 注意print是输出到控制台的

# 选择模型


# 生成会话时间标识
def generate_session_id():
    i = len(load_session_list()) + 1
    return f"{i}.{datetime.datetime.now().strftime("%Y-%m-%d_%H_%M_%S")}"  # .datetime.now()是datetime模块里的功能的名字,.strftime("%Y-%m-%d %H:%M:%S")是格式化这个 时间


# 加载所有的会话列表信息
def load_session_list():
    session_list = []
    # 加载session目录下的文件
    if os.path.exists("sessions"):
        file_list = os.listdir("sessions")  # 读取文件夹下的所有文件和子文件名称，返回一个字符串列表
        for file in file_list:
            if file.endswith(".json"):
                file_name = file.replace(".json", "")
                session_list.append(file_name)
                lst = session_list.sort(reverse=True)
    return session_list


# 加载指定会话信息
def load_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            with open(f"sessions/{session_name}.json", "r", encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.message = session_data["message"]
                st.session_state.nick_name = session_data["nick_name"]
                st.session_state.character = session_data["character"]
                st.session_state.disabled0 = session_data["disabled0"]
                st.session_state.disabled1 = session_data["disabled1"]
                st.session_state.disabled2 = session_data["disabled2"]
                st.session_state.disabled3 = session_data["disabled3"]
                st.session_state.set_up_first = session_data["set_up_first"]
                st.session_state.disabled4 = session_data["disabled4"]
                st.session_state.new_session = session_data["new_session"]
                st.session_state.current_session = session_data["current_session"]
                st.session_state.api_key = session_data["api_key"]
                st.session_state.address = session_data["address"]
                st.session_state.supply = session_data["supply"]
                st.session_state.llm_model = session_data["llm_model"]
                st.session_state.but_name = session_data["but_name"]
                st.session_state.but_bool = session_data["but_bool"]

    except Exception:
        st.error("加载会话失败")


def session_rerun():
    st.session_state.__delattr__("disabled0")
    st.session_state.__delattr__("disabled1")
    st.session_state.__delattr__("disabled2")
    st.session_state.__delattr__("disabled3")
    st.session_state.__delattr__("set_up_first")
    st.session_state.__delattr__("disabled4")
    st.session_state.__delattr__("disabled5")
    st.session_state.__delattr__("nick_name")
    st.session_state.__delattr__("character")
    st.session_state.__delattr__("new_session")
    st.session_state.__delattr__("current_session")
    st.session_state.__delattr__("api_key")
    st.session_state.__delattr__("address")
    st.session_state.__delattr__("supply")
    st.session_state.__delattr__("llm_model")
    st.session_state.__delattr__("character_confirmed")
    st.session_state.__delattr__("api_confirmed")
    st.session_state.__delattr__("model1")
    st.session_state.__delattr__("but_name")
    st.session_state.__delattr__("but_name1")
    st.session_state.__delattr__("but_bool")
    st.session_state.__delattr__("but_bool1")
    st.session_state.message = []


def delete_session(session_name):
    try:
        if os.path.exists(f"sessions/{session_name}.json"):
            os.remove(f"sessions/{session_name}.json")
            # 如果删除当前会话，则需要更新消息列表
            if session_name == st.session_state.current_session:
                session_rerun()
    except Exception:
        st.error("删除会话失败")


@st.dialog("确认删除吗？", width="small")
def delete_confirm(session_name):  # 删除会话的确认
    left, right = st.columns(2, gap="small")
    with left:
        if st.button("确认"):
            delete_session(session_name)
            st.rerun()
    with right:
        if st.button("取消"):
            st.rerun()


# 按确定键以后锁定确定键，并且把新建会话和聊天输入框打开
# def click_confirm1(): #控制第一个确认键，第一个确认键按下后执行
#     st.session_state.nick_name = nick_name
#     st.session_state.character = character
#     st.session_state.character_confirmed = True #这个目前是暂时储存点没点人设确定按钮的
#     # st.session_state.disabled1 = False
#     st.session_state.disabled2 = True
#     # st.session_state.new_session = ""     #这句后面要改
#     click_confirm4()

@st.dialog("确认后不能修改，修改需新建喔~", width="small")
def click_confirm1():  # 确认人设时弹出提示问能不能确认
    left, right = st.columns(2, gap="small")
    with left:
        if st.button("确认"):
            st.session_state.nick_name = nick_name
            st.session_state.character = character
            st.session_state.character_confirmed = True  # 这个目前是暂时储存点没点人设确定按钮的
            st.session_state.disabled2 = True
            click_confirm4()
            st.rerun()
    with right:
        if st.button("取消"):
            st.rerun()



def click_confirm2():  # 点击selectbox的确认键后执行
    st.session_state.but_bool = not st.session_state.but_bool
    if st.session_state.supply == None:
        st.error("模型为空喔")
        if st.button("返回"):
            st.rerun()
        st.stop()
    if st.session_state.but_bool:
        st.session_state.but_name = "确认"
        st.session_state.disabled0 = True
        st.session_state.disabled4 = False
        st.session_state.disabled3 = True
        st.session_state.api_confirmed = False
    else:
        st.session_state.but_name = "修改"
        st.session_state.disabled4 = True
        st.session_state.disabled3 = False
        st.session_state.api_confirmed = True  # 点击确认后就变true，用来避免刷新以后，再进入selcetbox把disabled5刷成false
        click_confirm4()

def click_confirm3(): #点击”删除聊天记录“后执行的步骤，会把整个页面渲染一遍，出现插号
    st.session_state.but_bool1 = not st.session_state.but_bool1
    st.session_state.disabled0 = not st.session_state.disabled0
    st.session_state.disabled5 = not st.session_state.disabled5
    if st.session_state.but_bool1:
        st.session_state.but_name1 = "删除聊天记录"
    else:
        st.session_state.but_name1 = "记录删除完毕"

def click_confirm4():
    if st.session_state.api_confirmed and st.session_state.character_confirmed:  # 让客户可以选择先填人设还是模型，两个都填好，才会解锁”chat“，disabled1仅做为界面到底显示“请选择模型，请输入人设”的判断
        st.session_state.disabled0 = False
        st.session_state.disabled1 = False
    elif st.session_state.api_confirmed and not st.session_state.disabled1:  # 在点击修改后modify()让chat锁起来，之后再点确认，会让chat解锁,此时所有全局变量都对，可以进行保存，如果是新建会话，走不到这一步
        st.session_state.disabled0 = False
        if st.session_state.supply == "deep_seek": #根据所选模型提供方储存会话信息，并且储存此时输入的api或者模型信息，记录在json文件中（即使没有对话）
            ds.save_data()
        elif st.session_state.supply =="ollama":
            ola.save_data()
        else:
            pass



def modify():  # 点击修改按钮实现
    st.session_state.disabled0 = True
    st.session_state.disabled4 = False
    if st.session_state.supply == "deep_seek":
        st.session_state.__delattr__("llm_model") #清除掉ollama的信息避免待会选择ollama后会占用model输入的格子
    elif st.session_state.supply == "ollama":
        st.session_state.__delattr__("api_key") #清除掉apikey的信息避免待会选择deepseek后会占用api输入的格子
    st.rerun()



def judge():  # 用来根据所选择的模型，判断是否有api或者输入模型错误的
    if st.session_state.supply == "deep_seek":
        ds.deep_seek_no_client()
    elif st.session_state.supply == "ollama":
        ola.ollama_no_client()


@st.dialog("确认删除吗", width="small")
def delect_history_session(x):
    left, right = st.columns(2, gap="small")
    with left:
        if st.button("确认"):
            del st.session_state.message[x]
            save_data()
            st.rerun()
    with right:
        if st.button("取消"):
            st.rerun()

def save_data():
    if st.session_state.supply == "deep_seek":  # 根据所选模型提供方储存会话信息，并且储存此时输入的api或者模型信息，记录在json文件中（即使没有对话）
        ds.save_data()
    elif st.session_state.supply == "ollama":
        ola.save_data()
    else:
        pass


# 初始化昵称和性格等各种网页信息
# disabled0控制“chat输入”
# disabled1仅做为界面到底显示“请选择模型，请输入人设”的判断
# disabled2控制“昵称”和“人设”能不能输入
#disabled3控制"删除聊天记录"能否选择
# disabled4控制selcetbox可不可选
if 'message' not in st.session_state:  # 判断session_state中是否有message这个属性
    st.session_state.message = []  # 这个.message保存的是全部信息，包括用户发的和ai大模型返回的，即界面上的所有信息
if 'nick_name' not in st.session_state:
    st.session_state.nick_name = "ai助手"
if 'character' not in st.session_state:
    st.session_state.character = "高效多功能智能体"
if "disabled0" not in st.session_state:  # 控制chat输入框能不能输入
    st.session_state.disabled0 = True
if "disabled1" not in st.session_state:  # 控制新建会话按钮能否点击
    st.session_state.disabled1 = True
if "disabled2" not in st.session_state:  # 控制昵称和人设能否输入
    st.session_state.disabled2 = False
if "disabled3" not in st.session_state:  # 控制"删除聊天记录"能否选择
        st.session_state.disabled3 = True
if "set_up_first" not in st.session_state:  # chat输入框的placeholder
    st.session_state.set_up_first = ""
if "disabled4" not in st.session_state:  # 控制selectbox和他的输入框能否输入
    st.session_state.disabled4 = False
if "disabled5" not in st.session_state:  # 控制"修改确认键"能否点击，不用储存但是要删除，跟bool联动
    st.session_state.disabled5 = False
# 会话标识,设置会话名字（用时间命名）
if 'current_session' not in st.session_state:  # 除了重新建立会话，其他操作下都不会有这个变量，所以其实每次都是新建
    st.session_state.current_session = generate_session_id()  # 这个是设定每个保存文件的名字的
if 'new_session' not in st.session_state:
    st.session_state.new_session = "已是最新对话"
if "api_key" not in st.session_state:  # 真正记录输入deepseek—api的变量
    st.session_state.api_key = None
if "address" not in st.session_state:  # 需要保存的url变量
    st.session_state.address = None
if "supply" not in st.session_state:  # 用来记录select_box选项的变量
    st.session_state.supply = None
if "llm_model" not in st.session_state:  # 真正记录输入ollama模型的变量
    st.session_state.llm_model = None
if "model1" not in st.session_state:  # model1是仅作为一个一开始是none的临时变量，为了暂时储存输入的ollama模型的
    st.session_state.model1 = None  # 此按键不需要储存，但是需要新会话时清除
if "character_confirmed" not in st.session_state:  # 输入人设然后点确认按钮后记录的变量
    st.session_state.character_confirmed = False  # 此按键不需要储存，但是需要新会话时清除
if "api_confirmed" not in st.session_state:  # 输入api然后点确认按钮后记录的变量，用来调整api输入后确认按钮的禁用状态，避免rerun一遍后，disabled5又跑回false
    st.session_state.api_confirmed = False  # 此按键不需要储存，但是需要新会话时清除
if "response" not in st.session_state:  #把deepseek模组和ollama模组里的response变量放在一起
    st.session_state.response = None


if 'but_name' not in st.session_state: #这两个是联动的，selcetbox的联动”修改“”确认
    st.session_state.but_name = "确认"
if 'but_bool' not in st.session_state:
    st.session_state.but_bool = True

if 'but_bool1' not in st.session_state: #bool1是点了以后显示每一条聊天信息的删除号的，不用储存但要删
    st.session_state.but_bool1 = True
if 'but_name1' not in st.session_state: #删除聊天记录的按钮，不储存但要删
    st.session_state.but_name1 = "删除聊天记录"



# 网页显示
st.set_page_config(
    page_title="AI智能聊天",  # 网页上显示的标题
    page_icon="🧊",  # 网页上显示的
    layout="wide",  # 网页占满整个页面
    initial_sidebar_state="expanded",  # 控制侧边栏的状态
    menu_items={}
)

# 大标题
col1,col2 = st.columns([8,1.1])
with col1:
    st.title("AI智能聊天")
    if st.session_state.but_bool1:
        if st.session_state.disabled1:
            if not st.session_state.disabled2:
                if not st.session_state.disabled4:
                    st.markdown("🌹请先设置参数")
                else:
                    st.markdown("🌹你希望我的人设是？~🌹")
            else:
                if not st.session_state.disabled4:
                    st.markdown("你要用哪个模型呢🌹")
        else:
            if not st.session_state.disabled4:
                st.markdown("🌹重置大脑中，请稍后")
            else:
                st.markdown("我准备好了🌹开始吧！")
    else:
        st.markdown("😵头好痛，我好像忘了好多东西😵")

with col2:
    st.space("large")
    st.button(label = st.session_state.but_name1, on_click=click_confirm3, disabled=st.session_state.disabled3,type="primary" if not st.session_state.but_bool1 else "secondary")





# 插入分割线
st.markdown("""
<hr style="
    margin-top: 0px;  /* 上间距，越小越往上，负数=-8px直接往上挤 */
    margin-bottom: 10px;
    border: none;
    height: 1px;
    background-color: #555;
">
""", unsafe_allow_html=True)

# logo
st.logo("🤖", size="large")

# 初始化聊天信息
# 初始化设置昵称性格后才能输入问题
if st.session_state.but_bool1:
    if st.session_state.disabled1:
        if not st.session_state.disabled2:
            if not st.session_state.disabled4:
                set_up_first = "先帮我选好模型和设定人设喔~"
            else:
                set_up_first = "大脑已链接，就等你给我设定人设了！"
        else:
            if not st.session_state.disabled4:
                set_up_first = "人设加载完毕，要用哪个模型呢？"
    else:
        if not st.session_state.disabled4:
            set_up_first = "我的大脑已被抽离"
        else:
            set_up_first = "好了，来跟我聊天吧！"
else:
    set_up_first = "请先退出记录删除"



# if st.session_state.api_key and st.session_state.address:  # 当有api值和网址时才进行client渲染
#     if st.session_state.supply == "deep_seek":   #deep_seek 和 ollama 的client渲染不同
#         ds.startset()
#     if st.session_state.supply == "ollama":
#         ola.stratset()

st.session_state.set_up_first = set_up_first

prompt = st.chat_input(placeholder=st.session_state.set_up_first, disabled=st.session_state.disabled0)

chat_container = st.container(border=False, height=600)
with chat_container:
    # 遍历展示聊天信息
    if st.session_state.but_bool1:
        for num, message in enumerate(st.session_state.message):  # 遍历session_state.message中的数据{"role": "system", "content": system_prompt}
            col1, col2 = st.columns([10, 1])
            with col1:
                if message["role"] == "user":
                    with st.chat_message("user"):
                        st.write(f"我：{message["content"]}")
                else:
                    with st.chat_message("ai"):
                        st.write(f"{st.session_state.nick_name}：{message["content"]}")
    else:
        for num, message in enumerate(st.session_state.message):  # 遍历session_state.message中的数据{"role": "system", "content": system_prompt}
            col1, col2 = st.columns([10, 1])
            with col1:
                if message["role"] == "user":
                    with st.chat_message("user"):
                        st.write(f"我：{message["content"]}")
                else:
                    with st.chat_message("ai"):
                        st.write(f"{st.session_state.nick_name}：{message["content"]}")
            with col2:
                if st.button("❌️", key=num):
                    delect_history_session(num)


        # 遍历展示跟下面chat.input展示好像有点重复，但是逻辑应该是：chat.input以后，自带刷新一遍网页，然后把遍历信息加载出来，再开始write user和assistant的文字内容

        # 简化版本：st.chat_message(message["role"]).write(message["content"])一句顶上面两句

    # 聊天输入框

    # prompt = st.chat_input(placeholder = set_up_first,disabled = st.session_state.disabled1) #这个要拿出来放chat_container前面
    if prompt:
        try:
            col1, col2 = st.columns([10, 1])
            with col1:
                with st.chat_message("user"):
                    st.write(f"我：{prompt}")

                # 保存用户输入的提示词
                    st.session_state.message.append({"role": "user", "content": prompt})
                # # 在终端输出一下看看对不对
                # print({"role": "system", "content": system_prompt},
                #       # {"role": "user", "content": prompt},
                #       *st.session_state.message  # 不用再一个一个写了，把刚刚列表里的东西解包就能得到上面的还有接下来的内容
                #       )

                judge()  # 进行一步选择了模型后，有没有输入对应信息的判断，避免报错

                if st.session_state.supply == "deep_seek":
                    cli = ds.startset()
                    ds.run(cli)
                if st.session_state.supply == "ollama":
                    cli = ola.stratset()
                    ola.run(cli)

                # 非流式输出
                # #输出大模型返回的结果，response是整个json返回体的数据，然后要返回choices的第一个，在apifox中可以看到
                # st.chat_message("assistant").write(response.choices[0].message.content)
                # print("<---- 回复结果：", response.choices[0].message.content)
                # 保存大模型返回的结果
                # st.session_state.message.append({"role": "assistant", "content": response.choices[0].message.content})

                # 流式输出方式
                start_time = time.time()
                # with col1:
                with st.spinner("正在生成..", show_time=True):
                    response_message = st.empty()  # 空容器占位,用于一个一个展示大模型返回的结果
                    full_response = ""
                    for chunk in st.session_state.response:  # chunk就是 每一个分片，一个分片就是一个json数据，可以在apifox中查看
                        if chunk.choices[0].delta.content is not None:  # 判断这个分片里面是否有内容
                            content = chunk.choices[0].delta.content
                            full_response += content
                            with response_message.chat_message("assistant"):
                                st.write(f"{st.session_state.nick_name}：{full_response}")  # 把st.chat 换成 response_message.chat
                end_time = time.time()
                cost_time = round(end_time - start_time, 2)
                st.session_state.message.append({"role": "assistant", "content": full_response})

                # 保存会话信息
                if st.session_state.supply == "deep_seek":
                    ds.save_data()
                elif st.session_state.supply == "ollama":
                    ola.save_data()
                else:
                    pass



            # 显示使用时间
            with st.bottom:
                st.caption(f"本次回答使用时间：{cost_time}s")


        except Exception:
            if st.session_state.supply == "":
                st.error("你啥都没选哦")
                if st.button("返回"):
                    st.rerun()
                st.stop()
            if st.session_state.supply == "deep_seek":
                st.error("你输入的api密钥有误喔~")
                if st.button("返回"):
                    st.rerun()
                st.stop()
            if st.session_state.supply == "ollama":
                st.error("你选用的模型好像不存在呢~")
                if st.button("返回"):
                    st.rerun()
                st.stop()




# 左侧侧边栏

with st.sidebar:
    # ai控制面板
    st.subheader("AI控制面板")

    # 新建会话
    if st.button("新建会话", width="stretch", icon="✏️", help=st.session_state.new_session):
        # 1.保存当前会话信息

        session_rerun()
        st.rerun()  # 页面重新运行一遍，重新装上新的空列表

    # 插入一个分隔线
    st.markdown("""
    <hr style="
        margin-top: 4px;  /* 上间距，越小越往上，负数=-8px直接往上挤 */
        margin-bottom: 10px;
        border: none;
        height: 1px;
        background-color: #555;
    ">
    """, unsafe_allow_html=True)

    # 会话历史
    st.subheader("历史会话")
    session_container = st.container(height=175, border=False)
    with session_container:
        left, right = st.columns([9, 1], gap='xxsmall')
        session_list = load_session_list()  # 读取会话列表
        for session in session_list:
            with left:
                #     if st.session_state.current_session == session:
                #         st.session_state.highligt = "primary"
                #     else:
                #         st.session_state.highligt = "secondary"
                if st.button(session, width="stretch", icon="📌",
                             type="primary" if session == st.session_state.current_session else "secondary"):
                    session_rerun()
                    load_session(session)
                    st.session_state.new_session = ""
                    st.rerun()
            with right:
                if st.button("", width="stretch", icon="❌️",
                             key=f"delete_{session}_id"):  # 设定按键名为空字符串，重复会报错，所以得生成key，变成唯一指定的按键
                    delete_confirm(session)

    # 插入一个分隔线
    st.markdown("""
    <hr style="
        margin-top: 4px;  /* 上间距，越小越往上，负数=-8px直接往上挤 */
        margin-bottom: 10px;
        border: none;
        height: 1px;
        background-color: #555;
    ">
    """, unsafe_allow_html=True)

    # st.subheader("人设信息")
    # nick_name = st.text_input("昵称",placeholder = "请输入昵称",value = st.session_state.nick_name, disabled = st.session_state.disabled2)
    # if nick_name:
    #     st.session_state.nick_name = nick_name
    # character = st.text_area("人设",placeholder = "请输入性格", value = st.session_state.character, disabled = st.session_state.disabled2, on_change=handle_enter)  #area的区域比input要大一点
    # if character:
    #     st.session_state.character = character
    st.subheader("人设信息")
    nick_name = st.text_input("昵称", placeholder="请输入昵称", value=st.session_state.nick_name,
                              disabled=st.session_state.disabled2)
    character = st.text_area("人设", placeholder="请输入人设", value=st.session_state.character,
                             disabled=st.session_state.disabled2)  # 这里使用了character_finish函数伪造回车输入的效果

    left1, left2, right1, right2 = st.columns([0.9, 0.9, 1.1, 1.1])
    with right2:
        # 捕获按钮点击状态
        but1 = st.button("确认", help="确认后不可修改", disabled=st.session_state.disabled2, on_click=click_confirm1)
        # if confirm_btn: #设置了click_confirm,不需要刷新了
        #     st.rerun()  # 刷新页面，后执行on_click立即禁用输入框

    # 插入一个分隔线
    st.markdown("""
    <hr style="
        margin-top: 4px;  /* 上间距，越小越往上，负数=-8px直接往上挤 */
        margin-bottom: 10px;
        border: none;
        height: 1px;
        background-color: #555;
    ">
    """, unsafe_allow_html=True)

    # 选择你的模型提供方
    str1 = st.subheader("模型提供方")
    api_select_box = st.selectbox("1", options=["deep_seek", "ollama", "llama"], \
                                  placeholder="请选择模型提供方", label_visibility="collapsed", key="supply",\
                                  disabled=st.session_state.disabled4)

    # print(st.session_state.supply) #看看selectbox选的东西

    if api_select_box == "deep_seek":
        st.text_input("1", placeholder="请输入api密钥", type="password", \
                             label_visibility="collapsed", disabled=st.session_state.disabled4, key = "api_key")





    elif api_select_box == "ollama":

        st.text_input("1", placeholder="请输入你要使用的模型名称",
                               label_visibility="collapsed",\
                               disabled=st.session_state.disabled4, key= "llm_model")




    else:
        pass

    # 输入的时候diable5要等于false

    left1, left2, right1, right2 = st.columns([0.9, 0.9, 1.1, 1.1])
    with right2:
        st.button(label = st.session_state.but_name, on_click=click_confirm2, disabled= st.session_state.disabled5)

