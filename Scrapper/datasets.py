import pandas as pd

def extract_tables(url):
    return pd.read_html(url)
