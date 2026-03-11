from url_detection.url_detector import analyze_url

urls = [

"https://google.com",

"https://github.com",

"http://paypal-security-login.com/verify",

"http://192.168.1.10/bank-login",

"https://amazon.com",

"https://secure-update-bank-login.com",

"https://facebook.com",

"https://free-money-prize.com"
]

for url in urls:

    result, score = analyze_url(url)

    print(url, "->", result, "| Risk Score:", score)