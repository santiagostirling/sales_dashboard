"""
Sales Dashboard Analysis
Run generate_data.py first to create the sample dataset.
"""
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

os.makedirs('output', exist_ok=True)

df = pd.read_csv('data/sales_2024.csv', parse_dates=['date'])

# --- Monthly Revenue Trend ---
monthly = df.groupby(df['date'].dt.to_period('M'))['revenue'].sum().reset_index()
monthly['date'] = monthly['date'].dt.to_timestamp()

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(monthly['date'], monthly['revenue'], marker='o', linewidth=2, color='#49bf9d')
ax.fill_between(monthly['date'], monthly['revenue'], alpha=0.15, color='#49bf9d')
ax.set_title('Monthly Revenue — 2024', fontsize=14, fontweight='bold')
ax.set_ylabel('Revenue (USD)')
ax.set_xlabel('')
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('output/monthly_revenue.png', dpi=150)
plt.close()

# --- Revenue by Category ---
cat_rev = df.groupby('category')['revenue'].sum().sort_values(ascending=True)

fig, ax = plt.subplots(figsize=(8, 5))
cat_rev.plot(kind='barh', ax=ax, color='#49bf9d')
ax.set_title('Revenue by Category — 2024', fontsize=14, fontweight='bold')
ax.set_xlabel('Revenue (USD)')
ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('output/sales_by_category.png', dpi=150)
plt.close()

# --- Top 10 Products ---
top10 = df.groupby('product')['revenue'].sum().nlargest(10).sort_values(ascending=True)

fig, ax = plt.subplots(figsize=(8, 5))
top10.plot(kind='barh', ax=ax, color='#3aa88a')
ax.set_title('Top 10 Products by Revenue', fontsize=14, fontweight='bold')
ax.set_xlabel('Revenue (USD)')
ax.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('output/top10_products.png', dpi=150)
plt.close()

# --- Sales by Region ---
region_rev = df.groupby('region')['revenue'].sum()

fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(region_rev, labels=region_rev.index, autopct='%1.1f%%', colors=['#49bf9d', '#3aa88a', '#2b9478', '#1d7f66'])
ax.set_title('Revenue Distribution by Region', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('output/region_distribution.png', dpi=150)
plt.close()

print("Charts saved to output/")
print(f"\nTotal Revenue: ${df['revenue'].sum():,.2f}")
print(f"Total Orders: {len(df):,}")
print(f"Avg Order Value: ${df['revenue'].mean():,.2f}")
