from load_data import load_sales_data
import numpy as np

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
    print(values)
    print('сколько в массиве значений:', values.shape)
    print('среднее:', values.mean(), 'максимум:', values.max())
    above_average = values[values > values.mean()]
    print('сколько значений выше среднего:', len(above_average))

    table = np.array([[row["unit_price"], row["quantity"]] for row in records])
    print('форма:', table.shape)
    print('первые три строки и два столбца:', table[:3, :2])

if __name__ == "__main__":
    main()