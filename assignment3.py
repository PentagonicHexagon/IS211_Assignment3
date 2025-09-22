import argparse
import urllib.request
import csv
import re
from datetime import datetime
from collections import Counter

def downloadData(url):
    with urllib.request.urlopen(url) as response:
        return response.read().decode('utf-8')

def processData(data_str):
    reader = csv.reader(data_str.strip().splitlines())
    return list(reader)

def analyzeImages(data):
    image_hits = 0
    total_hits = len(data)
    image_pattern = re.compile(r'\.(gif|jpg|png)$', re.IGNORECASE)
    for row in data:
        path = row[0]
        if image_pattern.search(path):
            image_hits += 1
    if total_hits > 0:
        percentage = (image_hits / total_hits) * 100
    else:
        percentage = 0
    print(f"Image requests account for {percentage:.1f}% of all requests.")

def analyzeBrowsers(data):
    browser_counts = Counter()
    chrome_pattern = re.compile(r'Chrome')
    firefox_pattern = re.compile(r'Firefox')
    safari_pattern = re.compile(r'Safari')
    ie_pattern = re.compile(r'MSIE')
    for row in data:
        user_agent = row[2]
        if chrome_pattern.search(user_agent):
            browser_counts['Chrome'] += 1
        elif firefox_pattern.search(user_agent):
            browser_counts['Firefox'] += 1
        elif safari_pattern.search(user_agent):
            browser_counts['Safari'] += 1
        elif ie_pattern.search(user_agent):
            browser_counts['Internet Explorer'] += 1
    top_browser = browser_counts.most_common(1)
    if top_browser:
        print(f"The most popular browser is {top_browser[0][0]}")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", help = "URL of the CSV data", required=True)
    args = parser.parse_args()
    try:
        data_str = downloadData(args.url)
        log_data = processData(data_str)
        analyzeImages(log_data)
        analyzeBrowsers(log_data)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()