import requests , smtplib , os
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

MY_EMAIL= os.getenv("MY_EMAIL")
MY_PASSWORD = os.getenv("MY_PASSWORD")

URL="https://www.amazon.in/realme-Wireless-Earbuds-Dynamic-Playback/dp/B0FBRBVY8Z/ref=sr_1_7?dib=eyJ2IjoiMSJ9.0-0yrGIyeDmUE1Bv70BIs8V4mRNwzfwN_ZI1A_VKob_uQKni4IlIQEtFz_MpLNcwTt59V5pKhqt8V3W-0wJRQW9biB8wJa3rJae6cT11RPLyw-lRLS00-3L59UgGDmpuDtf5jrcJdh5WVxAc84Tj9eWXn3Hrm2U_J7CEOAPDYfi2baWJ-QDFd1eCTFdHNAAxcQvMF1OPD0hFc_6qlxH_g1Pme0z_vh_lRjCTC8R67YY.PN59aYvnqs9494bRAWz8CP9GCEdIB0W-wX-G_0hMjWs&dib_tag=se&keywords=active%2Bnoise%2Bcancellation%2Bearbuds&qid=1767416786&refinements=p_n_g-1003195531111%3A27957752031%2Cp_72%3A1318476031&rnid=1318475031&sr=8-7&th=1" #(Put product link here)

header = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        "AppleWebKit/537.36 (KHTML, like Gecko)"
        "Chrome/143.0.0.0 Safari/537.36"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;"
        "q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8"
    ),
    "Accept-Language": "en-IN,en;q=0.9,hi-IN;q=0.8,hi;q=0.7",
    "Accept-Encoding": "gzip, deflate, br",
    "Upgrade-Insecure-Requests": "1",
    "Connection": "keep-alive"
}

TARGET_PRICE = 1200 #(Enter target price here)

webpage = requests.get(url=URL,headers=header)
soup = BeautifulSoup(webpage.content,"html.parser")

price = soup.find(class_="a-offscreen").get_text()
price_wo_curr = price.strip(price[0]).replace(",","")
product_price = float(price_wo_curr)
product_title = soup.find(id="productTitle").get_text()
product_title = " ".join(product_title.split())

print(product_title)
print(product_price)

if product_price<TARGET_PRICE:
    
    with smtplib.SMTP("smtp.gmail.com",587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL,password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg=f"Subject: Amazon-Price-Alert\n\n{product_title} is now available at {price}\n{URL}".encode("utf-8")
        )
    print("Mail sent to notify user.")