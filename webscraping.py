
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Chrome options
opts = Options()
# opts.add_argument("--headless=new")  # Uncomment for headless mode
opts.add_argument("--start-maximized")

# Set up WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)

# Navigate to CoinMarketCap
driver.get("https://coinmarketcap.com/")

# Wait until the table is loaded
WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "tbody tr"))
)

# Get top 10 cryptocurrency rows
rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")[:10]
print(f"🔍 Found {len(rows)} rows")

data = []

for i, row in enumerate(rows):
    try:
        # Get combined Name + Symbol text and split by newline
        name_symbol = row.find_element(By.CSS_SELECTOR, 'td:nth-child(3) a.cmc-link').text
        name, symbol = name_symbol.split('\n')
        name = name.strip()
        symbol = symbol.strip()
        
        # Get Price
        price = row.find_element(By.CSS_SELECTOR, 'td:nth-child(4)').text.strip()
        
        # Get 24h Change
        change_24h = row.find_element(By.CSS_SELECTOR, 'td:nth-child(5)').text.strip()

        print(f"{i+1}. {name} ({symbol}) - {price} | 24h Change: {change_24h}")
        data.append([name, symbol, price, change_24h])

    except Exception as e:
        print(f"❌ Error parsing row {i+1}: {e}")

# Convert to pandas DataFrame
df = pd.DataFrame(data, columns=["Name", "Symbol", "Price", "24h Change"])

# Save to CSV using pandas
df.to_csv("crypto_prices.csv", index=False, encoding="utf-8")

print("✅ Data saved to crypto_prices.csv using pandas")

# Close browser
driver.quit()
