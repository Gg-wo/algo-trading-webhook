# ⚡ Algo Trading Webhook Listener

> A lightweight, secure Python Flask microservice designed to receive, validate, and process automated trading signals (webhooks) from platforms like TradingView.

## 🌟 Key Features
* **Real-time Signal Processing:** Instantly receives JSON payloads via HTTP POST requests.
* **Security First:** Implements token-based authentication to reject unauthorized webhook attempts.
* **Extensible Architecture:** Act as the central middleware (Brain) between charting platforms (TradingView) and execution broker APIs (e.g., Tradovate, TradersPost).
* **Robust Logging:** Provides clear, timestamped console logs for monitoring trade executions and asset classes (e.g., MNQ, BTC).

## 🛠️ Tech Stack
* **Language:** Python 3
* **Framework:** Flask
* **Data Format:** JSON

## 🚀 How to Run Locally

### 1. Install Dependencies
```bash
pip install -r requirements.txt