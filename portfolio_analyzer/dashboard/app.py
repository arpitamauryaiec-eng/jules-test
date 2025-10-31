from flask import Flask, render_template, request
import sys
import os
import asyncio

# Add the parent directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from analysis.analysis import analyze_portfolio
from scrapers.screener_scraper import get_screener_data
from scrapers.moneycontrol_scraper import get_moneycontrol_data

app = Flask(__name__)

async def run_analysis(screener_username, screener_password):
    """
    Asynchronously runs the entire analysis pipeline.
    """
    watchlist = await get_screener_data(screener_username, screener_password)

    tasks = []
    for stock in watchlist:
        stock_name = stock.get("name")
        if stock_name:
            # This is still a simplification, but now it's at least async.
            tasks.append(get_moneycontrol_data(stock_name.replace(" ", "")))

    moneycontrol_results = await asyncio.gather(*tasks)

    combined_data = {}
    for i, stock in enumerate(watchlist):
        stock_name = stock.get("name")
        if stock_name:
            combined_data[stock_name] = {**stock, **moneycontrol_results[i]}

    if not combined_data:
        return "Could not retrieve any stock data. Please check your watchlist and credentials."

    return analyze_portfolio(combined_data)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    screener_username = request.form['username']
    screener_password = request.form['password']

    if not screener_username or not screener_password:
        return "Please provide both username and password."

    try:
        analysis_result = asyncio.run(run_analysis(screener_username, screener_password))
        return render_template('analysis.html', analysis=analysis_result)

    except Exception as e:
        return f"An error occurred: {e}"

if __name__ == '__main__':
    app.run(debug=True)
