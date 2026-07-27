import streamlit as st

st.title("🤎카페 메뉴 설문지🤍")

with st.form("survey_form"):  
    name = st.text_input("이름")  
    topic = st.selectbox("가장 어려웠던 주제", ["실행", "입력", "레이아웃", "표", "차트"])  
    satisfaction = st.slider("수업 만족도", min_value=1, max_value=5, value=3)  
    comment = st.text_area("추가 의견") 
    submitted = st.form_submit_button("설문 제출")

if submitted:  # 제출 버튼을 누른 뒤에만 설문 결과를 화면에 표시합니다.
    st.subheader("설문 결과")  # 결과 영역의 제목을 표시합니다.
    st.write(f"이름: {name if name else '미입력'}")  # 이름이 비어 있으면 '미입력'으로 표시합니다.
    st.write(f"어려웠던 주제: {topic}")  # 선택한 주제를 화면에 출력합니다.
    st.write(f"만족도: {satisfaction}점")  # 슬라이더로 선택한 만족도 점수를 화면에 출력합니다.
    if comment:  # 추가 의견이 입력된 경우에만 의견 내용을 표시합니다.
        st.caption(comment)  # 보조 설명 형태로 추가 의견을 표시합니다.
else:  # 아직 제출 버튼을 누르지 않은 상태라면 안내 메시지를 표시합니다.
    st.info("설문 내용을 입력한 뒤 '설문 제출' 버튼을 눌러 주세요.")