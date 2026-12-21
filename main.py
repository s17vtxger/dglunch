import streamlit as st

# 1. 웹 페이지의 기본 설정 (브라우저 탭 제목과 아이콘 지정)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered",
)

# 2. 화면 상단 제목 및 날짜 안내
st.title("두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")
st.write("마음에 드는 메뉴의 하트 버튼을 눌러 주세요!")
st.divider()  # 가로 구분선 추가

# 3. 급식 메뉴와 그림 주소(URL) 목록 정의 (딕셔너리 형태)
# "메뉴 이름": "그림 주소" 형식으로 저장합니다.
menu_items = {
    "추가밥": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp",
    "영양닭죽": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp",
    "돈육메추리알조림": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp",
    "오징어초무침": "https://greatsong.github.io/screens/meal/d/800f37310d.webp",
    "동치미": "https://greatsong.github.io/screens/meal/d/79163127dc.webp",
    "군고구마": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp",
    "흰우유": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp",
}

# 4. session_state를 이용해 메뉴별 하트 수 저장하기
# 스트림릿은 버튼을 누를 때마다 코드를 처음부터 다시 실행하므로,
# 숫자가 0으로 초기화되지 않도록 session_state에 기록해 둡니다.
if "likes" not in st.session_state:
  # 모든 메뉴의 하트 수를 0으로 초기화
  st.session_state.likes = {menu: 0 for menu in menu_items}

# 5. 메뉴를 한 줄씩 화면에 표시하고, 그림·이름·하트 버튼 배치하기
for menu, img_url in menu_items.items():
  # 화면을 가로로 3개 칸(비율 1:2:1)으로 나눕니다.
  # vertical_alignment="center"를 쓰면 그림, 글자, 버튼의 세로 중앙이 깔끔하게 맞습니다.
  col_img, col_name, col_btn = st.columns(
      [1, 2, 1], vertical_alignment="center"
  )

  with col_img:
    # 왼쪽 칸: 메뉴 그림 표시 (너비 80픽셀로 깔끔하게 통일)
    st.image(img_url, width=80)

  with col_name:
    # 가운데 칸: 메뉴 이름을 글자로 표시
    st.markdown(f"#### {menu}")

  with col_btn:
    # 현재 메뉴의 하트 수 가져오기
    count = st.session_state.likes[menu]

    # 오른쪽 칸: 하트 버튼 생성
    # key 값은 버튼마다 겹치지 않게 고유한 이름으로 지정합니다.
    if st.button(f"❤️ {count}", key=f"btn_{menu}", use_container_width=True):
      # 버튼을 누르면 해당 메뉴의 하트 수를 1 증가시킵니다.
      st.session_state.likes[menu] += 1
      # 바뀐 숫자를 버튼에 즉시 반영하기 위해 화면을 새로고침합니다.
      st.rerun()

# 6. 하단 구분선 및 안내 문구
st.divider()
st.caption(
    "※ 하트 수는 현재 열려 있는 브라우저 탭에서만 유지되며, 새로고침하면"
    " 초기화됩니다."
)
