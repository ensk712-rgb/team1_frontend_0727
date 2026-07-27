import streamlit as st
import pandas as pd

# 카페메뉴 데이터베이스

st.title("카페 메뉴")

menu = (
    {"메뉴명":"아메리카노","가격":5000,"재고량":150},
    {"메뉴명":"카페라떼","가격":6000,"재고량":140},
    {"메뉴명":"바닐라라떼","가격":6500,"재고량":120},
    {"메뉴명":"초코라떼","가격":5000,"재고량":200},
    {"메뉴명":"아인슈페너","가격":7000,"재고량":90},
)

df = pd.DataFrame(menu)

tab_table, tab_chart = st.tabs(["표", "차트"])

with tab_table:
    st.dataframe(df)
    selected_coffee = st.selectbox("메뉴명", ["전체"] + sorted(df["메뉴명"].unique()))
    min_price = st.slider("최소 선택금액", min_value=0,max_value=10000, value=5000)
    filtered_df = df[df["가격"] >= min_price]  # 먼저 최소 진도율 조건에 맞는 행만 남깁니다.
if selected_coffee != "전체":  # 특정 과정이 선택된 경우에는 과정 조건을 추가로 적용합니다.
    filtered_df = filtered_df[filtered_df["메뉴명"] == selected_coffee]

col_menu, col_price, col_stock = st.columns(3)  # 상단 지표 영역을 세 개의 열로 나눕니다.

with col_menu:  # 첫 번째 열에는 필터 결과에 포함된 학습자 수를 표시합니다.
    st.metric("메뉴 수", len(filtered_df))  # 핵심 숫자나 상태값을 대시보드 지표 형태로 표시합니다.

with col_price:  # 두 번째 열에는 평균 진도율을 표시합니다.
    average_price = filtered_df["가격"].mean() if not filtered_df.empty else 0  # 데이터가 없으면 평균 대신 0을 사용합니다.
    st.metric("평균 가격", f"{average_price:.1f}%")  # 평균 진도율을 소수점 한 자리로 표시합니다.

with col_stock:  # 세 번째 열에는 평균 점수를 표시합니다.
    average_stock = filtered_df["재고량"].mean() if not filtered_df.empty else 0  # 데이터가 없으면 평균 대신 0을 사용합니다.
    st.metric("평균 재고량", f"{average_stock:.1f}")  # 평균 점수를 소수점 한 자리로 표시합니다.


with tab_chart:
    chart_df = df.set_index("메뉴명")[["가격"]]
    st.line_chart(chart_df)
