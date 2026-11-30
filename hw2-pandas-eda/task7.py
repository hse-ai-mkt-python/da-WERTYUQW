"""
Задание 7. Динамика выручки.

Работаете с чистыми продажами sales (столбцы - как в задании 3). Выручка строки -
quantity * price, день продажи - дата invoice_date без времени. Неделя - с понедельника
по воскресенье.
"""

import pandas as pd


def daily_revenue(sales: pd.DataFrame) -> pd.Series:
    """
    Посчитайте выручку за каждый календарный день от первого до последнего дня в sales.
    Верните Series: индекс - даты (datetime64, без времени) по порядку, значения - выручка;
    в дни без продаж - 0.

    Пример: продажи 2010-05-03 на 20 и 2010-05-05 на 3 -> 2010-05-03: 20, 2010-05-04: 0,
    2010-05-05: 3.
    """
    dates = sales["invoice_date"].dt.normalize()
    revenue = sales["quantity"] * sales["price"]
    totals = revenue.groupby(dates).sum()

    if totals.empty:
        return totals

    all_days = pd.date_range(totals.index.min(), totals.index.max(), freq="D")
    return totals.reindex(all_days, fill_value=0)


def weekly_report(sales: pd.DataFrame) -> dict:
    """
    Соберите отчёт о динамике. Верните словарь:
        "weekly" - Series выручки по неделям: индекс - дата понедельника каждой недели по
            порядку, от первой до последней недели в sales, в неделях без продаж - 0; первая
            и последняя недели могут быть неполными - считайте их как есть;
        "wow" - Series изменения недельной выручки к предыдущей неделе в процентах:
            100 * (эта неделя - прошлая) / прошлая, индекс как у "weekly"; для первой недели
            и для недели после недели с нулевой выручкой - NaN;
        "rolling_7d" - Series: для каждого дня (как в daily_revenue) выручка за последние
            7 календарных дней, включая сам день; для первых 6 дней - NaN;
        "best_week" - понедельник недели с наибольшей выручкой (pd.Timestamp), при
            равенстве - более ранний;
        "zero_weeks" - список понедельников недель без продаж (pd.Timestamp) по порядку.

    Пример: выручка по неделям с понедельников 2010-12-20, 2010-12-27, 2011-01-03 - 40, 0, 40 ->
    "wow": NaN, -100, NaN; "best_week": 2010-12-20; "zero_weeks": [2010-12-27].
    """
    daily = daily_revenue(sales)
    weekly = daily.resample("W-MON", label="left", closed="left").sum()

    previous = weekly.shift(1)
    wow = 100 * (weekly - previous) / previous.where(previous != 0)

    best_week = pd.NaT
    if not weekly.empty:
        best_week = weekly.idxmax()

    return {
        "weekly": weekly,
        "wow": wow,
        "rolling_7d": daily.rolling(7).sum(),
        "best_week": best_week,
        "zero_weeks": weekly.index[weekly == 0].tolist(),
    }


if __name__ == "__main__":
    # Готовый код запуска - менять не нужно.
    from pathlib import Path

    sales = pd.read_csv(
        Path(__file__).parent / "data" / "sales.csv",
        dtype={"invoice": "str", "stock_code": "str", "customer_id": "Int64"},
        parse_dates=["invoice_date"],
    )
    print(daily_revenue(sales).head(10))
    report = weekly_report(sales)
    print(report["weekly"].tail(12))
    print(report["wow"].tail(12))
    print(report["rolling_7d"].tail(10))
    print("Лучшая неделя:", report["best_week"], "недели без продаж:", report["zero_weeks"])
