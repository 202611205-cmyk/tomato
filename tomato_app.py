import streamlit as st
import pandas as pd
import joblib

# 페이지 기본 설정
st.set_page_config(page_title="착과율 예측 시스템", layout="centered")

# --- 1. 모델 불러오기 ---
@st.cache_resource
def load_model():
    # 파일명은 실제 저장하신 모델 파일명(예: rf_model.pkl)으로 변경해 주세요.
    model = joblib.load('rf_model.pkl')
    return model

try:
    rf_model = load_model()
except FileNotFoundError:
    st.error("모델 파일을 찾을 수 없습니다. 'rf_model.pkl' 파일이 같은 폴더에 있는지 확인해주세요.")
    st.stop()

# --- 2. 웹 UI 화면 구성 ---
st.title("🍅 착과율 예측 시스템")
st.markdown("온실의 환경 데이터를 입력하고 **예측하기** 버튼을 눌러주세요.")

# 입력을 3개의 열로 나란히 배치하여 깔끔하게 구성
col1, col2, col3 = st.columns(3)

with col1:
    temperature = st.number_input("내부온도 (°C)", value=25.0, step=0.1)
with col2:
    humidity = st.number_input("내부습도 (%)", value=60.0, step=0.1)
with col3:
    # 기존 코드의 'temperatue2'와 'soil_temp'를 통합하여 '지온'으로 맞췄습니다.
    soil_temp = st.number_input("지온 (°C)", value=20.0, step=0.1)

# --- 3. 예측 로직 실행 ---
if st.button("착과율 예측하기", type="primary"):
    
    # DataFrame으로 변환 (기존 코드의 오타 수정 및 변수 매칭 완료)
    input_data = pd.DataFrame(
        [[temperature, humidity, soil_temp]], 
        columns=['내부온도', '내부습도', '지온']
    )

    # 모델을 사용한 예측
    predicted = rf_model.predict(input_data)

    # --- 4. 결과 출력 ---
    st.divider()
    st.subheader("📊 예측 결과")
    st.success(f"예측된 착과율은 **{predicted[0]:.2f}** 입니다.")