import streamlit as st
import pandas as pd

# 카페메뉴 데이터베이스

st.title("카페 메뉴")

menu = (
    {"메뉴명":"아메리카노","가격":"5000","재고량":150},
    {"메뉴명":"카페라떼","가격":"6000","재고량":140},
    {"메뉴명":"바닐라라떼","가격":"6500","재고량":120},
    {"메뉴명":"초코라떼","가격":"5000","재고량":200},
    {"메뉴명":"아인슈페너","가격":"7000","재고량":90},
)

df = pd.DataFrame(menu)

tab_table, tab_chart = st.tabs(["표", "차트"])

with tab_table:
    st.dataframe(df)

with tab_chart:
    chart_df = df.set_index("메뉴명")[["재고량"]]
    st.bar_chart(chart_df)
