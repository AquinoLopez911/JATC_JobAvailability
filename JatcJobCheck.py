from typing import List, Dict, Optional
import requests
from bs4 import BeautifulSoup

"""Fetch the given URL and return a BeautifulSoup object."""
def fetch_job_calls(url: str = "https://www.jatc26.org/documents/residential-job-calls/") -> BeautifulSoup:
	
	"""Raises requests.HTTPError if the response status is not 200."""
	headers = {"User-Agent": "python-requests/1.0 (+https://github.com/)"}
	response = requests.get(url, headers=headers, timeout=10)
	response.raise_for_status()
	html = BeautifulSoup(response.text, "html.parser")
	print("hi")
	return html.find_all("tr")

def get_job_details(row) -> List[Dict[str, str]]:
	cols = row.find_all("td")

	contractor = ""
	number_of_job_calls = ""
	location = ""
	classifications = ""
	results = []

	if len(cols) < 4:
		return None

	contractor = cols[0].get_text(" ", strip=True)
	number_of_job_calls = cols[1].get_text(" ", strip=True)
	location = cols[2].get_text(" ", strip=True)
	classifications = cols[3].get_text(" ", strip=True)
	print(classifications.lower())
	
	if "rtp" in classifications.lower():
		results.append({"contractor": contractor,"number_of_job_calls": number_of_job_calls,"location": location,"classifications": classifications})
		
	return results





if __name__ == "__main__":
    rows = fetch_job_calls()
    
    for row in rows:
        print(get_job_details(row));