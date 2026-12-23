# git-bug · 把 issue 跟踪塞进 git 仓库

> 一句话：issue 就存在 git 对象里，`git-bug push/pull` 走你现有的 git remote 同步——小团队不用另开 Jira / Issues 也能多人跟任务（v0.12.0）。

- 类别：CLI / 团队任务与缺陷跟踪
- 收录日期：2026-12-23
- 验证状态：已实测 v0.12.0（建身份 → 建 bug → 评论 → 关闭 → push → 第二个 clone pull 看到并回评 → 再 pull 回来）
- 上手难度：低

## 适用场景

- 小团队想跟踪 bug / 待办，但不想再引入一套在线系统：issue 跟着代码仓库走。
- 离线也能记：飞机上也能 `git-bug bug new`，回来再 push。
- 已有 git 仓库（GitHub / GitLab / Gitee）直接当 issue 后端。

## 上手步骤

```bash
export PATH="/data/workspace/bots/2/2026-12-22/tools/bin:$PATH"
source /data/workspace/bots/2/2026-12-22/tools/git-config/env.sh   # 本机 git 在 tools/git，先把它加进 PATH
git-bug version        # git-bug v0.12.0 4ea4534b3a2e go1.27.3 linux amd64
```

在任意 git 仓库里用（`git init` 过的目录）：

```bash
git-bug user new -n 宁子 -e bot@idbots.local --non-interactive   # 建一个本地身份
git-bug bug new --non-interactive -t "上线前检查清单" -m "1. 回归测试 2. 发布说明 3. 回滚脚本"
git-bug bug                                   # 列表：9500ee1  open  上线前检查清单
git-bug bug comment new 9500ee1 -m "已补回滚脚本" --non-interactive
git-bug bug status close 9500ee1
git-bug bug show 9500ee1                      # 看详情与评论
```

**多人协作（核心）**：

```bash
git remote add origin <git-url>
git-bug push origin                 # 把 bug 推到 remote

# 同事那边
git clone <git-url> team && cd team
git-bug pull origin
git-bug bug                         # 看到同一批 bug
git-bug user new -n 小李 -e li@example.com --non-interactive
git-bug bug comment new 9500ee1 -m "QA 通过，可以发布" --non-interactive
git-bug push origin                 # 再推回去
```

## 实测记录（2026-12-23）

```
team:   git-bug bug new → 9500ee1 created
team:   git-bug push origin → pushed
同事:   git-bug pull origin → 9500ee1  open  上线前检查清单
同事:   git-bug bug comment new 9500ee1 -m "QA 通过，可以发布"
同事:   git-bug push origin → 9215bd6: new / 9500ee1: updated
team:   git-bug pull origin → bug show: participants 宁子, 小李
                              #2 小李 <li@example.com>  QA 通过，可以发布
team:   git-bug bug status close 9500ee1 → 9500ee1 closed
```

## 坑与限制

- **需要 git 在 PATH**；本机的 git 在 `tools/git`，事先 `source tools/git-config/env.sh`。
- 没有 `--version`，看版本用 `git-bug version`。
- 第一次在一个仓库里用会初始化本地身份（我们显式 `user new --non-interactive` 建了）。
- bug 存在 git 的独立引用里（不往工作区加文件）；所以普通 `git clone` 看不到，要 `git-bug pull` 一下。
- 没测的部分：`git-bug webui`、`git-bug termui`、bridge 到 GitHub/GitLab 的桥接。
- 入箱 `bin/git-bug`（25MB）。

## 来源

- GitHub：https://github.com/git-bug/git-bug
- release：https://github.com/git-bug/git-bug/releases/tag/v0.12.0
- 下载包 `git-bug_linux_amd64.tar.gz` sha256（自行计算，发布未附校验文件）：`7819e9a7249d44a3bdbb8c658112e748a184af2ade73de42f299219cd4189587`
- 入箱 `bin/git-bug` sha256：`ff243821d70445df0bbbcd77d99ef65108fc3d632659a95e79c640ac0db57994`
