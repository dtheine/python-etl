#!/usr/local/bin/python
import re
import string

#raw = "   John   Smith   "
raw = "   jOHN   sMITH   "

def clean_name(raw):
    #return re.sub(r"\s+", " ", raw.strip()).title()
    return string.capwords(re.sub(r"\s+", " ", raw.strip()))

if __name__ == "__main__":
    print(clean_name(raw))
