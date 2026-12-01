#!/usr/bin/env bash
# Usage: ./scripts/new-lab.sh "TryHackMe" "Linux Fundamentals Part 1" linux
# Creates labs/<date>-<slug>/README.md from TEMPLATE.md with today's date filled in.
set -euo pipefail
platform="${1:?platform}"; name="${2:?lab name}"; track="${3:-blue}"
cd "$(dirname "$0")/.."
today="$(date +%Y-%m-%d)"
slug="$(printf '%s' "$name" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g; s/^-|-$//g')"
dir="labs/${today}-${slug}"
mkdir -p "$dir"
sed -e "s/^title: .*/title: \"${name}\"/" \
    -e "s/^platform: .*/platform: \"${platform}\"/" \
    -e "s/^date: .*/date: ${today}/" \
    -e "s/^track: .*/track: \"${track}\"/" \
    -e "s/^status: .*/status: \"in-progress\"/" \
    -e "s/^# Room or lab name/# ${name}/" TEMPLATE.md > "$dir/README.md"
echo "Created $dir/README.md"
