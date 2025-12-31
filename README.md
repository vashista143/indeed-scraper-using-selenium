# Indeed Job Scraper using Selenium

A simple web scraping project built using **Python, Selenium, and Pandas** that extracts job listings from **Indeed India** based on a search query and saves the data into a CSV file.

---

## 📌 Project Overview

This script automates a browser using **Selenium** to scrape job postings from Indeed.

It collects key job details such as:
- Role
- Company name
- Location
- Salary
- Job link

The extracted data is stored in a structured **CSV format** for further analysis.

---

## 🛠️ Technologies Used

- Python  
- Selenium WebDriver  
- Pandas  
- Google Chrome  
- ChromeDriver  

---

## 📄 Data Extracted

Each job listing contains the following fields:

- Role  
- Company  
- Location  
- Salary  
- Job Link  

---

## 📁 Output

The scraped data is saved as:

indeed_jobs.csv

yaml
Copy code

---

## ⚙️ Setup Instructions

1. Clone the repository  
2. Install required dependencies  
pip install selenium pandas

yaml
Copy code
3. Download **ChromeDriver** compatible with your Chrome version  
4. Add ChromeDriver to your system **PATH**

---

## ▶️ How to Run

Run the script using:

python scraper.py

yaml
Copy code

After successful execution, the CSV file will be generated in the project directory.

---

## 🔍 Search Customization

Modify the search keyword by changing the `query` variable:

query = "mern stack developer"

yaml
Copy code

---

## ⚠️ Disclaimer

This project is for **educational purposes only**.  
Please ensure you comply with **Indeed’s terms of service** while scraping data.

---

## 🚀 Future Enhancements

- Pagination support  
- Headless browser execution  
- Export to database  
- Docker and Selenium Grid integration  

---

## 👨‍💻 Author

**Vashista Dara**
