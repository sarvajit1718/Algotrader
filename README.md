# Moving Average Trading Strategy Simulator

This project implements a simple algorithmic trading strategy using a **10-day vs 50-day moving average crossover**.  
It processes an Excel file containing multiple assets (each in separate sheets), runs the strategy on each asset, and generates a final **results.csv** with PNL for every asset and the total net PNL.

---

## 📌 Features

- 10-day (short) SMA vs 50-day (long) SMA crossover strategy  
- Buys when SMA(10) crosses above SMA(50)  
- Sells when SMA(10) crosses below SMA(50)  
- 100% capital deployed on each trade  
- Automatically processes **all sheets** in the input Excel file  
- Generates:
  - **PNL per asset**
  - **Total Net PNL**
- Clean error handling for incomplete or invalid sheets

---

## 🚀 How It Works

The script performs the following steps:

1. Loads an Excel file with multiple sheets  
2. For each sheet:
   - Reads the price data  
   - Computes SMA10 & SMA50  
   - Executes the crossover strategy  
   - Computes profit/loss  
3. Saves all results into **results.csv**

---

## 📁 Input Format

The Excel file must contain:

- One sheet per asset  
- Each sheet must include a column named **`Close`** representing the daily closing price  

Example:

| Date       | Open | High | Low | Close |
|------------|------|------|-----|-------|
| 2022-01-01 | 100  | 105  | 99  | 102   |




python main.py <yourfile.xlsx>
