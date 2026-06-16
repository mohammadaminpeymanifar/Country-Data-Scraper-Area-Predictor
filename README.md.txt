*************************************************************************************English Version**************************************************************
************************************************************************Country Data Scraper & Area Predictor ****************************************************
This project collects country data from the website https://www.scrapethissite.com/ using web scraping techniques, stores the data in a SQLite database, 
and applies a machine learning model to predict a country's area based on its population.
> Note: The goal of this project is to demonstrate the full pipeline of data collection, storage, and machine learning rather than achieving high prediction accuracy.

---

## Features
- Web scraping of country data (name, capital, population, area)
- Data storage using SQLite database
- Data preprocessing with Pandas
- Machine Learning model using Linear Regression
- Prediction of country area based on population
- Model evaluation using MAE and R² Score

---

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- Pandas
- SQLite
- Scikit-learn

---

##  How to Run

1. Install dependencies
pip install -r requirements.txt

2. Run scraper
python scraper.py

3. Store data in database
python database.py

4. Train model
python train_model.py

---
## Model Details
Algorithm: Linear Regression
Input: Population
Output: Country Area
Evaluation Metrics: MAE, R² Score

---
## Disclaimer

This model is for educational purposes only and does not provide accurate real-world predictions due to limited features.

================================================================================================================================================================
================================================================================================================================================================
*************************************************************************🇮🇷 نسخه فارسی *****************************************************************************
*************************************************************** پروژه استخراج داده کشورها و پیش‌بینی مساحت ********************************************************************
این پروژه با استفاده از تکنیک 
Web Scraping
اطلاعات کشورها را از سایت
https://www.scrapethissite.com/
جمع‌آوری کرده، در پایگاه داده 
SQLite
ذخیره می‌کند و سپس با استفاده از الگوریتم یادگیری ماشین، مساحت کشورها را بر اساس جمعیت آن‌ها پیش‌بینی می‌کند.

> نکته: هدف پروژه نمایش فرآیند کامل جمع‌آوری داده، ذخیره‌سازی و یادگیری ماشین است، نه دقت بالای پیش‌بینی.

---

## ویژگی‌ها
- استخراج اطلاعات کشورها (نام، پایتخت، جمعیت، مساحت)
- ذخیره‌سازی داده‌ها در SQLite
- پردازش داده‌ها با Pandas
- استفاده از مدل Linear Regression
- پیش‌بینی مساحت کشورها بر اساس جمعیت
- ارزیابی مدل با MAE و R² Score

---

## تکنولوژی‌ها
- Python
- Requests
- BeautifulSoup4
- Pandas
- SQLite
- Scikit-learn

---

## نحوه اجرا

 1. نصب کتابخانه‌ها
```bash
pip install -r requirements.txt

2. Run to:
python scraper.py

3. Run to:
python database.py

4. Run to:
python train_model.py

---

## جزئیات مدل
الگوریتم: Linear Regression
ورودی: جمعیت کشور
خروجی: مساحت کشور
معیار ارزیابی: MAE و R² Score

---

## توضیح مهم
این پروژه صرفاً آموزشی است و به دلیل کم بودن ویژگی‌ها، دقت پیش‌بینی واقعی ندارد.