# 装了什么环境
python 3.12.5 跑代码的语言
pip 24.2 python下载库的工具
git 2.50.1.windows.1 管理版本，管理仓库
vs code 编辑器

# 遇到什么问题
1.python版本太低，不升级后续不够使用
2.建仓库步骤不清楚

# 解决问题
1.重新下载高版本，无须卸载
2.建仓步骤
本地先在根目录下创建一个git文件用于记录文件变化git init 
然后再用git add . 将.下的所有文件改动送进暂存区
git commit -m 'day1 :环境就绪。。。'git commit就是保存快照 -m 是注释
git branch -M main git branch是分支的意思，-M是强制改名
main是主分支，方便后续传到github的main
git remote add origin https://github.com/zxxovo-art/ai-30days.git git remote 远程链接的意思，然后add 一个链接记录，链接名为origin 对应的网址是，，，后续只需要输入链接名即可
git push -u origin main push就是真正上传了 -u是记录对应关系，下次直接git push就会默认push到main 
第一次 需要改分支名和添加链接github记录后续不需要