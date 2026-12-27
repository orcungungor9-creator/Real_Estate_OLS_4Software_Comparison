# -*- coding: utf-8 -*-
"""
Created on Mon Dec 21 15:30:23 2026

@author: Pau
"""

# Kutuphaneleri yukluyorum
import warnings
warnings.filterwarnings("ignore")

import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Soru - a) şıkkı: Veri setini programa aktar, "No" sütununu sil ve sütun adlarını düzenle
df = pd.read_excel(r"C:\Users\Pau\Downloads\veri_seti.xlsx")
df = df.drop(columns=["No"])
df = df.rename(columns={
    "Y house price of unit area": "price",
    "X2 house age": "age",
    "X3 distance to the nearest MRT station": "distance",
    "X4 number of convenience stores": "stores",
    "X5 latitude": "latitude",
    "X6 longitude": "longitude",
    "X1 transaction date": "date"
})
print(df.head())

# 1. Soru - b) şıkkı: Gözlem ve değişken sayılarını belirle
print("\nGözlem ve değişken sayısı:", df.shape)

# 1. Soru - c) şıkkı: Eksik gözlem bulunup bulunmadığını kontrol et
print("\nEksik gözlem sayıları:\n", df.isnull().sum())

# 1. Soru - d) şıkkı: Konut fiyatının doğal logaritmasını alarak ln_price değişkenini oluştur
df["ln_price"] = np.log(df["price"])
print("\n", df[["price", "ln_price"]].head())

# 2. Soru - Tanımlayıcı istatistikler tablosu
degiskenler = ["price", "ln_price", "age", "distance", "stores"]
tablo_s2 = df[degiskenler].agg(["count", "mean", "median", "std", "min", "max"]).T
tablo_s2.columns = ["Gözlem Sayısı", "Ortalama", "Medyan", "Standart Sapma", "Minimum", "Maksimum"]
print("\n2. Soru - Tanımlayıcı İstatistikler:\n", tablo_s2.round(4))

# 3. Soru - a) şıkkı: Konut fiyatı (price) ve doğal logaritması (ln_price) histogramları
plt.hist(df["price"], bins=20)
plt.title("Konut Fiyatı (price) Histogramı")
plt.show()

plt.hist(df["ln_price"], bins=20)
plt.title("Log Konut Fiyatı (ln_price) Histogramı")
plt.show()

# 3. Soru - b) ve e) şıkkı: ln_price ile konut yaşı (age) saçılım grafiği ve regresyon doğrusu
sns.regplot(x="age", y="ln_price", data=df)
plt.title("ln_price ve age İlişkisi")
plt.show()

# 3. Soru - c) ve e) şıkkı: ln_price ile metroya uzaklık (distance) saçılım grafiği ve regresyon doğrusu
sns.regplot(x="distance", y="ln_price", data=df)
plt.title("ln_price ve distance İlişkisi")
plt.show()

# 3. Soru - d) ve e) şıkkı: ln_price ile market sayısı (stores) saçılım grafiği ve regresyon doğrusu
sns.regplot(x="stores", y="ln_price", data=df)
plt.title("ln_price ve stores İlişkisi")
plt.show()

# 3. Soru - f) şıkkı: Modelde kullanılacak tüm değişkenler için saçılım grafikleri matrisi
sns.pairplot(df[["ln_price", "distance", "age", "stores"]])
plt.show()

# 4. Soru - Giriş: Pearson korelasyon matrisi (ln_price, age, distance, stores)
kor = df[["ln_price", "age", "distance", "stores"]].corr(method="pearson")
print("\n4. Soru - Pearson Korelasyon Matrisi:\n", kor.round(4))

# 4. Soru - a) şıkkı: ln_price ile açıklayıcı değişkenler arasındaki korelasyonlar
print("\n4. Soru - a):\n", kor["ln_price"].drop("ln_price").round(4))

# 4. Soru - b) şıkkı: ln_price ile en yüksek mutlak korelasyona sahip değişken
en_yuksek = kor["ln_price"].drop("ln_price").abs().idxmax()
print("\n4. Soru - b):", en_yuksek, round(kor.loc["ln_price", en_yuksek], 4))

# 4. Soru - c) şıkkı: Açıklayıcı değişkenlerin kendi aralarındaki korelasyonlar
print("\n4. Soru - c):\n", kor.loc[["age", "distance", "stores"], ["age", "distance", "stores"]].round(4))

# 4. Soru - d) şıkkı:
# Hayır, korelasyon analizinden hareketle değişkenler arasında nedensel bir ilişki olduğu sonucuna ulaşılamaz.
# Korelasyon katsayısı yalnızca iki değişkenin doğrusal olarak birlikte hareket etme yönünü ve gücünü ölçer.
# Örneğin distance ile ln_price arasındaki güçlü negatif korelasyon (-0.7523) veya distance ile stores
# arasındaki ilişki (-0.6025), tek başına birinin diğerine neden olduğunu kanıtlamaz; dışlanmış değişkenler
# (konum, mahalle kalitesi vb.) veya ters nedensellik gibi etkenler bu ilişkiyi ortaya çıkarabilir.

# ==========================================
# 5. SORU: BASİT DOĞRUSAL REGRESYON ANALİZİ
# ==========================================

# 5. Soru - a), b), f), g) şıkları: Basit doğrusal regresyon modeli ve sonuç tablosu
model1 = smf.ols("ln_price ~ distance", data=df).fit()
print("--- 5. Soru: Basit Doğrusal Regresyon Sonuçları ---")
print(model1.summary())

# 5. Soru - %95 güven aralıkları
print("\n--- 5. Soru: Model 1 %95 Güven Aralıkları ---")
print(model1.conf_int(alpha=0.05).round(6))

# 5. Soru - e) şıkkı: distance 100 metre arttığında fiyattaki tahmini % değişim
beta_distance = model1.params["distance"]
yuzde_100m = (np.exp(100 * beta_distance) - 1) * 100
print(f"\n5. Soru - e) 100 m artışta tahmini % değişim: {yuzde_100m:.4f}%")


# ==========================================
# 6. SORU: ÇOKLU DOĞRUSAL REGRESYON ANALİZİ
# ==========================================

# 6. Soru - a), d), e), f) şıkları: Çoklu doğrusal regresyon modeli ve sonuç tablosu
model2 = smf.ols("ln_price ~ distance + age + stores", data=df).fit()
print("\n--- 6. Soru: Çoklu Doğrusal Regresyon Sonuçları ---")
print(model2.summary())

# 6. Soru - b) şıkkı: Ödevde istenen sütunlarla özet tablo
ga2 = model2.conf_int(alpha=0.05)
tablo_s6 = pd.DataFrame({
    "Katsayı tahmini": model2.params,
    "Standart hata": model2.bse,
    "t ist.": model2.tvalues,
    "p değeri": model2.pvalues,
    "%95 GA alt": ga2[0],
    "%95 GA üst": ga2[1]
})
tablo_s6.index = ["Sabit terim", "distance", "age", "stores"]

print("\n--- 6. Soru - b) Şıkkı Tablosu ---")
print(tablo_s6.round(6))

# Tabloyu İndirilenler klasörüne Excel olarak kaydet
tablo_s6.round(6).to_excel(r"C:\Users\Pau\Downloads\soru6_tablo.xlsx")


# ==========================================
# 7. SORU: REGRESYON MODELLERİNİN KARŞILAŞTIRILMASI
# ==========================================

tablo_s7 = pd.DataFrame({
    "Basit regresyon": [
        int(model1.nobs),
        int(model1.df_model),
        model1.params["distance"],
        model1.bse["distance"],
        model1.pvalues["distance"],
        model1.rsquared,
        model1.rsquared_adj,
        model1.fvalue,
        model1.f_pvalue
    ],
    "Çoklu regresyon": [
        int(model2.nobs),
        int(model2.df_model),
        model2.params["distance"],
        model2.bse["distance"],
        model2.pvalues["distance"],
        model2.rsquared,
        model2.rsquared_adj,
        model2.fvalue,
        model2.f_pvalue
    ]
}, index=[
    "Gözlem sayısı",
    "Açıklayıcı değişken sayısı",
    "distance katsayısı",
    "distance standart hatası",
    "distance p değeri",
    "R2",
    "Düzeltilmiş R2",
    "F istatistiği",
    "F testi p değeri"
])

print("\n--- 7. Soru: Model Karşılaştırma Tablosu ---")
print(tablo_s7.round(6))

# Tabloyu İndirilenler klasörüne Excel olarak kaydet
tablo_s7.round(6).to_excel(r"C:\Users\Pau\Downloads\soru7_tablo.xlsx")


# ==========================================
# 8. SORU: PROGRAMLARIN KARŞILAŞTIRILMASI (PYTHON SÜTUNU)
# ==========================================

tablo_s8_python = pd.Series({
    "Sabit terim katsayısı": model2.params["Intercept"],
    "distance katsayısı": model2.params["distance"],
    "age katsayısı": model2.params["age"],
    "stores katsayısı": model2.params["stores"],
    "R2": model2.rsquared,
    "Düzeltilmiş R2": model2.rsquared_adj,
    "F istatistiği": model2.fvalue,
    "F testi p değeri": model2.f_pvalue
}, name="Python")

print("\n--- 8. Soru: Python Sütunu Değerleri (Stata ve EViews ile karşılaştırmak için) ---")
print(tablo_s8_python.round(6))

# Tabloyu İndirilenler klasörüne Excel olarak kaydet
tablo_s8_python.round(6).to_excel(r"C:\Users\Pau\Downloads\soru8_python.xlsx")