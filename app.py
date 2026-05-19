import streamlit as st

st.set_page_config(page_title="우리들 어린이 신문 교실", layout="centered")

st.title("📰 오늘의 어린이 신문 교실")
st.write("자기 학년에 맞는 버튼을 누르고 신문을 읽은 뒤 퀴즈를 풀어보세요!")

# 🔒 1단계에서 배운 우리반 비밀번호 설정 (아이들에게 알림장으로 알려주세요)
password = st.text_input("우리 반 비밀번호를 입력하세요 (힌트: 1234):", type="password")

if password == "1234":
    st.success("🔓 인증 성공! 오늘의 신문을 읽어봅시다.")
    st.markdown("---")
    
    # 학생 정보 입력
    name = st.text_input("자신의 이름을 입력하세요:")
    grade = st.radio("학년을 선택하세요:", ["1학년", "2학년", "3학년"])
    
    st.markdown("---")
    
    # 학년별 맞춤형 자료 화면
    if grade == "1학년":
        st.subheader("📺 1학년을 위한 신문 영상")
        st.info("💡 아래 영상을 끝까지 보고 퀴즈를 풀어보세요!")
        # 임시로 유익한 어린이 과학 영상 링크를 넣어두었습니다. 추후 Vrew 영상 등으로 교체 가능합니다.
        st.video("https://www.youtube.com/watch?v=FofGvjS_H6I") 
        
    elif grade == "2학년":
        st.subheader("🎨 2학년을 위한 그림 신문")
        # 어린이들이 이해하기 쉬운 귀여운 로봇 일러스트 링크입니다.
        st.image("https://images.unsplash.com/photo-1485827404703-89b55fcc595e?q=80&w=600", caption="우주정거장에 간 도우미 로봇")
        st.info("💡 [쉬운 글] 오늘 우주정거장에 새로운 로봇 친구가 도착했어요! 이 로봇은 우주비행사들을 도와 청소도 하고 사진도 찍어준대요. 위험한 일도 대신 해주는 고마운 친구랍니다.")
    
    elif grade == "3학년":
        st.subheader("✍️ 3학년을 위한 줄글 신문")
        st.markdown("""
        ### 우주로 간 인공지능 로봇, 우주비행사의 새로운 조력자 되다
        이번 달 전 세계의 주목을 받으며 발사된 우주선에 새로운 형태의 **인공지능(AI) 보조 로봇**이 탑재되었습니다. 
        
        이 로봇은 우주정거장 내부의 미세먼지를 측정하고 시설을 점검하는 등 인간에게 위험할 수 있는 임무를 대신 수행하게 됩니다. 
        
        전문가들은 이번 로봇 도입으로 우주비행사들의 업무 효율이 약 30% 이상 향상될 것으로 기대하고 있으며, 앞으로 더 다양한 분야에 로봇이 활용될 예정이라고 밝혔습니다.
        """)
    
    st.markdown("---")
    
    # 통합 퀴즈 섹션
    st.subheader("❓ 오늘의 확인 퀴즈")
    answer = st.radio("Q1. 이번에 우주정거장에 새로 도착해서 우주비행사를 도와주는 친구는 누구일까요?", 
                      ["선택 안 함", "1) 외계인 친구", "2) 인공지능 로봇", "3) 우주 강아지"], index=0)
    
    # 제출 버튼
    if st.button("정답 제출하기"):
        if not name:
            st.warning("⚠️ 이름을 먼저 입력해야 제출할 수 있어요!")
        elif answer == "선택 안 함":
            st.warning("⚠️ 퀴즈의 정답을 선택해 주세요!")
        else:
            # 기본 저장 메시지 (우선 화면에 기록을 띄워줍니다)
            st.success(f"🎉 {name} 학생! 성공적으로 제출되었습니다.")
            st.balloons() # 화면에 풍선 애니메이션 효과
            
            # 선생님 확인용 간이 대시보드 (화면 맨 아래에 임시 저장되게 구현)
            if 'db' not in st.session_state:
                st.session_state['db'] = []
            st.session_state['db'].append({"이름": name, "학년": grade, "선택정답": answer})
            
            # (옵션) 선생님 계정으로 로그인했을 때만 누적 데이터를 볼 수 있게 설정 가능
            st.write("📝 (임시 저장 확인용) 제출 기록:", st.session_state['db'])

else:
    if password: 
        st.error("❌ 비밀번호가 틀렸어요! 알림장을 다시 확인해 보세요.")
    st.stop()