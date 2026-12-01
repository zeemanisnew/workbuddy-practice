#!/usr/bin/env bash
# 检查仓库结构是否符合 STRUCTURE.md 的约定
# 用法: bash scripts/check_structure.sh

set -u
cd "$(dirname "$0")/.." || exit 1

fail=0
ok()   { printf '  \033[32m✓\033[0m %s\n' "$1"; }
bad()  { printf '  \033[31m✗\033[0m %s\n' "$1"; fail=1; }

echo "检查顶层目录"
allowed="README.md STRUCTURE.md .gitignore articles demos assets templates scripts .git"
for entry in $(ls -A); do
  case " $allowed " in
    *" $entry "*) ;;
    *) bad "不该出现在顶层的: $entry" ;;
  esac
done
[ $fail -eq 0 ] && ok "顶层结构干净"

echo "检查文章命名 (YYYY-MM-DD-kebab-slug.md)"
for f in articles/*.md; do
  [ -e "$f" ] || continue
  base=$(basename "$f")
  if [[ "$base" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}-[a-z0-9-]+\.md$ ]]; then
    ok "$base"
  else
    bad "$base  应为 YYYY-MM-DD-kebab-slug.md"
  fi
done

echo "检查 demo 命名 (NNN-kebab-slug/)"
for d in demos/*/; do
  [ -d "$d" ] || continue
  name=$(basename "$d")
  if [[ "$name" =~ ^[0-9]{3}-[a-z0-9-]+$ ]]; then
    if [ -f "$d/README.md" ]; then
      ok "$name"
    else
      bad "$name  缺少 README.md"
    fi
  else
    bad "$name  应为 NNN-kebab-slug"
  fi
done

echo "检查文件名编码 (只允许 ASCII)"
violations=$(git ls-files | grep -E '[^a-zA-Z0-9/._-]' || true)
if [ -n "$violations" ]; then
  echo "$violations" | while read -r v; do bad "文件名含非 ASCII 或非法字符: $v"; done
  fail=1
else
  ok "全部文件名合规"
fi

echo "检查敏感文件是否被跟踪"
if git ls-files | grep -qiE '(sessdata|\.env$|\.cookie$)'; then
  bad "有疑似凭证文件被提交"
else
  ok "无凭证文件"
fi

echo
if [ $fail -eq 0 ]; then
  printf '\033[32m结构检查通过\033[0m\n'
else
  printf '\033[31m结构检查未通过，请按 STRUCTURE.md 修正\033[0m\n'
fi
exit $fail
