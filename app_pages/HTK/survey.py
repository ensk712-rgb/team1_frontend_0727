import streamlit as st 

st.title("좋아하는 간식 설문")

with st.form("snack_survey_form"):
    name = st.text_input("이름")
    snack = st.selectbox("가장 좋아하는 간식은?",["떡볶이", "피자", "치킨", "과자"])
    count = st.slider("일주일에 간식을 몇 번 먹나요?",min_value=1,max_value=7,value=3)
    comment = st.text_area("추가 의견")
    submitted = st.form_submit_button("설문 제출")
#--------------------------------------------------------------------
if submitted:
    st.subheader("설문 결과")
    st.write(f"이름: {name if name else '미입력'}")
    st.write(f"좋아하는 간식: {snack}")
    st.write(f"일주일 간식 횟수: {count}번")
    if comment:
        st.caption(f"한마디: {comment}")
else:
    st.info("설문 내용을 입력한 뒤 '설문 제출' 버튼을 눌러 주세요.")