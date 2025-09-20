"""
LangGraph Multi-Agent 시스템 - Supervisor 패턴
Supervisor가 작업을 분석하고 적절한 Agent를 선택하여 병렬 실행
"""

import os
from typing import TypedDict, List, Annotated, Literal
from langgraph.graph import StateGraph, END, START
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, SystemMessage
from IPython.display import Image, display
import time
import json

# 환경 변수 설정 (필요시)
# os.environ["OPENAI_API_KEY"] = "your-api-key-here"

class State(TypedDict):
    """에이전트 간 공유되는 상태 정의"""
    messages: Annotated[List[BaseMessage], add_messages]
    user_request: str
    task_type: str  # "research", "writing", "analysis"
    research_results: str
    written_content: str
    final_output: str
    next_agent: str

class SupervisorAgent:
    """Supervisor Agent - 작업을 분석하고 적절한 Agent 선택"""
    
    def __init__(self):
        self.name = "🎯 Supervisor Agent"
        
    def analyze_and_route(self, state: State) -> State:
        """사용자 요청을 분석하고 적절한 에이전트로 라우팅"""
        print(f"{self.name} 작업 분석 중...")
        
        user_request = state.get("user_request", "")
        
        # 요청 유형 분석 (실제 환경에서는 LLM 사용)
        task_analysis = self._analyze_task_type(user_request)
        
        print(f"📋 요청 분석: {user_request}")
        print(f"🔍 작업 유형: {task_analysis}")
        
        time.sleep(1)
        
        return {
            **state,
            "task_type": task_analysis,
            "next_agent": task_analysis,
            "messages": state["messages"] + [AIMessage(content=f"작업 분석 완료: {task_analysis} 작업으로 분류")]
        }
    
    def _analyze_task_type(self, request: str) -> str:
        """요청 유형 분석 로직"""
        request_lower = request.lower()
        
        # 키워드 기반 분류
        research_keywords = ["조사", "연구", "분석", "동향", "현황", "정보", "데이터", "리서치", "research"]
        writing_keywords = ["작성", "글", "보고서", "문서", "콘텐츠", "writing", "write"]
        
        research_score = sum(1 for keyword in research_keywords if keyword in request_lower)
        writing_score = sum(1 for keyword in writing_keywords if keyword in request_lower)
        
        if research_score > writing_score:
            return "research"
        elif writing_score > research_score:
            return "writing"
        else:
            # 기본값: 리서치 먼저 수행
            return "research"

class ResearchAgent:
    """Research Agent - 정보 수집 및 리서치"""
    
    def __init__(self):
        self.name = "🔍 Research Agent"
        
    def conduct_research(self, state: State) -> State:
        """리서치 수행"""
        print(f"{self.name} 리서치 시작...")
        
        user_request = state.get("user_request", "")
        
        # Mock 리서치 수행
        research_data = self._perform_research(user_request)
        
        print(f"✅ {self.name} 리서치 완료!")
        time.sleep(1)
        
        return {
            **state,
            "research_results": research_data,
            "next_agent": "completed",
            "final_output": f"📊 리서치 결과:\n{research_data}",
            "messages": state["messages"] + [AIMessage(content="리서치 작업 완료")]
        }
    
    def _perform_research(self, topic: str) -> str:
        """리서치 수행 (Mock 데이터)"""
        return f"""
=== {topic} 리서치 결과 ===

🔍 핵심 정보:
• 최신 동향 및 트렌드 파악
• 주요 통계 데이터 수집
• 전문가 의견 및 분석
• 시장 현황 조사

📊 주요 발견사항:
1. 기술 발전 속도 가속화
2. 사용자 요구 다양화
3. 시장 경쟁 심화
4. 혁신적 솔루션 필요

🎯 핵심 인사이트:
• 지속적인 혁신이 필요한 분야
• 사용자 중심의 접근 방식 중요
• 데이터 기반 의사결정 필수
• 협업을 통한 시너지 효과 기대

📈 향후 전망:
• 긍정적 성장 예상
• 새로운 기회 창출
• 기술 융합 가속화
• 글로벌 확산 전망
        """

class WritingAgent:
    """Writing Agent - 콘텐츠 작성 및 문서화"""
    
    def __init__(self):
        self.name = "✍️ Writing Agent"
        
    def create_content(self, state: State) -> State:
        """콘텐츠 작성"""
        print(f"{self.name} 콘텐츠 작성 시작...")
        
        user_request = state.get("user_request", "")
        research_data = state.get("research_results", "")
        
        # 콘텐츠 작성
        if research_data:
            # 리서치 데이터가 있는 경우
            content = self._create_content_with_research(user_request, research_data)
        else:
            # 리서치 데이터 없이 직접 작성
            content = self._create_direct_content(user_request)
        
        print(f"✅ {self.name} 작성 완료!")
        time.sleep(1)
        
        return {
            **state,
            "written_content": content,
            "next_agent": "completed",
            "final_output": content,
            "messages": state["messages"] + [AIMessage(content="콘텐츠 작성 완료")]
        }
    
    def _create_content_with_research(self, topic: str, research_data: str) -> str:
        """리서치 데이터를 바탕으로 콘텐츠 작성"""
        return f"""
# 📋 {topic} - 종합 분석 보고서

## 🎯 개요
본 문서는 '{topic}'에 대한 심층적인 분석과 인사이트를 제공합니다.

## 📊 리서치 결과
{research_data}

## 💡 핵심 결론
위 리서치를 통해 다음과 같은 핵심 결론을 도출했습니다:

### 🔑 주요 특징
- **혁신성**: 지속적인 기술 혁신이 이루어지고 있음
- **확장성**: 다양한 분야로의 적용 가능성이 높음
- **실용성**: 실제 문제 해결에 효과적으로 활용 가능

### 🚀 추천 사항
1. **지속적 모니터링**: 최신 동향을 지속적으로 파악
2. **역량 강화**: 관련 기술 및 지식 습득
3. **협력 강화**: 다양한 이해관계자와의 협업 확대

## 📞 결론
{topic} 분야는 현재 중요한 변화의 시기에 있으며, 
적극적인 대응과 전략적 접근이 필요합니다.

---
*작성일: {time.strftime('%Y-%m-%d %H:%M:%S')}*
*작성자: Multi-Agent System*
        """
    
    def _create_direct_content(self, topic: str) -> str:
        """직접 콘텐츠 작성 (리서치 없이)"""
        return f"""
# ✍️ {topic} - 콘텐츠

## 📋 개요
'{topic}'에 대한 콘텐츠를 작성해드렸습니다.

## 🎯 주요 내용
본 주제는 다음과 같은 특징을 가지고 있습니다:

• **중요성**: 현시대에 매우 중요한 주제
• **관련성**: 다양한 분야와 연관성이 높음
• **실용성**: 실생활에 직접적으로 활용 가능

## 🔍 상세 설명
{topic}는 현재 많은 관심을 받고 있는 분야로, 
다음과 같은 측면에서 주목할 만합니다:

1. **현재 상황**: 빠른 변화와 발전이 이루어지고 있음
2. **미래 전망**: 지속적인 성장과 발전이 예상됨
3. **활용 방안**: 다양한 방식으로 활용 가능

## 💭 결론
{topic}에 대한 이해를 높이고 적극적으로 활용하는 것이 
향후 경쟁력 확보에 중요할 것입니다.

---
*작성일: {time.strftime('%Y-%m-%d %H:%M:%S')}*
*작성자: Writing Agent*
        """

def supervisor_router(state: State) -> Literal["research", "writing", "__end__"]:
    """Supervisor의 결정에 따라 다음 노드 결정"""
    next_agent = state.get("next_agent", "")
    
    if next_agent == "research":
        return "research"
    elif next_agent == "writing":
        return "writing"
    else:
        return "__end__"

def create_multi_agent_workflow():
    """Supervisor 패턴의 Multi-Agent 워크플로우 생성"""
    
    # 에이전트 인스턴스 생성
    supervisor = SupervisorAgent()
    research_agent = ResearchAgent()
    writing_agent = WritingAgent()
    
    # StateGraph 생성
    builder = StateGraph(State)
    
    # 노드 추가
    builder.add_node("supervisor", supervisor.analyze_and_route)
    builder.add_node("research", research_agent.conduct_research)
    builder.add_node("writing", writing_agent.create_content)
    
    # 엣지 정의
    builder.add_edge(START, "supervisor")
    
    # 조건부 엣지 (supervisor의 결정에 따라 분기)
    builder.add_conditional_edges(
        "supervisor",
        supervisor_router,
        {"research": "research", "writing": "writing", "__end__": END}
    )
    
    # 각 에이전트에서 END로
    builder.add_edge("research", END)
    builder.add_edge("writing", END)
    
    # 그래프 컴파일
    app = builder.compile()
    
    return app

def visualize_graph(app):
    """그래프 시각화"""
    try:
        # Mermaid 그래프 생성 및 표시
        graph_image = app.get_graph().draw_mermaid_png()
        display(Image(graph_image))
        print("📊 워크플로우 그래프가 표시되었습니다.")
    except Exception as e:
        print(f"그래프 시각화 중 오류 발생: {e}")
        print("대신 텍스트로 워크플로우를 표시합니다:")
        print("""
        📊 Multi-Agent 워크플로우:
        
        START
          ↓
      🎯 Supervisor
          ↓
      [작업 분석]
          ↓
    ┌─────┴─────┐
    ↓           ↓
🔍 Research  ✍️ Writing
    ↓           ↓
    └─────┬─────┘
          ↓
         END
        """)

def run_multi_agent_system(user_request: str = "AI 기술 동향 조사"):
    """Multi-Agent 시스템 실행"""
    
    print("🚀 Supervisor 패턴 Multi-Agent 시스템 시작!")
    print("="*60)
    
    # 워크플로우 생성
    app = create_multi_agent_workflow()
    
    # 그래프 시각화
    print("\n📊 워크플로우 구조:")
    visualize_graph(app)
    
    # 초기 상태 설정
    initial_state = {
        "messages": [HumanMessage(content=user_request)],
        "user_request": user_request,
        "task_type": "",
        "research_results": "",
        "written_content": "",
        "final_output": "",
        "next_agent": ""
    }
    
    print(f"\n🎯 사용자 요청: {user_request}")
    print("="*60)
    
    # 워크플로우 실행
    try:
        result = app.invoke(initial_state)
        
        print("\n" + "="*60)
        print("🎉 Multi-Agent 시스템 작업 완료!")
        print("="*60)
        
        print(f"\n📋 선택된 작업 유형: {result['task_type']}")
        print(f"\n📄 최종 결과:")
        print(result["final_output"])
        
        return result
        
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        return None

def main():
    """메인 함수"""
    print("🤖 LangGraph Multi-Agent 시스템 (Supervisor 패턴)")
    print("Supervisor가 작업을 분석하고 적절한 Agent 선택")
    print("="*60)
    
    # 사용 예시들
    test_cases = [
        "AI 기술 동향을 조사해주세요",
        "인공지능에 대한 보고서를 작성해주세요", 
        "머신러닝 현황 분석",
        "블록체인 기술 관련 문서 작성"
    ]
    
    print("\n📋 테스트 케이스:")
    for i, case in enumerate(test_cases, 1):
        print(f"{i}. {case}")
    
    # 사용자 입력 받기
    user_choice = input(f"\n테스트할 케이스 번호 (1-{len(test_cases)}) 또는 직접 입력: ").strip()
    
    if user_choice.isdigit() and 1 <= int(user_choice) <= len(test_cases):
        user_request = test_cases[int(user_choice) - 1]
    else:
        user_request = user_choice if user_choice else "AI 기술 동향 조사"
    
    # Multi-Agent 시스템 실행
    result = run_multi_agent_system(user_request)
    
    if result:
        print(f"\n✨ 작업이 성공적으로 완료되었습니다!")
        print(f"📊 처리된 메시지 수: {len(result['messages'])}")
    
    return result

if __name__ == "__main__":
    # 직접 실행 시
    result = main()
    
    # Jupyter 노트북에서 실행 시 그래프만 보고 싶다면:
    # app = create_multi_agent_workflow()
    # display(Image(app.get_graph().draw_mermaid_png()))