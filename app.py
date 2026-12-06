import streamlit as st
import pandas as pd
from datetime import datetime
from gtts import gTTS
import base64
import gspread
from google.oauth2.service_account import Credentials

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

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.8) !important;
        border-radius: 24px !important;
        padding: 28px 24px !important;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.06), 0 8px 10px -6px rgba(0, 0, 0, 0.04) !important;
        margin-bottom: 20px !important;
    }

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

# 3. 구글 시트 직접 연동 모듈 (gspread 사용)
COLUMNS = ["검사일시", "이름", "세부 식별정보", "비밀번호", "구분", "E/I", "S/N", "T/F", "J/P", "최종 MBTI"]

def get_gspread_spreadsheet():
    if "connections" not in st.secrets or "gsheets" not in st.secrets["connections"]:
        return None
    gs_cfg = dict(st.secrets["connections"]["gsheets"])
    spreadsheet_url = gs_cfg.get("spreadsheet", "")
    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]
    creds = Credentials.from_service_account_info(gs_cfg, scopes=scopes)
    gc = gspread.authorize(creds)
    return gc.open_by_url(spreadsheet_url)

def load_group_data(group: str) -> pd.DataFrame:
    try:
        sh = get_gspread_spreadsheet()
        if sh is not None:
            ws = sh.worksheet(group)
            records = ws.get_all_records()
            if not records:
                return pd.DataFrame(columns=COLUMNS)
            df = pd.DataFrame(records)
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
    pw_str = str(password).zfill(4)
    row_values = [
        now,
        name,
        detail_info,
        f"'{pw_str}",
        group,
        scores['EI'],
        scores['SN'],
        scores['TF'],
        scores['JP'],
        mbti_type
    ]

    try:
        sh = get_gspread_spreadsheet()
        if sh is not None:
            ws = sh.worksheet(group)
            ws.append_row(row_values, value_input_option="USER_ENTERED")
            return True
    except Exception as e:
        st.error(f"구글 시트 저장 오류 ({type(e).__name__}): {e}")
        st.stop()

    new_row = pd.DataFrame([{
        "검사일시": now,
        "이름": name,
        "세부 식별정보": detail_info,
        "비밀번호": pw_str,
        "구분": group,
        "E/I": scores['EI'],
        "S/N": scores['SN'],
        "T/F": scores['TF'],
        "J/P": scores['JP'],
        "최종 MBTI": mbti_type
    }])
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
        "comm_tip": "주변의 시선이나 평가에 신경을 많이 써서 정작 본인의 욕구를 뒤로 미룰 때가 있습니다. 다른 사람의 기분만큼 나의 마음도 소중히 돌보는 시간을 꼭 챙기세요.",
        "match": "ISFP, ISTP (나의 세심한 배려를 부담 없이 편하게 받아주는 유형)"
    },
    "ENFJ": {
        "alias": "사람을 성장시키는 따뜻한 리더",
        "tags": ["#긍정영향력", "#탁월한소통", "#성장조력자"],
        "summary": "타인의 잠재력을 믿고 이끌어주는 카리스마 넘치는 조력자입니다. 진심 어린 말과 열정으로 주변 사람들에게 동기를 부여하며, 모두가 함께 성장하는 방향을 모색합니다.",
        "strength": "뛰어난 공감 능력과 조직력을 바탕으로 갈등을 조율하고 팀워크를 극대화합니다.",
        "comm_tip": "타인을 돕는 일에 에너지를 쏟다가 정작 본인이 번아웃에 빠질 수 있습니다. 모든 문제를 혼자 짊어지려 하지 말고 주변 사람들에게 역할을 나누어 보세요.",
        "match": "INFP, ISFP (나의 진심을 깊이 이해하고 따뜻하게 지지해 주는 유형)"
    },
    "ENTJ": {
        "alias": "비전을 실현하는 대담한 지휘관",
        "tags": ["#목표달성머신", "#전략적결단", "#카리스마리더"],
        "summary": "장기적인 비전을 세우고 사람들과 자원을 이끌어 목표를 성취하는 타고난 리더입니다. 비효율을 과감히 개선하고 도전을 두려워하지 않으며, 성장을 향한 열정이 대단합니다.",
        "strength": "냉철한 판단력과 강력한 추진력으로 어려운 프로젝트도 성공으로 이끕니다.",
        "comm_tip": "성과와 속도를 중시하다 보면 주변 사람들의 감정적 속도를 놓칠 수 있습니다. 때로는 결과보다 과정에서의 노력을 칭찬해 주면 팀원들이 진심으로 따르게 됩니다.",
        "match": "INFP, INTP (나의 추진력에 깊은 통찰과 창의성을 더해주는 유형)"
    }
}

# 5. URL 파라미터 확인
query_params = st.query_params
role_param = query_params.get("role", "all")

role_map = {
    "student": "학생",
    "parent": "학부모",
    "staff": "교직원"
}
reverse_role_map = {
    "학생": "student",
    "학부모": "parent",
    "교직원": "staff"
}
target_group = role_map.get(role_param, None)

# 6. TTS 음성 재생 함수
def play_tts(text):
    try:
        tts = gTTS(text=text, lang='ko')
        tts.save("temp_voice.mp3")
        with open("temp_voice.mp3", "rb") as f:
            audio_bytes = f.read()
        b64 = base64.b64encode(audio_bytes).decode()
        audio_html = f'<audio autoplay="true"><source src="data:audio/mp3;base64,{b64}" type="audio/mp3"></audio>'
        st.markdown(audio_html, unsafe_allow_html=True)
    except Exception:
        pass

# 7. 결과 리포트 카드 렌더링 함수
def render_mbti_report(user_name, detail_info, mbti_type, score_dict=None, exam_date=None):
    desc = MBTI_DESC.get(mbti_type, MBTI_DESC["ISTJ"])
    tags_html = "".join([f"<span class='tag-chip'>{t}</span>" for t in desc["tags"]])
    
    st.markdown(
        f"<div class='report-hero'>"
        f"<span class='badge-pill'>✨ {user_name} ({detail_info}) 님의 유형 리포트</span>"
        f"<div class='report-mbti'>{mbti_type}</div>"
        f"<div class='report-alias'>“{desc['alias']}”</div>"
        f"<div>{tags_html}</div>"
        f"</div>",
        unsafe_allow_html=True
    )

    if score_dict:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("에너지 방향", score_dict.get("EI", ""))
        c2.metric("인식 방식", score_dict.get("SN", ""))
        c3.metric("판단 기준", score_dict.get("TF", ""))
        c4.metric("생활 양식", score_dict.get("JP", ""))
        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

    st.markdown(
        f"<div class='info-section'>"
        f"<div class='info-section-title'>🧠 나는 어떤 사람일까?</div>"
        f"<p class='info-section-text'>{desc['summary']}</p>"
        f"</div>"
        f"<div class='info-section' style='border-left-color: #10b981;'>"
        f"<div class='info-section-title'>💎 나의 핵심 강점</div>"
        f"<p class='info-section-text'>{desc['strength']}</p>"
        f"</div>"
        f"<div class='info-section' style='border-left-color: #f59e0b;'>"
        f"<div class='info-section-title'>🤝 다른 사람과 더 잘 소통하는 팁</div>"
        f"<p class='info-section-text'>{desc['comm_tip']}</p>"
        f"</div>"
        f"<div class='info-section' style='border-left-color: #ec4899;'>"
        f"<div class='info-section-title'>💞 나와 시너지가 좋은 유형</div>"
        f"<p class='info-section-text'>{desc['match']}</p>"
        f"</div>",
        unsafe_allow_html=True
    )
    if exam_date:
        st.caption(f"📅 검사 일시: {exam_date}")

# 8. 대상별 12개 정밀 문항 DB
QUESTION_DB = {
    "학생": [
        {"id": 0, "q": "주말에 쉬는 날, 나는?", "a": "친구들과 밖에서 노는 게 좋다", "b": "집에서 혼자 쉬는 게 좋다", "type_a": "E", "type_b": "I"},
        {"id": 1, "q": "새 학기 첫날, 나는?", "a": "먼저 옆 친구에게 말을 건다", "b": "누가 말을 걸어 주길 기다린다", "type_a": "E", "type_b": "I"},
        {"id": 2, "q": "힘들 때 기운을 얻는 방법은?", "a": "사람들과 이야기하며 푼다", "b": "혼자만의 시간을 가지며 푼다", "type_a": "E", "type_b": "I"},
        {"id": 3, "q": "새로운 것을 배울 때, 나는?", "a": "구체적인 예시와 사실이 좋다", "b": "전체 개념과 원리가 궁금하다", "type_a": "S", "type_b": "N"},
        {"id": 4, "q": "구름을 보면, 나는?", "a": "'오늘 비가 오려나?' 생각한다", "b": "'저 구름은 용처럼 생겼네!' 상상한다", "type_a": "S", "type_b": "N"},
        {"id": 5, "q": "설명서가 있는 조립 장난감을 받으면?", "a": "설명서 순서대로 차근차근 만든다", "b": "대충 보고 내 방식대로 만들어 본다", "type_a": "S", "type_b": "N"},
        {"id": 6, "q": "친구가 고민을 털어놓으면, 나는?", "a": "해결 방법을 알려 준다", "b": "먼저 마음을 공감해 준다", "type_a": "T", "type_b": "F"},
        {"id": 7, "q": "모둠 활동에서 의견이 갈리면?", "a": "더 논리적인 의견을 따라야 한다", "b": "모두의 기분이 상하지 않는 게 중요하다", "type_a": "T", "type_b": "F"},
        {"id": 8, "q": "칭찬을 들을 때 더 기분 좋은 말은?", "a": "'너 정말 똑똑하다!'", "b": "'너 정말 착하다!'", "type_a": "T", "type_b": "F"},
        {"id": 9, "q": "시험 공부를 할 때, 나는?", "a": "계획표를 세우고 그대로 한다", "b": "그날 기분에 따라 유연하게 한다", "type_a": "J", "type_b": "P"},
        {"id": 10, "q": "여행을 갈 때, 나는?", "a": "일정을 미리 꼼꼼히 짜 둔다", "b": "가서 끌리는 대로 다닌다", "type_a": "J", "type_b": "P"},
        {"id": 11, "q": "내 책상(방)의 상태는?", "a": "물건이 늘 정해진 자리에 있다", "b": "조금 어질러져도 어디 있는지 안다", "type_a": "J", "type_b": "P"},
    ],
    "교직원": [
        {"id": 0, "q": "연수나 회식이 끝난 뒤, 나는?", "a": "사람들과 더 어울리며 에너지를 얻는다", "b": "빨리 집에 가서 조용히 쉬고 싶다", "type_a": "E", "type_b": "I"},
        {"id": 1, "q": "새 학교에 발령받은 첫 주, 나는?", "a": "먼저 다가가 동료들에게 인사를 건넨다", "b": "분위기를 천천히 살피며 적응한다", "type_a": "E", "type_b": "I"},
        {"id": 2, "q": "퇴근 후 지친 하루를 푸는 방법은?", "a": "가족·지인과 이야기하며 푼다", "b": "혼자만의 시간을 가지며 푼다", "type_a": "E", "type_b": "I"},
        {"id": 3, "q": "수업을 준비할 때, 나는?", "a": "검증된 자료와 구체적인 예시를 활용한다", "b": "새로운 아이디어나 융합 수업을 시도한다", "type_a": "S", "type_b": "N"},
        {"id": 4, "q": "새 교육 정책 안내를 받으면?", "a": "세부 시행 절차와 일정이 먼저 궁금하다", "b": "정책의 취지와 앞으로의 방향이 먼저 궁금하다", "type_a": "S", "type_b": "N"},
        {"id": 5, "q": "반복되는 업무를 처리할 때, 나는?", "a": "기존 매뉴얼대로 정확하게 처리한다", "b": "더 나은 방법이 없을지 고민해 본다", "type_a": "S", "type_b": "N"},
        {"id": 6, "q": "학생 간 갈등을 지도할 때, 먼저 보는 것은?", "a": "사실관계와 학교 규정", "b": "학생들의 감정과 입장", "type_a": "T", "type_b": "F"},
        {"id": 7, "q": "동료의 업무에 의견을 줄 때, 나는?", "a": "문제점을 분명하고 명확하게 말한다", "b": "상처받지 않도록 부드럽게 돌려 말한다", "type_a": "T", "type_b": "F"},
        {"id": 8, "q": "중요한 결정을 내릴 때의 기준은?", "a": "원칙과 공정성", "b": "관계와 구성원의 상황", "type_a": "T", "type_b": "F"},
        {"id": 9, "q": "학기 계획을 세울 때, 나는?", "a": "학기 초에 미리 세세하게 계획한다", "b": "큰 틀만 정하고 상황에 맞춰 조정한다", "type_a": "J", "type_b": "P"},
        {"id": 10, "q": "마감이 있는 업무는?", "a": "미리미리 끝내 두어야 마음이 편하다", "b": "마감이 다가올 때 집중력이 올라간다", "type_a": "J", "type_b": "P"},
        {"id": 11, "q": "갑자기 학사 일정이 바뀌면?", "a": "계획이 틀어져 불편하다", "b": "금방 적응하고 새로 맞춘다", "type_a": "J", "type_b": "P"},
    ],
    "학부모": [
        {"id": 0, "q": "학부모 모임이나 학교 행사가 있으면?", "a": "적극적으로 참여하는 편이다", "b": "꼭 필요할 때만 참여하는 편이다", "type_a": "E", "type_b": "I"},
        {"id": 1, "q": "쉬는 날, 나는?", "a": "사람들을 만나거나 밖에 나가고 싶다", "b": "집에서 조용히 쉬고 싶다", "type_a": "E", "type_b": "I"},
        {"id": 2, "q": "스트레스를 받을 때, 나는?", "a": "누군가와 이야기하며 푼다", "b": "혼자 생각을 정리하며 푼다", "type_a": "E", "type_b": "I"},
        {"id": 3, "q": "자녀와 대화할 때, 주로 나누는 이야기는?", "a": "오늘 있었던 일을 구체적으로", "b": "꿈과 미래, 상상에 관한 이야기", "type_a": "S", "type_b": "N"},
        {"id": 4, "q": "가족 여행지를 고를 때, 나는?", "a": "후기가 검증된 익숙한 곳", "b": "가 보지 않은 새로운 곳", "type_a": "S", "type_b": "N"},
        {"id": 5, "q": "새 가전제품을 샀을 때, 나는?", "a": "설명서를 먼저 꼼꼼히 읽는다", "b": "일단 이것저것 눌러 보며 익힌다", "type_a": "S", "type_b": "N"},
        {"id": 6, "q": "자녀의 성적이 떨어졌을 때, 나는?", "a": "원인을 분석하고 해결책을 함께 찾는다", "b": "먼저 속상한 마음을 위로해 준다", "type_a": "T", "type_b": "F"},
        {"id": 7, "q": "자녀들이 서로 다툴 때, 나는?", "a": "누가 잘못했는지 따져서 정리한다", "b": "서로의 감정을 먼저 들어 준다", "type_a": "T", "type_b": "F"},
        {"id": 8, "q": "가족의 일을 결정할 때의 기준은?", "a": "합리적인 근거와 효율", "b": "가족 모두의 기분과 만족", "type_a": "T", "type_b": "F"},
        {"id": 9, "q": "주말 계획은?", "a": "미리 정해 두는 편이다", "b": "그날 상황 보고 정하는 편이다", "type_a": "J", "type_b": "P"},
        {"id": 10, "q": "장을 볼 때, 나는?", "a": "살 목록을 미리 적어 간다", "b": "가서 보고 필요한 걸 고른다", "type_a": "J", "type_b": "P"},
        {"id": 11, "q": "집안일을 할 때, 나는?", "a": "정해진 순서와 요일대로 한다", "b": "눈에 띄거나 생각날 때 한다", "type_a": "J", "type_b": "P"},
    ]
}

# 9. 세션 상태 초기화
if 'step' not in st.session_state:
    st.session_state.step = 1
    st.session_state.current_q = 0
    st.session_state.user_info = {}
    st.session_state.answers = {}
    st.session_state.result_mbti = None
    st.session_state.result_scores = None
if 'admin_auth' not in st.session_state:
    st.session_state.admin_auth = False

# 상단 헤더 영역
st.markdown("""
<div class='title-container'>
    <div class='badge-pill'>✨ 1분 완성 성격유형 & 소통 가이드</div>
    <div class='main-title'>🎈 재미로 하는 MBTI</div>
    <div class='sub-title'>나를 이해하고 서로의 다름을 알아가는 시간!</div>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📝 MBTI 검사하기", "🔍 내 결과 조회하기", "📊 관리자 대시보드"])

# ==============================================================================
# TAB 1: MBTI 검사하기
# ==============================================================================
with tab1:
    if st.session_state.step == 1:
        with st.container(border=True):
            st.markdown("#### 📋 기본 정보 입력")
            st.caption("검사 결과 저장 및 추후 조회를 위해 기본 정보를 입력해 주세요.")
            
            if target_group:
                group = target_group
                st.info(f"현재 **[{group} 전용 검사 페이지]**에 접속 중입니다.")
            else:
                group = st.selectbox("검사 대상", ["학생", "학부모", "교직원"])
                
            name = st.text_input("이름", placeholder="예: 홍길동")
            
            detail_info = ""
            if group == "학생":
                c1, c2, c3 = st.columns(3)
                with c1: grade = st.number_input("학년", min_value=1, max_value=6, value=1)
                with c2: class_num = st.number_input("반", min_value=1, max_value=20, value=1)
                with c3: number = st.number_input("번호", min_value=1, max_value=50, value=1)
                detail_info = f"{grade}학년 {class_num}반 {number}번"
            elif group == "학부모":
                detail_info = st.text_input("자녀 정보", placeholder="예: 2학년 3반 홍길동 (부/모)")
            elif group == "교직원":
                detail_info = st.text_input("소속 부서 및 담당", placeholder="예: 3학년부 / 수학")

            password = st.text_input("개인 비밀번호 (4자리)", type="password", max_chars=4, placeholder="숫자 4자리 입력", help="결과 재조회 시 사용됩니다.")
            
            st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
            if st.button("🚀 검사 시작하기", type="primary", use_container_width=True):
                if not name.strip() or not detail_info.strip() or not password.strip():
                    st.warning("이름, 세부정보, 비밀번호를 모두 입력해 주세요.")
                else:
                    st.session_state.user_info = {
                        "group": group,
                        "name": name.strip(),
                        "detail_info": detail_info.strip(),
                        "password": password.strip()
                    }
                    st.session_state.step = 2
                    st.session_state.current_q = 0
                    st.session_state.answers = {}
                    st.rerun()

        # 모바일 접속용 QR 코드 안내 카드
        with st.container(border=True):
            col_qr_txt, col_qr_img = st.columns([2, 1], vertical_alignment="center")
            with col_qr_txt:
                st.markdown("#### 📱 모바일로 간편 참여하기")
                st.markdown(
                    "<p style='color: #475569; font-size: 0.95rem; line-height: 1.5;'>"
                    "스마트폰 기본 카메라로 우측 QR 코드를 비추면 모바일 전용 화면으로 즉시 연결됩니다."
                    "</p>", 
                    unsafe_allow_html=True
                )
                st.caption(f"현재 설정: [{group}] 전용 링크")
            with col_qr_img:
                curr_role_key = reverse_role_map.get(group, "student")
                qr_img_url = f"https://api.qrserver.com/v1/create-qr-code/?size=150x150&data={APP_URL.rstrip('/')}/?role={curr_role_key}"
                st.image(qr_img_url, width=130)

    elif st.session_state.step == 2:
        group_name = st.session_state.user_info['group']
        questions = QUESTION_DB.get(group_name, QUESTION_DB["학생"])
        total_q = len(questions)
        curr_idx = st.session_state.current_q
        curr_item = questions[curr_idx]
        
        with st.container(border=True):
            progress = (curr_idx + 1) / total_q
            st.progress(progress)
            
            st.markdown(
                f"<div style='display: flex; justify-content: space-between; align-items: center; margin-top: 8px;'>"
                f"<span class='question-badge'>Q{curr_idx + 1}</span>"
                f"<span style='color: #64748b; font-weight: 700; font-size: 0.9rem;'>{curr_idx + 1} / {total_q} 문항</span>"
                f"</div>", 
                unsafe_allow_html=True
            )
            
            st.markdown(f"<div class='question-title'>{curr_item['q']}</div>", unsafe_allow_html=True)
            
            saved_answer = st.session_state.answers.get(curr_idx, None)
            default_index = None
            if saved_answer == curr_item["a"]:
                default_index = 0
            elif saved_answer == curr_item["b"]:
                default_index = 1

            selected_opt = st.radio(
                "하나를 선택하세요",
                [curr_item["a"], curr_item["b"]],
                index=default_index,
                key=f"q_radio_{curr_idx}",
                label_visibility="collapsed"
            )
            
            if selected_opt:
                st.session_state.answers[curr_idx] = selected_opt
                
            st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)
            
            col_nav1, col_nav2 = st.columns([1, 2])
            with col_nav1:
                if curr_idx > 0:
                    if st.button("⬅️ 이전", type="secondary", use_container_width=True):
                        st.session_state.current_q -= 1
                        st.rerun()
                        
            with col_nav2:
                if curr_idx < total_q - 1:
                    if st.button("다음 문항 ➡️", type="primary", use_container_width=True):
                        if curr_idx not in st.session_state.answers:
                            st.warning("답변을 먼저 선택해 주세요.")
                        else:
                            st.session_state.current_q += 1
                            st.rerun()
                else:
                    if st.button("🎉 결과 확인하기", type="primary", use_container_width=True):
                        if len(st.session_state.answers) < total_q:
                            st.error("아직 응답하지 않은 문항이 있습니다. [이전] 버튼으로 확인해 주세요.")
                        else:
                            scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}
                            for idx, item in enumerate(questions):
                                ans = st.session_state.answers[idx]
                                if ans == item["a"]:
                                    scores[item["type_a"]] += 1
                                else:
                                    scores[item["type_b"]] += 1
                            
                            final_mbti = f"{'E' if scores['E']>=scores['I'] else 'I'}{'S' if scores['S']>=scores['N'] else 'N'}{'T' if scores['T']>=scores['F'] else 'F'}{'J' if scores['J']>=scores['P'] else 'P'}"
                            score_summary = {
                                "EI": f"E {scores['E']} : {scores['I']} I",
                                "SN": f"S {scores['S']} : {scores['N']} N",
                                "TF": f"T {scores['T']} : {scores['F']} F",
                                "JP": f"J {scores['J']} : {scores['P']} P"
                            }
                            
                            with st.spinner("결과를 저장하고 리포트를 생성하는 중..."):
                                save_to_google_sheet(
                                    group_name,
                                    st.session_state.user_info['name'],
                                    st.session_state.user_info['detail_info'],
                                    st.session_state.user_info['password'],
                                    final_mbti,
                                    score_summary
                                )
                            
                            st.session_state.result_mbti = final_mbti
                            st.session_state.result_scores = score_summary
                            st.session_state.step = 3
                            st.rerun()

    elif st.session_state.step == 3:
        user_name = st.session_state.user_info['name']
        detail_info = st.session_state.user_info['detail_info']
        mbti_result = st.session_state.result_mbti
        score_dict = st.session_state.result_scores
        alias_text = MBTI_DESC[mbti_result]["alias"]
        
        with st.container(border=True):
            st.balloons()
            render_mbti_report(user_name, detail_info, mbti_result, score_dict)
            
            st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
            if st.button("🔄 처음으로 돌아가기", type="secondary", use_container_width=True):
                st.session_state.step = 1
                st.rerun()
        
        play_tts(f"{user_name} 님의 MBTI 유형은 {alias_text}, {mbti_result} 입니다.")

# ==============================================================================
# TAB 2: 내 결과 조회하기 (구글 시트 실시간 조회)
# ==============================================================================
with tab2:
    with st.container(border=True):
        st.markdown("#### 🔍 내 검사 결과 다시보기")
        st.caption("검사 시작 시 입력했던 구분, 이름, 비밀번호(4자리)를 입력해 주세요.")
        
        s_group = st.selectbox("구분 선택", ["학생", "학부모", "교직원"], key="s_grp")
        s_name = st.text_input("이름 입력", placeholder="예: 홍길동", key="s_nm")
        s_pw = st.text_input("비밀번호 입력 (4자리)", type="password", max_chars=4, placeholder="숫자 4자리", key="s_pass")
        
        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
        if st.button("🔎 내 결과 조회하기", type="primary", use_container_width=True):
            if not s_name.strip() or not s_pw.strip():
                st.warning("이름과 비밀번호를 모두 입력해 주세요.")
            else:
                with st.spinner("구글 시트에서 기록을 조회하는 중..."):
                    df = load_group_data(s_group)
                
                if not df.empty:
                    pw_input = s_pw.strip().zfill(4)
                    match = df[(df['이름'].astype(str).str.strip() == s_name.strip()) & (df['비밀번호'].astype(str).str.strip() == pw_input)]
                    if not match.empty:
                        rec = match.iloc[-1]
                        st.markdown("<hr style='margin: 24px 0; border-color: #e2e8f0;'>", unsafe_allow_html=True)
                        saved_scores = {
                            "EI": rec.get('E/I', ''),
                            "SN": rec.get('S/N', ''),
                            "TF": rec.get('T/F', ''),
                            "JP": rec.get('J/P', '')
                        }
                        render_mbti_report(
                            rec['이름'], 
                            rec['세부 식별정보'], 
                            rec['최종 MBTI'], 
                            saved_scores, 
                            rec['검사일시']
                        )
                        play_tts(f"{rec['이름']} 님의 MBTI 유형은 {rec['최종 MBTI']} 입니다.")
                    else:
                        st.error("일치하는 검사 기록이 없습니다. 구분, 이름, 비밀번호를 다시 확인해 주세요.")
                else:
                    st.warning("아직 저장된 검사 결과 데이터가 없습니다.")

# ==============================================================================
# TAB 3: 관리자 대시보드 (통계 차트 & 명단 관리 & QR 배포)
# ==============================================================================
with tab3:
    ADMIN_PW = st.secrets.get("admin_password", "1234") if hasattr(st, "secrets") else "1234"

    if not st.session_state.admin_auth:
        with st.container(border=True):
            st.markdown("#### 🔐 관리자 인증")
            st.caption("학교 구성원 전체 통계와 명단을 열람하려면 관리자 비밀번호를 입력하세요.")
            admin_input = st.text_input("관리자 비밀번호", type="password", placeholder="비밀번호 입력")
            if st.button("🔓 대시보드 접속", type="primary", use_container_width=True):
                if admin_input == str(ADMIN_PW):
                    st.session_state.admin_auth = True
                    st.rerun()
                else:
                    st.error("관리자 비밀번호가 일치하지 않습니다.")
    else:
        df_student = load_group_data("학생")
        df_parent = load_group_data("학부모")
        df_staff = load_group_data("교직원")
        df_all = pd.concat([df_student, df_parent, df_staff], ignore_index=True)

        with st.container(border=True):
            col_top1, col_top2 = st.columns([3, 1], vertical_alignment="center")
            with col_top1:
                st.markdown("#### 📊 우리 학교 MBTI 통계 현황")
                try:
                    is_connected = get_gspread_spreadsheet() is not None
                except Exception:
                    is_connected = False
                conn_status = "🟢 구글 시트 실시간 연동 중" if is_connected else "🟡 구글 시트 연결 확인 필요"
                st.caption(conn_status)
            with col_top2:
                if st.button("🔄 새로고침", type="secondary", use_container_width=True):
                    st.cache_data.clear()
                    st.rerun()

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("전체 참여자", f"{len(df_all)}명")
            m2.metric("학생", f"{len(df_student)}명")
            m3.metric("학부모", f"{len(df_parent)}명")
            m4.metric("교직원", f"{len(df_staff)}명")

        if not df_all.empty:
            with st.container(border=True):
                st.markdown("#### 📈 유형 분포 및 성향 분석")
                filter_group = st.radio(
                    "분석 대상 선택",
                    ["전체", "학생", "학부모", "교직원"],
                    horizontal=True
                )
                target_df = df_all if filter_group == "전체" else df_all[df_all["구분"] == filter_group]

                if not target_df.empty:
                    mbti_counts = target_df["최종 MBTI"].value_counts().reset_index()
                    mbti_counts.columns = ["MBTI 유형", "인원수"]
                    st.markdown(f"**[{filter_group}] MBTI 유형별 인원 분포 (총 {len(target_df)}명)**")
                    st.bar_chart(mbti_counts.set_index("MBTI 유형"), color="#4f46e5")

                    st.markdown("**4대 선호 지표 비율**")
                    valid_mbti = target_df["최종 MBTI"].dropna().astype(str)
                    total_n = len(valid_mbti)
                    if total_n > 0:
                        e_pct = round((valid_mbti.str[0] == "E").sum() / total_n * 100)
                        s_pct = round((valid_mbti.str[1] == "S").sum() / total_n * 100)
                        t_pct = round((valid_mbti.str[2] == "T").sum() / total_n * 100)
                        j_pct = round((valid_mbti.str[3] == "J").sum() / total_n * 100)

                        d1, d2, d3, d4 = st.columns(4)
                        d1.metric("외향(E) vs 내향(I)", f"E {e_pct}%", f"I {100-e_pct}%", delta_color="off")
                        d2.metric("감각(S) vs 직관(N)", f"S {s_pct}%", f"N {100-s_pct}%", delta_color="off")
                        d3.metric("사고(T) vs 감정(F)", f"T {t_pct}%", f"F {100-t_pct}%", delta_color="off")
                        d4.metric("판단(J) vs 인식(P)", f"J {j_pct}%", f"P {100-j_pct}%", delta_color="off")
                else:
                    st.info(f"[{filter_group}] 그룹에 아직 검사 데이터가 없습니다.")

            with st.container(border=True):
                st.markdown("#### 📋 참여자 명단 조회 및 다운로드")
                search_kw = st.text_input("이름 또는 학반/부서 검색", placeholder="예: 1학년 2반 또는 홍길동")
                
                display_df = target_df.copy()
                if search_kw.strip():
                    mask = (
                        display_df["이름"].astype(str).str.contains(search_kw.strip(), na=False) |
                        display_df["세부 식별정보"].astype(str).str.contains(search_kw.strip(), na=False) |
                        display_df["최종 MBTI"].astype(str).str.contains(search_kw.strip().upper(), na=False)
                    )
                    display_df = display_df[mask]

                if "비밀번호" in display_df.columns:
                    display_df["비밀번호"] = "****"

                st.dataframe(display_df, use_container_width=True, hide_index=True)

                csv_bytes = display_df.to_csv(index=False).encode("utf-8-sig")
                st.download_button(
                    label="📥 현재 명단 엑셀(CSV) 다운로드",
                    data=csv_bytes,
                    file_name=f"MBTI_검사결과_{filter_group}_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
        else:
            with st.container(border=True):
                st.info("아직 등록된 검사 데이터가 없습니다. 첫 검사가 완료되면 차트와 명단이 자동으로 나타납니다.")

        # 대상별 전용 QR 배포 카드
        with st.container(border=True):
            st.markdown("#### 📱 대상별 전용 접속 QR 코드 (가정통신문/게시용)")
            base_url = st.text_input("배포된 앱 기본 주소(URL)", value=APP_URL)
            q1, q2, q3 = st.columns(3)
            for col, (r_key, r_name) in zip([q1, q2, q3], role_map.items()):
                with col:
                    url = f"{base_url.rstrip('/')}/?role={r_key}"
                    qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=160x160&data={url}"
                    st.image(qr_url, caption=f"[{r_name} 전용]", use_container_width=True)

        if st.button("🔒 관리자 로그아웃", type="secondary", use_container_width=True):
            st.session_state.admin_auth = False
            st.rerun()
