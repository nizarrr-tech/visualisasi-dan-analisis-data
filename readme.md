# Laporan Praktikum: Analisis Data Penjualan dan Segmentasi Pelanggan

## 1. Business Question
Analisis data ini dirancang untuk menjawab beberapa pertanyaan strategis bisnis berikut:
* **Tren Penjualan:** Bagaimana performa total penjualan perusahaan dari bulan ke bulan sepanjang tahun berjalan?
* **Segmentasi Pelanggan (RFM):** Siapa saja kelompok pelanggan terbaik kita berdasarkan aspek *Recency*, *Frequency*, dan *Monetary*?
* **Dampak Diskon terhadap Penjualan:** Bagaimana pengaruh pemberian diskon terhadap total penjualan? Apakah diskon yang tinggi efektif meningkatkan nilai transaksi?
* **Performa Produk & Preferensi Transaksi:** Kategori produk apa yang menghasilkan penjualan tertinggi, metode pembayaran apa yang paling diminati, dan bagaimana karakteristik produk yang tergolong *underperformer*?

---

## 2. Data Wrangling
Proses pembersihan dan penyiapan data (*Data Wrangling*) yang telah dilakukan meliputi:
* **Dimensi Data:** Dataset memiliki ukuran total **3.660 baris** dan **8 kolom**.
* **Konversi Tipe Data:** Kolom `Purchase_Date` yang awalnya bertipe `object` (string) telah dikonversi menjadi tipe `datetime` agar visualisasi tren bulanan serta perhitungan metrik durasi (*Recency*) valid.
* **Evaluasi Data Kosong (Missing Values):** Berdasarkan hasil pengecekan, dataset dipastikan **100% bersih (0 missing values)** di semua kolom (`User_ID`, `Product_ID`, `Category`, `Price`, `Discount`, `Final_Price`, `Payment_Method`, `Purchase_Date`).

---

## 3. Insights

### A. Analisis Tren Penjualan Bulanan
Visualisasi pada grafik **Tren Penjualan Bulanan** menunjukkan fluktuasi performa penjualan sepanjang periode Januari hingga November 2024:

![Tren Penjualan Bulanan](Screenshot%202026-06-06%20144647.png)

**Insight:**
* Penjualan relatif stabil di awal tahun dengan pertumbuhan bertahap hingga mencapai salah satu puncak pertamanya pada **April 2024** (mendekati 75.000).
* Terjadi penurunan performa yang cukup signifikan pada bulan Mei hingga mencapai titik rendah di **Juni 2024** (sekitar 64.000). Namun, performa berhasil bangkit kembali di bulan Juli.
* **Puncak penjualan tertinggi (Peak Season)** sukses diraih pada **Oktober 2024** dengan angka menembus lebih dari 76.000. 
* Penjualan mengalami **penurunan drastis (Drop)** pada **November 2024** hingga menyentuh titik terendah sepanjang tahun (di bawah 55.000). Hal ini memerlukan evaluasi operasional atau strategi pemasaran segera.

### B. Analisis Korelasi & Dampak Diskon
Berdasarkan pengujian statistik dan visualisasi pada grafik **Korelasi Variabel**:

![Korelasi Variabel](Screenshot%202026-06-06%20144700.png)

* **Rata-rata Sales Diskon Tinggi:** 173.60
* **Rata-rata Sales Diskon Rendah:** 237.85
* **Koefisien Diskon:** -2.59
* **$R^2$ Score:** 0.101 (10.1%)

**Insight:**
Pemberian diskon tinggi justru menghasilkan rata-rata penjualan yang **lebih rendah** dibandingkan dengan diskon rendah. Koefisien korelasi antara `Discount` dan `Total_Sales` bernilai negatif (**-0.31**), mempertegas hubungan terbalik—makin besar diskon diberikan, nilai total penjualan per transaksi cenderung menurun. Skor $R^2$ yang hanya 10.1% mengindikasikan bahwa variasi penjualan sebagian besar dipengaruhi oleh faktor lain di luar diskon (seperti harga dasar produk itu sendiri yang berkorelasi sangat kuat sebesar **0.94** dengan penjualan).

### C. Performa Penjualan Per Kategori Produk
Visualisasi pada grafik **Penjualan per Kategori** menunjukkan kontribusi performa dari setiap divisi produk:

![Penjualan per Kategori](Screenshot%202026-06-06%20144713.png)

**Insight:**
* Kategori **Clothing** (Pakaian) menduduki peringkat pertama sebagai penghasil total penjualan terbesar (mendekati 115.000), disusul rapat oleh **Books** serta **Home & Kitchen**.
* Kategori **Electronics** berada di posisi paling buncit dengan total penjualan terendah di kisaran 100.000. 

### D. Analisis Preferensi Metode Pembayaran
Grafik **Metode Pembayaran** menampilkan distribusi volume transaksi pelanggan:

![Metode Pembayaran](Screenshot%202026-06-06%20144727.png)

**Insight:**
* Penggunaan **Card** (Kartu) dan **UPI** merupakan metode pembayaran yang paling mendominasi dengan jumlah transaksi tertinggi (masing-masing di atas 740 transaksi).
* Metode **Cash on Delivery (COD) / Delivery** mencatatkan frekuensi terendah, menandakan bahwa basis pelanggan sudah sangat adaptif dengan ekosistem pembayaran digital.

### E. Analisis Pelanggan Berdasarkan RFM & Produk Underperformer
Berdasarkan sampel data RFM dan grafik **Produk Underperformer**:

![Produk Underperformer](Screenshot%202026-06-06%20144738.png)

**Insight:**
* **Skor RFM Pelanggan:** Mayoritas pelanggan dalam sampel memiliki nilai `F_Score = 1`. Ini berarti tantangan terbesar perusahaan adalah retensi, karena sebagian besar pelanggan baru berbelanja sebanyak **1 kali**.
* **Karakteristik Produk Underperformer:** Grafik sebaran menunjukkan bahwa seluruh produk yang dianggap berkinerja rendah (*underperformer*) hanya mampu terjual dalam kuantitas flat, yaitu **1 unit per transaksi (`Quantity = 1.00`)**, tanpa memedulikan rentang harga produk (baik produk murah seharga kisaran 10 maupun produk mahal mendekati 500).

---

## 4. Recommendation

1. **Strategi Antisipasi Penurunan Penjualan Akhir Tahun (November):**
   Perusahaan perlu mengidentifikasi penyebab *drop* penjualan yang sangat ekstrem di bulan November. Direkomendasikan untuk menyiapkan kampanye khusus prabayar, program cuci gudang, atau *early bird promo* sebelum bulan November agar stabilitas profit terjaga setelah masa *peak* di bulan Oktober.
2. **Restrukturisasi Kebijakan Diskon:**
   Hentikan strategi diskon besar secara acak atau massal karena terbukti menekan margin pendapatan tanpa menaikkan volume penjualan secara signifikan. Alihkan potongan harga menjadi lebih terarah (misalnya diskon berbasis bundel produk).
3. **Strategi Retensi untuk Memperbaiki Frekuensi Belanja:**
   Karena mayoritas konsumen hanya membeli 1 kali (`F_Score = 1`), buatlah program *Loyalty Reward* atau berikan kupon *next-purchase* khusus bagi pembeli pertama guna merangsang transaksi berulang (*repeat order*).
4. **Optimasi Pemasaran Kategori Produk:**
   Berikan dorongan pemasaran digital yang lebih masif pada sektor **Clothing** dan **Books** yang terbukti menjadi penggerak utama *revenue*. Sementara untuk kategori **Electronics**, perlu dilakukan evaluasi harga atau variasi produk agar lebih kompetitif di pasar.
5. **Kemitraan Eksklusif Metode Pembayaran:**
   Mengingat transaksi digital menggunakan *Card* dan *UPI* sangat tinggi, perusahaan dapat bekerja sama dengan penyedia bank/e-wallet terkait untuk mengadakan promo *cashback* kemitraan guna memangkas biaya operasional transaksi manual.