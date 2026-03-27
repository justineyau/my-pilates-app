import streamlit as st
from streamlit_calendar import calendar
import datetime

# 設定頁面
st.set_page_config(page_title="Pilates 日誌", layout="wide")

st.title("🧘 My Pilates Journey")

# 簡單的內存數據 (注意：這版本重新啟動會清空，下一步我再教你連資料庫)
if 'events' not in st.session_state:
    st.session_state.events = []

# 側邊欄：新增紀錄
st.sidebar.header("新增練習")
with st.sidebar.form("input_form"):
    date = st.date_input("日期", datetime.date.today())
    workout = st.selectbox("類型", ["Reformer", "Mat", "Chair", "Cadillac"])
    note = st.text_area("心得")
    # 手機版上傳照片
    uploaded_file = st.file_uploader("上傳照片", type=['jpg', 'png'])
    
    submitted = st.form_submit_button("儲存")
    if submitted:
        new_event = {
            "title": f"{workout}: {note[:10]}...",
            "start": date.isoformat(),
            "end": date.isoformat(),
            "resource": note
        }
        st.session_state.events.append(new_event)
        st.success("已加入月曆！")

# 主界面：月曆
calendar_options = {
    "initialView": "dayGridMonth",
    "headerToolbar": {
        "left": "prev,next today",
        "center": "title",
        "right": "dayGridMonth,listWeek",
    },
}

state = calendar(events=st.session_state.events, options=calendar_options)

if state.get("eventClick"):
    st.info(f"詳細紀錄：{state['eventClick']['event']['extendedProps'].get('resource', '無備註')}")
