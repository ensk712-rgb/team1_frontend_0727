import streamlit as st

st.title("menu_codi")

st.divider()

# 상태 초기화 -------------------------------------

def init_state():
    if "codi" not in st.session_state:
        st.session_state.codi = ""
    if "top" not in st.session_state:
            st.session_state.top = ""
    if "bottom" not in st.session_state:
        st.session_state.bottom = ""
    if "accessory" not in st.session_state:
        st.session_state.accessory = ""

def clear_state():
        st.session_state.top = ""
        st.session_state.bottom = ""
        st.session_state.accessory = ""

init_state()

#  코디 값 ---------------------------------------------

def  make_codi1():
    st.toast("코디1을 골랐습니다.")
    st.session_state.codi = "codi1"
    st.session_state.top = "반팔"
    st.session_state.bottom = "반바지"
    st.session_state.accessory = "목걸이"
def  make_codi2():
    st.toast("코디2를 골랐습니다.")
    st.session_state.codi = "codi2"
    st.session_state.top = "긴팔"
    st.session_state.bottom = "롱스커트"
    st.session_state.accessory = "반지"
def  make_codi3():
    st.toast("코디3을 골랐습니다.")
    st.session_state.codi = "codi3"
    st.session_state.top = "민소매"
    st.session_state.bottom = "트레이닝 팬츠"
    st.session_state.accessory = "시계"

def select_codi(codi_name):
    st.session_state["codi"] = codi_name
    st.toast(f"{codi_name} 코디를 선택했습니다.")

#  화면 -------------------------------------------------------------

st.title("codi")

if st.session_state.codi != "":
    st.info(f"당신이 선택한 코디는: {st.session_state.codi}")

codi1, codi2, codi3 = st.columns(3)
with codi1:
    st.button("P1", on_click = make_codi1)
with codi2:
    st.button("P2", on_click = make_codi2)
with codi3:
    st.button("P3", on_click = make_codi3)

with st.form("codi_form"):
    input_top = st.text_input("상의 선택",  key = "top")
    input_bottom = st.text_input("하의 선택", key = "bottom")
    input_accessory = st.text_input("악세사리 선택", key = "accessory")

    col_submit, col_reset = st.columns(2)

    with col_submit:
        submit = st.form_submit_button("제출")

    with col_reset:
        reset = st.form_submit_button("초기화", on_click=clear_state)

# 결과 ---------------------------------------------------------------------

if submit:
    st.subheader(f"당신이 선택한 코디는 {st.session_state.codi}")
    st.info(f"{input_top}, {input_bottom}, {input_accessory}")
