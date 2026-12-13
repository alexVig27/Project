def load_sales_data(path: str) -> list[dict]:
    records = []
    header = None
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n").rstrip("\r")
            if line == "":
                continue
            fds = line.split(",")
            clean_fds = [field.strip() for field in fds]
            if header is None:
                header = clean_fds
                continue
            if len(clean_fds) != len(header):
                continue
            row_dict = {}
            for i in range(len(header)):
                row_dict[header[i]] = clean_fds[i]
            month_num = int(row_dict["Date"].split("/")[0])
            records.append({
                "city": row_dict['City'],
                "category": row_dict["Product line"],
                "unit_price": float(row_dict["Unit price"]),
                "quantity": int(row_dict["Quantity"]),
                "month": month_num
            })
    return records
