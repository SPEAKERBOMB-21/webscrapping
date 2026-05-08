import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Web Scraper Pro", page_icon="🌐")

def scrape_bbc_news():
    url = "https://www.bbc.com/news"
    response = requests.get(url)
    
    if response.status_code != 200:
        return None
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # BBC uses specific data-testid or class names for headlines
    # These can change, but usually 'h2' or specific 'promo' classes work
    headlines = soup.find_all(['h2', 'h3'])
    
    data = []
    for h in headlines:
        text = h.get_text().strip()
        if text and len(text) > 10:  # Filter out short fragments
            data.append({"Headline": text})
            
    return pd.DataFrame(data).drop_duplicates()

# --- STREAMLIT UI ---
st.title("🌐 Live News Web Scraper")
st.markdown("This app scrapes the latest headlines from **BBC News** using BeautifulSoup.")

# Sidebar for controls
st.sidebar.header("Settings")
if st.sidebar.button("Run Scraper"):
    with st.spinner("Fetching latest news..."):
        df = scrape_bbc_news()
        
        if df is not None and not df.empty:
            st.session_state['scraped_data'] = df
            st.success(f"Successfully scraped {len(df)} headlines!")
        else:
            st.error("Failed to retrieve data. The site structure might have changed.")

# Display Data
if 'scraped_data' in st.session_state:
    df = st.session_state['scraped_data']
    
    # Search functionality
    search_query = st.text_input("🔍 Search headlines:", "")
    if search_query:
        filtered_df = df[df['Headline'].str.contains(search_query, case=False)]
    else:
        filtered_df = df

    st.dataframe(filtered_df, use_container_width=True)

    # Download Button
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Data as CSV",
        data=csv,
        file_name='scraped_news.csv',
        mime='text/csv',
    )
else:
    st.info("Click 'Run Scraper' in the sidebar to start.")