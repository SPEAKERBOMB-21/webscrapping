import streamlit as st
import requests
from bs4 import BeautifulSoup

st.set_page_config(page_title="Web Scraper Pro", page_icon="🕷️", layout="centered")

st.title("🕷️ Simple Web Scraper")
st.write("Type a website URL below to pull out its text and structural headlines!")

# User inputs the target link
url = st.text_input("Enter Website URL:", placeholder="https://example.com")

if url:
    # Basic URL formatting check
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "https://" + url

    with st.spinner("Fetching data from website..."):
        try:
            # Set headers so the website doesn't instantly block the script
            headers = {
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
            }
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                st.success("Successfully loaded page!")
                
                # Parse the HTML code
                soup = BeautifulSoup(response.text, "html.parser")
                
                # Create tabs to display different data pieces neatly
                tab1, tab2, tab3 = st.tabs(["📌 Titles & Headings", "📄 Paragraph Text", "🔗 Links Found"])
                
                with tab1:
                    st.subheader("Headlines on Page")
                    # Find all headings (H1, H2, H3)
                    headings = soup.find_all(['h1', 'h2', 'h3'])
                    if headings:
                        for h in headings:
                            st.write(f"- **{h.name.upper()}:** {h.get_text(strip=True)}")
                    else:
                        st.info("No main text headlines found.")

                with tab2:
                    st.subheader("Paragraph Content")
                    # Find all paragraphs
                    paragraphs = soup.find_all('p')
                    if paragraphs:
                        for p in paragraphs:
                            text = p.get_text(strip=True)
                            if text:  # Skip empty whitespace lines
                                st.write(text)
                    else:
                        st.info("No paragraph content found.")

                with tab3:
                    st.subheader("Extracted Hyperlinks")
                    # Find all links
                    links = soup.find_all('a', href=True)
                    if links:
                        for link in links[:30]:  # Limit to first 30 links so it stays neat
                            href = link['href']
                            link_text = link.get_text(strip=True) or "Link"
                            if href.startswith("http"):
                                st.write(f"[{link_text}]({href})")
                    else:
                        st.info("No links discovered on this page.")
                        
            else:
                st.error(f"Could not scrape. Website returned Status Code: {response.status_code}")
                
        except Exception as e:
            st.error(f"Failed to connect to the URL. Double check the address format! Error: {e}")