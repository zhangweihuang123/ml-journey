# Git 提交流程速查（Windows PowerShell）

> 这份是 [`02-周计划总表.md`](02-周计划总表.md) 里"每天 2 分钟 commit"的完整操作说明。
> 环境：Windows PowerShell 5.1（**不支持 `&&`，命令逐行敲**）、git 2.45、身份已配好。

## 0. 先理解数据流向

```
     git add -A              git commit -m "..."            git push
工作区 ──────────► 暂存区 ──────────────────► 本地仓库 ───────────────► 远程仓库(GitHub)
（你改的文件）    （待提交清单）            （快照历史 .git）        （备份+展示）

撤销方向：
工作区 ◄── git restore <文件> ── 暂存区 ◄── git reset ── 本地仓库 ◄── git pull ── 远程
```

**三句话记住**：`add` 是"挑文件"，`commit` 是"拍快照"，`push` 是"上传备份"。前两个在本地，断网也能做。

---

## 1. 一次性准备（只做一次，约 10 分钟）

| # | 步骤 | 命令 | 成功标志 |
|---|---|---|---|
| 1 | 确认已装 git | `git --version` | 打印 `git version 2.45.1...` |
| 2 | 配置身份 | `git config --global user.name "名字"`<br>`git config --global user.email "邮箱"` | `git config --global user.name` 能回显 |
| 3 | 建仓库目录（英文路径） | `mkdir D:\ml\ml-journey`<br>`cd D:\ml\ml-journey` | 进入空目录 |
| 4 | 初始化版本库 | `git init` | 出现隐藏目录 `.git` |
| 5 | 写忽略规则 | 见下方 `.gitignore` | 文件存在 |
| 6 | 第一次提交 | `git add -A`<br>`git commit -m "init: 仓库初始化"` | `git log --oneline` 出现 1 行 |
| 7 | 建 GitHub 空仓库 | 网页操作，**不要勾选** README/LICENSE | 得到 https 地址 |
| 8 | 关联并首推 | `git remote add origin <地址>`<br>`git branch -M main`<br>`git push -u origin main` | 网页刷新能看到 `.gitignore` |

`.gitignore`（必写，否则 `.venv` 和数据集会被传上去）：

```gitignore
.venv/
data/
__pycache__/
.ipynb_checkpoints/
*.pt
*.pth
*.csv
```

---

## 2. 每天：核心循环（2 分钟）

| 顺序 | 时机 | 命令 | 说明 |
|---|---|---|---|
| 1 | 开始干活前 | `git status` | 确认"working tree clean"，昨天没留烂摊子 |
| 2 | —— 干活 —— | | |
| 3 | 收工前 | `git status` | 看今天改了哪些文件，心里有数 |
| 4 | | `git add -A` | 全部加入暂存 |
| 5 | | `git commit -m "W0X-Dx: 一句话"` | 拍快照，写清做了什么 |
| 6 | 每 2–3 天 | `git push` | 上传备份（不必每天） |
| 7 | 睡前 | 打勾周报/日记 | —— |

**提交信息格式**：`W07-D3: 手写逻辑回归，测试 acc 0.87`
`W07` 第 7 周 · `D0`–`D6` 周日到周六 · 冒号后是"做了什么 + 结果数字"。

**一天提交几次？** 1–3 次。做完一个小阶段（装好环境 / 跑通基线 / 调完参）就提交一次，不要攒到周末一次性提交——否则 `git log` 失去意义。

---

## 3. 每周日：核对 + 同步（5 分钟）

| # | 动作 | 命令 | 判据 |
|---|---|---|---|
| 1 | 数本周提交 | `git log --oneline --since="7 days ago"` | ≥5 条算正常，0 条要问为什么 |
| 2 | 确认没漏传 | `git status` | 显示 clean |
| 3 | 上传 | `git push` | 无报错 |
| 4 | 周报也进仓库 | `git add -A`<br>`git commit -m "W07: 周报"` | —— |

## 4. 项目节点：打标签（P1–P4 收尾各一次）

| 动作 | 命令 |
|---|---|
| 打标签 | `git tag -a v0.1-p1 -m "P1 表格基线完成，AUC 0.86"` |
| 上传标签 | `git push --tags` |
| 看所有标签 | `git tag` |

标签的价值：半年后能一键回到"P1 交作业那一刻"的完整状态，比翻 commit 快。

---

## 5. 出错恢复表（按"错到哪一步"找）

| 你干了什么 | 想达到 | 命令 | 危险度 |
|---|---|---|---|
| 改了文件，还没 add | 丢弃这些改动 | `git restore <文件名>` | ⚠️ 改动直接消失 |
| 已 add，还没 commit | 撤出暂存区（改动保留） | `git restore --staged <文件名>` | 安全 |
| 已 commit，没 push | 撤销这次提交，改动留着 | `git reset --soft HEAD~1` | 安全 |
| 已 commit，想改提交信息 | 改写上一条 message | `git commit --amend -m "新信息"` | 安全（未 push 前） |
| commit 漏了文件 | 补进上一次提交 | `git add <文件>`<br>`git commit --amend --no-edit` | 安全（未 push 前） |
| 想看某次提交的样子 | 临时回到过去 | `git switch -c tmp <commit哈希>` | 安全 |
| push 被拒（远程更新了） | 先同步再推 | `git pull --rebase`<br>`git push` | 可能有冲突 |
| 误删文件（已提交过） | 找回 | `git restore <文件名>` | 安全 |
| 彻底改乱了 | 全丢回到上次提交 | `git reset --hard HEAD` | ☠️ 未提交改动全没 |
| 忘了 commit 哈希 | 查历史 | `git log --oneline --graph -20` | 安全 |

> 口诀：**改坏了先 `git status` 看状态，再 `git log` 找退路**。真的慌，先 `git stash`（把改动暂存起来），什么都不丢。

---

## 6. 分支（W18 起做 P4 部署时再学，现在不用）

| 目的 | 命令 |
|---|---|
| 开新分支做实验 | `git switch -c feat/gradio-demo` |
| 看有哪些分支 | `git branch` |
| 切回主线 | `git switch main` |
| 合并实验成果 | `git merge feat/gradio-demo` |
| 冲突了 | 打开文件改掉 `<<<<<<<` 标记 → `git add <文件>` → `git commit` |

规则：**main 永远是能跑的版本**，实验在分支上做。这条守住了，演示前就不会翻车。

---

## 7. 常见报错对照

| 报错 | 原因 | 解决 |
|---|---|---|
| `not a git repository` | 不在仓库目录 | `cd` 到有 `.git` 的目录 |
| `nothing to commit, working tree clean` | 没改动/没保存 | 先 `git status`，检查是否改了别的目录 |
| `The token '&&' is not a valid statement separator` | PS 5.1 不支持 `&&` | 拆成两行 |
| `src refspec main does not match any` | 还没有任何 commit | 先 `git add` + `git commit` |
| `Please tell me who you are` | 没配身份 | 第 1 节第 2 步 |
| `LF will be replaced by CRLF` | Windows 换行符转换 | 可忽略（warning 非 error） |
| `fatal: remote origin already exists` | 远程已配过 | `git remote set-url origin <新地址>` |
| `rejected (fetch first)` | 远程比你新 | `git pull --rebase` 再 `git push` |
| 中文文件名显示乱码 | 编码设置 | `git config --global core.quotepath false` |

---

## 8. 20 周下来应该长什么样

```powershell
git log --oneline --graph
# * 8f3a2c1 W20-D5: P4 上线，README 补部署说明
# * 2b7e9d0 W20-D2: Docker 构建通过，镜像 1.2GB
# * ...
# * c41d0aa W01-D4: 环境装好，加州房价跑通
```

一眼能看出：**投入了多少次、每周有没有断、每个项目从基线到主模型的演进**。这份历史写不进简历的"技能"栏，但能写进"项目经历"——面试官问"这个模型你怎么调出来的"，你翻 log 就能答。
