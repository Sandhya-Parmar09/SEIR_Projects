import sys
import requests
from bs4 import BeautifulSoup


def valid_argus(arg):

    if len(arg) != 2:
        print("URL:not found")
        sys.exit(1)
    return arg[1]


BROWSER_HDRS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    )
}

def dwnld_page(url: str) -> str:
    try:
        req= requests.get(url, headers=BROWSER_HDRS, timeout=10)
    except requests.RequestException as network_err:
        print(f"server is not reachable: {network_err}")
        sys.exit(1)

    if req.status_code != 200:
        print(f"Server returned HTTP {req.status_code} — aborting.")
        sys.exit(1)

    return req.text


def prse_html(raw_html: str) -> BeautifulSoup:
    return BeautifulSoup(raw_html, "html.parser")


def extrct_title(soup: BeautifulSoup) -> str:
    return soup.title.get_text(strip=True) if soup.title else "title is not found"


def extract_body_text(soup: BeautifulSoup) -> str:
    """Return all human-readable text inside <body>, whitespace-normalised."""
    if not soup.body:
        return "body content is not found"
    return soup.body.get_text(separator="\n", strip=True)


def extrct_links(soup: BeautifulSoup, base_url: str) -> list[str]:
    gthrd = []
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()

        if href.startswith("http://") or href.startswith("https://"):
            gthrd.append(href)
        elif href.startswith("/"):
            gthrd.append(base_url.rstrip("/") + href)

    return gthrd


DIVIDER = "─" * 60

def dis_res(ttl: str, body: str, lnks: list[str]) -> None:
    print(f"\n{DIVIDER}")
    print("PAGE TITLE")
    print(DIVIDER)
    print(ttl)

    print(f"\n{DIVIDER}")
    print("BODY TEXT")
    print(DIVIDER)
    print(body)

    print(f"\n{DIVIDER}")
    print(f"LINKS FOUND ({len(lnks)} total)")
    print(DIVIDER)
    if lnks:
        for u in lnks:
            print(u)
    else:
        print("external links is not discovered.")
    print()


def main():
    trgt_url  = valid_argus(sys.argv)
    raw_html    = dwnld_page(trgt_url)
    soupp       = prse_html(raw_html)

    ttl  = extrct_title(soupp)
    body   = extract_body_text(soupp)
    lnks  = extrct_links(soupp, base_url=trgt_url)

    dis_res(ttl, body, lnks)


main()