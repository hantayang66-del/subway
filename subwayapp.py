import datetime

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import requests
import streamlit as st

인증키 = st.secrets.get("seoulkey")

plt.rcParams["font.family"] = "NanumGothic"
plt.rcParams["axes.unicode_minus"] = False

# 사이드바
st.sidebar.header("날짜 선택")
selected_date = st.sidebar.date_input(
    "사용일자를 선택하세요",
    value=datetime.date.today() - datetime.timedelta(days=4),
    max_value=datetime.date.today(),
)
use_ymd = selected_date.strftime("%Y%m%d")
formatted_date = selected_date.strftime("%Y년 %m월 %d일")

# 메인 영역
st.markdown("<h1 style='text-align: center;'>서울지하철 승하차 분석 대시보드</h1>", unsafe_allow_html=True)

with st.expander("프로젝트 설명서 보기 (클릭해 보세요)"):
    st.write("서울 열린데이터광장 API를 활용하여 지하철 역별 승하차 인원을 분석하는 웹 프로그램입니다.")
    st.write("좌측 사이드바의 달력에서 원하는 사용일자를 선택하면 해당 날짜의 데이터를 조회합니다.")
    st.write("데이터 요약 통계, 상위 3개 역 순위, 상위 10개 역/호선 승하차 현황 그래프를 제공합니다.")

st.divider()

url = f"http://openapi.seoul.go.kr:8088/{인증키}/json/CardSubwayStatsNew/1/1000/{use_ymd}"
response = requests.get(url)
data = response.json()

if "CardSubwayStatsNew" not in data or "row" not in data["CardSubwayStatsNew"] or len(data["CardSubwayStatsNew"]["row"]) == 0:
    st.warning("해당 사용일자의 데이터가 없습니다. 다른 날짜를 선택해주세요.")
    st.stop()

rows = data["CardSubwayStatsNew"]["row"]
df = pd.DataFrame(rows)
df["GTON_TNOPE"] = pd.to_numeric(df["GTON_TNOPE"], errors="coerce")
df["GTOFF_TNOPE"] = pd.to_numeric(df["GTOFF_TNOPE"], errors="coerce")
df["총승객수"] = df["GTON_TNOPE"] + df["GTOFF_TNOPE"]

st.subheader("[데이터 기본 정보]")
col1, col2, col3 = st.columns(3)
col1.metric("총 수집된 역/노선 수", f"{len(df):,} 개")
col2.metric("결측치", f"{df.isnull().sum().sum():,} 개")
col3.metric("중복 행", f"{df.duplicated().sum():,} 개")

st.subheader("[총승객수 통계 요약]")
col4, col5, col6 = st.columns(3)
col4.metric("최대 총승객수", f"{df['총승객수'].max():,.0f} 명")
col5.metric("최소 총승객수", f"{df['총승객수'].min():,.0f} 명")
col6.metric("평균 총승객수", f"{df['총승객수'].mean():,.0f} 명")

st.subheader("[역명별 총승객수 상위 3개 역]")
top3 = df.groupby("SBWY_STNS_NM")["총승객수"].sum().sort_values(ascending=False).head(3)
for rank, (station, total) in enumerate(top3.items(), start=1):
    st.write(f"**{rank}위. {station}** : {total:,.0f}명")

df["역명(호선명)"] = df["SBWY_STNS_NM"] + "(" + df["SBWY_ROUT_LN_NM"] + ")"
grouped = df.groupby("역명(호선명)", as_index=False)[["GTON_TNOPE", "GTOFF_TNOPE", "총승객수"]].sum()
top10 = grouped.sort_values(by="총승객수", ascending=False).head(10)

fig, ax1 = plt.subplots(figsize=(14, 7))

x = np.arange(len(top10))
ax1.bar(x, top10["총승객수"], width=0.8, color="skyblue", label="총승객수")
ax1.set_ylabel("총승객수")
ax1.yaxis.grid(True)

ax2 = ax1.twinx()
ax2.plot(x, top10["GTON_TNOPE"], marker="o", color="darkorange", label="승차총승객수")
ax2.plot(x, top10["GTOFF_TNOPE"], marker="s", color="blue", label="하차총승객수")
ax2.set_ylabel("승하차 승객수")
ax2.set_yticks(np.arange(0, 140001, 20000))
ax2.set_ylim(0, 140000)

ax1.set_xticks(x)
ax1.set_xticklabels(top10["역명(호선명)"], rotation=45, ha="right")

handles1, labels1 = ax1.get_legend_handles_labels()
handles2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(handles1 + handles2, labels1 + labels2, loc="upper right")

plt.title(f"[{formatted_date}] 지하철 역명(호선명) 기준 승하차 인원 상위 10개 항목")
plt.tight_layout()

st.pyplot(fig)
