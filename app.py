import streamlit as st

# ---------------------------------------------------------
# 1. 페이지 기본 설정
# ---------------------------------------------------------
# 스마트폰, PC 등 기기에 맞게 자동으로 화면이 조정되는 반응형 레이아웃을 사용합니다.
st.set_page_config(
    page_title="BMI 계산기 & 건강 관리", 
    page_icon="🏃‍♂️", 
    layout="centered"
)

# ---------------------------------------------------------
# 2. 세션 상태(Session State) 초기화
# ---------------------------------------------------------
# 처음 앱을 실행했을 때 기록(history) 리스트가 없으면 생길 수 있는 오류(KeyError)를 방지합니다.
if 'history' not in st.session_state:
    st.session_state.history = []

# ---------------------------------------------------------
# 3. 화면 상단 디자인 (제목 및 안내)
# ---------------------------------------------------------
st.title("🏃‍♂️ BMI 계산 및 건강 관리 앱 🍎")
st.markdown("환영합니다! 왼쪽 사이드바에서 **키**와 **몸무게**를 입력하고 계산 버튼을 눌러주세요.")
st.markdown("---") # 구분선

# ---------------------------------------------------------
# 4. 왼쪽 사이드바 (사용자 입력)
# ---------------------------------------------------------
with st.sidebar:
    st.header("나의 정보 입력")
    # 슬라이더(Slider)를 사용하여 직관적으로 키를 입력받습니다.
    height = st.slider("키 (cm)", min_value=0.0, max_value=250.0, value=160.0, step=1.0)
    
    # 숫자 입력창(Number Input)을 사용하여 몸무게를 입력받습니다.
    weight = st.number_input("몸무게 (kg)", min_value=0.0, max_value=200.0, value=50.0, step=1.0)
    
    # 계산 실행 버튼
    calc_button = st.button("BMI 계산하기")

# ---------------------------------------------------------
# 5. 계산 로직 및 결과 화면 출력
# ---------------------------------------------------------
if calc_button:
    # [오류 처리] 키나 몸무게가 0 이하의 비정상적인 값인지 확인합니다.
    if height <= 0 or weight <= 0:
        st.error("0보다 큰 올바른 값을 입력해 주세요.")
    else:
        # BMI 계산 공식: 몸무게(kg) / (키(m)의 제곱)
        height_m = height / 100  # cm를 m로 변환
        bmi = weight / (height_m ** 2)
        bmi = round(bmi, 1)  # 소수점 첫째 자리까지 표시

        # 4단계 상태 판별 및 맞춤형 조언 설정 (대한비만학회 기준 참고)
        if bmi < 18.5:
            status = "저체중"
            advice = "충분한 영양 섭취와 근력 운동이 필요합니다."
            alert_func = st.warning  # 노란색 메시지
        elif bmi < 23.0:
            status = "정상"
            advice = "현재의 건강한 상태를 꾸준히 유지하세요! 아주 좋습니다."
            alert_func = st.success  # 초록색 성공 메시지
        elif bmi < 25.0:
            status = "과체중"
            advice = "규칙적인 유산소 운동과 가벼운 식단 관리를 시작해 보세요."
            alert_func = st.warning  # 노란색 메시지
        else:
            status = "비만"
            advice = "건강을 위해 체계적인 체중 감량 계획을 세우는 것을 권장합니다."
            alert_func = st.error    # 빨간색 경고 메시지

        # 계산 결과 중앙 배치 및 강조 (Metric 컴포넌트 사용)
        st.subheader("📊 당신의 계산 결과")
        col1, col2, col3 = st.columns(3)
        col1.metric(label="입력한 키", value=f"{height} cm")
        col2.metric(label="입력한 몸무게", value=f"{weight} kg")
        col3.metric(label="나의 BMI", value=f"{bmi}")

        # 판별된 상태에 따라 메시지 색상을 다르게 출력
        alert_func(f"현재 상태는 **{status}**입니다. {advice}")

        # ---------------------------------------------------------
        # 6. 최근 기록 저장 로직
        # ---------------------------------------------------------
        new_record = {"키(cm)": height, "몸무게(kg)": weight, "BMI": bmi, "결과": status}
        
        # [중복 방지] 사용자가 버튼을 여러 번 눌러도 같은 결과가 연속으로 저장되지 않도록 방지
        if len(st.session_state.history) == 0 or st.session_state.history[0] != new_record:
            st.session_state.history.insert(0, new_record) # 리스트의 맨 앞에 새 기록 추가
            
            # 최대 5개까지만 기록 유지 (5개가 넘으면 가장 오래된 기록 삭제)
            if len(st.session_state.history) > 5:
                st.session_state.history.pop()

# ---------------------------------------------------------
# 7. 최근 계산 기록 출력 (최대 5개, 표 형식)
# ---------------------------------------------------------
st.markdown("---")
st.subheader("📝 최근 계산 기록 (최대 5개)")

if len(st.session_state.history) > 0:
    # 파이썬 표준 딕셔너리 리스트를 그대로 전달해도 Streamlit이 예쁜 표로 만들어줍니다.
    st.table(st.session_state.history)
else:
    st.info("아직 계산 기록이 없습니다. 왼쪽 사이드바에서 계산을 진행해 보세요.")
