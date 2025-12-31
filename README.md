**Indeed Job Scraper using Selenium**
A simple web scraping project built using Python, Selenium, and Pandas that extracts job listings from Indeed India based on a search query and saves the data into a CSV file.

**📌 Project Overview**
This script automates a browser using Selenium to scrape job postings from Indeed.
It collects key job details such as role, company name, location, salary, and job link, and stores them in a structured CSV format for further analysis.

**🛠️ Technologies Used**
Python
Selenium WebDriver
Pandas
Google Chrome
ChromeDriver

**📄 Data Extracted**
The following fields are scraped for each job listing:
Role
Company
Location
Salary
Job Link

**📁 Output**
The scraped data is saved as a CSV file:
indeed_jobs.csv

**⚙️ Setup Instructions**
Clone the repository
Install required dependencies
pip install selenium pandas
Download and configure ChromeDriver compatible with your Chrome version
Ensure ChromeDriver is added to your system PATH

**▶️ How to Run**
Run the Python script:
python scraper.py
After successful execution, the CSV file will be generated in the project directory.

**🔍 Search Customization**
You can change the job search keyword by modifying the query variable in the script:
query = "mern stack developer"

**⚠️ Disclaimer**
This project is for educational purposes only.
Please ensure you follow the website’s terms of service while scraping data.

**🚀 Future Enhancements**
Pagination support
Headless browser execution
Export to database
Docker and Selenium Grid integration

**👨‍💻 Author**
****Vashista Dara****
