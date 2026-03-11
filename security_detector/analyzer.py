from message_detection.message_detector import detect_message
from url_detection.url_detector import analyze_url
from utils.url_extractor import extract_urls


def analyze_message(message):

    result = {}

    msg_result = detect_message(message)

    urls = extract_urls(message)

    url_results = []

    for url in urls:

        status = analyze_url(url)

        url_results.append({
            "url": url,
            "status": status
        })

    result["message_result"] = msg_result
    result["urls"] = url_results

    if msg_result == "Scam":
        result["risk"] = "High"

    elif any(u["status"] == "Phishing" for u in url_results):
        result["risk"] = "High"

    else:
        result["risk"] = "Low"

    return result