from bs4 import BeautifulSoup
import re

def clean_text(text):

    text = BeautifulSoup(text,"html.parser").get_text()

    text = re.sub(r'\s+',' ',text)

    return text.strip()

