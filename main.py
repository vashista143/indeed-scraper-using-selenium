from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
query = "mern stack developer"
def encode_spaces(s):
    return s.replace(" ", "+")
query = encode_spaces(query)
driver.get(f"https://in.indeed.com/jobs?q={query}&l=India&fromage=1&from=searchOnDesktopSerp")
jobs = wait.until(
    EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "li.css-1ac2h1w")
    )
)
job_data = []
for job in jobs:
    try:
        title_elem = job.find_element(By.TAG_NAME, "h2")
        role = title_elem.text
        title_anchor = job.find_element(By.CSS_SELECTOR, "h2 a")
        job_link = title_anchor.get_attribute("href")
        company = job.find_element(By.CSS_SELECTOR, '[data-testid="company-name"]').text
        location = job.find_element(By.CSS_SELECTOR, '[data-testid="text-location"]').text
        try:
            salary = job.find_element(By.CSS_SELECTOR,'[data-testid="attribute_snippet_testid salary-snippet-container"]').text
        except:
            salary = "Not disclosed"
        job_data.append({
            "role": role,
            "company": company,
            "location": location,
            "salary": salary,
            "joblink": job_link
        })
    except Exception:
        continue
driver.close()
df = pd.DataFrame(job_data)
df.to_csv("indeed_jobs.csv", index=False)

print("CSV file saved as indeed_jobs.csv")
