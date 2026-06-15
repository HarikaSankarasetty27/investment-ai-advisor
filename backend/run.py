from tools.stock_tool import get_stock_data
from tools.news_tool import get_company_news

company = input("Enter company name: ")

print("\nFetching stock data...\n")

# Fetch stock data dynamically
stock_data = get_stock_data(company)

if not stock_data:
    print("Company not found.")
    exit()

# Fetch news
news_data = get_company_news(company)

print("STOCK DATA:")
print(stock_data)

print("\nLATEST NEWS:")

for news in news_data:
    print("-", news["title"])

print("\nAI INVESTMENT DECISION\n")

try:

    pe_ratio = stock_data.get("pe_ratio")

    if pe_ratio is None:
        print("Insufficient financial data.")

    elif pe_ratio < 30:
        print(f"{company} looks like a GOOD investment.")

    else:
        print(f"{company} may be OVERVALUED. Invest carefully.")

except Exception as e:
    print("Error during analysis:", e)