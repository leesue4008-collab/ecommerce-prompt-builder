import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. 웹페이지 기본 설정
st.set_page_config(page_title="이커머스 AI 영상 프롬프트 빌더", layout="centered")
st.title("🎬 이커머스 실사 영상 프롬프트 자동화 (Pro)")
st.caption("툴별(Kling, Midjourney 등) 완벽 맞춤형 프롬프트 생성기")

# 🚨 구글 제미나이 API 키 입력 (스트림릿 금고에서 안전하게 가져옴)
GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=GEMINI_API_KEY)

# 2. 프로그램 먼저 선택 (가장 중요)
st.subheader("⚙️ 1. AI 프로그램 및 방식 선택")
ai_tool = st.selectbox("사용할 AI 프로그램을 선택하세요", 
                       ["Kling AI (클링)", 
                        "Midjourney (미드저니)", 
                        "Runway Gen-3 (런웨이)", 
                        "Luma Dream Machine", 
                        "Hailuo AI (해뤄)", 
                        "Veo 3 (제미나이 영상)", 
                        "Grok (그록)"])

# 3. 툴에 맞는 제작 방식 동적 제공
if ai_tool == "Kling AI (클링)":
    mode_options = ["텍스트로만 영상 만들기 (T2V)", "시작 이미지 지정 (I2V)", "시작 + 엔딩 이미지 모두 지정"]
elif ai_tool == "Midjourney (미드저니)":
    mode_options = ["기본 텍스트로 이미지/영상 생성", "시작 프레임 + 엔딩 프레임 지정", "기존 결과물 확장용 (Pan/Zoom)"]
else:
    # 런웨이, 루마, 해뤄 등 범용 비디오 툴
    mode_options = ["텍스트로만 영상 만들기 (T2V)", "시작 이미지 지정 (I2V)"]

mode = st.radio(f"{ai_tool} 제작 방식을 선택하세요", mode_options)

st.divider() # 구분선 추가

# 4. 선택한 방식에 따른 맞춤형 입력창 띄우기
st.subheader("📌 2. 상세 정보 입력")

product_text = ""
action_text = ""
start_file = None
end_file = None

# A. 텍스트로만 만드는 경우
if "텍스트로" in mode or "기본 텍스트" in mode:
    product_text = st.text_area("제품 형태 및 배경 묘사 (필수)", placeholder="예: 깔끔한 대리석 식탁 위에 놓인 투명한 유리병에 담긴 파란색 주방세제")
    action_text = st.text_area("원하는 행동 지침 및 카메라 무빙 (필수)", placeholder="예: 세제가 천천히 흘러내리며, 카메라는 제품을 중심으로 부드럽게 줌인 됨")

# B. 시작 이미지만 지정하는 경우
elif "시작 이미지" in mode or "확장" in mode:
    st.info("💡 준비된 이미지를 업로드하면 AI가 해당 이미지를 분석하여 완벽하게 이어지는 영상 프롬프트를 작성합니다.")
    start_file = st.file_uploader("시작(또는 기준) 이미지 업로드", type=["png", "jpg", "jpeg"])
    action_text = st.text_area("이후 어떤 변화나 움직임이 있어야 하나요? (필수)", placeholder="예: 사진 속 베개 위로 쇠구슬이 떨어지며 충격을 흡수함")

# C. 시작 + 엔딩 모두 지정하는 경우 (Kling 등)
elif "엔딩" in mode:
    st.info("💡 시작 이미지와 엔딩 이미지를 모두 올리면, AI가 그 사이의 극적인 변화를 자연스럽게 이어주는 프롬프트를 짭니다.")
    col1, col2 = st.columns(2) # 화면을 반으로 나누어 업로드 창 배치
    with col1:
        start_file = st.file_uploader("시작 이미지 업로드", type=["png", "jpg", "jpeg"], key="start")
    with col2:
        end_file = st.file_uploader("엔딩 이미지 업로드", type=["png", "jpg", "jpeg"], key="end")
    action_text = st.text_area("시작 ➡️ 엔딩으로 변하는 과정 묘사 (필수)", placeholder="예: 시작 이미지의 더러운 모자가 빳빳한 브러쉬가 지나가자마자 엔딩 이미지처럼 새하얗게 변함")

# 5. 프롬프트 생성 버튼 및 처리
if st.button("🚀 최적화 프롬프트 생성"):
    # 입력값 검증
    if (("텍스트로" in mode and not product_text) or 
        ("이미지" in mode and not start_file) or 
        ("엔딩" in mode and (not start_file or not end_file)) or 
        not action_text):
        st.error("필수 입력 사항(이미지 또는 텍스트)을 모두 채워주세요!")
    else:
        with st.spinner(f"AI가 {ai_tool} ({mode})에 완벽하게 맞춰진 프롬프트를 빌딩 중입니다..."):
            
            # AI에게 내리는 시스템 지시사항 (툴과 모드에 대한 강력한 인지)
            system_instruction = f"""
            You are a master AI video prompt engineer. 
            Target Tool: {ai_tool}
            Generation Mode: {mode}
            
            [CRITICAL INSTRUCTIONS]
            1. You MUST tailor the prompt specifically for the quirks and best practices of '{ai_tool}'.
            2. For Midjourney, use parameters like --v 6.0, --ar, --zoom, or --pan if applicable to the mode.
            3. For Kling/Runway I2V (Image-to-Video), focus ONLY on the motion, physics, and camera movement, as the starting visual is already provided by the image.
            4. If a Start and End image are provided, describe the precise transition and material transformation linking the two states.
            5. Ensure the final output is highly realistic, UGC-style, and strictly adheres to real-world physics (fluid dynamics, gravity).
            6. OUTPUT LANGUAGE: The final generated prompt MUST be written completely in ENGLISH. Never write the prompt in Korean.
            """
            
            # 사용자 정보 취합
            prompt_parts = [f"Tool: {ai_tool}\nMode: {mode}\nAction/Motion Details: {action_text}"]
            
            if product_text:
                prompt_parts[0] += f"\nProduct & Environment: {product_text}"
                
            try:
                # 구글 제미나이 2.5 최신 모델 호출
                model = genai.GenerativeModel('gemini-2.5-flash', system_instruction=system_instruction)
                
                # 이미지 분석 데이터 추가
                if start_file:
                    s_img = Image.open(start_file)
                    prompt_parts.append(s_img)
                    prompt_parts.append("This is the Start Image. Analyze the core subject, lighting, and textures to maintain consistency.")
                
                if end_file:
                    e_img = Image.open(end_file)
                    prompt_parts.append(e_img)
                    prompt_parts.append("This is the End Image. Explain how the start image transforms into this exact end image.")
                
                # 생성 요청
                response = model.generate_content(prompt_parts)
                
                # 결과 출력
                st.success("✨ 맞춤형 프롬프트 생성이 완료되었습니다!")
                st.subheader(f"📋 {ai_tool} 입력창에 복사/붙여넣기 하세요")
                st.code(response.text, language="text")
                
            except Exception as e:
                st.error(f"오류가 발생했습니다: {str(e)}")