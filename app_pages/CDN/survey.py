import streamlit as st

st.title("🤎카페 메뉴 설문지🤍")

def clear_state():
    st.session_state["coffee"] = "" 
    st.session_state["price"] = ""
    st.session_state["category"] = ""
    st.session_state["option"] = ""

with st.form("coffee_form"):
    quantity = st.number_input("수량",min_value=1,value=1)
    menu = st.text_input("메뉴 이름")
    size = st.selectbox("음료 크기",["레귤러","벤티","그란데"])
    toppings = st.multiselect(
        "추가 토핑",
        ["아이스크림","휘핑크림","연하게","1샷추가","2샷추가"]
    )
    take_away = st.checkbox("포장인가요?")
    review = st.slider("설문 만족도",min_value=0,max_value=100,value=50)
    request = st.text_area("요청 사항")

    left_col, right_col = st.columns(2)
    with left_col:
        submit = st.form_submit_button("제출")
    with right_col:
        reset = st.form_submit_button("초기화",on_click= clear_state)
if submit:
    st.subheader(f"당신이 선택한 커피는 {st.session_state.coffee}")
    st.caption("맛있게 드세요!!☕")
else:  # 아직 제출 버튼을 누르지 않은 상태라면 안내 메시지를 표시합니다.
    st.info("설문 내용을 입력한 뒤 '설문 제출' 버튼을 눌러 주세요.")