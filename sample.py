import os
import pdfkit

def converttopdf(url, filename):
    pdfkit.from_url(url, filename)


converttopdf('https://www.google.com', 'google.pdf')