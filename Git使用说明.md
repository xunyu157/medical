# Git 使用说明（MedRAX 项目专用）

## 一、日常上传流程（记住这 4 条就够了）

在命令行（Anaconda Prompt 或 PowerShell 都行）进入项目文件夹后执行：

```cmd
cd /d C:\Users\zxtxt\Desktop\medical
git status
git add -A
git commit -m "这次改了什么，写在这里"
git push origin main
```

每一步的作用：

| 命令 | 作用 | 打个比方 |
|---|---|---|
| `git status` | 查看有哪些改动、有没有不该传的文件 | 看看屋里哪些东西动了 |
| `git add -A` | 把所有改动放入"待提交区" | 把要寄的东西装进包裹 |
| `git commit -m "说明"` | 拍一张快照，附上说明 | 给包裹贴标签封好 |
| `git push origin main` | 把本地提交上传到 GitHub | 把包裹寄出去 |

示例输出：

```text
[main 75b089b] Update main.py for local deployment
 2 files changed, 10 insertions(+), 3 deletions(-)
```

```text
To https://github.com/xunyu157/medical.git
   c352f1a..75b089b  main -> main
```

看到 `main -> main` 就是上传成功。

## 二、新手必看：上传前检查

每次 `git add -A` 之后，先执行 `git status` 看一眼暂存区：

- 只应有你改过的代码文件；
- **绝不能出现** `.env`（里面有 API Key）和 `.whl`/`.tar.gz` 等大文件——它们已被 `.gitignore` 自动排除；
- 如果看到意外文件，用 `git restore --staged <文件名>` 把它移出暂存区。

## 三、查看历史版本

```cmd
git log --oneline
```

列出所有提交（每个提交就是一个版本，前面的编号就是版本号）：

```text
75b089b Update main.py for local deployment
c352f1a Initial commit: MedRAX medical reasoning agent
```

```cmd
git show 75b089b               查看某次提交改了什么
git show 75b089b:MedRAX/main.py 查看某个版本里某个文件的完整内容
git diff c352f1a 75b089b        对比两个版本的差异
```

## 四、还原到某个版本

### 只还原单个文件（最常用、最安全）

```cmd
git restore --source=c352f1a -- MedRAX/main.py
```

把 `main.py` 变回 `c352f1a` 版本的样子，其他文件不动。改完记得重新 add + commit。

### 撤销某次已上传的提交（推荐）

```cmd
git revert 75b089b
```

生成一个新提交，把 `75b089b` 的改动"反着撤销"，历史记录完整，最安全。

### 整体回退本地项目（慎用！）

```cmd
git reset --hard c352f1a
```

⚠️ 会**永久丢弃** `c352f1a` 之后的所有提交和未提交改动。只打算"看一眼"旧版时，请用 `git show`，不要用这个。

## 五、安全提醒

- `.env` 里有你的 API Key，**永远不要提交**（`.gitignore` 已自动排除）；
- 不要上传大文件（模型权重、安装包），GitHub 单文件上限 100MB；
- 只要 commit 过的版本，永远都能找回；没提交的改动一旦被 `reset --hard` 就没了。

## 六、常见问题

### push 时弹出 GitHub 登录窗口

正常现象，在浏览器里完成登录授权即可，之后会自动记住。

### push 报连接失败

本项目 git 已配置代理（127.0.0.1:7897）。确认 Clash 开着再试；如果换了代理端口，用以下命令更新：

```cmd
git config http.proxy http://127.0.0.1:新端口
git config https.proxy http://127.0.0.1:新端口
```

### 提交了不该提交的文件怎么办

还没 push：`git restore --staged <文件名>` 移出暂存区即可。
已经 push：用 `git revert <版本号>` 撤销。
