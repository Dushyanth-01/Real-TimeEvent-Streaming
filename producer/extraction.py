
import requests
import time

API_URL = "https://dummyjson.com/products"


# Function to fetch one page with retry logic

def fetch_page(skip, limit, max_retries=3):

    for attempt in range(1, max_retries + 1):

        try:
            print(f"Fetching page: skip={skip}, attempt={attempt}")

            response = requests.get(
                API_URL,
                params={
                    "limit": limit,
                    "skip": skip
                },
                timeout=10
            )

            response.raise_for_status()

            return response.json()

        except requests.RequestException as error:

            print(f"Request failed: {error}")

            if attempt < max_retries:
                print("Retrying in 2 seconds...")
                time.sleep(2)

            else:
                raise RuntimeError(
                    f"Page failed after {max_retries} attempts: skip={skip}"
                ) from error

def extract_products():

    limit = 50
    skip = 0
    all_products = []

    while True:

        data = fetch_page(skip, limit)

        products = data["products"]

        all_products.extend(products)

        print(f"Successfully fetched {len(products)} products")

        total_records = data["total"]

        skip += limit

        if skip >= total_records:
            break

    print("Total products extracted:", len(all_products))

    return all_products

if __name__ == "__main__":

    try:
        products = extract_products()

        print("Extraction completed successfully!")

    except Exception as error:
        print("Extraction failed:", error)