from crewai import Agent, Task, Crew, Process
from tools import ScrapeWebsiteTool
from dotenv import load_dotenv
import os

load_dotenv()

# Get API keys from environment variables
firecrawl_api_key = os.getenv("FIRECRAWL_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY") 

if not firecrawl_api_key:
    raise ValueError("FIRECRAWL_API_KEY not found in environment variables. Please add it to your .env file.")
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables. Please add it to your .env file.")

os.environ["OPENAI_API_KEY"] = openai_api_key

# Instantiate the tool
scrape_tool = ScrapeWebsiteTool(api_key=firecrawl_api_key)

# Define the agents
data_collector = Agent(
    role='Data Collector',
    goal='Scrape data from a given website and provide the content in markdown format.',
    backstory='An expert web scraper who can extract content from any website.',
    tools=[scrape_tool],
    verbose=True
)

product_identifier = Agent(
    role='Product Identifier',
    goal='Analyze the provided markdown content and extract a list of prediction market products.',
    backstory='An AI assistant with expertise in identifying and structuring data from unstructured text.',
    verbose=True
)

csv_generator = Agent(
    role='CSV Report Generator',
    goal='Generate a CSV file from a JSON list of products.',
    backstory='A meticulous data handler, skilled in converting structured data into well-formatted CSV files.',
    verbose=True
)

# Define the tasks
scrape_website_task = Task(
    description='Scrape the website with the URL: {website_url}',
    expected_output='The full markdown content of the website.',
    agent=data_collector
)

identify_products_task = Task(
    description='From the scraped markdown content, identify and list all the prediction market products. '
                'For each product, extract the title, the possible outcomes, and their prices.',
    expected_output='A JSON object containing a list of products, where each product has a "title", and a list of "outcomes" with "name" and "price".',
    agent=product_identifier
)

generate_csv_task = Task(
    description='Take the JSON list of products and generate a CSV file named `products.csv`. '
                'The CSV file should have the following columns: "Product Title", "Outcome", "Price", "Source".',
    expected_output='A CSV file named `products.csv` with the extracted data.',
    agent=csv_generator
)

# Create the crew
product_analysis_crew = Crew(
    agents=[data_collector, product_identifier, csv_generator],
    tasks=[scrape_website_task, identify_products_task, generate_csv_task],
    process=Process.sequential,
    verbose=True
)

# Main execution block
if __name__ == '__main__':
    print("## Welcome to the Market Analysis Crew")
    print('---------------------------------------')
    
    # The user can modify this list to scrape different websites.
    websites_to_analyze = [
        "https://polymarket.com",
        # "https://kalshi.com/markets", # Kalshi is heavily JS-rendered and might be harder to scrape
    ]

    all_results = []
    for url in websites_to_analyze:
        print(f"\n--- Analyzing {url} ---")
        crew_result = product_analysis_crew.kickoff(inputs={'website_url': url})
        all_results.append(crew_result)
    
    print("\n\n########################")
    print("## Crew Execution Complete")
    print("########################")
    
    # The final result of the crew will be the output of the last task, which is the CSV file.
    # The user can check the generated products.csv file.
    print("\n--- You can find the generated CSV file in `products.csv` ---")
