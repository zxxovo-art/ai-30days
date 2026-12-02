# print(f"你好，我是{name},我今年{age}岁，还想找{job}方向的工作")
f是f - string 格式化字符串字面量 **往 {} 嵌入变量、表达式**。

# 强制转换
age = int(input(...))
要考虑变量类型是否需要强转

# for循环 遍历循环
for i , word in enumerate(keywords, start=1):
enumerate()会把keywords变成(1，keyword[0]),(2,keyword[1])....然后两个i，word对应1，keyword[0].....

# 链式调用方法
return text.strip().lower()
对象.方法.方法 如果一个函数**不返回字符串**，就不能继续点方法

# 字典{},列表[]
job[{"key":"value"},{...},....]
## 多个变量时，字典要用items转换成元组才能分成多份
for word, times in summary.items():

# 遇到的问题
代码不熟悉基础不牢固，但是简单的事情反复做也能提升全局理解。

# 解决方法
多花点时间理解