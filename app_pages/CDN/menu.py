import streamlit as st

st.title("카페메뉴")
st.caption("카페 메뉴 조회☕")

def init_state():
    if "coffee" not in st.session_state:
        st.session_state.coffee = ""
    if "price" not in st.session_state:
        st.session_state.price = ""
    if "category" not in st.session_state:
        st.session_state.category = ""
    if "option" not in st.session_state:
        st.session_state.option = ""

def clear_state():
    st.session_state["coffee"] = "" 
    st.session_state["price"] = ""
    st.session_state["category"] = ""
    st.session_state["option"] = ""

init_state()

def make_co1():
    st.toast("1번째 커스텀메뉴")
    st.session_state.coffee = "아메리카노"
    st.session_state.price = "5000"
    st.session_state.category = "카페인"
    st.session_state.option = "연하게"

def make_co2():
    st.toast("2번째 커스텀메뉴")
    st.session_state.coffee = "바닐라라떼"
    st.session_state.price = "6500"
    st.session_state.category = "카페인"
    st.session_state.option = "더달게"

def make_co3():
    st.toast("3번째 커스텀메뉴")
    st.session_state.coffee = "초코라떼"
    st.session_state.price = "5000"
    st.session_state.category = "베버리지"
    st.session_state.option = "덜달게"

if st.session_state.coffee != "":
    st.info(f"당신이 제작한 커피는: {st.session_state.coffee}")

co1, co2, co3 = st.columns(3)

with co1:
    co1_clicked = st.button("1번째 커스텀메뉴",on_click = make_co1)
with co2:
    co1_clicked = st.button("2번째 커스텀메뉴",on_click = make_co2)
with co3:
    co1_clicked = st.button("3번째 커스텀메뉴",on_click = make_co3)

with st.form("coffee_form"):
    input_coffee = st.text_input("선택한 커피", key="coffee")
    input_category = st.text_input("선택한 카테고리", key= "category")
    input_option = st.text_input("선택한 옵션", key= "option")
    request = st.text_area("요청 사항")
    left_col, right_col = st.columns(2)
    with left_col:
        submit = st.form_submit_button("제출")
    with right_col:
        reset = st.form_submit_button("초기화",on_click= clear_state)
if submit:
    st.subheader(f"당신이 선택한 커피는 {st.session_state.coffee}")
    st.caption("맛있게 드세요!!☕")
    st.info(f"{input_coffee}, {input_category},{input_option}")
    