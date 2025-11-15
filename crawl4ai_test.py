import asyncio
from crawl4ai import *

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://kcmarketingservices.com/",
        )
        with open("result1.md","w") as file:
            file.write(result.markdown)

if __name__ == "__main__":
    asyncio.run(main())