"""
Задание 5. Отчёт по странам.

Работаете с чистыми продажами sales (столбцы - как в задании 3, пример - data/sales.csv).
Выручка строки - quantity * price.
"""

import pandas as pd


def monthly_pivot(sales: pd.DataFrame) -> pd.DataFrame:
    """
    Постройте таблицу выручки «страна × месяц»: строки - страны по алфавиту, столбцы - месяцы
    в виде строк "ГГГГ-ММ" по порядку, от первого до последнего месяца в sales без пропусков.
    Если в стране в каком-то месяце продаж не было, поставьте 0.

    Пример: продажи France в 2010-11 на 40 и в 2011-01 на 20 -> столбцы
    "2010-11", "2010-12", "2011-01", строка France: 40, 0, 20.
    """
    rows = sales.copy()
    rows["month"] = rows["invoice_date"].dt.to_period("M")
    rows["revenue"] = rows["quantity"] * rows["price"]

    pivot = rows.pivot_table(
        index="country",
        columns="month",
        values="revenue",
        aggfunc="sum",
        fill_value=0,
    )

    if len(pivot.columns) > 0:
        months = pd.period_range(pivot.columns.min(), pivot.columns.max(), freq="M")
        pivot = pivot.reindex(columns=months, fill_value=0)

    pivot.columns = pivot.columns.astype(str)
    return pivot.sort_index()


def country_report(sales: pd.DataFrame) -> pd.DataFrame:
    """
    Соберите отчёт по странам. Верните DataFrame: индекс - страна, строки по убыванию выручки,
    при равенстве - по алфавиту; столбцы:
        "revenue" - выручка;
        "invoices" - число счетов;
        "buyers" - число разных клиентов (гостевые продажи - не клиенты);
        "aov" - средний чек, средняя сумма одного счёта;
        "best_month" - месяц "ГГГГ-ММ" с наибольшей выручкой в стране (как в monthly_pivot),
            при равенстве - более ранний.

    Пример: в Spain два счёта клиента 7 на 100 и 300 в 2010-11 и 2010-12 -> revenue 400,
    invoices 2, buyers 1, aov 200, best_month "2010-12".
    """
    rows = sales.assign(revenue=sales["quantity"] * sales["price"])

    report = rows.groupby("country", sort=True).agg(
        revenue=("revenue", "sum"),
        invoices=("invoice", "nunique"),
        buyers=("customer_id", "nunique"),
    )
    report["aov"] = report["revenue"] / report["invoices"]

    pivot = monthly_pivot(sales)
    report["best_month"] = None
    if len(pivot.columns) > 0:
        report["best_month"] = pivot.idxmax(axis=1)

    return report.sort_values("revenue", ascending=False, kind="stable")


if __name__ == "__main__":
    # Готовый код запуска - менять не нужно.
    from pathlib import Path

    sales = pd.read_csv(
        Path(__file__).parent / "data" / "sales.csv",
        dtype={"invoice": "str", "stock_code": "str", "customer_id": "Int64"},
        parse_dates=["invoice_date"],
    )
    print(monthly_pivot(sales).iloc[:5, :6])
    print(country_report(sales).head(10))
