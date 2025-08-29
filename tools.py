from crewai.tools import BaseTool
from firecrawl import FirecrawlApp
import json
from typing import Any, Type
from pydantic import BaseModel, Field, ConfigDict

class ScrapeWebsiteToolArgs(BaseModel):
    url: str = Field(..., description="The URL of the website to scrape.")

class ScrapeWebsiteTool(BaseTool):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    name: str = "Scrape Website Tool"
    description: str = "A tool to scrape a website and return its content in markdown format using Firecrawl."
    args_schema: Type[BaseModel] = ScrapeWebsiteToolArgs
    firecrawl_app: Any = None
    
    def __init__(self, api_key: str, **kwargs):
        super().__init__(**kwargs)
        self.firecrawl_app = FirecrawlApp(api_key=api_key)

    def _run(self, url: str) -> str:
        try:
            scrape_result = self.firecrawl_app.scrape(url=url)
            
            if not scrape_result:
                return "Could not load the website using Firecrawl."

            return scrape_result.markdown

        except Exception as e:
            return f"An unexpected error occurred while using Firecrawl: {e}"
