import pandas as pd
from datetime import datetime
import calendar

BUDGET = 150000
CSV_PATH = "expenses.csv"


def load_expenses(path):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    df["amount"] = pd.to_numeric(df["amount"])
    return df


def analyze_expenses(df):
    total = df["amount"].sum()
    by_category = df.groupby("category")["amount"].sum().sort_values(ascending=False)

    today = datetime.today()
    days_passed = today.day
    days_in_month = calendar.monthrange(today.year, today.month)[1]

    expected_monthly_spending = total / days_passed * days_in_month

    return {
        "total": total,
        "by_category": by_category,
        "expected_monthly_spending": expected_monthly_spending,
    }


def make_feedback(result):
    feedback = []

    total = result["total"]
    expected = result["expected_monthly_spending"]
    top_category = result["by_category"].index[0]

    feedback.append(f"현재까지 총지출은 {total:,.0f}원입니다.")
    feedback.append(f"가장 지출이 큰 항목은 '{top_category}'입니다.")
    feedback.append(f"현재 소비 속도라면 이번 달 예상 지출은 {expected:,.0f}원입니다.")

    if expected > BUDGET:
        feedback.append("예산을 초과할 가능성이 높습니다. 이번 주에는 반복 소액 지출을 줄이는 것이 좋습니다.")
    else:
        feedback.append("현재 소비 속도는 예산 안에 들어올 가능성이 있습니다.")

    return feedback


def main():
    df = load_expenses(CSV_PATH)
    result = analyze_expenses(df)
    feedback = make_feedback(result)

    print("=== Smart Budget Coach Report ===")
    for line in feedback:
        print("-", line)

    print("\n[카테고리별 지출]")
    print(result["by_category"])


if __name__ == "__main__":
    main()
