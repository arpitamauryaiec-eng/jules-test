# Portfolio Analyzer

This project is a portfolio analyzer that scrapes data from screener.in and moneycontrol.in, uses a local LLM to generate analysis, and displays the results in a web dashboard.

## How to Run

1.  **Install dependencies:** `pip install -r requirements.txt`
2.  **Install Playwright browsers:** `playwright install`
3.  **Set up Ollama:** Follow the instructions in `ollama_setup.md`.
4.  **Run the dashboard:** `python portfolio_analyzer/dashboard/app.py`

## Important Note on Stock Symbol Mapping

This application currently uses a very basic method to map stock names from `screener.in` to stock symbols on `moneycontrol.in` (by removing spaces). This is **not a reliable method** and may fail for many stocks. A more robust solution would require a more sophisticated mapping mechanism, such as a search-and-match system.

## Known Issues

The web scraper for `moneycontrol.in` is currently unable to extract the real-time price, volume, and news data. The selectors used in the scraper are likely outdated due to changes in the website's structure. This is a known issue, and a future version of this project will need to address this by finding the correct selectors.
