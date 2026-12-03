# analysis.py - 성적 CSV 정제와 반별 통계 분석 (pandas만 사용)
import pandas as pd


def 정제(df):
    df = df.copy()  # 원본 df는 건드리지 않고 복사본으로 작업
    print("시작        ", len(df))

    # 1) 점수가 비어 있는 행 삭제
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거  ", len(df))

    # 2) 모든 열이 같은 중복 행은 하나만 남김
    df = df.drop_duplicates()
    print("중복 제거   ", len(df))

    # 3) 반, 과목의 앞뒤 공백 제거
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print("공백 제거   ", len(df), "(행 수는 그대로)")

    # 4) 점수가 0~100 밖인 행 삭제
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거", len(df))
    return df


def 반별평균(df):
    # 반 이름을 키로 하는 평균 점수 (Series), 소수 둘째 자리 반올림
    return df.groupby("반")["점수"].mean().round(2)


def 반별통계(df):
    # 반별 개수·평균·중앙값·최댓값을 한 표로
    표 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"])
    return 표.round(2)


if __name__ == "__main__":
    원본 = pd.read_csv("scores_2026.csv")
    df = 정제(원본)

    print("\n[B] 필터링")
    수학 = df[df["과목"] == "수학"]
    print("수학 행 수:", len(수학))
    응용 = df[(df["반"] == "1반") & (df["점수"] >= 90)]
    print("1반이면서 90점 이상 행 수:", len(응용))

    print("\n[C] 그룹화")
    print(df.groupby("반")["점수"].mean().round(2))
    print(df.groupby(["과목", "반"])["점수"].agg(["count", "mean"]).round(2))

    print("\n[D] 통계")
    print(반별통계(df))

    print("\n[검증] 합계 / 개수 일치")
    print(df.groupby("반")["점수"].sum().sum(), df["점수"].sum())
    print(df.groupby("반")["점수"].count().sum(), len(df))
