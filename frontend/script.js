
function showAnalyze() {

    document.querySelector(".mode-buttons").style.display = "none";

    document.getElementById("searchSection").innerHTML = `

        <div class="search-box">

            <input
                type="text"
                id="companyInput"
                placeholder="Enter company name"
            >

            <button onclick="analyzeCompany()">

                Analyze

            </button>

        </div>

        <br>

        <button onclick="goHome()">

            ← Back

        </button>

    `;
}

function showCompare() {

    document.querySelector(".mode-buttons").style.display = "none";

    document.getElementById("searchSection").innerHTML = `

        <div class="compare-container">

            <input
                type="text"
                id="company1"
                placeholder="Enter Company 1"
            >

            <input
                type="text"
                id="company2"
                placeholder="Enter Company 2"
            >

            <button onclick="compareCompanies()">

                Compare

            </button>

        </div>

        <br>

        <button onclick="goHome()">

            ← Back

        </button>

    `;
}


function goHome() {

    const modeButtons =
        document.querySelector(".mode-buttons");

    if (modeButtons) {
        modeButtons.style.display = "flex";
    }

    document.getElementById("searchSection").innerHTML = `

        <h3 style="text-align:center;color:#94a3b8;">
            Select an option above to continue
        </h3>

    `;

    document.getElementById("result").innerHTML = "";
}

let isLoading = false;


// Google Charts
google.charts.load('current', {
    packages: ['corechart']
});



async function analyzeCompany() {

    if (isLoading) return;

    isLoading = true;

    const company =
        document.getElementById("companyInput").value;

    const resultDiv =
        document.getElementById("result");

    resultDiv.innerHTML =
        "<h2>Analyzing Company...</h2>";

    try {

        const response = await fetch(
            `http://127.0.0.1:8000/analyze/${company}`
        );

        const data = await response.json();

        if (data.error) {

            resultDiv.innerHTML = `
                <div class="card">
                    <h2>${data.error}</h2>
                </div>
            `;

            isLoading = false;
            return;
        }

        resultDiv.innerHTML = `

        <div class="analysis-dashboard">

            <div class="company-top">

                <img
                    class="company-logo-large"
                    src="https://assets.parqet.com/logos/symbol/${data.stock_data.ticker}"
                    onerror="this.src='https://upload.wikimedia.org/wikipedia/commons/a/ac/No_image_available.svg'"
                >

                <h1>${data.stock_data.company}</h1>

                <p>Ticker: ${data.stock_data.ticker}</p>

            </div>

            <div class="metrics-grid">

                <div class="metric-box">
                    <span>💲 Current Price</span>
                    <strong>$${data.stock_data.current_price} USD</strong>
                </div>

                <div class="metric-box">
                    <span>📊 Avg Volume</span>
                    <strong>${data.stock_data.average_volume ?? "N/A"}</strong>
                </div>

                <div class="metric-box">
                    <span>📈 PE Ratio</span>
                    <strong>${data.stock_data.pe_ratio}</strong>
                </div>

                <div class="metric-box">
                    <span>💰 Dividend Yield</span>
                    <strong>${data.stock_data.dividend_yield ?? "N/A"}</strong>
                </div>

                <div class="metric-box">
                    <span>🚀 52W High</span>
                    <strong>${data.stock_data.fifty_two_week_high ?? "N/A"}</strong>
                </div>

                <div class="metric-box">
                    <span>🏢 Sector</span>
                    <strong>${data.stock_data.sector}</strong>
                </div>

                <div class="metric-box">
                    <span>📉 52W Low</span>
                    <strong>${data.stock_data.fifty_two_week_low ?? "N/A"}</strong>
                </div>

                <div class="metric-box">
                    <span>📊 Market Cap</span>
                    <strong>${data.stock_data.market_cap ?? "N/A"}</strong>
                </div>

            </div>

            <div class="chart-card">

                <h3>Price Trend (Last 30 Days)</h3>

                <div id="chart_div"></div>

            </div>
          
<div class="recommendation-card">

    <h2>Investment Recommendation</h2>

    <div class="recommendation ${data.recommendation.toLowerCase()}">
        ${data.recommendation}
    </div>

    <p>${data.decision}</p>

    <h3>Risk Level</h3>

    <div class="risk ${data.risk.toLowerCase()}">
        ${data.risk}
    </div>

    <h3>Market Sentiment</h3>

    <div class="sentiment ${data.sentiment.toLowerCase()}">
        ${data.sentiment}
    </div>

</div>

<div class="news-card">

    <h2>Latest News</h2>

    ${data.news.map(news => `

        <div class="news-item">

            • ${news.title}

        </div>

    `).join("")}

</div>




            </div>

        </div>

        `;

        drawChart(data);

        isLoading = false;

    } catch (error) {

        console.log(error);

        resultDiv.innerHTML = `
            <div class="card">
                <h2>Error Fetching Data</h2>
            </div>
        `;

        isLoading = false;
    }
}

function drawChart(data) {

    const chartData = new google.visualization.DataTable();

    chartData.addColumn('string', 'Date');

    chartData.addColumn('number', 'Price');

    for (let i = 0; i < data.stock_data.chart_dates.length; i++) {

        chartData.addRow([

            data.stock_data.chart_dates[i],

            data.stock_data.chart_prices[i]
        ]);
    }

    const options = {

        backgroundColor: '#f8fafc',

        colors: ['#22c55e'],

        curveType: 'function',

        areaOpacity: 0.15,

        legend: {

            position: 'none'
        },

        chartArea: {

            width: '85%',

            height: '70%'
        },

        hAxis: {

            textStyle: {

                color: '#1e293b'
            }
        },

        vAxis: {

            textStyle: {

                color: '#1e293b'
            }
        }
    };

    const chart = new google.visualization.AreaChart(
        document.getElementById('chart_div')
    );

    chart.draw(chartData, options);
}


async function compareCompanies() {

    const company1 =
        document.getElementById("company1").value;

    const company2 =
        document.getElementById("company2").value;

    const resultDiv =
        document.getElementById("result");

    resultDiv.innerHTML =
        "<h2>Loading Comparison...</h2>";

    try {

        const response = await fetch(
            `http://127.0.0.1:8000/compare/${company1}/${company2}`
        );

        const data = await response.json();

        if (data.error) {

            resultDiv.innerHTML = `
                <div class="card">
                    <h2>${data.error}</h2>
                </div>
            `;

            return;
        }

        const reasonsHtml = (data.reasons || []).map(reason => `

            <div class="reason-item">${reason}</div>

        `).join("");

        resultDiv.innerHTML = `

        <div class="analysis-dashboard">

            <div class="company-top">

                <h1>🏆 Company Comparison</h1>

                <p>AI Powered Investment Comparison</p>

            </div>

            <div class="compare-card">

                <!-- Company 1 -->

                <div class="compare-company ${data.winner_side === "company1" ? "winner-company" : ""}">

                    <img
                        class="company-logo-large"
                        src="https://assets.parqet.com/logos/symbol/${data.company1.ticker}"
                        onerror="this.src='https://upload.wikimedia.org/wikipedia/commons/a/ac/No_image_available.svg'"
                    >

                    <h2>${data.company1.company}</h2>

${data.winner_side === "company1" ? `
    <div class="winner-tag">
        🏆 Best Choice
    </div>
` : ""}

                    <div class="metric-box">
                        <span>💲 Price</span>
                        <strong>$${data.company1.current_price}</strong>
                    </div>

                    <div class="metric-box">
                        <span>📈 PE Ratio</span>
                        <strong>${data.company1.pe_ratio}</strong>
                    </div>

                    <div class="metric-box">
                        <span>🚀 52W High</span>
                        <strong>${data.company1.fifty_two_week_high ?? "N/A"}</strong>
                    </div> 

                    <div class="metric-box">
                        <span>📉 52W Low</span>
                        <strong>${data.company1.fifty_two_week_low ?? "N/A"}</strong>
                    </div>

                    <div class="metric-box">
                        <span>🏢 Sector</span>
                        <strong>${data.company1.sector}</strong>
                    </div>

                    <div class="recommendation ${data.recommendation1.toLowerCase()}">
                        ${data.recommendation1}
                    </div>

                    <div class="risk ${data.risk1.toLowerCase()}">
                        Risk: ${data.risk1}
                    </div>

                </div>

                <!-- Company 2 -->

                <div class="compare-company ${data.winner_side === "company2" ? "winner-company" : ""}">

                    <img
                        class="company-logo-large"
                        src="https://assets.parqet.com/logos/symbol/${data.company2.ticker}"
                        onerror="this.src='https://upload.wikimedia.org/wikipedia/commons/a/ac/No_image_available.svg'"
                    >

                    <h2>${data.company2.company}</h2>

${data.winner_side === "company2" ? `
    <div class="winner-tag">
        🏆 Best Choice
    </div>
` : ""}

                    <div class="metric-box">
                        <span>💲 Price</span>
                        <strong>$${data.company2.current_price}</strong>
                  </div>

                    <div class="metric-box">
                        <span>📈 PE Ratio</span>
                        <strong>${data.company2.pe_ratio}</strong>
                    </div>

                    <div class="metric-box">
                        <span>🚀 52W High</span>
                        <strong>${data.company2.fifty_two_week_high ?? "N/A"}</strong>
                   </div>

                    <div class="metric-box">
                        <span>📉 52W Low</span>
                        <strong>${data.company2.fifty_two_week_low ?? "N/A"}</strong>
                     </div>

                    <div class="metric-box">
                        <span>🏢 Sector</span>
                        <strong>${data.company2.sector}</strong>
                    </div>

                    <div class="recommendation ${data.recommendation2.toLowerCase()}">
                        ${data.recommendation2}
                    </div>

                    <div class="risk ${data.risk2.toLowerCase()}">
                        Risk: ${data.risk2}
                    </div>

                </div>

            </div>
<div class="chart-card">

    <h2>📈 Stock Performance Comparison</h2>

    <div
        id="compare_chart"
        style="
            width:100%;
            height:500px;
        "
    ></div>

</div>



            <div class="winner-card">

                <div class="winner-badge">

                    🏆 TOP PICK

                </div>

                <h1>${data.winner}</h1>

<p class="winner-subtitle">

    Recommended investment based on valuation,
    market capitalization and risk analysis

</p>

<div class="reason-box">

    ${data.reasons.map(reason => `

        <div class="reason-item">

            ✅ ${reason}

        </div>

    `).join("")}

</div>




            </div>

        </div>

        `;
        console.log(
    document.getElementById("compare_chart")
);

    setTimeout(() => {

    drawCompareChart(data);

}, 200);

    } catch (error) {

        console.log(error);

        resultDiv.innerHTML = `
            <div class="card">
                <h2>Comparison Failed</h2>
            </div>
        `;
    }
}

function drawCompareChart(data) {

    const container =
        document.getElementById("compare_chart");

    if (!container) {

        console.log(
            "compare_chart not found"
        );

        return;
    }

    if (
        !data.company1.chart_prices ||
        !data.company2.chart_prices
    ) {

        console.log(
            "Chart data missing from API"
        );

        return;
    }

    const chartData =
        new google.visualization.DataTable();

    chartData.addColumn(
        "string",
        "Date"
    );

    chartData.addColumn(
        "number",
        data.company1.company
    );

    chartData.addColumn(
        "number",
        data.company2.company
    );

    const length = Math.min(
        data.company1.chart_dates.length,
        data.company2.chart_dates.length
    );

    for (let i = 0; i < length; i++) {

        chartData.addRow([

            data.company1.chart_dates[i],

            Number(
                data.company1.chart_prices[i]
            ),

            Number(
                data.company2.chart_prices[i]
            )

        ]);
    }

    const options = {

        backgroundColor: "#ffffff",

        curveType: "function",

        legend: {

            position: "top"

        },

        chartArea: {

            width: "85%",

            height: "75%"

        }

    };

    const chart =
        new google.visualization.LineChart(
            container
        );

    chart.draw(
        chartData,
        options
    );
}

