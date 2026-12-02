def clean_text(text):
    return text.strip().lower()

def has_keyword(text,keyword):
    return keyword.lower() in text.lower()

raw = "Python 基础 ，了解 API 调用" 
print(clean_text(raw))
print(has_keyword(raw,"Python"))
print(has_keyword(raw,"Java"))
