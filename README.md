

## 기술 스택

- Python
- Streamlit
- pandas (`import pandas as pd`)
- 데이터베이스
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

> 구현에 사용하는 데이터베이스 종류와 연결 라이브러리는 수업에서 배운 방식에 맞춰 `requirements.txt`에 추가합니다. `pandas`도 함께 기록해 팀원들이 동일한 환경을 사용할 수 있게 합니다.

## 각자 파일 및 폴더명 설정방법
1. app_pages 폴더 밑에 본인들의 이니셜 이름으로 폴더를 생성.
2. 각자 본인 이니셜폴더 안에서 파일을 생성.
3. 파일이름은 동일하게 chart_df/survey/menu
4. 다른 파일이름은 본인이 하고싶은 파일명으로 생성.

## 본인의 폴더 안에서 테스트 하는 방법
- streamlit run .\app_pages\본인폴더이름\python파일

## 구현 목표

- 데이터베이스 메뉴 정보 조회
- 메뉴명 검색, 카테고리·가격 범위 필터
- 품절 여부 표시
- 카테고리별 메뉴 수와 평균 가격 분석
- DataFrame 기반 표와 차트 표시

## 협업 규칙

1. 작업 전에 담당 파일을 팀 채널에 알립니다.
2. 다른 팀원이 담당한 파일에 변경이 필요하면 먼저 공유합니다.
3. 테이블과 열 이름은 계획서의 정의를 따릅니다.
4. 개인 테스트를 활용하여서 작동여부를 확인한다.
5. 기능 구현 후 실행 여부와 변경 내용을 팀장에게 공유합니다.

## 실행 문제 해결

- PowerShell에서 가상환경 활성화가 제한되면 현재 터미널에서 `Set-ExecutionPolicy -Scope Process Bypass`를 실행한 뒤 다시 활성화합니다.
- `ModuleNotFoundError: No module named 'pandas'`가 나타나면 가상환경을 활성화한 상태에서 `pip install pandas`를 실행합니다.
<<<<<<< HEAD
- Streamlit 실행을 끝내려면 터미널에서 `Ctrl + C`를 누릅니다.
=======
- Streamlit 실행을 끝내려면 터미널에서 `Ctrl + C`를 누릅니다.
>>>>>>> 5d8efd3c040271ce1c9c9c9bd46c4e8cc0c84a3d
