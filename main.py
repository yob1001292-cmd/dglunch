# main.py
# 두근두근 급식실 - 메뉴별 하트 버튼 앱

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 앱 제목
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 3. 메뉴 목록 (리스트에 문자열로 저장)
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 4. 하트 수를 저장할 공간 만들기
# st.session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 줍니다.
# 처음 실행할 때만 '메뉴 이름: 0' 형태의 딕셔너리를 만듭니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {menu: 0 for menu in menus}


# 5. 버튼을 눌렀을 때 실행될 함수
# 해당 메뉴의 하트 수를 1 올립니다.
def add_heart(menu_name):
    st.session_state.hearts[menu_name] += 1


# 6. 메뉴를 한 줄씩 보여주기
for menu in menus:
    # 한 줄을 두 칸(메뉴 이름 / 버튼)으로 나눕니다.
    col1, col2 = st.columns([3, 2])

    # 왼쪽 칸: 메뉴 이름 글자로 표시
    with col1:
        st.write(f"**{menu}**")

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 현재 하트 수가 보입니다)
    with col2:
        st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{menu}",          # 버튼마다 서로 다른 key가 필요합니다.
            on_click=add_heart,           # 클릭하면 add_heart 함수 실행
            args=(menu,),                 # 함수에 메뉴 이름을 전달
        )
