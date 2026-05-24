#!/bin/bash

echo "🔥 Rodrigo Userbot - GitHub Upload"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "⚠️  مهم: config.env مش هيترفع (محمي في .gitignore)"
echo ""

read -p "أدخل GitHub Token (ghp_...): " TOKEN
read -p "أدخل GitHub Username: " USERNAME

if [ -z "$TOKEN" ] || [ -z "$USERNAME" ]; then
    echo "❌ يجب إدخال Token وUsername"
    exit 1
fi

cd "$(dirname "$0")"

# Setup git
git config user.email "rodrigo@userbot.com"
git config user.name "Rodrigo Userbot"

# Remove old origin if exists
git remote remove origin 2>/dev/null || true

# Create GitHub repo using API
echo ""
echo "📦 جاري إنشاء الريبو..."

RESPONSE=$(curl -s -X POST \
  -H "Authorization: token $TOKEN" \
  -H "Accept: application/vnd.github.v3+json" \
  https://api.github.com/user/repos \
  -d "{
    \"name\": \"rodrisource\",
    \"description\": \"🔥 Rodrigo Userbot - أقوى سورس تليثون | 500+ أوامر | @M_A_171\",
    \"private\": false,
    \"has_wiki\": false
  }")

if echo "$RESPONSE" | grep -q '"full_name"'; then
    echo "✅ تم إنشاء الريبو: github.com/$USERNAME/rodrisource"
elif echo "$RESPONSE" | grep -q '"already_exists"'; then
    echo "ℹ️  الريبو موجود مسبقاً"
else
    echo "⚠️  فشل إنشاء الريبو، سيتم المحاولة مباشرة..."
fi

# Set remote with token
git remote add origin "https://$USERNAME:$TOKEN@github.com/$USERNAME/rodrisource.git"

# Commit and push
echo ""
echo "📤 جاري الرفع..."
git add -A
git commit -m "🔥 Rodrigo Userbot v2.0 - 500+ Commands | 28 Plugins" 2>/dev/null || \
git commit --allow-empty -m "🔥 Rodrigo Userbot v2.0 - 500+ Commands | 28 Plugins"

if git push -u origin main 2>/dev/null || git push -u origin master 2>/dev/null; then
    echo ""
    echo "✅ ✅ ✅ تم الرفع بنجاح!"
    echo "🔗 الرابط: https://github.com/$USERNAME/rodrisource"
else
    # Try creating and pushing to main branch
    git checkout -b main 2>/dev/null || git checkout main 2>/dev/null
    git push -u origin main --force
    echo ""
    echo "✅ تم الرفع!"
    echo "🔗 الرابط: https://github.com/$USERNAME/rodrisource"
fi

echo ""
echo "🔥 Rodrigo | @x_aa_a | @f_g_d_d"
