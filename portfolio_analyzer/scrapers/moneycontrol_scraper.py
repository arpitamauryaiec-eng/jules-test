import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def get_moneycontrol_data(stock_symbol):
    """
    Fetches real-time data and news for a given stock from moneycontrol.in.

    Args:
        stock_symbol (str): The stock symbol (e.g., "RELIANCE").

    Returns:
        dict: A dictionary containing the stock's real-time data and news.
    """
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        await page.goto(f"https://www.moneycontrol.com/india/stockpricequote/computers-software/{stock_symbol}")

        content = await page.content()
        soup = BeautifulSoup(content, 'html.parser')

        stock_data = {
            "price": "N/A",
            "volume": "N/A",
            "news": []
        }

        price_tag = soup.find('div', {'id': 'nsecp'})
        if price_tag:
            stock_data['price'] = price_tag.text.strip()

        volume_tag = soup.select_one("#nse_volume > .max-w-52")
        if volume_tag:
            stock_data["volume"] = volume_tag.text.strip()

        # Extract news headlines
        news_headlines = soup.select("ul.nws_class li a")
        for headline in news_headlines:
            article_url = headline['href']
            article_page = await browser.new_page()
            await article_page.goto(article_url)
            article_content = await article_page.content()
            article_soup = BeautifulSoup(article_content, 'html.parser')

            article = {}
            title_tag = article_soup.find(attrs={"class": "article_title"})
            if title_tag:
                article["title"] = title_tag.string.strip()

            summary_tag = article_soup.find(attrs={"class": "article_desc"})
            if summary_tag:
                article["summary"] = summary_tag.string.strip()

            stock_data["news"].append(article)
            await article_page.close()

        await browser.close()
        return stock_data

async def main():
    stock = "infosys/IT"  # Example stock
    data = await get_moneycontrol_data(stock)
    print(data)

if __name__ == "__main__":
    asyncio.run(main())
