from load_data import load_sales_data
import numpy as np
import matplotlib.pyplot as plt


def sum_rubble(d: dict) -> float:
    return d['quantity'] * d['unit_price']

def total_revenue(records: list[dict]) -> float:
    total = 0.0
    for row in records:
        total += sum_rubble(row)
    return total

def group_revenue(records: list[dict], key=str) -> dict:
    totals = {}
    for row in records:
        group = row[key]
        if group not in totals:
            totals[group] = 0.0
        totals[group] += sum_rubble(row)
    return totals

def top_category(d: dict) -> str:
    best_category = ""
    best_value = -1.0
    for cat, value in d.items():
        if value > best_value:
            best_category = cat
            best_value = value
    return best_category

def average_num(records: list[dict]) -> float:
    if len(records) == 0:
        return 0.0
    return total_revenue(records) / len(records)

def save_res(file: str, lines: list[str]):
    with open(file, "w", encoding="utf-8") as f:
        for line in lines:
            print(line)
            f.write(line + '\n')

def main():
    records = load_sales_data('data/source.csv')
    lines = [
        f"Строк в файле: {len(records)}",
        f"Общая выручка: {total_revenue(records):.2f}",
        f"Самая доходная категория: {top_category(group_revenue(records, "category"))}",
        f"Выручка в январе: {group_revenue(records, "month")[1]:.2f}",
        f"Выручка в феврале: {group_revenue(records, "month")[2]:.2f}",
        f"Выручка в марте: {group_revenue(records, "month")[3]:.2f}",
        f"Выручка в Yangon: {group_revenue(records, "city")['Yangon']:.2f}",
        f"Выручка в Naypyitaw: {group_revenue(records, "city")['Naypyitaw']:.2f}",
        f"Средний чек: {average_num(records):.2f}",
    ]
    save_res('results/answers.txt', lines)
    print()
    values = np.array([sum_rubble(row) for row in records])
    print('сколько в массиве значений:', values.shape)
    print('среднее:', values.mean(), 'максимум:', values.max())
    above_average = values[values > values.mean()]
    print('сколько значений выше среднего:', len(above_average))

    table = np.array([[row["unit_price"], row["quantity"]] for row in records])
    print('форма:', table.shape)
    print('первые три строки и два столбца:', table[:3, :2])

    by_month = group_revenue(records, 'month')
    months = ['Январь', 'Февраль', 'Март']
    month_vals = [by_month[1], by_month[2], by_month[3]]

    fig, ax = plt.subplots()
    ax.plot(months, month_vals, marker='o')
    ax.set_title('Выручка по месяцам')
    ax.set_xlabel('Месяц')
    ax.set_ylabel('Выручка')
    fig.savefig('charts/by_month.png', dpi=160, bbox_inches='tight')
    plt.close(fig)

    by_cat = group_revenue(records, 'category')
    cats = list(by_cat.keys())
    cat_vals = list(by_cat.values())

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(cats, cat_vals)
    ax.set_ylim(bottom=0)
    ax.set_title('Выручка по категориям')
    ax.set_xlabel('Категория')
    ax.set_ylabel('Выручка')
    plt.xticks(rotation=25, ha='right')
    fig.savefig('charts/by_category.png', dpi=160, bbox_inches='tight')
    plt.close(fig)

    fig, ax = plt.subplots()
    ax.hist(values, bins=15, edgecolor='black')
    ax.set_title('Распределение суммы чека')
    ax.set_xlabel('Сумма чека')
    ax.set_ylabel('Количество чеков')
    fig.savefig('charts/revenue_hist.png', dpi=160, bbox_inches='tight')
    plt.close(fig)

    fig, ax = plt.subplots()
    ax.scatter(table[:, 0], values, alpha=0.6)
    ax.set_title('Зависимость суммы чека от цены товара')
    ax.set_xlabel('Цена за единицу')
    ax.set_ylabel('Сумма чека')
    fig.savefig('charts/price_vs_revenue.png', dpi=160, bbox_inches='tight')
    plt.close(fig)


if __name__ == "__main__":
    main()