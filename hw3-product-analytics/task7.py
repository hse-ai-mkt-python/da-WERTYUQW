"""
Задание 7. Отчёт по каналам привлечения: CAC и ROMI.

Работаете с очищенными events и users. Затраты на рекламу - spend (data/marketing_spend.csv):
week - понедельник недели, channel - канал, spend - затраты в рублях за неделю.
Выручка - покупки (purchase) минус возвраты (refund).
"""

import pandas as pd


def channel_report(users: pd.DataFrame, events: pd.DataFrame, spend: pd.DataFrame) -> pd.DataFrame:
    """
    Соберите отчёт по каналам за весь период данных. Канал пользователя - channel в users.
    Верните DataFrame: индекс - все каналы, которые есть в users или в spend, по алфавиту; столбцы:
        "users" - число пользователей канала (целое);
        "paying_users" - число пользователей канала с хотя бы одной покупкой (целое);
        "spend" - затраты на канал, 0 если затрат не было;
        "revenue" - выручка от пользователей канала;
        "cac" - затраты на одного пользователя канала;
        "romi" - (revenue - spend) / spend.
    Если затрат нет, cac и romi - NaN; если нет пользователей, cac - NaN.

    Пример: a и b пришли из ads_search, a купил на 3000; затраты на ads_search - 600 и 400
    за две недели -> users 2, paying_users 1, spend 1000, revenue 3000, cac 500, romi 2.0.
    """
    channel_names = pd.concat([users["channel"], spend["channel"]])
    channels = pd.Index(sorted(channel_names.dropna().unique()), name="channel")
    report = pd.DataFrame(index=channels)

    counts = users.groupby("channel")["user_id"].nunique()
    report["users"] = counts.reindex(channels, fill_value=0)

    linked = events.merge(users[["user_id", "channel"]], on="user_id")
    purchases = linked.loc[linked["event"] == "purchase"]
    refunds = linked.loc[linked["event"] == "refund"]

    paying = purchases.groupby("channel")["user_id"].nunique()
    report["paying_users"] = paying.reindex(channels, fill_value=0)

    costs = spend.groupby("channel")["spend"].sum()
    report["spend"] = costs.reindex(channels, fill_value=0)

    income = purchases.groupby("channel")["amount"].sum()
    returned = refunds.groupby("channel")["amount"].sum()
    report["revenue"] = income.reindex(channels, fill_value=0) - returned.reindex(
        channels, fill_value=0
    )

    user_count = report["users"].where(report["users"] != 0)
    nonzero_spend = report["spend"].where(report["spend"] != 0)
    report["cac"] = nonzero_spend / user_count
    report["romi"] = (report["revenue"] - report["spend"]) / nonzero_spend

    return report


if __name__ == "__main__":
    # Готовый код запуска - менять не нужно.
    from pathlib import Path

    DATA = Path(__file__).parent / "data"
    events = pd.read_csv(DATA / "clean_events.csv", dtype={"user_id": "str"}, parse_dates=["event_ts", "event_date"])
    users = pd.read_csv(DATA / "clean_users.csv", dtype={"user_id": "str"}, parse_dates=["signup_date"])
    spend = pd.read_csv(DATA / "marketing_spend.csv", parse_dates=["week"])
    print(channel_report(users, events, spend).round(2))
