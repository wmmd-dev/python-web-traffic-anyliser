# python-web-traffic-anyliser

A lightweight Python CLI tool by **William** (wmmd-dev) that scrapes Wikipedia's list of the most-visited websites using BS4 and Requests : , exports the data to CSV with pandas, and generates visualisations with matplotlib.


https://en.wikipedia.org/wiki/List_of_most-visited_websites


## Features
- **Web Scraping:** Fetches domain, global rank, category/type, and country of origin from Wikipedia using `BeautifulSoup` and `requests`.
- **CSV Export:** Cleans and saves scraped records into `most_visited_websites.csv` via `pandas`.
- **Data Visualisation:** Generates bar charts (rank comparison by domain) and pie charts (website distribution by country) with `matplotlib`.

## Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/yourusername/web-traffic-analyser.git](https://github.com/yourusername/web-traffic-analyser.git)
   cd web-traffic-analyser
