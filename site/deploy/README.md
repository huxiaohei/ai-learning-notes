# 部署说明

网站地址：<https://book.huxiaohei.online>

## 结构

```
访问者 ──HTTPS──> Caddy（QuantitativeTrading 项目的容器，占用 80/443，自动管理证书）
                    │  book.huxiaohei.online
                    ▼
              book-site.service（python http.server，以 book 用户运行，监听 172.17.0.1:8081）
                    │
                    ▼
              /home/book/www  →  /home/book/releases/<时间>-<提交>/   （软链接，指向最新一次构建）
```

服务器上 book 用户的主目录：

| 路径 | 用途 |
|------|------|
| `~/ai-learning-notes/` | 仓库克隆 |
| `~/venv/` | 构建用的 Python 虚拟环境（MkDocs Material） |
| `~/releases/` | 每次构建的结果，保留最近 3 个 |
| `~/www` | 软链接，指向当前发布的版本 |
| `~/logs/update.log` | 自动更新日志 |

## 自动更新

book 用户的 crontab 每 2 分钟执行一次 `update.sh`：拉取 GitHub 的 `main` 分支，有新提交就重新构建，构建成功才切换 `~/www`，失败则保持上一个版本。

```cron
*/2 * * * * bash $HOME/ai-learning-notes/site/deploy/update.sh
```

## 常用操作

```bash
ssh book@43.128.130.82

tail -f ~/logs/update.log                                   # 看更新日志
bash ~/ai-learning-notes/site/deploy/update.sh --force      # 强制重新构建
ls -l ~/www                                                 # 当前发布的是哪个版本
```

需要 root 的操作：

```bash
systemctl status book-site                                  # 静态文件服务
docker exec quantitativetrading-proxy-1 caddy reload --config /etc/caddy/Caddyfile   # 改完 Caddyfile 后重新加载
```

## 本地预览

```bash
python3 -m venv .venv && .venv/bin/pip install -r site/requirements.txt
.venv/bin/python site/build.py --out /tmp/book && python3 -m http.server -d /tmp/book 8000
```
