"""초보자를 위한 가장 간단한 Streamlit 멀티페이지 앱입니다."""

import streamlit as st
from streamlit_session_browser_storage import SessionStorage


st.set_page_config(
    page_title="5팀",
    page_icon="🖐️",
    layout="wide",
)

home_page = st.Page("app_pages/01_home.py", default=True)
login_page = st.Page("app_pages/00_login.py")
signup_page = st.Page("app_pages/02_signup.py")
coffee_chart_page = st.Page("app_pages/CDN/chart_df.py")
coffee_menu = st.Page("app_pages/CDN/menu.py")
coffee_survey = st.Page("app_pages/CDN/survey.py")
ham_total = st.Page(
    "app_pages/idh/survey.py",
    title="햄버거 수요조사",
    url_path="hamburger-survey",
    )
fruit_survey = st.Page(
    "app_pages/HTK/survey.py",
    title="간식 수요조사",
    url_path="fruit-survey"
)
fruit_select = st.Page(
    "app_pages/HTK/menu.py",
    title="음료 선택",
    url_path="fruit-select"
)
fruit_chart = st.Page(
    "app_pages/HTK/chart_df.py",
    title="과일 판매량",
    url_path="fruit-chart"
)
fassion_survey = st.Page(
    "app_pages/dy/survey.py",
    title="패션 설문조사",
    url_path="fassion-survey"
)
fassion_select = st.Page(
    "app_pages/dy/menu.py",
    title="패션코디",
    url_path="fassion-select"
)
fassion_total = st.Page(
    "app_pages/dy/chart_df.py",
    title="쇼핑가격",
    url_path="fassion-total"
)


pages = [home_page, login_page, signup_page,
         coffee_chart_page,coffee_menu,coffee_survey,
         ham_total,fruit_survey,fruit_select,fruit_chart,
         fassion_survey,fassion_select,fassion_total]



navigation = st.navigation(pages, position="hidden")

with st.sidebar:
    st.info("화면왼쪽")
    st.divider()
    st.page_link(home_page,label = "✨ 홈 ✨")
    st.page_link(login_page,label = "✨ 로그인 ✨")
    st.page_link(signup_page,label = "✨ 회원가입 ✨")
    st.divider() 
    st.page_link(coffee_chart_page,label = "☕카페재고량")
    st.page_link(coffee_menu, label= "☕카페메뉴 커스텀제작🛠️")
    st.page_link(coffee_survey, label="☕카페메뉴 설문조사🤎")
    st.divider()
    st.page_link(ham_total,label= "🍔햄버거수요조사")
    st.divider() 
    st.page_link(fruit_survey,label= "🍭간식수요조사🍭")
    st.page_link(fruit_select,label= "🍹음료선택🍹")
    st.page_link(fruit_chart,label= "🍎과일 판매량🍎")
    st.divider() 
    st.page_link(fassion_survey,label= "👗패션 수요조사")
    st.page_link(fassion_select,label= "👗패션 코디")
    st.page_link(fassion_total,label= "👗패션쇼핑가격💸")


navigation.run()
