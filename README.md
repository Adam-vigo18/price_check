# Price Check 📉

A Python script that uses **Selenium** to track Amazon product prices and log them into a CSV file.  
It helps you monitor price drops so you can buy at the right time.

## 🚀 Features
- Scrapes the current price of a product from Amazon.
- Compares it to a target price you set.
- Logs all prices into `data/price_log.csv` with timestamps.
- Alerts you when the price drops below your target.

## 🛠 Requirements
- Python 3.x
- Google Chrome
- ChromeDriver
- Selenium

Install dependencies:
```bash
pip install selenium
```

## 📌 Usage
1. Open `price_check.py`
2. Edit the URL and target price:
   ```python
   url = "https://www.amazon.eg/-/en/Apple-iPhone-Pro-Max-256/dp/B0DGHR9VG2"
   target_price = 80000
   ```
3. Run the script:
   ```bash
   python price_check.py
   ```

## 📝 Example Output
```
💰 Price dropped! Current: 79000, Target: 80000
```

## 📂 Project Structure
```
price_check/
│── price_check.py   # main script
│── README.md        # project documentation
└── data/
    └── price_log.csv
```

## 📜 License
Open source — feel free to fork and improve!
