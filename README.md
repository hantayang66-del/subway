# 🚇 서울지하철 승하차 분석 대시보드

서울 열린데이터광장의 **서울시 지하철 호선별 역별 승하차 인원 정보 API**를 활용하여, 선택한 날짜의 지하철 이용 현황을 한눈에 분석하고 시각화하는 Streamlit 기반 웹 대시보드입니다.

---

## ✨ 주요 기능

1. **날짜별 데이터 조회 (사이드바)**
   - 좌측 사이드바의 달력(`st.date_input`)을 통해 원하는 사용일자를 간편하게 선택할 수 있습니다.
2. **데이터 기본 정보 및 요약 통계**
   - 수집된 총 역/노선 수, 결측치, 중복 행 개수를 확인합니다.
   - 해당 날짜의 최대, 최소, 평균 총승객수를 지표(`st.metric`)로 제공합니다.
3. **역명별 총승객수 상위 3개 역**
   - 승차 및 하차 인원을 합산하여 가장 이용객이 많은 상위 3개 역을 순위별로 표시합니다.
4. **상위 10개 역/호선 승하차 현황 시각화**
   - 역명(호선명) 기준 총승객수 상위 10개 항목을 막대그래프(총승객수)와 꺾은선그래프(승차/하차 승객수)의 이중 축 차트로 시각화합니다.

---

## 🛠️ 사용 기술 및 라이브러리

- **Language:** Python 3
- **Web Framework:** Streamlit
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib
- **API Communication:** Requests

---

## 📁 프로젝트 파일 구성

```text
├── subwayapp.py        # Streamlit 메인 웹 애플리케이션 소스
├── requirements.txt    # 파이썬 필수 라이브러리 목록
├── packages.txt        # Streamlit Cloud 리눅스 환경 한글 폰트(fonts-nanum) 설치 목록
└── README.md           # 프로젝트 설명서
```

---

## 🚀 실행 및 배포 방법

### 1. API 키 발급
- [서울 열린데이터광장](https://data.seoul.go.kr/)에서 `CardSubwayStatsNew`(서울시 지하철 호선별 역별 승하차 인원 정보) API 인증키를 발급받습니다.

### 2. Streamlit Cloud 배포 설정
1. 본 저장소를 [Streamlit Community Cloud](https://share.streamlit.io/)에 연결합니다.
2. 배포 설정(`Advanced settings` → `Secrets`)에 발급받은 API 키를 아래와 같이 등록합니다.
   ```toml
   seoulkey = "발급받은_서울시_API_인증키"
   ```
3. 배포 완료 후 생성된 URL로 접속하여 대시보드를 확인합니다.

### 3. 로컬 환경 실행 (참고)
로컬에서 실행할 경우 프로젝트 폴더 내에 `.streamlit/secrets.toml` 파일을 생성하여 위와 동일하게 `seoulkey`를 입력한 뒤, 터미널에서 아래 명령어를 실행합니다.
```bash
pip install -r requirements.txt
streamlit run subwayapp.py
```