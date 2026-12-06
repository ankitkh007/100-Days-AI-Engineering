import pymupdf
import tiktoken

encoding = tiktoken.get_encoding("o200k_base")

document = pymupdf.open("sample.pdf")

full_text = " "

for page in document:

    full_text += page.get_text() + "\n"

tokens = encoding.encode(full_text)

print("Pages:", len(document))
print("Characters:", len(full_text))
print("Total tokens:", len(tokens))

document.close()