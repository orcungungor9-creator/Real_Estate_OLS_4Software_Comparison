# 🏠 Real Estate Valuation — 4 Yazılımla EKK (OLS) Regresyon Analizi

![Stata](https://img.shields.io/badge/Stata-1A5276?style=for-the-badge)
![EViews](https://img.shields.io/badge/EViews-1E8449?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![R](https://img.shields.io/badge/RStudio-4A3B7C?style=for-the-badge&logo=r&logoColor=white)

Bu proje, **UCI Machine Learning Repository – Real Estate Valuation** ($N = 414$) veri seti üzerinde **Stata**, **EViews**, **Python (Spyder)** ve **R (RStudio)** programları kullanılarak gerçekleştirilen uygulamalı ekonometri çalışmasını içermektedir. Çalışma; veri hazırlama, tanımlayıcı istatistikler, grafiksel analiz, Pearson korelasyon analizi, basit ve çoklu doğrusal regresyon (EKK/OLS) tahminleri ile yazılımlar arası sonuç karşılaştırmasını kapsamaktadır.

---

## 📊 Veri Seti

- **Kaynak:** [UCI Machine Learning Repository – Real Estate Valuation](https://archive.ics.uci.edu/dataset/477/real+estate+valuation+data+set)
- **Gözlem Sayısı:** $N = 414$ (Eksik gözlem bulunmamaktadır)
- **Bağımlı Değişken:** $\ln(\text{price})$ (Birim alan konut fiyatının doğal logaritması)

| Orijinal Değişken | Yeni Ad | Açıklama |
| :--- | :--- | :--- |
| `Y house price of unit area` | `price` | Birim alan fiyatı (10.000 NTD/ping) |
| `X2 house age` | `age` | Konut yaşı (yıl) |
| `X3 distance to the nearest MRT station` | `distance` | En yakın metro istasyonuna uzaklık (metre) |
| `X4 number of convenience stores` | `stores` | Çevredeki market sayısı |
| `X5 latitude` | `latitude` | Enlem |
| `X6 longitude` | `longitude` | Boylam |
| `X1 transaction date` | `date` | Satış işlem tarihi |

---

## 📈 Temel Ekonometrik Bulgular

### 1. Basit Doğrusal Regresyon Modeli
$$\widehat{\ln(\text{price}_i)} = 3.820271 - 0.000234 \cdot \text{distance}_i$$

- $R^2 = 0.5660$ | Düzeltilmiş $R^2 = 0.5650$ | $F(1, 412) = 537.33$ ($p = 1.09 \times 10^{-76}$)
- Metro istasyonuna uzaklık 100 metre arttığında, konut fiyatının koşullu geometrik ortalaması tahmini olarak **%2,31 azalmaktadır**.

### 2. Çoklu Doğrusal Regresyon Modeli
$$\widehat{\ln(\text{price}_i)} = 3.747016 - 0.0001861 \cdot \text{distance}_i - 0.0064144 \cdot \text{age}_i + 0.0329746 \cdot \text{stores}_i$$

- $R^2 = 0.6337$ | Düzeltilmiş $R^2 = 0.6310$ | $F(3, 410) = 236.41$ ($p = 5.05 \times 10^{-89}$)
- Tüm açıklayıcı değişkenler `%1` anlamlılık düzeyinde istatistiksel olarak anlamlıdır.
- Basit modelden çoklu modele geçildiğinde `distance` katsayısının mutlak değerce **%20,5 küçülmesi** (`-0.0002340` $\rightarrow$ `-0.0001861`), `distance` ve `stores` arasındaki negatif korelasyondan ($r = -0.6025$) kaynaklanan **dışlanan değişken sapmasının (omitted variable bias)** giderildiğini göstermektedir.

---

## 💻 Dört Programın Karşılaştırılması (Çoklu Regresyon)

| Tahmin Sonucu | Stata | EViews | Python | R (RStudio) |
| :--- | :---: | :---: | :---: | :---: |
| **Sabit terim ($\hat{\beta}_0$)** | `3.747016` | `3.747016` | `3.7470` | `3.747016` |
| **`distance` ($\hat{\beta}_1$)** | `-0.0001861` | `-0.000186` | `-0.0002` | `-0.0001861` |
| **`age` ($\hat{\beta}_2$)** | `-0.0064144` | `-0.006414` | `-0.0064` | `-0.0064144` |
| **`stores` ($\hat{\beta}_3$)** | `0.0329746` | `0.032975` | `0.0330` | `0.0329746` |
| **$R^2$** | `0.6337` | `0.633676` | `0.634` | `0.6337` |
| **Düzeltilmiş $R^2$** | `0.6310` | `0.630995` | `0.631` | `0.6310` |
| **$F$ İstatistiği** | `236.41` | `236.4089` | `236.4` | `236.41` |
| **$F$ Testi $p$ Değeri** | `0.0000` | `0.0000` | `5.05e-89` | `< 2.2e-16` |

> **Sonuç:** Dört yazılımın tamamı aynı EKK tahminlerini üretmektedir; tablodaki küçük farklar yalnızca programların varsayılan ondalık yuvarlama ve bilimsel gösterim tercihlerinden kaynaklanmaktadır.

---

## 📁 Depo İçeriği

| Dosya | Açıklama |
| :--- | :--- |
| `veri_seti.xlsx` | UCI Real Estate Valuation veri seti |
| `*.do` | Stata veri hazırlama, grafik ve regresyon kodları |
| `*.prg` / `*.wf1` | EViews komut betiği ve çalışma dosyası |
| `*.py` | Python (`pandas`, `statsmodels`, `seaborn`, `matplotlib`) analiz kodu |
| `*.R` | R (`readxl`, `ggplot2`, `GGally`) analiz kodu |
| `*.docx` | Tüm tablolar, grafikler ve ekonometrik yorumları içeren tam rapor |

---

## 👤 Hazırlayan

**Orçun Güngör**  
Ekonometri Uygulama Ödevi — 2026
