#!/usr/bin/env bash
# 由 book 用户的 cron 每 2 分钟执行一次：
# 拉取 GitHub 上的 main 分支，有新提交就重新构建网站。
# 手动强制重建：bash ~/ai-learning-notes/site/deploy/update.sh --force
set -euo pipefail

REPO="$HOME/ai-learning-notes"
VENV="$HOME/venv"
WWW="$HOME/www"                  # 网站根目录（指向最新一次构建的软链接）
RELEASES="$HOME/releases"         # 每次构建一个目录，保留最近 3 个
LOG="$HOME/logs/update.log"

mkdir -p "$RELEASES" "$(dirname "$LOG")"
exec 9>"$HOME/.update.lock"
flock -n 9 || exit 0              # 上一次还没跑完就跳过

log() { echo "$(date '+%F %T') $*" >> "$LOG"; }

cd "$REPO"
if ! git fetch -q origin main 2>>"$LOG"; then
  log "git fetch 失败"
  exit 1
fi

LOCAL=$(git rev-parse HEAD)
REMOTE=$(git rev-parse origin/main)
if [[ "$LOCAL" == "$REMOTE" && -e "$WWW/index.html" && "${1:-}" != "--force" ]]; then
  exit 0
fi

git reset -q --hard origin/main
"$VENV/bin/pip" install -q -r site/requirements.txt >>"$LOG" 2>&1 || true

TARGET="$RELEASES/$(date +%Y%m%d%H%M%S)-${REMOTE:0:7}"
if "$VENV/bin/python" site/build.py --out "$TARGET" >>"$LOG" 2>&1; then
  ln -sfn "$TARGET" "$WWW.tmp" && mv -Tf "$WWW.tmp" "$WWW"
  ls -1dt "$RELEASES"/*/ | tail -n +4 | xargs -r rm -rf
  log "已发布 ${REMOTE:0:7}"
else
  rm -rf "$TARGET"
  log "构建失败 ${REMOTE:0:7}，网站保持上一个版本"
  exit 1
fi
