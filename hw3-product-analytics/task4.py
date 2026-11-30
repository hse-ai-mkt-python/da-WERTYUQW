"""
Задание 4. Отчёт по аудитории: DAU, WAU, MAU.

Работаете с очищенным логом events (data/clean_events.csv). Активный пользователь за день - тот,
у кого в этот день (event_date) есть хотя бы одно событие любого типа.
"""

import pandas as pd


def audience_report(events: pd.DataFrame) -> dict:
    """
    Соберите отчёт по аудитории за каждый календарный день от первого до последнего дня в events.
    Верните словарь из четырёх Series с одинаковым индексом - даты по порядку:
        "dau" - число активных пользователей за день (целые числа);
        "wau" - число пользователей, активных хотя бы в один из 7 последних дней, включая сам день;
            для первых 6 дней - NaN;
        "mau" - то же за 28 последних дней; для первых 27 дней - NaN;
        "stickiness" - dau / mau; где mau не определён, - NaN.

    Пример: a активен 01.01 и 07.01, b - 03.01, данные с 01.01 по 07.01 -> dau 1, 0, 1, 0, 0, 0, 1;
    wau NaN за 01.01-06.01 и 2 за 07.01.
    """
    users_by_day = {}
    for day, rows in events.groupby("event_date"):
        users_by_day[day] = set(rows["user_id"].dropna())

    dates = pd.DatetimeIndex([], name="event_date")
    if users_by_day:
        dates = pd.date_range(
            min(users_by_day), max(users_by_day), freq="D", name="event_date"
        )

    day_users = [users_by_day.get(day, set()) for day in dates]

    dau = pd.Series([len(users) for users in day_users], index=dates, dtype=int)
    wau = pd.Series(float("nan"), index=dates)
    mau = pd.Series(float("nan"), index=dates)

    for i in range(len(dates)):
        if i >= 6:
            week_users = set().union(*day_users[i - 6:i + 1])
            wau.iloc[i] = len(week_users)

        if i >= 27:
            month_users = set().union(*day_users[i - 27:i + 1])
            mau.iloc[i] = len(month_users)

    stickiness = dau / mau.where(mau != 0)

    return {
        "dau": dau,
        "wau": wau,
        "mau": mau,
        "stickiness": stickiness,
    }


if __name__ == "__main__":
    # Готовый код запуска - менять не нужно.
    from pathlib import Path

    events = pd.read_csv(
        Path(__file__).parent / "data" / "clean_events.csv",
        dtype={"user_id": "str"},
        parse_dates=["event_ts", "event_date"],
    )
    print(pd.DataFrame(audience_report(events)).tail(10))
