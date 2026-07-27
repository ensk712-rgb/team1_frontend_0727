import pandas as pd
import streamlit as st
from app_pages.idh.chart_df import 카테고리분석
from app_pages.idh.menu import menus

st.title("햄버거 메뉴 조회")

df = pd.DataFrame(menus)

st.dataframe(df)
검색어 = st.text_input("찾고 싶은 메뉴를 입력하세요")

결과메뉴 = []

if 검색어 == "":
    결과메뉴 = menus
else:
    결과메뉴 = []

    for 메뉴 in menus:
        if 검색어 in 메뉴 ["메뉴명"]:
            결과메뉴.append(메뉴)

선택카테고리 = st.selectbox(
    "카테고리를 선택하세요",
    ["전체", "버거", "사이드", "음료"]
)

카테고리결과 = []
if 선택카테고리 == "전체":
    카테고리결과 = 결과메뉴
else:
    for 메뉴 in 결과메뉴:
        if 메뉴["카테고리"] == 선택카테고리:
            카테고리결과.append(메뉴)

선택품절 = st.selectbox(
    "품절 상태를 선택하세요",
    ["전체", "판매 중", "품절"]
)

품절결과 = []

if 선택품절 == "전체":
    품절결과 = 카테고리결과

elif 선택품절 == "판매 중":
    for 메뉴 in 카테고리결과:
        if 메뉴["품절"] == "아니오":
            품절결과.append(메뉴)

else:
    for 메뉴 in 카테고리결과:
        if 메뉴["품절"] == "예":
            품절결과.append(메뉴)

최소가격, 최대가격 = st.slider(
    "가격 범위를 선택하세요",
    0,
    10000,
    (0, 10000),
    500
)

가격결과 = []

for 메뉴 in 품절결과:
    if 최소가격 <= 메뉴["가격"] <= 최대가격:
        가격결과.append(메뉴)

결과표 = pd.DataFrame(가격결과)
st.dataframe(결과표)

st.subheader("카테고리별 메뉴 분석")

분석결과 = 카테고리분석(가격결과)

분석표 = pd.DataFrame(분석결과)

st.dataframe(분석표)

st.subheader("카테고리별 메뉴 수 차트")

메뉴수차트df = 분석표.set_index("카테고리")[["메뉴 수"]]
st.bar_chart(메뉴수차트df)

st.subheader("카테고리별 평균 가격 차트")

평균가격차트df = 분석표.set_index("카테고리")[["평균 가격"]]
st.bar_chart(평균가격차트df)