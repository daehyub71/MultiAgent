# 나만의 Multi-Agent 시스템 (Supervisor 패턴)

LangGraph를 사용하여 구축한 지능형 Multi-Agent 시스템입니다.
Supervisor Agent가 작업을 분석하고 적절한 전문 Agent를 선택하여 실행합니다.

## 🏗️ 시스템 구조 (병렬 선택 실행)

```
        START
          ↓
    🎯 Supervisor
      [작업 분석]
          ↓
    ┌─────┴─────┐
    ↓           ↓
🔍 Research  ✍️ Writing
    ↓           ↓
    └─────┬─────┘
          ↓
         END
```

### 에이전트 구성
- **🎯 Supervisor Agent**: 사용자 요청 분석 및 적절한 Agent 선택
- **🔍 Research Agent**: 정보 수집, 리서치, 데이터 분석 전담
- **✍️ Writing Agent**: 콘텐츠 작성, 문서화, 보고서 생성 전담

## 🚀 설치 및 실행

### 1. 필요한 패키지 설치
```bash
pip install -r requirements.txt
```

### 2. 프로그램 실행
```bash
python main.py
```

### 3. Jupyter 노트북에서 그래프 시각화
```python
from main import create_multi_agent_workflow
from IPython.display import Image, display

app = create_multi_agent_workflow()
display(Image(app.get_graph().draw_mermaid_png()))
```

## 📋 주요 기능

### 1. 지능형 작업 분석
- Supervisor가 사용자 요청을 분석하여 최적의 Agent 선택
- 키워드 기반 자동 분류 (리서치 vs 작성)

### 2. 선택적 병렬 실행
- 요청에 따라 Research Agent 또는 Writing Agent 중 선택 실행
- 불필요한 작업 단계 생략으로 효율성 향상

### 3. 워크플로우 시각화
- `display(Image(app.get_graph().draw_mermaid_png()))` 사용
- Mermaid 다이어그램으로 조건부 분기 시각화

### 4. 유연한 상태 관리
- 조건부 엣지(conditional edges)로 동적 라우팅
- 각 Agent의 독립적 실행 결과 관리

## 🔧 확장 방법

### 새로운 Agent 추가
```python
class AnalysisAgent:
    def analyze_data(self, state: State) -> State:
        # 분석 로직 구현
        return state

# Supervisor 라우팅 로직에 추가
def supervisor_router(state: State):
    next_agent = state.get("next_agent", "")
    if next_agent == "analysis":
        return "analysis"
    # 기존 로직...

# 워크플로우에 추가
builder.add_node("analysis", analysis_agent.analyze_data)
builder.add_conditional_edges(
    "supervisor",
    supervisor_router,
    {"research": "research", "writing": "writing", "analysis": "analysis"}
)
```

### Supervisor 판단 로직 개선
- 더 정교한 키워드 분석
- ML 모델 기반 분류
- 사용자 선호도 학습

## 📁 파일 구조

```
프로젝트 파일/
├── main.py           # 메인 프로그램
├── requirements.txt  # 필요한 패키지 목록
└── README.md        # 사용법 안내
```

## 🎯 사용 예시

### 리서치 작업 (Research Agent 선택)
```python
# "조사", "연구", "분석" 등 키워드 포함 시
result = run_multi_agent_system("AI 기술 동향을 조사해주세요")
# → Supervisor가 Research Agent 선택
```

### 작성 작업 (Writing Agent 선택)
```python
# "작성", "문서", "보고서" 등 키워드 포함 시  
result = run_multi_agent_system("인공지능 보고서를 작성해주세요")
# → Supervisor가 Writing Agent 선택
```

### 워크플로우 확인
```python
app = create_multi_agent_workflow()
display(Image(app.get_graph().draw_mermaid_png()))
# → 조건부 분기가 포함된 그래프 표시
```

## ⚙️ 시스템 특징

### 🎯 지능형 라우팅
- **자동 분류**: 사용자 요청을 자동으로 분석하여 적절한 Agent 선택
- **키워드 기반**: "조사", "작성" 등 키워드로 작업 유형 판단
- **효율성**: 필요한 Agent만 실행하여 리소스 절약

### 🔀 조건부 실행
- **동적 분기**: Supervisor의 판단에 따라 실행 경로 결정
- **독립 실행**: 각 Agent가 독립적으로 완전한 결과 생성
- **확장성**: 새로운 Agent 추가 시 라우팅 로직만 수정

## 🔍 트러블슈팅

### 그래프 시각화 문제
- Pillow 패키지가 제대로 설치되었는지 확인
- Jupyter 환경에서 실행 권장

### 패키지 충돌
```bash
pip install --upgrade langgraph langchain
```

## 📞 문의

추가 기능이나 문제 해결이 필요하시면 언제든 연락 주세요!