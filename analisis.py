# ================================
# IMPORT LIBRARY
# ================================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import datetime as dt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# ================================
# LOAD DATA
# ================================
df = pd.read_csv("ecommerce_dataset_updated.csv")

# ================================
# DATA CLEANING
# ================================

# Bersihkan nama kolom
df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace(" ", "_")
df.columns = df.columns.str.replace("(", "")
df.columns = df.columns.str.replace(")", "")
df.columns = df.columns.str.replace(".", "")

# Rename biar lebih enak dipakai
df = df.rename(columns={
    'Price_Rs': 'Price',
    'Final_PriceRs': 'Final_Price',
    'Discount_%': 'Discount'
})

# Cek data
print("INFO DATA:")
print(df.info())
print("\nMISSING VALUE:")
print(df.isnull().sum())

# Ubah tipe data
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
df['Final_Price'] = pd.to_numeric(df['Final_Price'], errors='coerce')
df['Discount'] = pd.to_numeric(df['Discount'], errors='coerce')

df['Purchase_Date'] = pd.to_datetime(df['Purchase_Date'], dayfirst=True, errors='coerce')

# Hapus data kosong
df = df.dropna()

# ================================
# TAMBAHAN KOLOM (UNTUK ANALISIS)
# ================================
df['Quantity'] = 1
df['Total_Sales'] = df['Final_Price']
df['Order_ID'] = range(len(df))

# ================================
# ANALISIS 1: TREN PENJUALAN BULANAN
# ================================
df['Month'] = df['Purchase_Date'].dt.to_period('M').astype(str)

monthly_sales = df.groupby('Month')['Total_Sales'].sum()

plt.figure(figsize=(10,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title('Tren Penjualan Bulanan')
plt.xticks(rotation=45)
plt.xlabel('Bulan')
plt.ylabel('Total Sales')
plt.grid()

# SIMPAN GAMBAR 1 (Sebelum plt.show)
plt.savefig('Screenshot 2026-06-06 144647.png', bbox_inches='tight', dpi=300)
plt.show()

# ================================
# ANALISIS 2: KORELASI
# ================================
plt.figure(figsize=(6,4))
corr = df[['Total_Sales', 'Price', 'Discount']].corr()
sns.heatmap(corr, annot=True)
plt.title('Korelasi Variabel')

# SIMPAN GAMBAR 2 (Sebelum plt.show)
plt.savefig('Screenshot 2026-06-06 144700.png', bbox_inches='tight', dpi=300)
plt.show()

# ================================
# ANALISIS 3: KATEGORI TERLARIS
# ================================
category_sales = df.groupby('Category')['Total_Sales'].sum().sort_values()

plt.figure(figsize=(8,5))
category_sales.plot(kind='barh')
plt.title('Penjualan per Kategori')
plt.xlabel('Total Sales')

# SIMPAN GAMBAR 3 (Sebelum plt.show)
plt.savefig('Screenshot 2026-06-06 144713.png', bbox_inches='tight', dpi=300)
plt.show()

# ================================
# ANALISIS 4: METODE PEMBAYARAN
# ================================
payment = df['Payment_Method'].value_counts()

plt.figure(figsize=(6,4))
payment.plot(kind='bar')
plt.title('Metode Pembayaran')
plt.ylabel('Jumlah Transaksi')

# SIMPAN GAMBAR 4 (Sebelum plt.show)
plt.savefig('Screenshot 2026-06-06 144727.png', bbox_inches='tight', dpi=300)
plt.show()

# ================================
# ANALISIS 5: PRODUK UNDERPERFORMER
# ================================
product_summary = df.groupby('Product_ID').agg({
    'Price': 'mean',
    'Quantity': 'sum'
}).reset_index()

avg_price = product_summary['Price'].mean()

underperform = product_summary[
    (product_summary['Price'] > avg_price) &
    (product_summary['Quantity'] < product_summary['Quantity'].mean())
]

plt.figure(figsize=(8,5))
plt.scatter(product_summary['Price'], product_summary['Quantity'])
plt.xlabel('Price')
plt.ylabel('Quantity')
plt.title('Produk Underperformer')

# SIMPAN GAMBAR 5 (Sebelum plt.show)
plt.savefig('Screenshot 2026-06-06 144738.png', bbox_inches='tight', dpi=300)
plt.show()

# ================================
# ANALISIS 6: RFM ANALYSIS
# ================================
snapshot_date = df['Purchase_Date'].max() + dt.timedelta(days=1)

rfm = df.groupby('User_ID').agg({
    'Purchase_Date': lambda x: (snapshot_date - x.max()).days,
    'Order_ID': 'count',
    'Total_Sales': 'sum'
})

rfm.columns = ['Recency', 'Frequency', 'Monetary']

# Scoring
rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1])
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])
rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5])

rfm['RFM_Group'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)

print("\nRFM SAMPLE:")
print(rfm.head())

# ================================
# ANALISIS 7: UJI HIPOTESIS IKLAN (DISKON)
# ================================
median_discount = df['Discount'].median()

high_discount = df[df['Discount'] > median_discount]
low_discount = df[df['Discount'] <= median_discount]

print("\nRata-rata Sales Diskon Tinggi:", high_discount['Total_Sales'].mean())
print("Rata-rata Sales Diskon Rendah:", low_discount['Total_Sales'].mean())

# ================================
# ANALISIS 8: REGRESI LINEAR
# ================================
X = df[['Discount']]
y = df['Total_Sales']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LinearRegression()
model.fit(X_train, y_train)

print("\nKoefisien Diskon:", model.coef_[0])
print("R2 Score:", model.score(X_test, y_test))

# ================================
# SELESAI
# ================================
print("\nAnalisis selesai 🚀")