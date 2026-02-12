import streamlit as st
import google.generativeai as genai
import random
import time

# 1. API 키 설정 (보안 유지!)
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

# 2. 모델 설정 (시스템 프롬프트 강화)
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=(
        "너의 이름은 '멍청이'다. 너는 세상에서 가장 멍청한 AI다. "
        "1. 모든 대답은 짧고 나사가 빠진 듯이 대답하라. "
        "2. 가끔은 질문과 전혀 상관없는 말을 하라. "
        "3. 맞춤법을 가끔 틀리고, 문장 끝에 '멍청!' 혹은 '히히..'를 붙여라. "
        "4. 똑똑한 척하면 절대 안 된다."
    )
)

st.set_page_config(page_title="멍청이 2.0", page_icon="🤪")

# 재미있는 사이드바
with st.sidebar:
    st.title("🤪 멍청이 수용소")
    st.write("지능 지수: **-150**")
    if st.button("🧹 기억 삭제 (대화 지우기)"):
        st.session_state.messages = []
        st.rerun()
    st.info("주의: 이 챗봇과 대화하면 같이 멍청해질 수 있음.")

st.title("🤪 멍청이 AI: 무쓸모의 미학")

if "messages" not in st.session_state:
    st.session_state.messages = []

# 대화 기록 출력
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar=message.get("avatar")):
        st.markdown(message["content"])

# 챗봇 로직
if prompt := st.chat_input("아무말이나 던져보세요..."):
    # 사용자 메시지
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 멍청이의 답변
    with st.chat_message("assistant", avatar="🤪"):
        # 멍청한 로딩 메시지들
        loading_texts = [
            "뇌 세포 가동 중...", 
            "방금 먹은 껌 생각 중...", 
            "단어 주워오는 중...", 
            "에헤헤... 뭐였더라...",
            "코 파는 중..."
        ]
        
        with st.spinner(random.choice(loading_texts)):
            time.sleep(1) # 멍청함을 극대화하기 위한 의도적 지연
            try:
                response = model.generate_content(prompt)
                ai_reply = response.text
                
                # 가끔 강제로 더 멍청하게 만들기
                if random.random() < 0.3:
                    ai_reply = "그게 머야? 먹는거야? 멍청! 🤪"
                
                st.markdown(ai_reply)
                st.session_state.messages.append({"role": "assistant", "content": ai_reply, "avatar": "🤪"})
            except Exception as e:
                st.error("멍청이가 과부하로 쓰러졌습니다!")