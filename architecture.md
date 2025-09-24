# 線性迴歸互動平台 - 架構設計 (Architecture)

## 1. 左側控制面板 (Configuration)

- **Number of data points (n)**  
  控制產生多少筆資料點。  
  → 用來模擬不同資料規模下的線性迴歸效果。  
  → value = 0 ~ 500

- **Coefficient (a in y = ax + b + noise)**  
  設定斜率。  
  → 可以動態觀察斜率變化對迴歸線的影響。  
  → value = 0 ~ 10
  

- **Noise Variance (var)**  
  調整資料的隨機雜訊。  
  → 測試在資料更乾淨或更雜亂的情況下，迴歸模型的表現。  
  → value = 0 ~ 1000

👉 **功能定位**：資料生成與實驗設計。  
使用者可自由控制資料分布條件，模擬不同研究場景。  

---

## 2. 中央主要圖表 (Generated Data and Linear Regression)

- **藍色點**：生成的資料 (含隨機雜訊)  
- **紅線**：擬合後的線性迴歸直線  
- **紫色點**：標註的異常值 (outliers)  

👉 **功能定位**：即時視覺化。  
讓使用者直觀看到資料點、迴歸直線，以及異常值如何影響迴歸模型。  

---

## 3. 模型參數輸出 (Model Coefficients)

- **Coefficient (斜率 a)**  
- **Intercept (截距 b)**  

👉 **功能定位**：模型解釋。  
使用者可以看到迴歸模型估計出來的參數，並與原始設定值比較，了解雜訊與異常值對模型的干擾。  

---

## 4. Top N Outliers 表格

- 列出最影響迴歸模型的前 5 個異常值  
- 包含 (x, y) 值與 **residuals (殘差)**  
- 設定 N 個Outliers 表格
👉 **功能定位**：異常值分析。  
透過殘差值排序，幫助使用者理解哪些資料點造成模型偏差最大。  

---

# 🔗 Streamlit 對應設計

- `st.sidebar.slider()` → Number of data points / Coefficient / Noise Variance  
- `st.pyplot()` 或 `st.plotly_chart()` → 主圖表 (資料點 + 迴歸線 + outliers)  
- `st.metric()` 或 `st.write()` → 顯示模型參數  
- `st.table()` 或 `st.dataframe()` → 顯示 Top 5 Outliers  
