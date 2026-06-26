# timeclock 개발 문서

## 개요

`timeclock` 프로젝트는 PySide6 기반의 데스크톱 애플리케이션으로, 엑셀 파일을 불러와 데이터 변환과 SQLite 데이터 저장을 지원하는 툴입니다. UI는 `pyside6-designer`로 설계된 `.ui` 파일을 사용하며, `.py` 코드로 변환하여 애플리케이션 로직과 연결합니다.

## 프로젝트 목표

1. 엑셀 파일(`.xlsx`, `.csv`)을 불러와 화면에 표 형태로 표시
2. 불러온 데이터에서 선택 또는 범위 삭제 기능 지원
3. SQLite 데이터베이스에 정리된 데이터를 저장하기 위한 SQLAlchemy 모델 구성
4. 탭 기반 UI를 통해 여러 작업 영역 제공

## 폴더 구조

```
timeclock/
├── README.md
├── DEVELOPMENT.md
├── suga_2026.xlsx
├── ui/
│   ├── main_window.ui
│   └── ...
├── src/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── views.py
│   ├── controllers.py
│   └── utils.py
└── requirements.txt
```

## 기술 스택

- Python 3.11
- PySide6
- PySide6 Designer
- SQLite3
- SQLAlchemy
- pandas (엑셀/CSV 로딩 용도)

## UI 설계

### 탭 구성

- 탭 0: 엑셀/CSV 불러오기 및 데이터 전처리
- 탭 1: DB 정보 표시 및 그룹 설정 확인
- 탭 2: 2번 탭의 정리된 DB 데이터를 활용할 기능(추후 확장)

### 탭 0: 엑셀 로드 및 편집

- 파일 선택 버튼
- 파일 선택 다이얼로그에서 `.xlsx`, `.csv` 필터 제공
- 로드된 데이터는 테이블 그리드에 표시
- 행 다중 선택 지원
- 시작 행 번호, 끝 행 번호 입력 필드
- 삭제 버튼 클릭 시 지정 범위의 행 삭제
- 저장 버튼 클릭 시 SQLite3에 저장

### 탭 1: DB 보기 및 그룹 설정

- DB 레코드 요약 표시
- 그룹 필터 또는 그룹 선택 드롭다운
- 그룹 매핑 상태 확인 뷰
- 필요한 경우 그룹 편집/재설정 버튼

### 탭 2: 추가 기능 영역

- 현재는 비워둔 상태로 템플릿 형태로 유지
- 추후 분석, 보고서, 통계 등 기능 확장 예정

## 데이터 모델

`SQLAlchemy` 모델은 `suga_2026.xlsx` 헤더를 기반으로 구성합니다.

### 후보 모델 필드

- `id`: Integer, Primary Key
- `suga_code` (`수가코드`): String
- `effective_date` (`적용일자`): Date/String
- `category_number` (`분류번호`): String
- `korean_name` (`한글명`): String
- `calculation_name` (`산정명칭`): String
- `division_1_2` (`1_2구분`): String
- `procedure_type` (`시술구분`): String
- `oriental_hospital_fee` (`한방병의원단가`): Numeric
- `hospital_fee` (`병원단가`): Numeric
- `public_health_institution_fee` (`보건기관단가`): Numeric
- `dental_hospital_fee` (`치과병원단가`): Numeric
- `nursing_psych_institution` (`요양·정신병원`): Numeric
- `relative_value_score` (`상대가치점수`): Numeric
- `classification` (`장구분`): String

## 데이터 흐름

1. 사용자 탭 0에서 파일 선택
2. 파일을 읽어 `pandas.DataFrame`로 변환
3. UI 테이블에 표시
4. 사용자 선택 또는 범위 삭제 수행
5. 변경된 데이터를 SQLite 저장
6. 탭 1에서 DB 레코드를 조회하여 그룹 상태 확인

## 개발 단계

### 1. 개발 준비

- `requirements.txt` 작성
- PySide6 Designer 설치
- 프로젝트 디렉터리 구조 생성

### 2. UI 생성

- `main_window.ui`를 생성하고 탭 위젯, 버튼, 입력 필드, 테이블 뷰를 배치
- `.ui` 파일을 `pyside6-uic`로 `.py`로 변환

### 3. 데이터 모델 구현

- `src/models.py`에 SQLAlchemy 모델 정의
- `src/database.py`에 DB 세션 생성 및 초기화 함수 구현

### 4. 파일 로딩 및 테이블 바인딩

- `src/utils.py`에 `.xlsx`, `.csv` 파일 로딩 함수 작성
- `src/views.py` 또는 `src/controllers.py`에 테이블 모델 연결 로직 작성

### 5. 삭제 및 저장 기능

- 삭제 버튼 이벤트: 선택된 행 또는 범위 삭제
- 저장 버튼 이벤트: 데이터 검증 후 DB 저장

### 6. 검증

- `suga_2026.xlsx`를 불러와 UI에서 표시
- 삭제 기능 확인
- DB 저장 및 조회 확인

## 파일명 및 모듈 제안

- `requirements.txt`
- `ui/main_window.ui`
- `src/main.py`
- `src/models.py`
- `src/database.py`
- `src/controllers.py`
- `src/utils.py`

## 요구 사항 요약

- PySide6 + PySide6 Designer 기반
- 탭 UI
- `.xlsx` / `.csv` 로드 및 그리드 표시
- 행 다중 선택 및 범위 삭제
- SQLite3 저장 (SQLAlchemy 사용)
- `suga_2026.xlsx` 헤더 기준 모델 설계
- “지금 개발하지 않음” — 문서만 작성

## 다음 단계

1. `requirements.txt` 작성
2. `ui/main_window.ui` 설계
3. SQLAlchemy 모델/DB 초기화 구현
4. `.ui` -> `.py` 변환 파이프라인 구성
5. UI 이벤트 연결 및 기능 완성
