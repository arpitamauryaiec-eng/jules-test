import ollama

def analyze_portfolio(stock_data):
    """
    Analyzes the portfolio data using a local LLM.

    Args:
        stock_data (dict): A dictionary where keys are stock symbols and values
                           are dictionaries containing the scraped data for each stock.

    Returns:
        str: The analysis from the LLM.
    """
    prompt = "Analyze the following portfolio and provide a summary of the portfolio, buy/sell/hold signals for each stock, and future perspectives. \n\n"

    for symbol, data in stock_data.items():
        prompt += f"--- {symbol} ---\n"
        prompt += f"CMP: {data.get('cmp', 'N/A')}\n"
        prompt += f"P/E: {data.get('p/e', 'N/A')}\n"
        prompt += f"Market Cap: {data.get('mar_cap', 'N/A')}\n"
        prompt += f"Dividend Yield: {data.get('div_yld', 'N/A')}\n"
        prompt += f"Net Profit (Quarter): {data.get('np_qtr', 'N/A')}\n"
        prompt += f"Quarterly Profit Variation: {data.get('qtr_profit_var', 'N/A')}\n"
        prompt += f"Sales (Quarter): {data.get('sales_qtr', 'N/A')}\n"
        prompt += f"Quarterly Sales Variation: {data.get('qtr_sales_var', 'N/A')}\n"
        prompt += f"ROCE: {data.get('roce', 'N/A')}\n"
        prompt += f"Real-time Price: {data.get('price', 'N/A')}\n"
        prompt += f"Volume: {data.get('volume', 'N/A')}\n"

        news = data.get('news', [])
        if news:
            prompt += "Recent News:\n"
            for item in news:
                prompt += f"- {item}\n"
        prompt += "\n"

    response = ollama.chat(model='mistral', messages=[
        {
            'role': 'user',
            'content': prompt,
        },
    ])
    return response['message']['content']

if __name__ == '__main__':
    # Example usage with dummy data
    dummy_data = {
        "RELIANCE": {
            "cmp": "2500", "p/e": "30", "mar_cap": "1500000 Cr", "div_yld": "0.5%",
            "np_qtr": "15000 Cr", "qtr_profit_var": "10%", "sales_qtr": "200000 Cr",
            "qtr_sales_var": "5%", "roce": "8%", "price": "2510", "volume": "10M",
            "news": ["Reliance Retail launches new stores.", "Reliance Jio adds 5M subscribers."]
        },
        "TCS": {
            "cmp": "3500", "p/e": "25", "mar_cap": "1300000 Cr", "div_yld": "1.2%",
            "np_qtr": "10000 Cr", "qtr_profit_var": "8%", "sales_qtr": "50000 Cr",
            "qtr_sales_var": "6%", "roce": "40%", "price": "3520", "volume": "5M",
            "news": ["TCS wins a major deal in Europe.", "TCS to hire 20,000 freshers."]
        }
    }
    analysis = analyze_portfolio(dummy_data)
    print(analysis)
