# 햄버거 메뉴 조회 · 분석 프로그램

Streamlit과 Pandas를 사용해 햄버거 메뉴를 검색하고, 카테고리·품절 상태·가격으로 필터링한 뒤 표와 차트로 분석 결과를 보여 주는 프로그램입니다.

## 기술 스택

- Python
- Streamlit
- pandas
- `.venv` 가상환경

## 시작하기

PowerShell에서 프로젝트 폴더로 이동한 뒤 아래 명령을 실행합니다.

```powershell
.\.venv\Scripts\Activate.ps1
pip install streamlit pandas
streamlit run .\app_pages\idh\survey.py
```

브라우저에서 Streamlit이 안내하는 주소를 열면 됩니다. 기본 주소는 `http://localhost:8501`입니다.

## 파일 역할

- `menu.py`: 햄버거, 사이드, 음료 메뉴의 가짜 데이터를 저장하는 파일입니다.
- `survey.py`: Streamlit 화면을 만들고 메뉴 검색, 카테고리·품절·가격 필터, 표와 차트를 표시하는 파일입니다.
- `chart_df.py`: 카테고리별 메뉴 수와 평균 가격을 계산하는 파일입니다.

## 구현 기능

- 메뉴명 검색
- 카테고리 선택: 전체, 버거, 사이드, 음료
- 품절 상태 선택: 전체, 판매 중, 품절
- 가격 범위 선택
- 필터링된 메뉴를 DataFrame 표로 표시
- 카테고리별 메뉴 수와 평균 가격 분석
- 카테고리별 메뉴 수와 평균 가격을 막대 차트로 표시

## 프로그램 동작 순서

```text
메뉴 데이터 불러오기
→ 메뉴명 검색
→ 카테고리 선택
→ 품절 상태 선택
→ 가격 범위 선택
→ 최종 메뉴 표 표시
→ 카테고리별 메뉴 수와 평균 가격 분석
→ 막대 차트 표시
```

## 메뉴 데이터 형식

`menu.py`에는 메뉴명, 카테고리, 가격, 품절 여부를 작성합니다.

```python
{
    "메뉴명": "불고기 버거",
    "카테고리": "버거",
    "가격": 5500,
    "품절": "아니오"
}
```

## 폴더 안에서 테스트하는 방법

프로젝트 최상위 폴더에서 아래 명령을 실행합니다.

```powershell
streamlit run .\app_pages\idh\survey.py
```

또는 `app_pages\idh` 폴더로 이동한 뒤 아래처럼 실행합니다.

```powershell
streamlit run survey.py
```

## 실행 문제 해결

- 가상환경 활성화가 제한되면 현재 PowerShell에서 아래 명령을 실행한 뒤 다시 활성화합니다.

  ```powershell
  Set-ExecutionPolicy -Scope Process Bypass
  ```

- `ModuleNotFoundError: No module named 'pandas'` 또는 Streamlit 관련 오류가 나타나면 가상환경을 활성화한 상태에서 아래 명령을 실행합니다.

  ```powershell
  pip install streamlit pandas
  ```

- Streamlit 실행을 종료하려면 터미널에서 `Ctrl + C`를 누릅니다.

## 향후 개선 방향

- 가짜 메뉴 데이터 대신 데이터베이스에서 메뉴 정보를 조회
- 메뉴 사진과 메뉴 설명 추가
- 메뉴 등록, 수정, 삭제 기능 추가
- 사용자별 즐겨찾기 메뉴 기능 추가
