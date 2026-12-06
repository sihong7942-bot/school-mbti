import streamlit as st
import pandas as pd
from datetime import datetime
from gtts import gTTS
import base64

# ------------------------------------------------------------------------------
# [설정] 본인의 실제 Streamlit 앱 주소
# ------------------------------------------------------------------------------
APP_URL = "https://school-mbti-fsdczapp9zxjgmjwhwny3hc.streamlit.app"

# 1. 페이지 기본 설정 및 브랜딩
st.set_page_config(
    page_title="재미로 하는 MBTI 검사", 
    page_icon="🎈", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. 전문 UI/UX 디자이너 커스텀 CSS
st.markdown("""
<style>
    @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');

    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, sans-serif;
        color: #1e293b;
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
    }
    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 3rem !important;
        max-width: 720px !important;
    }

    /* 상단 타이틀 영역 */
    .title-container {
        text-align: center;
        padding: 10px 0 24px 0;
    }
    .badge-pill {
        display: inline-block;
        background: #e0e7ff;
        color: #4338ca;
        font-size: 0.85rem;
        font-weight: 700;
        padding: 6px 14px;
        border-radius: 999px;
        margin-bottom: 12px;
    }
    .main-title {
        color: #0f172a;
        font-size: 2.4rem;
        font-weight: 800;
        margin-bottom: 8px;
        letter-spacing: -0.8px;
    }
    .sub-title {
        color: #475569;
        font-size: 1.05rem;
        font-weight: 500;
    }

    /* 모던 카드 UI */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.8) !important;
        border-radius: 24px !important;
        padding: 28px 24px !important;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.06), 0 8px 10px -6px rgba(0, 0, 0, 0.04) !important;
        margin-bottom: 20px !important;
    }

    /* 탭 디자인 */
    .stTabs [data-baseweb="tab-list"] {
        background-color: rgba(255, 255, 255, 0.65);
        padding: 6px;
        border-radius: 16px;
        gap: 6px;
        justify-content: center;
        margin-bottom: 20px;
        backdrop-filter: blur(8px);
    }
    .stTabs [data-baseweb="tab"] {
        flex: 1;
        height: 46px;
        border-radius: 12px !important;
        font-size: 0.95rem !important;
        font-weight: 700 !important;
        color: #64748b !important;
        border: none !important;
        transition: all 0.2s ease;
    }
    .stTabs [aria-selected="true"] {
        background-color: #ffffff !important;
        color: #4f46e5 !important;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.06) !important;
    }
    .stTabs [data-baseweb="tab-highlight"] {
        display: none !important;
    }

    /* 입력 필드 라벨 및 인풋 박스 */
    label[data-testid="stWidgetLabel"] p {
        color: #334155 !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
    }
    div[data-baseweb="input"] > div, div[data-baseweb="select"] > div {
        border-radius: 12px !important;
        border-color: #cbd5e1 !important;
        background-color: #f8fafc !important;
        color: #0f172a !important;
    }

    /* 질문 타이틀 */
    .question-badge {
        display: inline-block;
        background-color: #eef2ff;
        color: #4f46e5;
        font-weight: 800;
        font-size: 0.9rem;
        padding: 4px 12px;
        border-radius: 8px;
        margin-bottom: 12px;
    }
    .question-title {
        font-size: 1.45rem;
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 24px;
        line-height: 1.45;
        word-break: keep-all;
    }

    /* 선택지 라디오 버튼 카드형 UX */
    div[role="radiogroup"] {
        gap: 14px;
    }
    div[role="radiogroup"] > label {
        background-color: #f8fafc !important;
        border: 2px solid #e2e8f0 !important;
        padding: 18px 20px !important;
        border-radius: 16px !important;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
        cursor: pointer;
        margin: 0 !important;
    }
    div[role="radiogroup"] > label:hover {
        border-color: #818cf8 !important;
        background-color: #eef2ff !important;
        transform: translateY(-2px);
    }
    div[role="radiogroup"] > label:has(input:checked) {
        border-color: #4f46e5 !important;
        background-color: #eef2ff !important;
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.15) !important;
    }
    div[role="radiogroup"] label p {
        font-size: 1.15rem !important;
        font-weight: 600 !important;
        color: #1e293b !important;
        line-height: 1.45 !important;
        word-break: keep-all;
    }

    /* 버튼 디자인 */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #4f46e5 0%, #3b82f6 100%) !important;
        color: #ffffff !important;
        border-radius: 14px !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        padding: 14px 24px !important;
        border: none !important;
        box-shadow: 0 8px 16px -4px rgba(79, 70, 229, 0.35) !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button[kind="primary"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 20px -4px rgba(79, 70, 229, 0.45) !important;
    }

    .stButton > button[kind="secondary"] {
        background-color: #f1f5f9 !important;
        color: #475569 !important;
        border-radius: 14px !important;
        font-weight: 700 !important;
        font-size: 1.02rem !important;
        padding: 14px 24px !important;
        border: 1px solid #cbd5e1 !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button[kind="secondary"]:hover {
        background-color: #e2e8f0 !important;
        color: #0f172a !important;
    }

    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #4f46e5, #3b82f6) !important;
    }

    /* 결과 리포트 전용 스타일 */
    .report-hero {
        background: linear-gradient(135deg, #eef2ff 0%, #e0e7ff 100%);
        border-radius: 20px;
        padding: 28px 20px;
        text-align: center;
        margin-bottom: 20px;
    }
    .report-mbti {
        color: #4f46e5;
        font-size: 4rem;
        font-weight: 900;
        letter-spacing: 3px;
        margin: 4px 0;
        line-height: 1.1;
    }
    .report-alias {
        color: #1e293b;
        font-size: 1.35rem;
        font-weight: 800;
        margin-bottom: 12px;
    }
    .tag-chip {
        display: inline-block;
        background-color: #ffffff;
        color: #4f46e5;
        font-size: 0.85rem;
        font-weight: 700;
        padding: 5px 12px;
        border-radius: 999px;
        margin: 3px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.04);
    }
    .info-section {
        background-color: #f8fafc;
        border-left: 4px solid #4f46e5;
        border-radius: 12px;
        padding: 16px 18px;
        margin-bottom: 14px;
    }
    .info-section-title {
        font-size: 1.05rem;
        font-weight: 800;
        color: #0f172a;
        margin-bottom: 6px;
    }
    .info-section-text {
        font-size: 0.96rem;
        color: #334155;
        line-height: 1.6;
        margin: 0;
        word-break: keep-all;
    }
</style>
""", unsafe_allow_html=True)

# 3. 구글 시트 연동 모듈
COLUMNS = ["검사일시", "이름", "세부 식별정보", "비밀번호", "구분", "E/I", "S/N", "T/F", "J/P", "최종 MBTI"]

def get_gsheet_connection():
    try:
        from streamlit_gsheets import GSheetsConnection
        return st.connection("gsheets", type=GSheetsConnection)
    except Exception:
        return None

def load_group_data(group: str) -> pd.DataFrame:
    conn = get_gsheet_connection()
    if conn is not None:
        try:
            df = conn.read(worksheet=group, ttl=5)
            if df is None or df.empty:
                return pd.DataFrame(columns=COLUMNS)
            df = df.dropna(how="all")
            if "비밀번호" in df.columns:
                df["비밀번호"] = df["비밀번호"].astype(str).str.replace(r"\.0$", "", regex=True).str.zfill(4)
            return df
        except Exception:
            pass

    if "sheet_data" not in st.session_state:
        st.session_state.sheet_data = {
            "학생": pd.DataFrame(columns=COLUMNS),
            "학부모": pd.DataFrame(columns=COLUMNS),
            "교직원": pd.DataFrame(columns=COLUMNS)
        }
    return st.session_state.sheet_data[group]

def save_to_google_sheet(group, name, detail_info, password, mbti_type, scores):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_row = pd.DataFrame([{
        "검사일시": now,
        "이름": name,
        "세부 식별정보": detail_info,
        "비밀번호": str(password).zfill(4),
        "구분": group,
        "E/I": scores['EI'],
        "S/N": scores['SN'],
        "T/F": scores['TF'],
        "J/P": scores['JP'],
        "최종 MBTI": mbti_type
    }])

    conn = get_gsheet_connection()
    if conn is not None:
        try:
            existing_df = load_group_data(group)
            updated_df = pd.concat([existing_df, new_row], ignore_index=True)
            conn.update(worksheet=group, data=updated_df)
            st.cache_data.clear()
            return True
        except Exception as e:
            st.error(f"구글 시트 저장 오류: {e}")
            st.stop()

    if "sheet_data" not in st.session_state:
        st.session_state.sheet_data = {
            "학생": pd.DataFrame(columns=COLUMNS),
            "학부모": pd.DataFrame(columns=COLUMNS),
            "교직원": pd.DataFrame(columns=COLUMNS)
        }
    st.session_state.sheet_data[group] = pd.concat([st.session_state.sheet_data[group], new_row], ignore_index=True)
    return False

# 4. 16가지 MBTI 유형별 심층 해설 데이터베이스
MBTI_DESC = {
    "ISTJ": {
        "alias": "빈틈없는 원칙주의 해결사",
        "tags": ["#책임감끝판왕", "#계획대로착착", "#신뢰의아이콘"],
        "summary": "한번 맡은 일은 끝까지 정확하게 해내는 성실파입니다. 뜬구름 잡는 이야기보다 명확한 사실과 검증된 데이터를 신뢰하며, 질서와 규칙이 잘 지켜질 때 가장 큰 안정감을 느낍니다.",
        "strength": "뛰어난 집중력과 꼼꼼함으로 실수가 적으며, 약속과 마감 기한을 철저히 지킵니다.",
        "comm_tip": "갑작스러운 일정 변경이나 두루뭉술한 지시는 스트레스를 줍니다. 반면, 상대방이 감정적인 위로를 원할 때는 해결책보다 먼저 '많이 속상했겠다'라고 공감 한마디를 건네보세요.",
        "match": "ESFP, ESTP (나의 신중함에 활력을 불어넣어 주는 유형)"
    },
    "ISFJ": {
        "alias": "따뜻한 배려의 수호천사",
        "tags": ["#세심한관찰력", "#조용한헌신", "#갈등평화주의자"],
        "summary": "주변 사람들의 표정과 기분을 세심하게 살피고 챙기는 따뜻한 조력자입니다. 겉으로 드러나지 않아도 묵묵히 자기 역할을 다하며, 모두가 편안하고 조화로운 분위기를 만드는 데 탁월합니다.",
        "strength": "인내심이 강하고 상대방의 이야기를 진심으로 경청해 주변에 늘 믿고 의지하는 사람이 많습니다.",
        "comm_tip": "남을 배려하느라 정작 본인의 힘든 점을 참다가 한 번에 지칠 수 있습니다. 거절해야 할 때는 정중하지만 분명하게 내 의견을 표현하는 연습을 해보세요.",
        "match": "ESFP, ESTP (나의 배려에 밝은 에너지로 보답해 주는 유형)"
    },
    "INFJ": {
        "alias": "통찰력 깊은 이상주의 조언자",
        "tags": ["#깊은공감능력", "#의미탐구자", "#조용한카리스마"],
        "summary": "사람의 내면과 상황의 본질을 꿰뚫어 보는 통찰력이 뛰어납니다. 단순한 성과보다 '왜 이 일을 해야 하는가'에 대한 가치와 의미를 중요시하며, 주변 사람들이 올바른 방향으로 성장하도록 돕습니다.",
        "strength": "타인의 감정을 깊이 이해하면서도 미래를 내다보는 기획력과 창의적인 문제 해결력을 갖추고 있습니다.",
        "comm_tip": "혼자만의 생각에 깊이 잠기거나 완벽주의로 스스로를 피곤하게 만들 때가 있습니다. 머릿속의 좋은 아이디어를 주변 사람들과 가볍게 나누며 현실화해 보세요.",
        "match": "ENFP, ENTP (내 깊은 생각을 흥미롭게 들어주고 넓혀주는 유형)"
    },
    "INTJ": {
        "alias": "치밀한 전략가형 완벽주의자",
        "tags": ["#큰그림설계자", "#논리적분석", "#독립적탐구가"],
        "summary": "문제의 핵심을 빠르게 파악하고 가장 효율적인 해결 시스템을 설계하는 전략가입니다. 관습에 얽매이지 않고 '더 나은 방법'을 끊임없이 탐구하며, 목표를 세우면 흔들림 없이 추진합니다.",
        "strength": "복잡한 상황에서도 감정에 휘둘리지 않고 객관적이고 합리적인 대안을 제시합니다.",
        "comm_tip": "효율과 논리를 중시하다 보니 본의 아니게 차갑거나 직설적이라는 오해를 받을 수 있습니다. 대화할 때 상대의 노력을 먼저 인정해 주면 훨씬 부드럽게 소통할 수 있습니다.",
        "match": "ENFP, ENTP (나의 전략에 신선한 영감을 더해주는 유형)"
    },
    "ISTP": {
        "alias": "만능 재주꾼 현실 해결사",
        "tags": ["#쿨한관찰자", "#위기대처능력", "#효율중시"],
        "summary": "불필요한 말보다 행동과 결과로 보여주는 실용주의자입니다. 도구, 원리, 구조를 빠르게 이해하며, 돌발 상황이 터져도 당황하지 않고 가장 현실적이고 빠른 해결책을 찾아냅니다.",
        "strength": "상황 적응력이 뛰어나고 객관적인 시선을 유지하며, 최소한의 노력으로 최대의 효율을 냅니다.",
        "comm_tip": "간섭받거나 장황한 설명을 듣는 것을 답답해합니다. 상대방과 소통할 때는 핵심만 간결하게 전달하되, 가끔은 내 속마음과 고마움을 말로 표현해 보세요.",
        "match": "ESFJ, ESTJ (나의 자유로움을 존중하며 세심하게 챙겨주는 유형)"
    },
    "ISFP": {
        "alias": "온화한 감성 예술가",
        "tags": ["#자유로운영혼", "#현재를즐기는자", "#따뜻한감수성"],
        "summary": "자기만의 색깔과 감성이 뚜렷하면서도 타인에게 강요하지 않는 온화한 성품입니다. 경쟁보다는 현재의 평화와 소소한 행복을 소중히 여기며, 누구와도 편하게 어울리는 유연함을 지녔습니다.",
        "strength": "편견 없이 상대를 있는 그대로 받아들이며, 예술적·감각적인 센스가 뛰어납니다.",
        "comm_tip": "갈등을 피하려다 결정을 미루거나 속마음을 숨기는 경향이 있습니다. 의견 차이가 생겼을 때 피하지 않고 차분히 내 생각을 이야기하면 관계가 더욱 단단해집니다.",
        "match": "ENFJ, ESFJ (나의 감성을 이해하고 따뜻하게 이끌어주는 유형)"
    },
    "INFP": {
        "alias": "진정성 있는 따뜻한 몽상가",
        "tags": ["#가치중심", "#풍부한상상력", "#진심어린공감"],
        "summary": "내면의 신념과 진정성을 가장 소중히 여기는 이상주의자입니다. 겉으로는 조용해 보이지만 마음속에는 풍부한 상상력과 열정이 가득하며, 타인의 아픔에 진심으로 귀 기울입니다.",
        "strength": "창의적인 아이디어가 풍부하고, 자신이 옳다고 믿는 가치나 소중한 사람을 위해 헌신합니다.",
        "comm_tip": "상대의 사소한 말에도 깊이 고민하거나 상처받기 쉽습니다. 모든 일을 내 탓으로 돌리지 말고, 때로는 객관적인 사실과 감정을 분리해 바라보는 여유를 가져보세요.",
        "match": "ENFJ, ENTJ (나의 꿈을 응원하고 현실로 이끌어주는 유형)"
    },
    "INTP": {
        "alias": "호기심 많은 논리적 사색가",
        "tags": ["#원리탐구왕", "#지적호기심", "#유연한사고"],
        "summary": "'왜 그럴까?'라는 질문을 멈추지 않는 지적 탐구가입니다. 기존의 틀이나 권위보다 논리적 타당성을 중요하게 여기며, 복잡한 개념을 분석하고 새로운 아이디어를 연결하는 데 탁월합니다.",
        "strength": "편견 없는 열린 사고로 남들이 보지 못하는 허점을 찾아내고 독창적인 해법을 제시합니다.",
        "comm_tip": "머릿속으로 완벽히 정리되기 전까지 말이나 행동을 아끼는 편입니다. 주변 사람들에게 현재 진행 상황이나 내 생각의 과정을 조금씩 공유해 주면 오해를 줄일 수 있습니다.",
        "match": "ENTJ, ESTJ (나의 아이디어를 체계적으로 실현해 주는 유형)"
    },
    "ESTP": {
        "alias": "에너지 넘치는 행동파 모험가",
        "tags": ["#즉각실행력", "#분위기메이커", "#현실감각최고"],
        "summary": "백 번 고민하기보다 일단 부딪혀 보며 답을 찾는 실행력의 소유자입니다. 유머 감각이 뛰어나고 주변 상황을 빠르게 파악해 어떤 자리에서도 유쾌한 분위기를 만들어냅니다.",
        "strength": "순발력과 문제 해결 능력이 탁월하며, 스트레스 상황에서도 긍정적인 에너지를 잃지 않습니다.",
        "comm_tip": "빠른 진행을 선호하다 보니 신중한 사람들의 속도가 답답하게 느껴질 수 있습니다. 중요한 결정을 내릴 때는 한 템포 쉬어가며 장기적인 계획을 함께 점검해 보세요.",
        "match": "ISFJ, ISTJ (나의 추진력에 안정감과 꼼꼼함을 더해주는 유형)"
    },
    "ESFP": {
        "alias": "유쾌한 긍정 에너지 스타",
        "tags": ["#인간비타민", "#즐거움전도사", "#뛰어난친화력"],
        "summary": "사람들과 어울리며 즐거움을 나누는 것에서 에너지를 얻는 분위기 메이커입니다. 낙천적이고 표현력이 풍부해 주변 사람들을 금세 미소 짓게 만드는 매력이 있습니다.",
        "strength": "낯선 환경에도 금방 적응하며, 팀의 사기를 높이고 활기찬 소통을 이끌어냅니다.",
        "comm_tip": "즐거운 일에 집중하다 보면 마감 기한이나 세부 계획을 놓칠 수 있습니다. 해야 할 일의 우선순위를 간단히 메모하는 습관만 더해도 완벽한 성과를 낼 수 있습니다.",
        "match": "ISTJ, ISFJ (나의 자유분방함을 든든하게 받쳐주는 유형)"
    },
    "ENFP": {
        "alias": "열정 가득한 아이디어 뱅크",
        "tags": ["#상상력폭발", "#공감형리더", "#새로운도전"],
        "summary": "호기심과 열정이 넘치며 사람들에게 긍정적인 영감을 주는 스타일입니다. 틀에 박힌 일상보다 새로운 시도와 의미 있는 대화를 즐기며, 상대의 장점을 기가 막히게 찾아내 칭찬합니다.",
        "strength": "풍부한 창의력과 뛰어난 소통 능력으로 다양한 사람들을 하나로 연결하는 힘이 있습니다.",
        "comm_tip": "하고 싶은 일이 많아 이것저것 동시에 벌이다가 마무리가 버거워질 수 있습니다. 가장 중요한 한두 가지에 집중해 끝을 맺는 연습을 하면 성취감이 배가 됩니다.",
        "match": "INFJ, INTJ (나의 반짝이는 아이디어를 깊이 있게 정리해 주는 유형)"
    },
    "ENTP": {
        "alias": "유쾌한 발명가형 토론가",
        "tags": ["#두뇌회전최고", "#틀깨기전문", "#재치만점"],
        "summary": "기존의 방식을 뒤집어 보고 새로운 가능성을 탐색하는 혁신가입니다. 재치 있는 입담과 날카로운 논리로 대화를 주도하며, 어려운 난제도 재미있는 게임처럼 즐기며 풀어냅니다.",
        "strength": "다방면에 지식이 풍부하고 고정관념을 깬 창의적인 대안을 누구보다 빠르게 제시합니다.",
        "comm_tip": "아이디어를 주고받는 토론을 즐기지만, 상대방은 이를 반박이나 공격으로 받아들일 수 있습니다. 대화할 때 상대의 감정에 먼저 동의해 주면 최고의 설득력을 발휘합니다.",
        "match": "INFJ, INTJ (나의 거침없는 아이디어를 차분히 받아주는 유형)"
    },
    "ESTJ": {
        "alias": "추진력 최고 현실적 리더",
        "tags": ["#체계적관리", "#명확한기준", "#강력한실행력"],
        "summary": "목표가 정해지면 자원과 일정을 체계적으로 조직해 확실한 결과를 만들어내는 리더입니다. 규칙과 원칙을 중시하며, 불분명한 상황을 명확하게 정리하는 데 탁월한 능력을 발휘합니다.",
        "strength": "책임감이 강하고 결단력이 빨라 조직이나 모임이 흔들리지 않고 목표를 달성하도록 이끕니다.",
        "comm_tip": "옳고 그름을 분명히 따지다 보니 주변 사람들이 위축될 수 있습니다. 지시나 피드백을 줄 때 '수고했다'는 따뜻한 격려를 곁들이면 신뢰가 더욱 깊어집니다.",
        "match": "ISFP, ISTP (나의 추진력에 유연함과 여유를 선물해 주는 유형)"
    },
    "ESFJ": {
        "alias": "다정다감한 화합의 리더",
        "tags": ["#인간관계달인", "#세심한챙김", "#공동체중심"],
        "summary": "주변 사람들을 살뜰히 챙기고 공동체의 화합을 이끄는 따뜻한 소통가입니다. 소외되는 사람 없이 모두가 어울릴 수 있도록 분위기를 살피며, 약속과 협력을 무엇보다 소중히 여깁니다.",
        "strength": "공감 능력과 현실 감각을 동시에 갖추어 실질적인 도움과 정서적 지지를 함께 제공합니다.",
        "comm_tip": "주변의 시선이나 평가에 신경을 많이 써서 정작 본인의 욕구를 뒤로 미룰 때가 있습니다.
