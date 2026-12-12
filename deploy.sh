#!/bin/sh
# Usage: ./deploy.sh "message"  (SITE_URL env sets canonical domain)
set -e
python3 build.py && python3 validate.py
cp -r out/. ./
git add -A && git commit -m "$1" && git push
