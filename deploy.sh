#!/bin/sh
# Usage: ./deploy.sh "message"  (SITE_URL env sets canonical domain)
set -e
python3 build.py && python3 validate.py
rsync -a --exclude CNAME out/ ./docs/ 2>/dev/null || { mkdir -p docs; cp -r out/. docs/; }
git add -A && git commit -m "$1" && git push
