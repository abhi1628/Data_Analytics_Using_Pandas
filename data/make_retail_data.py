"""Generate the synthetic retail dataset in data/retail/.

The data is invented but shaped like a small online store's exports: four related tables, an Excel
workbook, a nested JSON API dump, a Parquet file and a deliberately messy customer export.
Run from the repository root:  python data/make_retail_data.py
The fixed seed makes the output identical on every run.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).parent / "retail"
rng = np.random.default_rng(2024)

CITIES = {
    "Mumbai": "Maharashtra", "Pune": "Maharashtra", "Delhi": "Delhi", "Bengaluru": "Karnataka",
    "Chennai": "Tamil Nadu", "Hyderabad": "Telangana", "Kolkata": "West Bengal", "Ahmedabad": "Gujarat",
    "Jaipur": "Rajasthan", "Lucknow": "Uttar Pradesh", "Kochi": "Kerala", "Indore": "Madhya Pradesh",
}
FIRST = ["Aarav", "Vivaan", "Aditya", "Ananya", "Diya", "Ishaan", "Kavya", "Meera", "Rohan", "Saanvi",
         "Arjun", "Priya", "Rahul", "Neha", "Kabir", "Zara", "Vikram", "Pooja", "Siddharth", "Riya"]
LAST = ["Sharma", "Verma", "Iyer", "Nair", "Reddy", "Gupta", "Mehta", "Das", "Khan", "Singh",
        "Patel", "Joshi", "Menon", "Bose", "Kulkarni"]
CATALOG = {
    "Electronics": [("Wireless earbuds", 2499), ("Power bank 20000mAh", 1799), ("Bluetooth speaker", 3299),
                    ("Smart watch", 4999), ("USB-C cable", 399), ("Laptop stand", 1499), ("Webcam 1080p", 2799),
                    ("Mechanical keyboard", 5499), ("Wireless mouse", 899), ("Phone case", 499)],
    "Home & Kitchen": [("Steel water bottle", 649), ("Non-stick pan", 1299), ("Pressure cooker 5L", 2399),
                       ("Mixer grinder", 3499), ("Cotton bedsheet", 1199), ("Table lamp", 999),
                       ("Storage containers set", 799), ("Electric kettle", 1399), ("Dinner set", 2899), ("Cushion covers", 549)],
    "Books": [("Python for Data Analysis", 1599), ("The Pragmatic Programmer", 1299), ("Atomic Habits", 499),
              ("Sapiens", 599), ("Clean Code", 1199), ("Deep Work", 449), ("Thinking, Fast and Slow", 699),
              ("The Alchemist", 299), ("Wings of Fire", 349), ("Ikigai", 399)],
    "Fashion": [("Cotton kurta", 1299), ("Denim jeans", 1799), ("Running shoes", 3499), ("Leather wallet", 899),
                ("Sunglasses", 1199), ("Backpack", 1599), ("Saree", 2499), ("Hoodie", 1499), ("Sneakers", 2999), ("Cap", 399)],
    "Grocery": [("Basmati rice 5kg", 749), ("Green tea 100 bags", 399), ("Almonds 500g", 549), ("Olive oil 1L", 899),
                ("Coffee beans 250g", 649), ("Honey 500g", 349), ("Masala chai mix", 249), ("Dark chocolate", 199),
                ("Muesli 1kg", 449), ("Ghee 1L", 699)],
}


def make_customers(n=600):
    city = rng.choice(list(CITIES), n, p=np.array([14, 9, 14, 13, 8, 9, 7, 6, 5, 5, 5, 5]) / 100)
    return pd.DataFrame({
        "customer_id": np.arange(1001, 1001 + n),
        "name": [f"{a} {b}" for a, b in zip(rng.choice(FIRST, n), rng.choice(LAST, n))],
        "city": city,
        "state": [CITIES[c] for c in city],
        "segment": rng.choice(["consumer", "small business", "corporate"], n, p=[0.75, 0.18, 0.07]),
        "signup_date": pd.to_datetime("2022-01-01") + pd.to_timedelta(rng.integers(0, 900, n), unit="D"),
    })


def make_products():
    rows, pid = [], 1
    for cat, items in CATALOG.items():
        for name, price in items:
            rows.append({"product_id": f"P{pid:03d}", "product_name": name, "category": cat,
                         "unit_price": float(price),
                         "unit_cost": round(price * rng.uniform(0.45, 0.75), 2)})
            pid += 1
    return pd.DataFrame(rows)


def make_orders(customers, n=4000):
    days = pd.date_range("2023-01-01", "2024-12-31", freq="D")
    # seasonality: festive peak in Oct-Nov, dip in mid-year, weekend lift, upward trend
    month_w = {1: 0.9, 2: 0.85, 3: 0.95, 4: 0.9, 5: 0.85, 6: 0.8, 7: 0.85, 8: 0.95, 9: 1.0, 10: 1.6, 11: 1.5, 12: 1.2}
    w = np.array([month_w[d.month] * (1.25 if d.day_of_week >= 5 else 1.0) * (1 + 0.35 * (d.year - 2023) + 0.0004 * d.day_of_year)
                  for d in days])
    order_day = rng.choice(days, n, p=w / w.sum())
    seconds = rng.integers(8 * 3600, 23 * 3600, n)
    cust = customers.sample(n, replace=True, weights=rng.lognormal(0, 0.9, len(customers)),
                            random_state=7)["customer_id"].to_numpy()
    orders = pd.DataFrame({
        "order_id": np.arange(50001, 50001 + n),
        "customer_id": cust,
        "order_ts": pd.to_datetime(order_day) + pd.to_timedelta(seconds, unit="s"),
        "channel": rng.choice(["web", "app", "marketplace"], n, p=[0.45, 0.4, 0.15]),
        "payment": rng.choice(["UPI", "card", "COD", "netbanking"], n, p=[0.5, 0.25, 0.18, 0.07]),
        "status": rng.choice(["delivered", "cancelled", "returned"], n, p=[0.88, 0.07, 0.05]),
    }).sort_values("order_ts", ignore_index=True)
    orders["order_id"] = np.arange(50001, 50001 + n)
    ship = rng.gamma(2.0, 1.3, n).round().astype(int) + 1
    orders["delivered_date"] = (orders["order_ts"].dt.normalize() + pd.to_timedelta(ship, unit="D")).where(
        orders["status"] != "cancelled")
    return orders


def make_items(orders, products):
    n_items = rng.choice([1, 1, 1, 2, 2, 3, 4], len(orders))
    order_ids = np.repeat(orders["order_id"].to_numpy(), n_items)
    cat_w = products["category"].map({"Electronics": 1.0, "Home & Kitchen": 1.2, "Books": 1.4,
                                      "Fashion": 1.3, "Grocery": 1.8}).to_numpy()
    prod = rng.choice(products["product_id"].to_numpy(), len(order_ids), p=cat_w / cat_w.sum())
    items = pd.DataFrame({"order_id": order_ids, "product_id": prod})
    items = items.drop_duplicates(["order_id", "product_id"], ignore_index=True)
    items["quantity"] = rng.choice([1, 1, 1, 1, 2, 2, 3, 5], len(items))
    items["discount_pct"] = rng.choice([0, 0, 0, 5, 10, 15, 20, 30], len(items))
    items = items.merge(products[["product_id", "unit_price"]], on="product_id")
    items.insert(0, "line_id", np.arange(1, len(items) + 1))
    return items.sort_values(["order_id", "line_id"], ignore_index=True)


def make_messy(customers):
    m = customers.sample(220, random_state=3).copy()
    m["name"] = m["name"].where(rng.random(len(m)) > 0.2, m["name"].str.upper())
    m["name"] = m["name"].where(rng.random(len(m)) > 0.2, "  " + m["name"] + " ")
    city_variants = {"Bengaluru": ["Bangalore", "bengaluru", "Bengaluru "], "Mumbai": ["Bombay", "mumbai", "MUMBAI"],
                     "Delhi": ["New Delhi", "delhi", "Delhi NCR"], "Kolkata": ["Calcutta", "kolkata"],
                     "Chennai": ["Madras", "chennai"]}
    m["city"] = [rng.choice(city_variants[c]) if c in city_variants and rng.random() < 0.45 else c for c in m["city"]]
    fmt = rng.choice(["%Y-%m-%d", "%d/%m/%Y", "%d %b %Y", "%Y%m%d"], len(m))
    m["signup_date"] = [d.strftime(f) for d, f in zip(m["signup_date"], fmt)]
    m.loc[m.sample(8, random_state=1).index, "signup_date"] = "unknown"
    m["phone"] = [rng.choice(["+91 ", "0", "", "91-"]) + str(rng.integers(7_000_000_000, 9_999_999_999)) for _ in range(len(m))]
    m["annual_spend"] = rng.gamma(2, 9000, len(m)).round(-1).astype(int).astype(str)
    m.loc[m.sample(10, random_state=2).index, "annual_spend"] = "not provided"
    m.loc[m.sample(5, random_state=4).index, "annual_spend"] = "-1"
    m.loc[m.sample(4, random_state=5).index, "annual_spend"] = "9999999"
    m.loc[m.sample(12, random_state=6).index, "segment"] = None
    m = pd.concat([m, m.sample(15, random_state=8)])  # exact duplicates
    return m.sample(frac=1, random_state=9).drop(columns="state")


def main():
    OUT.mkdir(exist_ok=True)
    customers, products = make_customers(), make_products()
    orders = make_orders(customers)
    # nobody orders before signing up
    first = orders.groupby("customer_id")["order_ts"].min().dt.normalize()
    lead = pd.to_timedelta(rng.integers(0, 120, len(customers)), unit="D")
    customers["signup_date"] = customers["signup_date"].where(
        customers["customer_id"].map(first).isna() | (customers["signup_date"] <= customers["customer_id"].map(first)),
        customers["customer_id"].map(first) - lead)
    items = make_items(orders, products)

    customers.to_csv(OUT / "customers.csv", index=False)
    products.to_csv(OUT / "products.csv", index=False)
    orders.to_csv(OUT / "orders.csv", index=False)
    items.to_csv(OUT / "order_items.csv", index=False)
    make_messy(customers).to_csv(OUT / "customers_messy.csv", index=False)

    # one wide table in Parquet, typed, for analysis
    sales = (items.merge(orders, on="order_id").merge(products.drop(columns="unit_price"), on="product_id")
                  .merge(customers[["customer_id", "city", "state", "segment"]], on="customer_id"))
    sales["revenue"] = (sales["quantity"] * sales["unit_price"] * (1 - sales["discount_pct"] / 100)).round(2)
    for col in ["channel", "payment", "status", "category", "city", "state", "segment"]:
        sales[col] = sales[col].astype("category")
    sales.to_parquet(OUT / "sales.parquet", index=False)

    # Excel workbook: a store manager's monthly report with several sheets
    monthly = (sales[sales["status"] == "delivered"]
               .groupby([pd.Grouper(key="order_ts", freq="MS"), "category"], observed=True)["revenue"].sum()
               .unstack().round(0))
    monthly.index = monthly.index.strftime("%Y-%m")
    with pd.ExcelWriter(OUT / "store_report.xlsx") as xw:
        monthly.to_excel(xw, sheet_name="monthly_revenue", index_label="month")
        products.to_excel(xw, sheet_name="products", index=False)
        customers.groupby("city").size().rename("customers").to_excel(xw, sheet_name="customers_by_city")

    # nested JSON as an API would return it: 150 orders with customer and line items embedded
    sub = orders.head(150)
    cust = customers.set_index("customer_id")
    records = []
    for o in sub.itertuples(index=False):
        c = cust.loc[o.customer_id]
        lines = items[items["order_id"] == o.order_id]
        records.append({
            "order_id": int(o.order_id), "placed_at": o.order_ts.isoformat(), "status": o.status,
            "customer": {"id": int(o.customer_id), "name": c["name"], "address": {"city": c["city"], "state": c["state"]}},
            "payment": {"method": o.payment, "channel": o.channel},
            "items": [{"sku": r.product_id, "qty": int(r.quantity), "price": float(r.unit_price),
                       "discount_pct": int(r.discount_pct)} for r in lines.itertuples()],
        })
    (OUT / "orders_api.json").write_text(json.dumps({"page": 1, "count": len(records), "results": records}, indent=1))

    for f in sorted(OUT.iterdir()):
        print(f"{f.name:24s} {f.stat().st_size / 1024:7.1f} KB")


if __name__ == "__main__":
    main()
