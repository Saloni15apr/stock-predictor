from django.shortcuts import render
from .forms import StockForm
from .ml_model import predict_price

import yfinance as yf
import plotly.graph_objects as go


def home(request):

    form = StockForm()

    stock1_data = None
    stock2_data = None
    chart_html = None

    if request.method == "POST":

        form = StockForm(request.POST)

        if form.is_valid():

            stock1 = form.cleaned_data["stock1"]
            stock2 = form.cleaned_data["stock2"]

            try:

                ticker1 = yf.Ticker(stock1)
                ticker2 = yf.Ticker(stock2)

                hist1 = ticker1.history(period="7d")
                hist2 = ticker2.history(period="7d")

                info1 = ticker1.info
                info2 = ticker2.info

                pred1 = predict_price(hist1)
                pred2 = predict_price(hist2)

                fig = go.Figure()

                fig.add_trace(
                    go.Scatter(
                        x=hist1.index,
                        y=hist1["Close"],
                        name=stock1
                    )
                )

                fig.add_trace(
                    go.Scatter(
                        x=hist2.index,
                        y=hist2["Close"],
                        name=stock2
                    )
                )

                fig.update_layout(
                    template="plotly_dark",
                    title="7-Day Stock Comparison"
                )

                chart_html = fig.to_html(full_html=False)

                stock1_data = {
                    "name": stock1,
                    "price": info1.get("currentPrice"),
                    "market_cap": info1.get("marketCap"),
                    "pe": info1.get("trailingPE"),
                    "volume": info1.get("volume"),
                    "prediction": pred1
                }

                stock2_data = {
                    "name": stock2,
                    "price": info2.get("currentPrice"),
                    "market_cap": info2.get("marketCap"),
                    "pe": info2.get("trailingPE"),
                    "volume": info2.get("volume"),
                    "prediction": pred2
                }

            except Exception as e:
                print(e)

    return render(
        request,
        "predictor/home.html",
        {
            "form": form,
            "stock1_data": stock1_data,
            "stock2_data": stock2_data,
            "chart_html": chart_html
        }
    )