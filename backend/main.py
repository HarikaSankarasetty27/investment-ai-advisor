from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from tools.stock_tool import get_stock_data
from tools.news_tool import get_company_news

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




@app.get("/")
def home():

    return {
        "message": "Investment AI Advisor Running"
    }


@app.get("/analyze/{company}")
def analyze(company: str):

    try:

        # Fetch stock data
        stock_data = get_stock_data(company)

        if not stock_data:

            return {
                "error": "Company not found"
            }

        # Fetch news
        news_data = get_company_news(company)

        # Sentiment Analysis

        positive_words = [
            "growth",
            "profit",
            "rise",
            "surge",
            "gain",
            "bullish",
            "strong",
            "recovery"
        ]

        negative_words = [
            "fall",
            "loss",
            "drop",
            "decline",
            "bearish",
            "weak",
            "crash",
            "risk"
        ]

        positive_score = 0
        negative_score = 0

        for news in news_data:

            title = news["title"].lower()

            for word in positive_words:

                if word in title:
                    positive_score += 1

            for word in negative_words:

                if word in title:
                    negative_score += 1

        # Final Sentiment

        if positive_score > negative_score:

            sentiment = "POSITIVE"

        elif negative_score > positive_score:

            sentiment = "NEGATIVE"

        else:

            sentiment = "NEUTRAL"

        # Financial Recommendation Logic

        pe_ratio = stock_data.get("pe_ratio")

        if pe_ratio is None:

            recommendation = "HOLD"

            decision = (
                "Insufficient financial data available "
                "for proper investment analysis."
            )

            risk = "MEDIUM"

        elif pe_ratio < 20:

            recommendation = "BUY"

            decision = (
                "Company appears undervalued with "
                "strong investment potential."
            )

            risk = "LOW"

        elif pe_ratio < 40:

            recommendation = "HOLD"

            decision = (
                "Company valuation appears moderate. "
                "Hold and monitor market trends."
            )

            risk = "MEDIUM"

        else:

            recommendation = "SELL"

            decision = (
                "Company may be overvalued. "
                "Investment risk is higher."
            )

            risk = "HIGH"


        return {

    "stock_data": stock_data,

    "news": news_data,

    "recommendation": recommendation,

    "risk": risk,

    "sentiment": sentiment,

    "decision": decision,

}

    except Exception as e:

        return {
            "error": str(e)
        }


@app.get("/compare/{company1}/{company2}")
def compare(company1: str, company2: str):

    stock1 = get_stock_data(company1)
    stock2 = get_stock_data(company2)

    if not stock1 or not stock2:
        return {
            "error": "One or both companies not found"
        }

    def get_recommendation(pe):

        if pe is None:
            return "HOLD", "MEDIUM"

        if pe < 20:
            return "BUY", "LOW"

        elif pe < 40:
            return "HOLD", "MEDIUM"

        else:
            return "SELL", "HIGH"

    rec1, risk1 = get_recommendation(
        stock1.get("pe_ratio")
    )

    rec2, risk2 = get_recommendation(
        stock2.get("pe_ratio")
    )

    def company_name(stock):
        return stock.get("company") or stock.get("ticker") or "Company"

    def safe_number(value):
        return value if isinstance(value, (int, float)) else None

    def add_point(side, points=1):
        scores[side] += points

    pe1 = safe_number(stock1.get("pe_ratio"))
    pe2 = safe_number(stock2.get("pe_ratio"))
    market_cap1 = safe_number(stock1.get("market_cap"))
    market_cap2 = safe_number(stock2.get("market_cap"))

    name1 = company_name(stock1)
    name2 = company_name(stock2)

    scores = {
        "company1": 0,
        "company2": 0
    }

    reasons = []

    if pe1 is not None and pe2 is not None:

        if pe1 < pe2:
            add_point("company1", 2)
            reasons.append(f"{name1} has the lower PE Ratio.")

        elif pe2 < pe1:
            add_point("company2", 2)
            reasons.append(f"{name2} has the lower PE Ratio.")

        else:
            reasons.append("Both companies have the same PE Ratio.")

    elif pe1 is not None:
        add_point("company1")
        reasons.append(f"{name1} has PE Ratio data available.")

    elif pe2 is not None:
        add_point("company2")
        reasons.append(f"{name2} has PE Ratio data available.")

    else:
        reasons.append("PE Ratio data is unavailable for both companies.")

    if market_cap1 is not None and market_cap2 is not None:

        if market_cap1 > market_cap2:
            add_point("company1")
            reasons.append(f"{name1} has the larger Market Cap.")

        elif market_cap2 > market_cap1:
            add_point("company2")
            reasons.append(f"{name2} has the larger Market Cap.")

        else:
            reasons.append("Both companies have the same Market Cap.")

    elif market_cap1 is not None:
        add_point("company1")
        reasons.append(f"{name1} has Market Cap data available.")

    elif market_cap2 is not None:
        add_point("company2")
        reasons.append(f"{name2} has Market Cap data available.")

    else:
        reasons.append("Market Cap data is unavailable for both companies.")

    recommendation_points = {
        "BUY": 2,
        "HOLD": 1,
        "SELL": 0
    }

    add_point(
        "company1",
        recommendation_points.get(rec1, 0)
    )

    add_point(
        "company2",
        recommendation_points.get(rec2, 0)
    )

    if recommendation_points.get(rec1, 0) > recommendation_points.get(rec2, 0):
        reasons.append(f"{name1} has the stronger recommendation.")

    elif recommendation_points.get(rec2, 0) > recommendation_points.get(rec1, 0):
        reasons.append(f"{name2} has the stronger recommendation.")

    else:
        reasons.append("Both companies have the same recommendation.")

    if scores["company1"] > scores["company2"]:

        winner = name1
        winner_side = "company1"

    elif scores["company2"] > scores["company1"]:

        winner = name2
        winner_side = "company2"

    elif market_cap1 and market_cap2 and market_cap1 > market_cap2:

        winner = name1
        winner_side = "company1"

    else:

        winner = name2
        winner_side = "company2"

    return {

        "company1": stock1,

        "company2": stock2,

        "recommendation1": rec1,

        "recommendation2": rec2,

        "risk1": risk1,

        "risk2": risk2,

        "reasons": reasons,

        "winner": winner,

        "winner_side": winner_side,

        "score1": scores["company1"],

        "score2": scores["company2"]

    }

