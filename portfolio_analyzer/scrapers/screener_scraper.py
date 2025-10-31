import asyncio
from playwright.async_api import async_playwright
import os

async def get_screener_data(username, password):
    """
    Logs in to screener.in, navigates to the watchlist, and extracts stock data.

    Args:
        username (str): The username for screener.in.
        password (str): The password for screener.in.

    Returns:
        list: A list of dictionaries, where each dictionary represents a stock
              and contains the extracted data.
    """
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Navigate to the login page
        await page.goto("https://www.screener.in/login/")

        # Fill in the login credentials and submit
        await page.fill('input[name="username"]', username)
        await page.fill('input[name="password"]', password)
        await page.click('button[type="submit"]')

        # Wait for navigation to the dashboard (or handle login failure)
        await page.wait_for_url("https://www.screener.in/dash/")

        # Navigate to the watchlist
        await page.goto("https://www.screener.in/watchlist/")

        # Extract data from the watchlist table
        # This part will need to be adjusted based on the actual HTML structure
        # of the watchlist table on screener.in.
        stock_data = []

        table = await page.query_selector("table.data-table")
        if table:
            rows = await table.query_selector_all("tbody tr")
            for row in rows:
                cols = await row.query_selector_all("td")
                if len(cols) > 10:  # Ensure it's a data row
                    stock_data.append({
                        "s.no": await cols[0].inner_text(),
                        "name": await cols[1].inner_text(),
                        "cmp": await cols[2].inner_text(),
                        "p/e": await cols[3].inner_text(),
                        "mar_cap": await cols[4].inner_text(),
                        "div_yld": await cols[5].inner_text(),
                        "np_qtr": await cols[6].inner_text(),
                        "qtr_profit_var": await cols[7].inner_text(),
                        "sales_qtr": await cols[8].inner_text(),
                        "qtr_sales_var": await cols[9].inner_text(),
                        "roce": await cols[10].inner_text(),
                    })
        await browser.close()
        return stock_data

async def main():
    # It's recommended to use environment variables for credentials
    username = os.environ.get("SCREENER_USERNAME", "your_username")
    password = os.environ.get("SCREENER_PASSWORD", "your_password")

    if username == "your_username" or password == "your_password":
        print("Please set the SCREENER_USERNAME and SCREENER_PASSWORD environment variables.")
        return

    data = await get_screener_data(username, password)
    print(data)

if __name__ == "__main__":
    asyncio.run(main())
