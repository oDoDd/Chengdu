# 公司网络到 GitHub 测试记录

## 测试目标

验证公司网络环境下访问 GitHub 的 HTTPS 连通、CLI 认证、Git 读取与推送、GitHub API 请求，以及网页文件上传行为，并记录不同文件大小下的结果。

文件大小统一使用十进制 KB，按 `1 KB = 1,000 字节` 换算，结果保留三位小数。

测试文件只用于连通性验证。记录中不保存访问令牌或其他凭据。

## 环境信息

- 测试日期：2026-12-09
- 设备环境：macOS，Miniconda 环境 `chengdu`
- GitHub 账号：`oDoDd`
- Git 远端：`https://github.com/oDoDd/Chengdu.git`
- 目标分支：`main`
- Git 协议：HTTPS

## 直连 HTTPS 检查

以下命令通过 `--noproxy '*'` 忽略 curl 配置的代理，并保持 TLS 证书校验开启。

检查 GitHub 网页域名：

```bash
curl --noproxy '*' --head --silent --show-error --max-time 15 \
  --output /dev/null \
  --write-out 'HTTP %{http_code}, TLS verify %{ssl_verify_result}\n' \
  https://github.com
```

检查 GitHub API 域名：

```bash
curl --noproxy '*' --head --silent --show-error --max-time 15 \
  --output /dev/null \
  --write-out 'HTTP %{http_code}, TLS verify %{ssl_verify_result}\n' \
  https://api.github.com
```

预期能建立 HTTPS 连接，HTTP 返回成功状态，TLS 校验结果为 `0`。这项检查验证了命令行未使用 curl 配置的代理时能够访问目标域名。它没有单独检查公司网络设备是否执行透明代理或 TLS 检查。

## GitHub SSH 连接

检查 GitHub SSH 的 22 端口：

```bash
ssh -T -o BatchMode=yes -o ConnectTimeout=8 git@github.com
```

## GitHub CLI 认证和 API

确认 CLI 登录账号和授权范围：

```bash
conda activate chengdu
gh auth status
```

不要复制或记录输出中的令牌。查询网页上传文件的 GitHub 元数据，并将字节数换算为 KB：

```bash
gh api 'repos/oDoDd/Chengdu/contents/web-upload-test.txt?ref=main' --jq '.size / 1000'
```

此命令通过 GitHub API 读取仓库文件元数据，预期输出单位为 KB。

## Git HTTPS 读取和推送

查看当前远端分支：

```bash
git -c http.proxy= ls-remote origin refs/heads/main
```

推送测试文件时，在测试仓库中使用合成文本，检查提交和远端分支是否更新：

```bash
git status --short --branch
git -c http.proxy= push origin main
git ls-remote origin refs/heads/main
```

检查 `test.txt` 的 KB 大小：

```bash
wc -c test.txt | awk '{printf "%.3f KB\n", $1 / 1000}'
```

GitHub 网页上传会直接在远端创建提交。网页上传后，本地克隆可能落后于远端。下次本地推送前先同步：

```bash
git pull --ff-only origin main
```

## GitHub 网页文件上传

在 GitHub 仓库页面使用文件上传功能，记录文件名、KB 大小、上传结果和生成的提交。使用测试文件，不上传公司数据或凭据。

## 测试结果

| 日期 | 用例 | 结果 | 记录 |
| --- | --- | --- | --- |
| 2026-12-09 | HTTPS 直连 `github.com` | 通过 | HTTP 200，TLS verify `0` |
| 2026-12-09 | HTTPS 直连 `api.github.com` | 通过 | HTTP 200，TLS verify `0` |
| 2026-12-09 | GitHub SSH 22 端口 | 超时 | SSH banner exchange 超时，无法建立 SSH 会话 |
| 2026-12-09 | Git HTTPS 远端读取 | 通过 | 不使用 Git HTTP 代理配置时，`ls-remote` 返回 `main` 提交 `03d060a` |
| 2026-12-09 | GitHub CLI 认证 | 通过 | 账号 `oDoDd` 已登录，状态显示有 `repo` 范围；令牌未记录 |
| 2026-12-09 | 未登录时 Git HTTPS 推送 | 认证失败 | GitHub 未接受缺少凭据的写入；CLI 登录后推送成功 |
| 2026-12-09 | GitHub API 文件元数据读取 | 通过 | `web-upload-test.txt` 为 85.023 KB |
| 2026-12-09 | Git HTTPS 推送 20 KB 文件 | 通过 | `test.txt` 为 20.000 KB，提交 `2731dd7` |
| 2026-12-09 | Git HTTPS 推送 50 KB 文件 | 通过 | `test.txt` 为 50.000 KB，提交 `a7a969b` |
| 2026-12-09 | 不经代理配置的认证 Git HTTPS 推送 | 通过 | `git -c http.proxy= push` 成功，`test.txt` 为 50.042 KB，提交 `03d060a` |
| 2026-12-09 | GitHub 网页上传 | 通过 | 用户确认 `web-upload-test.txt` 上传成功，大小为 85.023 KB |
| 2026-12-09 | TLS 证书发行方检查 | 通过 | `github.com` 证书主题匹配，签发方为 Sectigo Public Server Authentication CA DV E36，TLS 校验通过，未观察到企业 CA 签发的证书 |

## 当前仓库状态

本地与远端 `main` 当前均为 `03d060a`。`test.txt` 为 50.042 KB，`web-upload-test.txt` 为 85.023 KB。测试文档当前只在本地，尚未提交或推送。
