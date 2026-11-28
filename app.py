import os
import time
import streamlit as st
from pypdf import PdfReader
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="AI 강의자료 요약 & 퀴즈 생성기", page_icon="📚")
st.title("📚 AI 강의자료 요약 및 퀴즈 생성기")
st.write("PDF 강의자료를 업로드하면 핵심 요약과 복습용 퀴즈를 자동으로 만들어 줍니다.")

uploaded_file = st.file_uploader("강의자료 PDF 파일을 선택하세요", type="pdf")

if uploaded_file is not None:
    if st.button("요약 및 퀴즈 생성하기"):
        # 1단계: PDF 텍스트 추출
        reader = PdfReader(uploaded_file)
        full_text = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"
        
        if not full_text.strip():
            st.error("스캔된 이미지 PDF라 텍스트를 읽을 수 없습니다. 글자가 드래그되는 PDF를 올려주세요.")
            st.stop()

        input_text = full_text[:30000]

        prompt = f"""
        당신은 대학생을 위한 일타강사입니다. 아래 강의자료 전체 내용을 바탕으로 시험 공부를 완벽하게 할 수 있도록 **최소 1,500자 이상의 매우 상세한 학습 노트**를 작성해 주세요. 절대 5줄로 짧게 요약하지 마세요.

        ## 📝 단원별 상세 학습 노트
        - 강의자료에 나오는 모든 주요 주제마다 `### 1. 주제명`, `### 2. 주제명` 형태로 소제목을 최소 5개 이상 만드세요.
        - 각 소제목 아래에는 **개념 정의, 작동 원리, 구성 요소, 장단점 및 주의사항**을 4~5문장 이상으로 풀어서 자세하게 설명해 주세요.
        - 중요한 키워드는 **굵게** 표시하세요.

        ---

        ## ❓ 복습용 예상 퀴즈
        - 위 학습 노트를 바탕으로 시험 출제 가능성이 높은 객관식 퀴즈 3문제를 만들어 주세요.
        - 각 문제마다 질문, 보기(1~4번), 정답, 상세한 해설을 포함해 주세요.

        [강의자료 내용]
        {input_text}
        """

        # 2단계: 서버 혼잡 대비 자동 재시도 및 모델 백업 로직
        models_to_try = ["gemini-3.8-flash", "gemini-3.8-pro"]
        result_box = st.empty()
        success = False

        for model_name in models_to_try:
            for attempt in range(2):
                try:
                    result_text = ""
                    for chunk in client.models.generate_content_stream(
                        model=model_name,
                        contents=prompt
                    ):
                        if chunk.text:
                            result_text += chunk.text
                            result_box.markdown(result_text)
                    success = True
                    break
                except Exception as e:
                    if "503" in str(e) or "504" in str(e):
                        result_box.info(f"서버가 혼잡하여 자동으로 다시 시도 중입니다... ({model_name})")
                        time.sleep(2)
                    else:
                        st.error(f"오류가 발생했습니다: {e}")
                        st.stop()
            if success:
                break

        if success:
            st.download_button(
                label="📥 결과물 마크다운(.md)으로 저장",
                data=result_text,
                file_name="study_note.md",
                mime="text/markdown"
            )
        else:
            st.error("현재 구글 AI 서버가 일시적으로 매우 혼잡합니다. 10초 뒤 버튼을 다시 눌러주세요.")
