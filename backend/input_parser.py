import re


def extract_budget(text):
    text = text.lower()

    crore = re.search(r'(\d+)\s*crore', text)
    if crore:
        return int(crore.group(1)) * 10000000

    lakh = re.search(r'(\d+)\s*lakh', text)
    if lakh:
        return int(lakh.group(1)) * 100000

    return None


def extract_timeline(text):
    text = text.lower()

    month = re.search(r'(\d+)\s*month', text)

    if month:
        return int(month.group(1))

    return None


def extract_area_type(text):

    text = text.lower()

    keywords = [
        "school",
        "hospital",
        "residential",
        "commercial",
        "road",
        "park"
    ]

    for word in keywords:
        if word in text:
            return word

    return None


def extract_area_name(text):

    text = text.lower()

    if "my area is" in text:

        return text.replace("my area is", "").strip()

    return None