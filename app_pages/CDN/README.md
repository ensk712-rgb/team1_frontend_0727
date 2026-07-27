# Cafe Menu Manager

카페 메뉴를 데이터로 관리하고 검색·분석하는 Streamlit 팀 프로젝트입니다. 메뉴 데이터를 `pandas` DataFrame으로 불러와 카테고리와 가격별로 조회하며, 이후 관리자 메뉴 관리 기능까지 구현합니다.

## 팀 구성

4인 팀 프로젝트이며 역할과 일정은 [프로젝트계획서.md](./프로젝트계획서.md)에서 확인할 수 있습니다.

## 기술 스택

- Python
- Streamlit
- pandas (`import pandas as pd`)
- CSV 파일 기반 데이터 관리
- `.venv` 가상환경

## 시작하기

PowerShell에서 프로젝트 폴더로 이동한 뒤 아래 명령을 실행합니다.

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install pandas
streamlit run app.py
```

브라우저에서 Streamlit이 안내하는 주소(기본값 `http://localhost:8501`)를 엽니다.

> 최초 구현 시 `requirements.txt`에 `pandas`를 추가해 두면 팀원 모두 같은 명령으로 개발 환경을 준비할 수 있습니다.

## 메뉴 데이터 예시

메뉴 데이터는 `data/menu.csv`에 아래 형식으로 저장합니다.

```csv
menu_id,name,category,price,is_sold_out,description,image_url
1,아메리카노,커피,4500,False,진한 에스프레소 베이스,
2,카페라떼,커피,5000,False,부드러운 우유와 에스프레소,
3,딸기 스무디,스무디,6000,True,상큼한 딸기 음료,
```

`price`는 숫자로 저장하고, `is_sold_out`은 `True` 또는 `False`로 입력합니다.

## 구현 목표

- 메뉴 전체 목록 표시
- 메뉴명 검색, 카테고리·가격 범위 필터
- 카테고리별 메뉴 수와 평균 가격 분석
- 관리자용 메뉴 등록·수정·삭제

## 협업 규칙

1. 작업 전에 담당 파일을 팀 채널에 알립니다.
2. 다른 팀원의 파일을 수정해야 하면 먼저 공유합니다.
3. 데이터 열 이름은 계획서의 정의를 따릅니다.
4. 기능 구현 후 실행 여부와 변경 내용을 팀장에게 공유합니다.

## 실행 문제 해결

- PowerShell에서 가상환경 활성화가 제한되면 현재 터미널에서 `Set-ExecutionPolicy -Scope Process Bypass`를 실행한 뒤 다시 활성화합니다.
- `ModuleNotFoundError: No module named 'pandas'`가 나타나면 가상환경을 활성화한 상태에서 `pip install pandas`를 실행합니다.
- Streamlit 실행을 끝내려면 터미널에서 `Ctrl + C`를 누릅니다.
