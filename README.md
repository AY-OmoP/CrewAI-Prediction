# CrewAI Market Analysis Project

This project uses a CrewAI-powered team of agents to scrape prediction market websites, analyze the data, and generate a unified product list in a CSV file.

## Features

-   **Web Scraping:** Uses Firecrawl to scrape data from specified websites.
-   **AI-Powered Analysis:** Leverages a CrewAI team to process and structure the scraped data.
-   **Unified Product Board:** Identifies and consolidates prediction market products from multiple sources.
-   **CSV Output:** Generates a clean CSV file with the unified product list.

## Prerequisites

-   Python 3.8+
-   pip for package management

## Installation

1.  **Clone the repository (or download the files):**
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up your API keys:**
    -   Create a file named `.env` in the project's root directory (`crewai_project`).
    -   You can use the `.env.example` file as a template.
    -   You will need to provide two API keys:
        -   `OPENAI_API_KEY`: Your API key from an LLM provider like OpenAI, Groq, or Anthropic. This is required for the agents' reasoning capabilities.
        -   `FIRECRAWL_API_KEY`: Your API key from [firecrawl.dev](https://firecrawl.dev), which is used for scraping the websites.
    -   Your `.env` file should look like this:
        ```
        OPENAI_API_KEY="your_llm_api_key_here"
        FIRECRAWL_API_KEY="your_firecrawl_api_key_here"
        ```

## Usage

Once you have installed the dependencies and set up your API keys, you can run the script with the following command:

```bash
python main.py
```

The script will then:
1.  Scrape the websites listed in the `WEBSITES_TO_SCRAPE` variable in `main.py`.
2.  Process the data using the CrewAI agents.
3.  Generate a `products.csv` file in the same directory with the extracted market data.

## Sample Output

After running the script, you will find a `products.csv` file in the project directory. It will contain the following columns:

-   `Product Title`
-   `Outcome Name`
-   `Outcome Price`
-   `Source Website`

You can open this file with any spreadsheet software to view the results.
