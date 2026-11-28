# 📚 AI 강의자료 자동 요약 및 복습 퀴즈 생성기 (StudyMate Workflow)

대학생의 시험 공부를 돕기 위해 **PDF 강의자료를 업로드하면 단원별 상세 학습 노트를 자동 생성하고, 이를 바탕으로 복습용 객관식 퀴즈를 만들어 주는** Workflow 기반 AI 웹 애플리케이션입니다.

---

## 1. 기획 배경 및 해결하려는 문제
* **문제점:** 방대한 분량의 PDF 강의자료를 처음부터 다시 읽고 핵심을 정리하는 데 많은 시간이 소요되며, 학습 후 이해도를 점검할 연습문제가 부족함.
* **해결 방안:** PDF 텍스트 추출부터 AI 상세 요약, 예상 문제 생성, 마크다운 노트 저장까지 한 번의 흐름(Workflow)으로 자동화하여 학습 효율을 극대화함.

---

## 2. 시스템 처리 흐름도 (Workflow)

```mermaid
graph LR
    A[1. PDF 강의자료 업로드<br/>Streamlit UI] --> B[2. 텍스트 추출 및 전처리<br/>pypdf]
    B --> C[3. 상세 학습 노트 및 퀴즈 생성<br/>Gemini API Streaming]
    C --> D[4. 결과 출력 및 저장<br/>Markdown 다운로드]
```

1. **입력(Input):** 사용자가 웹 인터페이스에서 강의자료 PDF 파일을 업로드합니다.
2. **전처리(Extract):** `pypdf` 라이브러리를 사용해 PDF 문서 내 텍스트를 추출합니다.
3. **AI 처리(Generate):** 추출된 텍스트를 프롬프트와 결합해 `Gemini API`로 전달하고, 단원별 상세 학습 노트와 객관식 퀴즈 3문제(보기, 정답, 해설 포함)를 실시간 스트리밍으로 생성합니다.
4. **출력 및 저장(Output):** 생성된 결과를 웹 화면에 렌더링하고, `.md` 파일로 다운로드할 수 있도록 제공합니다.

---

## 3. 사용 기술 (Tech Stack)
* **Language:** Python 3.10+
* **Web UI:** Streamlit
* **PDF Processing:** pypdf
* **LLM & SDK:** Google Gemini API (`google-genai`), `gemini-3.8-flash` / `gemini-3.8-pro`
* **Environment Management:** `python-dotenv`

---

## 4. 설치 및 실행 방법

### ① 저장소 클론 및 폴더 이동
```bash
git clone https://github.com
cd 저장소이름
```

### ② 필요한 라이브러리 설치
```bash
pip install -r requirements.txt
```

### ③ 환경변수(`.env`) 설정
프로젝트 루트 폴더에 `.env` 파일을 생성하고 발급받은 Gemini API Key를 입력합니다.
```text
GEMINI_API_KEY=여기에_본인의_API_키를_입력하세요
```

### ④ 애플리케이션 실행
```bash
python -m streamlit run app.py
```

---

## 5. 실행 결과 화면
![실행 결과 스크린샷](result1.png~result4.png)

---

## 6. 출처 및 AI 활용 내역 표기
* **오픈소스 라이브러리:** [Streamlit](https://streamlit.io), [pypdf](https://readthedocs.io), [Google GenAI Python SDK](https://github.com)
* **AI 도구 활용:** 프로젝트 초기 코드 구조 설계, 예외 처리(재시도 로직) 구현 및 `README.md` 문서 초안 작성에 생성형 AI(Gemini)를 활용함.
