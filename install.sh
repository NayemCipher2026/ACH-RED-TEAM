#!/data/data/com.termux/files/usr/bin/bash

set -e

echo "Installing ACH RED TEAM..."

pkg update -y
pkg install python curl -y

mkdir -p "$HOME/ACH-RED-TEAM"

curl -fL \
"https://raw.githubusercontent.com/NayemCipher2026/ACH-RED-TEAM/main/ach.py" \
-o "$HOME/ACH-RED-TEAM/ach.py"

mkdir -p "$PREFIX/bin"

cat > "$PREFIX/bin/ach" <<'EOF'
#!/data/data/com.termux/files/usr/bin/bash
exec python "$HOME/ACH-RED-TEAM/ach.py" "$@"
EOF

chmod +x "$PREFIX/bin/ach"

echo "Installation complete!"
echo "Type ach to launch."
