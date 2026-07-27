import pandas as pd
import streamlit as st

st.title("과일 가게 판매량")

sales = [
    {"요일": "월요일", "사과": 10, "바나나": 7},
    {"요일": "화요일", "사과": 15, "바나나": 9},
    {"요일": "수요일", "사과": 8, "바나나": 12},
    {"요일": "목요일", "사과": 20, "바나나": 10},
    {"요일": "금요일", "사과": 18, "바나나": 15},
]

df = pd.DataFrame(sales)

st.subheader("판매 데이터 표")
st.dataframe(df)

chart_df = df.set_index("요일")

st.subheader("과일 판매량")
st.bar_chart(chart_df)
st.subheader("요일별 판매량 변화")
st.line_chart(chart_df)

# -------------------------------------------------------------------
df = pd.DataFrame(sales)

apple_total = df["사과"].sum()
banana_total = df["바나나"].sum()
fruit_total = apple_total + banana_total

col_total, col_apple, col_banana = st.columns(3)

with col_total:
    st.metric("전체 판매량", f"{fruit_total}개")
with col_apple:
    st.metric("사과 판매량", f"{apple_total}개")
with col_banana:
    st.metric("바나나 판매량", f"{banana_total}개")