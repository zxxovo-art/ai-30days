jobs= [
    {"title": "数据标注", "company": "A公司", "exp": "经验不限", "salary": "面议"},
{"title": "人工智能训练师", "company": "B公司", "exp": "1年以下", "salary": "7-12K"},
{"title": "AI应用工程师", "company": "C公司", "exp": "3年以上", "salary": "面议"},
]
for job in jobs:
    if job["exp"] in ["经验不限", "1年以下"]:
        print(f"{job['title']} - {job['company']} - {job['salary']}")