import streamlit as st
from collections import defaultdict

# 1. 교구 데이터베이스 정의 (확장된 키워드 포함)
tools_db = [
    {
        "name": "수 모형",
        "keywords": ["덧셈", "뺄셈", "더하기", "빼기", "수의 크기", "받아올림", "받아내림",
                     "연산", "자릿수", "일의 자리", "십의 자리", "백의 자리", "계산", "숫자", "수"],
        "description": "기본적인 연산 원리와 자릿수 개념을 익히는데 좋습니다."
    },
    {
        "name": "칠교판",
        "keywords": ["도형", "넓이", "삼각형", "사각형", "모양", "채우기", "기하",
                     "조각", "퍼즐", "평면도형", "직사각형", "정사각형", "모양 만들기"],
        "description": "도형의 감각과 공간 지각 능력을 키우는데 효과적입니다."
    },
    {
        "name": "분수 막대",
        "keywords": ["분수", "단위분수", "크기 비교", "전체와 부분", "나눗셈", "나누기",
                     "분자", "분모", "진분수", "가분수", "대분수", "분수의 덧셈", "분수의 뺄셈",
                     "통분", "약분"],
        "description": "추상적인 분수 개념을 시각적으로 이해할 수 있습니다."
    },
    {
        "name": "도형판 (지오보드)",
        "keywords": ["다각형", "꼭짓점", "변", "둘레", "넓이", "대칭", "선대칭", "점대칭",
                     "오각형", "육각형", "각", "각도", "도형의 성질"],
        "description": "도형의 성질을 탐구하고 다양한 모양을 만들어볼 수 있습니다."
    },
    {
        "name": "시계",
        "keywords": ["시각", "시간", "시침", "분침", "몇 시", "달력", "초침",
                     "오전", "오후", "1시간", "30분", "하루", "분", "초"],
        "description": "시간의 흐름과 시계 보는 법을 학습할 수 있습니다."
    },
    {
        "name": "쌓기나무",
        "keywords": ["입체도형", "위에서 본 모양", "앞에서 본 모양", "옆에서 본 모양",
                     "개수", "공간", "블록", "정육면체", "직육면체", "쌓기", "층"],
        "description": "3차원 공간 감각과 입체 도형의 성질을 파악합니다."
    }
]

# 2. 개선된 추천 함수 정의
def recommend_tool(text):
    """
    텍스트 기반으로 교구를 추천하고 관련성 점수를 계산합니다.

    Args:
        text: 사용자 입력 텍스트

    Returns:
        관련성이 높은 순서로 정렬된 (교구, 점수, 매칭된 키워드) 튜플 리스트
    """
    if not text:
        return []

    # 텍스트 전처리
    text = text.strip().lower()

    recommendations = []

    for tool in tools_db:
        matched_keywords = []
        score = 0

        # 각 키워드 확인
        for keyword in tool["keywords"]:
            if keyword in text:
                matched_keywords.append(keyword)
                score += 1

        # 매칭된 키워드가 있으면 추천 목록에 추가
        if score > 0:
            recommendations.append({
                "tool": tool,
                "score": score,
                "matched_keywords": matched_keywords,
                "relevance_percent": min(100, int((score / len(tool["keywords"])) * 100))
            })

    # 점수(매칭 키워드 개수)에 따라 내림차순 정렬
    recommendations.sort(key=lambda x: x["score"], reverse=True)

    return recommendations

# 3. UI 레이아웃 구성
st.title("🧮 매쓰캔버스 AI 교구 추천기")
st.write("수학 문제 지문을 입력하면 가장 적합한 교구를 추천해 드립니다.")

# 입력창
user_input = st.text_area(
    "문제 내용을 입력하세요:",
    height=150,
    placeholder="예: 분수의 크기를 비교하는 문제를 내고 싶어.\n예: 삼각형과 사각형으로 모양을 만드는 활동을 하고 싶어."
)

if st.button("교구 추천받기"):
    if user_input:
        results = recommend_tool(user_input)

        if results:
            st.success(f"총 {len(results)}개의 교구를 찾았습니다!")

            # 가장 관련성이 높은 교구 강조
            if len(results) > 1 and results[0]["score"] > results[1]["score"]:
                st.info(f"💡 **'{results[0]['tool']['name']}'**이(가) 가장 적합합니다!")

            for idx, item in enumerate(results, 1):
                tool = item["tool"]
                score = item["score"]
                matched = item["matched_keywords"]
                relevance = item["relevance_percent"]

                # 순위 표시 (1위는 🥇, 2위는 🥈, 3위는 🥉)
                rank_emoji = ["🥇", "🥈", "🥉"][idx-1] if idx <= 3 else f"{idx}."

                with st.expander(f"{rank_emoji} {tool['name']} (관련도: {relevance}%)", expanded=(idx==1)):
                    st.write(f"**매칭된 키워드 ({score}개):** {', '.join(matched)}")
                    st.write(f"**설명:** {tool['description']}")

                    # 관련도 프로그레스 바
                    st.progress(relevance / 100)
        else:
            st.info("💭 딱 맞는 교구를 찾지 못했어요. '도형', '분수', '덧셈' 같은 핵심 단어를 포함해 보세요.")

            # 사용 가능한 키워드 힌트
            with st.expander("📚 사용 가능한 키워드 보기"):
                for tool in tools_db:
                    st.write(f"**{tool['name']}:** {', '.join(tool['keywords'][:5])}...")
    else:
        st.warning("내용을 입력해 주세요!")

# 4. 사이드바에 도움말 추가
with st.sidebar:
    st.header("📖 사용 방법")
    st.markdown("""
    1. 수학 문제나 학습 내용을 입력하세요
    2. 핵심 키워드를 포함하면 더 정확해요
    3. 여러 교구가 추천될 수 있습니다

    **예시 입력:**
    - "분수의 크기를 비교해요"
    - "시계를 보고 시간을 읽어요"
    - "쌓기나무로 모양을 만들어요"
    """)

    st.header("🎯 지원 교구")
    for tool in tools_db:
        st.write(f"• {tool['name']}")
