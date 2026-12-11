import pandas as pd
import numpy as np

# Membaca file Excel
df = pd.read_csv("data_catur.csv", sep=';')
# Menampilkan data awal
print(df.head())
print(df.columns)

## Tipe data
print(df.info())

## Membuat kolom baru
df["Total"] = df["Jumlah"]*df["Harga Satuan"]
print(df.head())

## Mengganti nama kolom 
df.rename(columns={"Harga Satuan":"Harga"},inplace=True)
print(df.head())

## Memfilter tabel
print(df["Harga"])
print(df["Cabang"])
print(df["Produk"])
print(df.iloc[0:2])

def tampil_cabang(nama):
    return df[df["Cabang"]==nama]

print(tampil_cabang("Surabaya"))
print(tampil_cabang("Jakarta"))

# Menggunakan numpy
df["Total"]=np.multiply(df["Jumlah"],df["Harga"])
df["kategori"]= np.where(df["Total"]>1000000, "Tinggi", 'Rendah')
print(df.head())
