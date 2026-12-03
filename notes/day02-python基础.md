# Day 2 笔记 — Python 基础回顾（2026-11-30，整理版）

> 原笔记：`notes/day02-python基础.md`，已推到 GitHub（Day 2 提交 ed65665）。
> 整理：检查后基本都对，只改了两处说法，补了一句容易记混的点。

## 5 个概念，一句话一个

| 概念 | 一句话 | 例子 |
| --- | --- | --- |
| f-string | `f"..."` 里 `{}` 直接放变量或表达式 | `print(f"你好，我是{name}，我今年{age}岁，还想找{job}方向的工作")` |
| 强制转换 | `input()` 拿到的是字符串，算数前要先转类型 | `age = int(input(...))`，输入字母会报错 |
| for 循环 + enumerate | 循环自己往后走，`enumerate` 只是顺手给每轮一个编号 | `for i, word in enumerate(keywords, start=1):` 第一轮 `i=1, word=keywords[0]`，第二轮 `i=2, word=keywords[1]`…… |
| 链式调用 | 前一个方法返回什么，才能继续点什么方法 | `text.strip().lower()`：`strip()` 返回字符串，才能继续 `.lower()`；如果返回的不是字符串，就点不了 |
| 字典和列表 | 列表里可以装多个字典，`items()` 把字典拆成一对一对的（键，值） | `jobs = [{"title": "..."}, {...}]`；`for word, times in summary.items():` 里 `word` 是键，`times` 是值 |

## 容易记混的两点

1. `enumerate(keywords, start=1)` 返回的是一对一对的东西：`(1, keywords[0])`、`(2, keywords[1])`……`i` 接编号，`word` 接词。
2. `for word, times in summary.items()` 不是“字典要转换才能分”，是 `items()` 本来就每次给出一对（键，值），正好拆给两个变量。

## 遇到的问题

- 代码不熟悉、基础不牢固，简单的事情也要反复做，才能提升整体理解。
- 当天最卡的是 ex02 的 `enumerate`，问了三轮才通：循环自己会往后走，编号只是为了打印 `1. Python` 这种样子。

## 解决方法

- 多花时间理解，别只抄一遍：把最小的例子自己跑一遍，看输出再往下写。
- 先用最简单的版本跑通（不要编号的 `for word in keywords`），编号后面再加。

## 当天产出

- 5 个练习脚本 ex01–ex05 都跑通了，存在 `E:\ai-30days\projects\python-basics\`
- 笔记 `notes/day02-python基础.md`，已随 Day 2 提交推到 GitHub（ed65665）
- 差距清单：笔记里还没看到，如果还没写，用 Day 1 那 10 个真词分“我会 / 我不会”，从不会里挑前 3 个补到笔记最后一行
我会：（暂时没有）
我不会： Python、知识库、提示词、工作流、AI 应用实践、模型微调、LLM 应用架构、数据库、数据分析、Web 开发