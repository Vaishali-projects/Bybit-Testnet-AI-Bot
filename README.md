# AI-Powered Bybit Trading Bot

This is a Python-based trading bot that uses a trained LSTM machine learning model to analyze market data and execute trades on the Bybit Testnet.

## Features
- Fetches live market data from Bybit.
- Calculates dozens of technical indicators for analysis.
- Uses a trained LSTM model to predict price movements.
- Automatically places Market orders with pre-calculated Stop Loss and Take Profit levels.
- Includes a robust, modular code structure for easy maintenance.

## Setup Instructions

1.  **Clone the repository:**
    `git clone https://github.com/Vaishali-projects/Bybit-Testnet-AI-Bot.git`

2.  **Install dependencies:**
    `pip install -r requirements.txt`

3.  **Set up Environment Variables:**
    Create a file named `.env` in the main project folder and add your Bybit Testnet API keys:
    ```
    BYBIT_API_KEY="YOUR_KEY_HERE"
    BYBIT_API_SECRET="YOUR_SECRET_HERE"
    ```

4.  **Train the AI Model:**
    Run the training script to generate the `lstm_model.h5` file. This may take several minutes.
    ```
    python train_model.py
    ```

5.  **Run the Bot:**
    Once the model is trained, you can start the live trading bot.
    ```
    python main.py
    ```