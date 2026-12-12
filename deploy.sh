#!/bin/sh
# Usage: ./deploy.sh "message"  (SITE_URL env sets canonical domain)
# GitHub Pages serves the /docs folder of branch main.
set -e
python3 build.py && python3 validate.py
rm -rf docs && mkdir docs && cp -r out/. docs/ && touch docs/.nojekyll
git add -A && git commit -m "$1" && git push
