def count_keywords(text, keywords):
    result = {}
    for word in keywords:
        result[word] = text.lower().count(word.lower())
    return result

desc = "要求 Python 基础，了解 API 调用，了解 RAG 概念，熟悉 Python 和 API"
keywords = ["Python", "API", "RAG", "Excel"]
summary = count_keywords(desc, keywords)
for word, times in summary.items():
    print(f"{word}: 出现 {times} 次")
print (f"关键词统计结果: {summary}")