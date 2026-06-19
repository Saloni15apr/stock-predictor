from django import forms

COMPANIES = [
    ("AAPL", "Apple"),
    ("MSFT", "Microsoft"),
    ("GOOG", "Google"),
    ("AMZN", "Amazon"),
    ("TSLA", "Tesla"),
    ("META", "Meta"),
    ("NVDA", "NVIDIA"),
    ("RELIANCE.NS", "Reliance"),
    ("TCS.NS", "TCS"),
    ("INFY.NS", "Infosys"),
]

class StockForm(forms.Form):

    stock1 = forms.ChoiceField(
        choices=COMPANIES,
        label="Select Company"
    )

    stock2 = forms.ChoiceField(
        choices=COMPANIES,
        label="Compare With"
    )