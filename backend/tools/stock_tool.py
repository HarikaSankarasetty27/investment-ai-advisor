
import yfinance as yf
import math


def clean_value(value):

    if isinstance(value, float):

        if math.isnan(value) or math.isinf(value):
            return None

    return value


def get_stock_data(company_name):

    try:

        # Search ticker
        search = yf.Search(company_name)

        quotes = search.quotes

        if not quotes:
            return None

        ticker_symbol = quotes[0]["symbol"]

        stock = yf.Ticker(ticker_symbol)

        info = stock.info

        # Historical data
        history = stock.history(period="1mo")

        chart_prices = [
            clean_value(x)
            for x in history["Close"].tolist()
        ]

        chart_dates = [
            str(date.date())
            for date in history.index
        ]

        return {

            "ticker": ticker_symbol,

            "company": info.get("longName"),

            "current_price": clean_value(
                info.get("currentPrice")
            ),

            "market_cap": clean_value(
                info.get("marketCap")
            ),

            "pe_ratio": clean_value(
                info.get("trailingPE")
            ),

            "sector": info.get("sector"),

            "fifty_two_week_high": clean_value(
                info.get("fiftyTwoWeekHigh")
            ),

            "fifty_two_week_low": clean_value(
                info.get("fiftyTwoWeekLow")
            ),

            "average_volume": clean_value(
                info.get("averageVolume")
            ),

            "dividend_yield": clean_value(
                info.get("dividendYield")
            ),

            "chart_prices": chart_prices,

            "chart_dates": chart_dates

        }

    except Exception as e:

        print("Stock fetch error:", e)

        return None

