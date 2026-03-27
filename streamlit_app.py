import streamlit as st
from streamlit_calendar import calendar
import datetime

# --- 1. 終極美容 CSS ---
st.set_page_config(page_title="Pilates Diary", layout="wide")

st.markdown("""
    <style>
    /* 整體背景 */
    .main { background-color: #FAF9F6; }
    
    /* 標題美化 */
    h1 {
        font-family: 'Optima', sans-serif;
        color: #8E9775; /* 鼠尾草綠 */
        font-weight: 400;
        letter-spacing: 2px;
        padding: 20px 0;
    }

    /* 徹底改造月曆按鈕 (原本紅色的部分) */
    .fc .fc-button-primary {
        background-color: #E28E8E !important; /* 溫柔的乾枯玫瑰粉 */
        border: none !important;
        border-radius: 8px !important;
        text-transform: capitalize !important;
        box-shadow: none !important;
    }
    .fc .fc-button-primary:hover {
        background-color: #D47B7B !important;
    }
    
    /* 隱藏那個突兀的黑色/灰色按鈕 */
    .fc .fc-button-active {
        background-color: #8E9775 !important;
    }

    /* 月曆表格美化 */
    .fc-theme-standard td, .fc-theme-standard th {
        border: 1px solid #EEEAE3 !important; /* 淡化邊框 */
    }
    .fc-day-today {
        background-color: #F4F9F4 !important; /* 今日淡淡的高亮 */
    }
    
    /* 調整月曆字體 */
    .fc-col-header-cell-cushion { color: #666; font-weight: 300; text-decoration: none !important; }
    .fc-daygrid-day-number { color: #999; text-decoration: none !important; padding: 5px !important; }

    /* 側邊欄美化 */
    [data-testid="stSidebar"] { background-color: #FFFFFF; border-right: 1px solid #F0EBE3; }
    .stSelectbox label, .stTextArea label, .stDateInput label {
        color: #8E9775 !important;
        font-weight: 600;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🧘 My Pilates Journey")

# --- 2. 數據 ---
if 'events' not in st.session_state:
    st.session_state.events = [
        {"title": "✨ 歡迎開始", "start": datetime.date.today().isoformat(), "backgroundColor": "#E28E8E", "borderColor": "transparent"}
    ]

# --- 3. 側邊欄紀錄 ---
with st.sidebar:
    st.markdown("### 📝 Log Your Flow")
    with st.form("workout_form", clear_on_submit=True):
        date = st.date_input("日期", datetime.date.today())
        workout = st.selectbox("類型", ["Reformer", "Mat", "Chair", "Cadillac"])
        note = st.text_area("心得", placeholder="感覺如何？")
        
        submitted = st.form_submit_button("儲存紀錄")
        if submitted:
            st.session_state.events.append({
                "title": f"🧘 {workout}",
                "start": date.isoformat(),
                "backgroundColor": "#D4E2D4" if "Mat" in workout else "#E6D5B8",
                "borderColor": "transparent",
                "extendedProps": {"note": note}
            })
            st.rerun()

# --- 4. 月曆配置 ---
calendar_options = {
    "headerToolbar": {
        "left": "today prev,next",
        "center": "title",
        "right": "dayGridMonth,listWeek",
    },
    "initialView": "dayGridMonth",
    "height": "650px",
    "locale": "zh-tw",
}

state = calendar(events=st.session_state.events, options=calendar_options)

# 顯示詳情
if state.get("eventClick"):
    res = state["eventClick"]["event"]["extendedProps"].get("note", "無心得")
    st.success(f"**紀錄內容：** {res}")
