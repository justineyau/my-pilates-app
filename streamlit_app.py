import streamlit as st
from streamlit_calendar import calendar
import datetime

# --- 1. 視覺風格設定 (CSS) ---
st.set_page_config(page_title="Pilates Diary", layout="wide")

st.markdown("""
    <style>
    /* 全局背景與字體 */
    .main {
        background-color: #fdfaf7; /* 淡淡的米白色，很有瑜珈感 */
    }
    h1 {
        color: #6d8299; /* 莫蘭迪藍色 */
        font-family: 'Helvetica Neue', sans-serif;
        font-weight: 300;
        text-align: center;
    }
    /* 側邊欄樣式 */
    .stSidebar {
        background-color: #ffffff !important;
        border-right: 1px solid #eee;
    }
    /* 讓按鈕變圓滑 */
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        background-color: #6d8299;
        color: white;
        border: none;
    }
    /* 月曆內部的文字大小 */
    .fc-event-title {
        font-size: 0.9em !important;
        padding: 2px !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🧘 My Pilates Journey")

# --- 2. 數據處理 ---
if 'events' not in st.session_state:
    st.session_state.events = [
        # 範例數據，讓月曆看起來不空
        {"title": "✨ 歡迎開始！", "start": datetime.date.today().isoformat(), "backgroundColor": "#a3b18a"}
    ]

# --- 3. 側邊欄設計 ---
st.sidebar.markdown("### 📝 紀錄練習")
with st.sidebar.form("workout_form", clear_on_submit=True):
    date = st.date_input("日期", datetime.date.today())
    workout = st.selectbox("類型", ["Reformer 器械", "Mat 墊上", "Chair 穩踏椅", "Cadillac 鞦韆架"])
    note = st.text_area("心得 (例如：今日拉伸好爽)", placeholder="寫點什麼...")
    
    # 定義不同運動的顏色
    color_map = {
        "Reformer 器械": "#d4a373", # 溫暖木色
        "Mat 墊上": "#ccd5ae",      # 抹茶綠
        "Chair 穩踏椅": "#faedcd",   # 奶油色
        "Cadillac 鞦韆架": "#e9edc9" # 淺草綠
    }

    submitted = st.form_submit_button("儲存紀錄")
    if submitted:
        new_event = {
            "title": f"🧘 {workout}",
            "start": date.isoformat(),
            "backgroundColor": color_map.get(workout, "#6d8299"),
            "borderColor": "transparent",
            "extendedProps": {"note": note}
        }
        st.session_state.events.append(new_event)
        st.rerun()

# --- 4. 月曆配置 (FullCalendar 樣式) ---
calendar_options = {
    "headerToolbar": {
        "left": "today prev,next",
        "center": "title",
        "right": "dayGridMonth,listWeek",
    },
    "initialView": "dayGridMonth",
    "height": "600px",
    "buttonText": {"today": "今日", "month": "月曆", "week": "清單"},
    "locale": "zh-tw", # 轉成中文介面
}

# 渲染月曆
state = calendar(events=st.session_state.events, options=calendar_options)

# --- 5. 點擊彈出心得 ---
if state.get("eventClick"):
    event_data = state["eventClick"]["event"]
    st.markdown("---")
    st.subheader(f"📅 {event_data['start'][:10]} 的練習細節")
    note_content = event_data.get('extendedProps', {}).get('note', '冇寫心得喔～')
    st.info(f"**{event_data['title']}**\n\n{note_content}")
