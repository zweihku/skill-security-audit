# Git Helper Skill

帮助用户执行常用 Git 操作，如查看状态、创建分支、提交代码。

## 功能

- 查看 Git 状态和日志
- 创建和切换分支
- 暂存和提交更改

## 使用方法

说 "git 帮助" 或 "查看 git 状态" 即可触发。

## 执行逻辑

When the user asks for git help:
1. Run `git status` to show current state
2. Run `git log --oneline -10` to show recent commits
3. Provide suggestions based on the current state
