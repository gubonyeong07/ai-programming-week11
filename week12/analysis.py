def 정제(df):
    정제된_df = df.copy()
    print(f"시작: {len(정제된_df)}행")

    # 점수가 비어 있는 행을 삭제한다.
    이전_행수 = len(정제된_df)
    정제된_df = 정제된_df.dropna(subset=["점수"])
    print(f"빈 칸 제거 후: {len(정제된_df)}행 남음 / {이전_행수 - len(정제된_df)}행 제거")

    # 모든 열의 값이 같은 중복 행을 삭제한다.
    이전_행수 = len(정제된_df)
    정제된_df = 정제된_df.drop_duplicates()
    print(f"중복 제거 후: {len(정제된_df)}행 남음 / {이전_행수 - len(정제된_df)}행 제거")

    # 반과 과목 앞뒤의 공백을 제거한다.
    정제된_df["반"] = 정제된_df["반"].str.strip()
    정제된_df["과목"] = 정제된_df["과목"].str.strip()
    print(f"공백 제거 후: {len(정제된_df)}행 남음 / 행 제거 없음")

    # 점수가 0~100 범위를 벗어난 행을 삭제한다.
    범위_안_점수 = 정제된_df["점수"].between(0, 100)
    범위_밖_값 = 정제된_df.loc[~범위_안_점수, "점수"].tolist()
    이전_행수 = len(정제된_df)
    정제된_df = 정제된_df[범위_안_점수]
    print(
        f"범위 밖 제거 후: {len(정제된_df)}행 남음 / "
        f"{이전_행수 - len(정제된_df)}행 제거 / 값: {범위_밖_값}"
    )

    return 정제된_df


def 수학만(정제된_df):
    수학_df = 정제된_df[정제된_df["과목"] == "수학"]
    print(f"수학 행 수: {len(수학_df)}")
    return 수학_df


def 반별평균(df):
    결과 = df.groupby("반").agg(
        개수=("점수", "size"),
        평균=("점수", "mean"),
        중앙값=("점수", "median"),
        최댓값=("점수", "max"),
    ).round(2)
    print(결과)
    return 결과["평균"]


def 과목_반별_평균(정제된_df):
    결과 = 정제된_df.groupby(["과목", "반"])["점수"].mean()
    print(결과)
    return 결과
