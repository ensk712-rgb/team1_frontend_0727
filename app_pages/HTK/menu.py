<<<<<<< HEAD
# coffee order
=======
# coffe order
>>>>>>> origin/tkhan
import streamlit as st  

def init_state():
    if "coffee" not in st.session_state:
        st.session_state.coffee = ""
    if "size" not in st.session_state:
        st.session_state.size = ""
    if "temperature" not in st.session_state:
        st.session_state.temperature = ""
    if "syrup" not in st.session_state:
        st.session_state.syrup = ""
def clear_state():
    st.session_state.size = ""
    st.session_state.temperature = ""
    st.session_state.syrup = ""

init_state()

def make_americano():
    st.toast("아메리카노를 선택했습니다.") 
    st.session_state.coffee = "아메리카노"  
    st.session_state.size = "Tall"
    st.session_state.temperature = "Ice" 
    st.session_state.syrup = "없음" 
def make_latte():
    st.toast("카페라떼를 선택했습니다.")
    st.session_state.coffee = "카페라떼"
    st.session_state.size = "Grande"
    st.session_state.temperature = "Hot"
    st.session_state.syrup = "바닐라"
def make_mocha():
    st.toast("카페모카를 선택했습니다.")
    st.session_state.coffee = "카페모카"
    st.session_state.size = "Tall"
    st.session_state.temperature = "Hot"
    st.session_state.syrup = "초콜릿"

#---------------------------------------------------------------------
st.title("Coffee")  

if st.session_state.coffee != "":
    st.info(f"선택한 커피: {st.session_state.coffee}")

c1, c2, c3 = st.columns(3)

with c1:
    st.button("아메리카노", on_click=make_americano)
with c2:
    st.button("카페라떼", on_click=make_latte)
with c3:
    st.button("카페모카", on_click=make_mocha)

with st.form("coffee_form"):
    input_size = st.text_input("사이즈", key="size")
    input_temperature = st.text_input("온도", key="temperature")
    input_syrup = st.text_input("시럽", key="syrup")
    submit = st.form_submit_button("주문")
    reset = st.form_submit_button("초기화", on_click=clear_state)
#--------------------------------------------------------------------
if submit:
    st.subheader(f"주문한 커피: {st.session_state.coffee}")
    st.info(f"{input_size} / {input_temperature} / {input_syrup}")