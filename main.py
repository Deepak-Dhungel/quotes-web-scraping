# main.py

from scrape_quotes import scrape_quotes
from utils import save_into_json_file, read_print_quotes_with_tag
from config import BASE_URL, OUTPUT_FILE, PAGE_COUNT

# Scrape quotes
scraped_data = scrape_quotes(BASE_URL, PAGE_COUNT)  

output_file = "scraped_data.json"  # name of the file where the data will be stored

# Save scraped data into a JSON file
save_into_json_file(scraped_data, OUTPUT_FILE)

# filter and display quotes. The tag can be changed to find quotes related to different tags
read_print_quotes_with_tag(OUTPUT_FILE, tag = 'Philosophy')