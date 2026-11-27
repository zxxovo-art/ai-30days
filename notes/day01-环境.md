# Day 1 笔记 — 环境就绪（2026-11-27）

## 1. 装了什么

| 工具 | 版本 | 用途 |
|---|---|---|
| Python | 3.12.5 | 跑代码的语言 |
| pip | 24.2（Python 3.12.5 自带） | 给 Python 装库的工具 |
| Git | 2.50.1 | 管版本、管仓库 |
| VS Code | 1.120.0 | 写代码的编辑器 |

> 原来是 Python 3.8.3，太旧了，后续 RAG 的库用不了，才升到 3.12.5。旧版本不用卸载。

## 2. 今天做出了什么

- `projects/hello/hello.py` 跑通了
- 建好 GitHub 仓库：https://github.com/zxxovo-art/ai-30days
- README 和这份环境笔记已提交推送（提交 5aecf7d）
- 账号都注册了：DeepSeek（已选，API Key 已建好，先不充值）、Coze、Dify

## 3. 遇到什么问题

1. Python 版本太低，不升级后续不够用。
2. 建仓库的步骤不清楚。

## 4. 怎么解决的

1. 重新下载高版本 Python 安装，不用卸载旧的。
2. 建仓按下面 6 步走，一步一步来：

| 顺序 | 命令 | 作用 |
|---|---|---|
| 1 | `git init` | 在项目根目录建一个隐藏文件夹 `.git`，用来记录文件变化 |
| 2 | `git add .` | 把当前目录下所有改动放进暂存区，准备提交 |
| 3 | `git commit -m "Day 1: 环境就绪，第一个Python程序"` | 存一个快照，`-m` 后面是这次快照的说明 |
| 4 | `git branch -M main` | 把分支强制改名叫 `main`，`main` 是主分支 |
| 5 | `git remote add origin https://github.com/zxxovo-art/ai-30days.git` | 存一个远程链接，名字叫 `origin`，指向 GitHub 上的仓库 |
| 6 | `git push -u origin main` | 真正上传到 GitHub，`-u` 是记下对应关系 |

> 第 4、5 步第一次做一次就行。第 6 步的 `-u` 也是第一次加一次，以后只用写 `git push`，默认就推到 `main`。

## 5. 一句话记住

- `add` 是挑出来放进暂存区，`commit` 才是存快照。
- `add` 之后再改文件，要再 `add` 一次，`commit` 才会带上新改的内容。
- 快照就是存档点，改坏了能回到上一个能跑的版本。

## 6. 今天花的时间

约 3 小时，其中建仓库、弄懂 Git 花了约 1 小时。
