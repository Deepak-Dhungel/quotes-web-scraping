import requests
from bs4 import BeautifulSoup


# ---------------------------------------------
# function to get author link
# ---------------------------------------------
def get_author_link(url, quote):
    link = quote.find("a")["href"]
    return url+link

# ---------------------------------------------
# main function to scrape quotes from the website. page_number specifies how many pages to scrape
# ---------------------------------------------
def scrape_quotes(base_url, page_number):
    all_quotes = []

    # Loop through each page of the website
    for page in range(1, page_number + 1):
        curr_page_url = f"{base_url}/page/{page}/"

        try:
            response = requests.get(curr_page_url, timeout=10)
            response.raise_for_status()   # raise error for bad http request
        except requests.RequestException as e:
            print(f"Error fetching page {page}: {e}")
            continue

        
        soup = BeautifulSoup(response.text, "html.parser") # parse the html content of the page
        quotes = soup.find_all("div", class_="quote") # find all the quotes container/block on the page

        # extract required data from each quote block
        for quote in quotes:
            try:
                quote_text = quote.find("span", class_="text").get_text(strip=True)
                author = quote.find("small", class_="author").get_text(strip=True)

                # all tags are looped, extracted and stored in a list
                tags = []
                for tag in quote.find_all("a", class_="tag"):
                    tags.append(tag.get_text(strip=True))
                
                author_link = get_author_link(base_url, quote) #calling get_author_link fn which returns the url of the author page
            
                all_quotes.append(
                    {
                        "text":quote_text,
                        "author": author,
                        "tags": tags,
                        "author_detail_link": author_link
                    })

            except Exception as e:
                print("error getting quote", e)

        
    return all_quotes

# ---------------------------------------------
# function to save scraped data into a json file
# ---------------------------------------------
def save_into_json_file(data, file_name):
    with open(file_name, 'w', encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"Done! {len(data)} quotes saved to {file_name}")
    print("*" * 50)
    
# ---------------------------------------------
# function to read json file and print data with specific tag
# ---------------------------------------------
def read_print_quotes_with_philosophy(file, tag):
    with open(file, 'r', encoding="utf-8") as f:
        quotes_data = json.load(f)
    print(f"\nQuotes with the tag of {tag}")
    print("-" * 50)

    tag_to_check = tag.lower() #convert tag string to lowercase
    checked_output = [] #data with specific tag are added to this list

    # Filter quotes based on the given tag
    for quote in quotes_data:
        if tag_to_check in quote['tags']:
            checked_output.append(quote)

    if not checked_output:
        print(f"No quotes found with tag: {tag}")
    else:
        for item in checked_output:
            print(f"\n{item}\n")
            print("-" * 30)
    