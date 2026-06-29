import pandas as pd
import numpy as np
import os

np.random.seed(42)

categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books']
products = {
    'Electronics': ['Laptop', 'Headphones', 'Tablet', 'Smartwatch', 'Monitor'],
    'Clothing': ['Jacket', 'Sneakers', 'T-Shirt', 'Jeans', 'Dress'],
    'Home & Garden': ['Lamp', 'Planter', 'Rug', 'Toolset', 'Curtains'],
    'Sports': ['Yoga Mat', 'Dumbbells', 'Running Shoes', 'Bike Helmet', 'Tennis Racket'],
    'Books': ['Fiction Novel', 'Cookbook', 'Self-Help', 'Science Book', 'Biography']
}
regions = ['North', 'South', 'East', 'West']

rows = []
for month in pd.date_range('2024-01-01', '2024-12-31', freq='D'):
    n_orders = np.random.poisson(15)
    for _ in range(n_orders):
        cat = np.random.choice(categories, p=[0.30, 0.25, 0.20, 0.15, 0.10])
        product = np.random.choice(products[cat])
        qty = np.random.randint(1, 6)
        base_price = {'Electronics': 250, 'Clothing': 60, 'Home & Garden': 45, 'Sports': 80, 'Books': 20}[cat]
        price = round(base_price * np.random.uniform(0.7, 1.3), 2)
        rows.append({
            'date': month.strftime('%Y-%m-%d'),
            'category': cat,
            'product': product,
            'region': np.random.choice(regions),
            'quantity': qty,
            'unit_price': price,
            'revenue': round(qty * price, 2)
        })

df = pd.DataFrame(rows)
os.makedirs('data', exist_ok=True)
df.to_csv('data/sales_2024.csv', index=False)
print(f"Generated {len(df)} rows -> data/sales_2024.csv")
