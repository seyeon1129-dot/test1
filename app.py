import streamlit as st
import random
import time
from sentences import SENTENCES

# 페이지 설정
st.set_page_config(page_title="어린 왕자의 별 가꾸기", page_icon="🌹", layout="centered")

# CSS 스타일링 (Premium Aesthetics)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Noto Serif KR', serif;
    }
    
    .main {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
        color: #f8fafc;
    }
    
    .stApp {
        background: radial-gradient(circle at center, #1e293b 0%, #0f172a 100%);
    }
    
    .game-container {
        text-align: center;
        padding: 2rem;
        border-radius: 20px;
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-top: 2rem;
    }
    
    .sprout-container {
        font-size: 80px;
        margin-bottom: 20px;
        animation: float 3s ease-in-out infinite;
    }
    
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }
    
    .sentence-box {
        font-size: 1.5rem;
        color: #e2e8f0;
        margin: 20px 0;
        min-height: 3.5rem;
        padding: 1rem;
        background: rgba(0, 0, 0, 0.2);
        border-radius: 10px;
    }
    
    .stat-box {
        display: flex;
        justify-content: space-around;
        background: rgba(255, 255, 255, 0.05);
        padding: 10px;
        border-radius: 15px;
        margin-bottom: 20px;
    }
    
    .stat-item {
        font-size: 1.1rem;
        font-weight: bold;
        color: #94a3b8;
    }
    
    .stat-value {
        color: #f59e0b;
    }
    
    .rose-text { color: #f43f5e; }
    .baobab-text { color: #10b981; }
    
    /* 타이핑 입력창 커스텀 */
    .stTextInput input {
        background-color: rgba(255, 255, 255, 0.9) !important;
        color: black !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 10px !important;
        padding: 15px !important;
        font-size: 1.1rem !important;
    }
    
    .stTextInput input:focus {
        border-color: #f59e0b !important;
        box-shadow: 0 0 10px rgba(245, 158, 11, 0.3) !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 게임 상태 초기화
if 'game_state' not in st.session_state:
    st.session_state.game_state = {
        'score': 0,
        'health': 100,
        'level': 'easy',
        'current_sentence': '',
        'current_type': '', # 'rose' or 'baobab'
        'game_over': False,
        'message': '',
        'input_key': 0
    }

def get_next_target():
    # 레벨 결정
    if st.session_state.game_state['score'] > 200:
        st.session_state.game_state['level'] = 'hard'
    elif st.session_state.game_state['score'] > 100:
        st.session_state.game_state['level'] = 'medium'
    else:
        st.session_state.game_state['level'] = 'easy'
    
    level = st.session_state.game_state['level']
    st.session_state.game_state['current_sentence'] = random.choice(SENTENCES[level])
    st.session_state.game_state['current_type'] = random.choice(['rose', 'baobab'])

# 초기 타겟 설정
if not st.session_state.game_state['current_sentence']:
    get_next_target()

def handle_input():
    user_input = st.session_state.user_input.strip()
    target = st.session_state.game_state['current_sentence']
    
    if user_input == target:
        if st.session_state.game_state['current_type'] == 'rose':
            st.session_state.game_state['score'] += 30
            st.session_state.game_state['message'] = "🌹 장미가 아름답게 피어났습니다!"
        else:
            st.session_state.game_state['score'] += 10
            st.session_state.game_state['message'] = "🌳 바오밥나무 싹을 제거했습니다!"
        
        get_next_target()
        st.session_state.game_state['input_key'] += 1 # 입력창 초기화를 위한 키 업데이트
    elif len(user_input) >= len(target) and user_input != target:
        # 오타 처리 (원할 경우 패널티 추가 가능)
        pass

# 게임 화면
st.title("✨ 어린 왕자의 소행성 B612")
st.write("별에 솟아나는 새싹들을 정성껏 가꿔주세요.")

# 상태 대시보드
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f'<div class="stat-item">점수: <span class="stat-value">{st.session_state.game_state["score"]}</span></div>', unsafe_allow_html=True)
with col2:
    health_color = "#ef4444" if st.session_state.game_state["health"] < 30 else "#f59e0b"
    st.markdown(f'<div class="stat-item">별 건강도: <span style="color:{health_color}">{st.session_state.game_state["health"]}%</span></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="stat-item">난이도: <span class="stat-value">{st.session_state.game_state["level"].upper()}</span></div>', unsafe_allow_html=True)

# 게임 컨테이너
st.markdown('<div class="game-container">', unsafe_allow_html=True)

# 새싹 시각화
sprout_emoji = "🌱"
sprout_name = "장미 새싹" if st.session_state.game_state['current_type'] == 'rose' else "바오밥나무 싹"
sprout_class = "rose-text" if st.session_state.game_state['current_type'] == 'rose' else "baobab-text"

st.markdown(f'<div class="sprout-container">{sprout_emoji}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="stat-item"><span class="{sprout_class}">{sprout_name}</span>이 나타났습니다!</div>', unsafe_allow_html=True)

# 문장 표시
st.markdown(f'<div class="sentence-box">"{st.session_state.game_state["current_sentence"]}"</div>', unsafe_allow_html=True)

# 타이핑 입력창
st.text_input(
    "위 문장을 정확하게 입력하고 Enter를 누르세요:",
    key="user_input",
    on_change=handle_input,
    placeholder="여기에 타이핑하세요...",
    label_visibility="collapsed"
)

# 피드백 메시지
if st.session_state.game_state['message']:
    st.info(st.session_state.game_state['message'])

st.markdown('</div>', unsafe_allow_html=True)

# 게임 하단 도움말
st.markdown("""
---
- **장미 새싹**: 타이핑 성공 시 높은 점수를 얻습니다.
- **바오밥나무**: 별을 파괴하지 않도록 빠르게 제거해야 합니다!
""")

# 재시작 버튼
if st.button("게임 재시작"):
    st.session_state.game_state = {
        'score': 0,
        'health': 100,
        'level': 'easy',
        'current_sentence': '',
        'current_type': '',
        'game_over': False,
        'message': '게임이 초기화되었습니다.',
        'input_key': 0
    }
    st.rerun()
