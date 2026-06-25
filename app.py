import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. 웹페이지 기본 설정
st.set_page_config(page_title="이커merce AI 영상 프롬프트 마스터 빌더", layout="centered")
st.title("🎬 이커머스 실사 영상 프롬프트 마스터 빌더 (Ultimate)")
st.caption("플랫폼별 전용 옵션, 카메라 무빙, 물리 제어 요소를 반영한 완벽 맞춤형 프롬프트 생성기")

# 🚨 구글 제미나이 API 키 입력 (스트림릿 금고에서 안전하게 가져옴)
GEMINI_API_KEY = str(st.secrets["GEMINI_API_KEY"])
genai.configure(api_key=GEMINI_API_KEY)

# 2. [1단계] 프로그램 및 전용 제작 방식 선택
st.subheader("⚙️ 1. AI 프로그램 및 전용 모드 선택")
ai_tool = st.selectbox("사용할 AI 프로그램을 선택하세요", 
                       ["Kling AI (클링)", 
                        "Runway Gen-3 (런웨이)", 
                        "Luma Dream Machine", 
                        "Hailuo AI (해뤄)", 
                        "Midjourney (미드저니)", 
                        "Veo 3 (제미나이 영상)", 
                        "Grok (그록)"])

# 각 AI 프로그램별 모든 실무 선택지 세분화 정의
if ai_tool == "Kling AI (클링)":
    mode_options = [
        "텍스트로만 영상 만들기 (T2V)", 
        "시작 이미지 고정 후 영상화 (I2V)", 
        "시작 프레임 + 엔딩 프레임 지정 (극적인 상태 변형)",
        "기존 생성 영상 뒤로 연장하기 (Extend Video)"
    ]
elif ai_tool == "Runway Gen-3 (런웨이)":
    mode_options = [
        "텍스트로만 영상 만들기 (T2V)", 
        "시작 이미지 지정 (I2V)", 
        "시작 + 엔딩 이미지 지정 (Keyframe Transition)",
        "고급 모션 브러시 모드 (특정 영역 물리적 움직임 개별 통제)",
        "텍스트 + 스타일 레퍼런스 이미지 적용"
    ]
elif ai_tool == "Luma Dream Machine":
    mode_options = [
        "텍스트로만 영상 만들기 (T2V)", 
        "시작 이미지 지정 (I2V)", 
        "시작 키프레임 + 엔딩 키프레임 지정", 
        "무한 반복 루핑 영상 연출 (Seamless Looping)",
        "카메라 역방향 무빙 연출 (Reverse Camera Path)"
    ]
elif ai_tool == "Hailuo AI (해뤄)":
    mode_options = [
        "텍스트로만 영상 만들기 (T2V)", 
        "시작 이미지 지정 (I2V)", 
        "시작 이미지 + 엔딩 이미지 모두 지정 (프레임 고정)",
        "스타일 및 톤앤매너 참고 이미지 (Reference Image) 기반 생성"
    ]
elif ai_tool == "Midjourney (미드저니)":
    mode_options = [
        "제품/배경 이미지 생성 (기본 텍스트형)", 
        "인물 고정 제품 촬영 (--cref 인물 참조)", 
        "브랜드 스타일 고정 패키지 연출 (--sref 스타일 참조)",
        "기존 이미지 방향 확장 및 배율 조정 (Pan / Zoom)"
    ]
elif ai_tool == "Veo 3 (제미나이 영상)":
    mode_options = [
        "텍스트로만 영상 만들기 (T2V)", 
        "시작 이미지 지정 (I2V)", 
        "특정 영역 지정 수정 및 제품 교체 (Inpainting / Masking)",
        "시각 스타일 트랜스퍼 (Style Transfer)"
    ]
elif ai_tool == "Grok (그록)":
    mode_options = [
        "텍스트로만 영상 생성 (T2V)", 
        "기존 이미지 + 텍스트 프롬프트 믹싱 모드",
        "트렌딩 UGC 스타일 숏폼 레이아웃 연출"
    ]

mode = st.radio(f"👇 {ai_tool}의 상세 제작 방식을 선택하세요", mode_options)

st.divider()

# 3. [2단계] 디테일 제어 요소 설정 (카메라, 모션, 비율 등)
st.subheader("📐 2. 공통 제어 변수 설정")
st.caption("AI 영상 툴의 물리법칙과 촬영 장비를 제어하기 위한 필수 파라미터 값입니다.")

col_param1, col_param2, col_param3 = st.columns(3)

with col_param1:
    aspect_ratio = st.selectbox("화면 비율 (Aspect Ratio)", 
                                ["9:16 (인스타 릴스 / 틱톡 / 숏폼)", 
                                 "16:9 (유튜브 / 가로형 와이드 사키)", 
                                 "1:1 (정사각형 피드 광고용)", 
                                 "4:5 (인스타그램 커머스 최적화)"])
with col_param2:
    camera_movement = st.selectbox("카메라 연출 (Camera Work)", 
                                   ["UGC 실사 스타일 (실제 유저가 폰으로 들고 찍는 흔들림)", 
                                    "초정밀 매크로 줌인 (Macro Zoom-in)", 
                                    "부드러운 좌우 무빙 (Subtle Pan Left/Right)", 
                                    "위아래 틸트 제어 (Tilt Up/Down)", 
                                    "시네마틱 트래킹 숏 (Dynamic Tracking)",
                                    "정적 고정 캠 (Static Camera / Tripod)"])
with col_param3:
    motion_intensity = st.select_slider("움직임 및 물리 제어 세기", 
                                        options=["매우 정적임", "부드럽고 자연스러움", "역동적이고 빠름", "극적인 폭발/제형 변화"])

st.divider()

# 4. [3단계] 방식별 가변 입력 및 미디어 업로드 창
st.subheader("📌 3. 상세 정보 입력 및 미디어 파일 업로드")

product_text = ""
action_text = ""
brush_text = ""
start_file = None
end_file = None
ref_file = None

# UI 동적 분기 처리
if "텍스트로만" in mode or "기본 텍스트형" in mode:
    product_text = st.text_area("제품 형태 및 배경 묘사 (필수)", 
                                placeholder="예: 무광 블랙 코팅된 원통형 텀블러가 미니멀한 대리석 테이블 위에 놓여 있음")
    action_text = st.text_area("원하는 행동 지침 및 텍스처 변화 (필수)", 
                               placeholder="예: 얼음물이 텀블러 표면을 따라 흐르며 맺히고, 조명이 은은하게 반사됨")

elif "엔딩" in mode or "키프레임" in mode or "프레임 고정" in mode:
    st.info("💡 시작 상태와 종료 상태의 이미지를 모두 분석하여 기괴한 워핑 없이 물리적으로 매끄러운 트랜지션 프롬프트를 빌딩합니다.")
    c1, c2 = st.columns(2)
    with c1:
        start_file = st.file_uploader("🎬 영상이 시작될 이미지 (Start Frame)", type=["png", "jpg", "jpeg"], key="s_frame")
    with c2:
        end_file = st.file_uploader("🏁 영상이 끝날 이미지 (End Frame)", type=["png", "jpg", "jpeg"], key="e_frame")
    action_text = st.text_area("시작에서 끝으로 변하는 중간 과정의 물리 법칙 기술 (필수)", 
                               placeholder="예: 수조 내부의 습기와 물방울이 점진적으로 줄어들며, 전면의 전자저울 숫자가 442에서 450으로 실시간 변동됨")

elif "레퍼런스" in mode or "참고 이미지" in mode or "cref" in mode or "sref" in mode:
    st.info("💡 올리신 이미지의 시각적 아이덴티티(색감, 톤, 인물, 패키지 질감)를 완벽하게 유지한 채 새로운 모션을 부여합니다.")
    ref_file = st.file_uploader("🖼️ 스타일/인물/톤앤매너 레퍼런스 이미지 업로드", type=["png", "jpg", "jpeg"], key="r_frame")
    product_text = st.text_area("레퍼런스 이미지에서 반드시 유지해야 하는 핵심 요소", 
                                placeholder="예: 제품 라벨의 고유 폰트 방향, 네온 핑크 컬러의 조명 톤앤매너")
    action_text = st.text_area("해당 스타일 위에서 일어날 구체적인 비디오 동작", 
                                placeholder="예: 제품이 우아하게 360도 회전하며 매크로 렌즈로 질감을 클로즈업")

elif "모션 브러시" in mode or "마스크" in mode:
    st.info("💡 배경은 완벽하게 고정하고, 브러시가 지정될 특정 영역의 유체역학이나 물리 역학적 움직임만 따로 정밀 통제합니다.")
    start_file = st.file_uploader("🎨 기준 이미지 업로드", type=["png", "jpg", "jpeg"], key="m_brush")
    brush_text = st.text_input("모션 브러시를 칠할 특정 영역 지정", placeholder="예: 액체 세제 제형 부분, 베개의 우측 메모리폼 영역")
    action_text = st.text_area("해당 영역에 가해질 모션 벡터 및 물리적 변화", 
                               placeholder="예: 브러시가 칠해진 액체가 위에서 아래로 흐르지 않고 사방으로 미세하게 튀며 팽창함")

else:
    # 일반적인 I2V 이나 비디오 연장 모드 등
    start_file = st.file_uploader("🖼️ 기준/시작 이미지 업로드", type=["png", "jpg", "jpeg"], key="base_img")
    action_text = st.text_area("이미지 스틸컷 이후 전개될 모션 디테일", 
                               placeholder="예: 카메라가 제품을 중심에 두고 부드럽게 오른쪽으로 돌면서 줌인됨")

# 5. 프롬프트 마스터 빌딩 엔진 작동
if st.button("🚀 최적화 프롬프트 생성"):
    # 무결성 검증
    is_valid = True
    if ("텍스트로만" in mode and not product_text) or (not "텍스트로만" in mode and "엔딩" in mode and (not start_file or not end_file)) or (not "텍스트로만" in mode and not "엔딩" in mode and "참고" in mode and not ref_file) or (not "텍스트로만" in mode and not "엔딩" in mode and not "참고" in mode and not start_file and not ref_file) or not action_text:
        is_valid = False
        
    if not is_valid:
        st.error("필수 입력 요소(텍스트 기입 혹은 지정된 모드별 이미지 업로드)가 누락되었습니다.")
    else:
        with st.spinner(f"AI가 {ai_tool}의 [{mode}] 모프 및 전용 엔진 문법 규칙에 맞춰 빌딩 중입니다..."):
            
            # 각 프로그램이 가지고 있는 독자적인 명령어 문법 체계를 세팅
            system_instruction = f"""
            You are a world-class AI video prompt engineer specializing in hyper-realistic e-commerce product demonstrations.
            Your job is to compile an absolute master-level English video prompt for '{ai_tool}' using the option mode '{mode}'.
            
            [TARGET ENGINE & SYNTAX RULES]
            - Target Platform: {ai_tool}
            - Tool Generation Mode: {mode}
            - Selected Aspect Ratio: {aspect_ratio}
            - Selected Camera Direction: {camera_movement}
            - Motion Vector Control: {motion_intensity}
            
            [SPECIFIC PLATFORM SYNTAX FORMULAS]
            1. Kling AI: Optimize for strong object boundaries and linear chronological sequences. Formulate prompt with raw action keywords at the front.
            2. Runway Gen-3: Translate parameters into high-end cinematography terms. For Motion Brush, encapsulate localized vector movements clearly (e.g., 'isolated motion on [area]: directional blow, zero background mutation').
            3. Luma Machine: Inject clear camera path commands. For Looping, append 'infinite seamless looping clip, matching terminal frames'.
            4. Hailuo AI: Focus on literal physical properties. For Start+End frame constraints, precisely describe the seamless morphing matrix linking State A to State B without spatial distortion.
            5. Midjourney: Do NOT output a video prompt. Output a highly detailed image prompt ending with precise parameters like '--ar', '--v 6.0', and referential flags if applicable.
            6. Veo 3: Use structured scene text architecture optimized for Google's spatial intelligence.
            
            [MANDATORY PHYSICAL & VISUAL REQUISITES]
            - Maintain extreme UGC (User Generated Content) realism: Looks like it was captured on a flagship smartphone (iPhone 15 Pro/S24 Ultra) by a normal user. No cinematic artificial lighting.
            - Flawless material consistency: Strict preservation of product label placement, text directions, and material textures. Absolutely zero texture collapse or unnatural morphing.
            - Follow strict real-world physics: fluid dynamics, precise gravity coefficients, natural friction.
            
            [OUTPUT FORMAT]
            - OUTPUT LANGUAGE: Print the final generated prompt COMPLETELY IN ENGLISH. No Korean.
            - Deliver ONLY the clean, ready-to-copy prompt text.
            """
            
            # 데이터 패키지 조립
            prompt_parts = [
                f"User Intent Action: {action_text}\n"
                f"Camera Framework: {camera_movement}\n"
                f"Aspect Ratio Flag: {aspect_ratio}\n"
                f"Motion Speed Index: {motion_intensity}"
            ]
            
            if product_text:
                prompt_parts[0] += f"\nProduct/Environment Spec: {product_text}"
            if brush_text:
                prompt_parts[0] += f"\nTarget Isolated Masking Area: {brush_text}"
                
            try:
                model = genai.GenerativeModel('gemini-2.5-flash', system_instruction=system_instruction)
                
                # 가변 파일 처리 (데이터 바인딩)
                if start_file:
                    prompt_parts.append(Image.open(start_file))
                    prompt_parts.append("[Start Image / Base Canvas] Treat this asset as the strict origin of physics and geometry.")
                if end_file:
                    prompt_parts.append(Image.open(end_file))
                    prompt_parts.append("[End Image / Destination State] Treat this asset as the exact terminal framework.")
                if ref_file:
                    prompt_parts.append(Image.open(ref_file))
                    prompt_parts.append("[Style/Identity Reference] Extract the exact color mapping, brand fonts, and lighting aesthetics.")
                
                response = model.generate_content(prompt_parts)
                
                st.success("✨ 최적화 프롬프트 빌딩이 완벽하게 완료되었습니다!")
                st.subheader(f"📋 {ai_tool} [{mode}] 전용 카피셋")
                st.code(response.text, language="text")
                
            except Exception as e:
                st.error(f"엔진 처리 중 오류가 발생했습니다: {str(e)}")
