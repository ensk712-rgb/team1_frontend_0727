# 5팀 카페 메뉴 Streamlit 앱

Streamlit과 pandas를 활용해 만든 카페 메뉴 관리·주문 체험 과제입니다. 사이드바에서 페이지를 이동하며 메뉴 데이터, 가격과 재고 현황, 커스텀 메뉴 선택, 주문 설문을 확인할 수 있습니다.

## 주요 기능

### 1. 카페 메뉴 데이터 조회 및 차트

- 아메리카노, 카페라떼, 바닐라라떼 등 카페 메뉴 데이터를 `pandas.DataFrame`으로 표시합니다.
- 최소 가격 슬라이더와 메뉴 선택 상자로 원하는 메뉴를 필터링합니다.
- 필터링된 결과를 바탕으로 메뉴 수, 평균 가격, 평균 재고를 지표로 보여 줍니다.
- 메뉴별 가격을 선 그래프로 시각화합니다.

### 2. 커스텀 메뉴 제작

- 추천 커스텀 메뉴 버튼을 눌러 메뉴명, 가격, 카테고리, 옵션을 빠르게 선택합니다.
- 선택한 메뉴와 옵션, 요청 사항을 입력해 주문 내용을 확인합니다.
- 초기화 기능으로 입력 값을 다시 비울 수 있습니다.

### 3. 카페 메뉴 설문조사

- 수량, 메뉴명, 음료 크기, 추가 토핑을 선택합니다.
- 매장/포장 여부와 주문 만족도를 입력합니다.
- 요청 사항을 작성한 뒤 주문 내용을 제출합니다.

## 화면 구성

| 페이지 | 파일 | 내용 |
| --- | --- | --- |
| 홈 | `app_pages/01_home.py` | 앱의 첫 화면 |
| 로그인 | `app_pages/00_login.py` | 로그인 화면 |
| 회원가입 | `app_pages/02_signup.py` | 회원가입 화면 |
| 카페 재고량 | `app_pages/CDN/chart_df.py` | 메뉴 데이터 표, 가격 필터, 재고·가격 분석 차트 |
| 카페 메뉴 커스텀 제작 | `app_pages/CDN/menu.py` | 추천 메뉴 선택 및 커스텀 주문 폼 |
| 카페 메뉴 설문조사 | `app_pages/CDN/survey.py` | 주문 정보와 만족도 설문 폼 |

## 사용 기술

- Python
- Streamlit
- pandas
- Streamlit Session State
- `.venv` 가상환경

## 실행 방법

PowerShell에서 프로젝트 폴더로 이동한 뒤 실행합니다.

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install pandas
streamlit run app.py
```

실행 후 브라우저에서 표시되는 주소(기본값 `http://localhost:8501`)로 접속합니다.

## 프로젝트 구조

```text
team1_frontend_0727/
├── app.py                         # 앱 설정 및 페이지 이동 메뉴
├── app_pages/
│   ├── 00_login.py                 # 로그인
│   ├── 01_home.py                  # 홈
│   ├── 02_signup.py                # 회원가입
│   └── CDN/
│       ├── chart_df.py             # 메뉴 DataFrame·필터·차트
│       ├── menu.py                 # 커스텀 메뉴 제작
│       └── survey.py               # 주문 설문조사
├── requirements.txt
└── README.md
```

## pandas 활용 예시

`chart_df.py`에서는 메뉴 목록을 DataFrame으로 만들고 가격 조건에 맞는 메뉴만 골라 통계를 계산합니다.

```python
df = pd.DataFrame(menu)
filtered_df = df[df["price"] >= min_price]
average_price = filtered_df["price"].mean()
```

가격 열은 숫자형이어야 비교와 평균 계산이 가능합니다. 문자열 가격 데이터라면 `pd.to_numeric()`으로 변환한 뒤 사용합니다.

## 문제 해결

- `ModuleNotFoundError: No module named 'pandas'` 오류: 가상환경을 활성화한 뒤 `pip install pandas`를 실행합니다.
- 실행을 멈추려면 터미널에서 `Ctrl + C`를 누릅니다.
- 브라우저 탭의 앱 아이콘 또는 제목이 바뀌지 않으면 서버를 다시 실행하고 `Ctrl + F5`로 새로고침합니다.
