# Count word frequencies from the page body
# Write a 64-bit polynomial rolling hash for each word
# Use those hashes to build a SimHash fingerprint for the whole document
# Do this for two URLs
# Count how many of the 64 bits are the same between the two fingerprints



import sys
import requests
from bs4 import BeautifulSoup
import re

def body_text(URL):
    try:
        hdrs = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
        req = requests.get(URL, headers=hdrs)
    except:
        print("could not open", URL)
        return ""
    
    if req.status_code != 200:
        print("Page not loaded properly")
        return ""

    B_soup = BeautifulSoup(req.text, "html.parser")
    if B_soup.body:
        return B_soup.body.get_text()
    else:
        return ""


def Total_words(text):
    wrds = re.findall(r"[a-zA-Z0-9]+", text.lower())
    f = {}
    for w in wrds:
        if w in f:
            f[w] += 1
        else:
            f[w] = 1
    return f


def hash_word(wrd):
    p = 53
    mod = 2**64
    h_val = 0
    power = 1
    for ch in wrd:
        h_val = (h_val + ord(ch) * power) % mod
        power = (power * p) % mod
    return h_val


def simhash(freq):
    vec = [0] * 64
    for w, c in freq.items():
        h = hash_word(w)
        for i in range(64):
            bitmask = 1 << i
            if h & bitmask:
                vec[i] += c
            else:
                vec[i] -= c
    res = 0

    for i in range(64):
        if vec[i] > 0:
            res |= (1 << i)
    return res


def common_bits(h1, h2):
    x = h1 ^ h2
    diff_bits = bin(x).count("1")
    return 64 - diff_bits


def main():
    if len(sys.argv) != 3:
        print("enter two URL's")
        return

    URL1 = sys.argv[1]
    URL2 = sys.argv[2]

    txt1 = body_text(URL1)
    freq1 = Total_words(txt1)
    shash1 = simhash(freq1)

    txt2 = body_text(URL2)
    freq2 = Total_words(txt2)
    shash2 = simhash(freq2)

    com_bits = common_bits(shash1, shash2)
    print("Common bits in Simhash:", com_bits)

main()





