import pandas as pd 
import streamlit as st

st.title("Chart & df")
st.subheader("설문 결과 데이터 분석")

st.divider()

#  설문조사 데이터 -------------------

survey_data = [
    {"이름": "김민지", "나이": 20, "쇼핑금액": 100000, "선호쇼핑몰": "무신사"},
    {"이름": "이서준", "나이": 22, "쇼핑금액": 150000, "선호쇼핑몰": "에이블리"},
    {"이름": "박지우", "나이": 25, "쇼핑금액": 200000, "선호쇼핑몰": "무신사"},
    {"이름": "최도윤", "나이": 28, "쇼핑금액": 120000, "선호쇼핑몰": "지그재그"},
    {"이름": "정하은", "나이": 30, "쇼핑금액": 300000, "선호쇼핑몰": "29CM"},
    {"이름": "강현우", "나이": 24, "쇼핑금액": 180000, "선호쇼핑몰": "무신사"},
    {"이름": "윤서아", "나이": 27, "쇼핑금액": 250000, "선호쇼핑몰": "W컨셉"},
    {"이름": "장예준", "나이": 32, "쇼핑금액": 350000, "선호쇼핑몰": "29CM"},
    {"이름": "임수빈", "나이": 21, "쇼핑금액": 90000, "선호쇼핑몰": "에이블리"},
    {"이름": "한유진", "나이": 26, "쇼핑금액": 220000, "선호쇼핑몰": "지그재그"},
]

df = pd.DataFrame(survey_data)

#  화면 ---------------------------------------

st.subheader("table") 
st.table(df)  

st.divider()

chart_df = (
    df[["이름", "쇼핑금액"]]
    .set_index("이름")
)

st.subheader("이름별 쇼핑 금액") 
st.bar_chart(chart_df)

st.subheader("보너스 트랙..") 

st.subheader("쇼핑몰별 쇼핑 금액") 

selected_mall = st.selectbox(
    "쇼핑몰 선택",
    ["전체"] + sorted(df["선호쇼핑몰"].unique())
)

filtered_df = df

# 전체가 아닌 특정 쇼핑몰을 선택한 경우만 필터링
if selected_mall != "전체":
    filtered_df = filtered_df[
        filtered_df["선호쇼핑몰"] == selected_mall
    ]


st.metric("필터 결과 수", len(filtered_df))

shopping_sum = filtered_df["쇼핑금액"].sum()
shopping_avg = filtered_df["쇼핑금액"].mean()

col_sum, col_avg = st.columns(2)

with col_sum:
    st.metric("쇼핑금액 합계", f"{shopping_sum:,}원")

with col_avg:
    st.metric("쇼핑금액 평균", f"{shopping_avg:,.0f}원")
