import streamlit as st
from Scrapper.fetcher import fetch_html
from Scrapper.parser import get_soup
from Scrapper.extractor import extract_text, extract_links, extract_images
from Scrapper.datasets import extract_tables

st.set_page_config(layout="wide")
st.title("🌐 Educational Web Scraper")

url = st.text_input("Enter Website URL")

if url:
    html = fetch_html(url)
    soup = get_soup(html)

    tab1, tab2, tab3, tab4 = st.tabs(["Text", "Links", "Images", "Datasets"])

    with tab1:
        st.write(extract_text(soup))

    with tab2:
        st.write(extract_links(soup, url))

    with tab3:
        for img in extract_images(soup, url):
            st.image(img, width=250)

    with tab4:
        tables = extract_tables(url)
        for df in tables:
            st.dataframe(df)
