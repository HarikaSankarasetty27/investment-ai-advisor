from ddgs import DDGS


def get_company_news(company):

    try:
        with DDGS() as ddgs:

            results = ddgs.news(
                f"{company} stock news",
                max_results=5
            )

            news_list = []

            for news in results:
                news_list.append({
                    "title": news["title"],
                    "source": news["source"]
                })

            return news_list

    except Exception:

        return [
            {
                "title": "No news found for this company.",
                "source": "System"
            }
        ]