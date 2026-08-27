from api_client import APIClient
from processor import clean_data
from output import save_json, save_csv


API_URL = "https://jsonplaceholder.typicode.com/users"


def main():

    client = APIClient(API_URL)

    data = client.fetch_data()

    if data:

        cleaned_data = clean_data(data)

        save_json(cleaned_data, "output.json")
        save_csv(cleaned_data, "output.csv")

        print("Data fetched successfully!")
        print("JSON and CSV files created.")


if __name__ == "__main__":
    main()