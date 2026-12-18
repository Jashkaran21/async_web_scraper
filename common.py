import re

TITLE_RE = re.compile(r"<title>(.*?)</title>")


def get_urls(count=500):
    return [f"http://localhost:8080/page/{i}" for i in range(count)]


def parse(url, html):
    match = TITLE_RE.search(html)
    title = match.group(1) if match else ""
    return {"url": url, "title": title, "words": len(html.split())}


if __name__ == "__main__":
    print(get_urls(3))
    print(parse("x", "<title>Hi</title> a b c"))