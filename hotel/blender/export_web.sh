#!/usr/bin/env bash
# Convert Blender renders into the web assets used by hotel/index.html.
#   $1 = folder with hero.png + floors.json (hero mode output)
#   $2 = folder with f_0000.jpg ... f_0199.jpg (anim mode output)
set -euo pipefail
HERO_DIR="$1"
FRAMES_DIR="$2"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$HERE/assets/frames"

ffmpeg -v error -y -i "$HERO_DIR/hero.png" -c:v libwebp -quality 84 "$HERE/assets/hero.webp"

for f in "$FRAMES_DIR"/f_*.jpg; do
  n=$(basename "$f" .jpg); n=${n#f_}
  ffmpeg -v error -y -i "$f" -c:v libwebp -quality 74 "$HERE/assets/frames/f_$(printf '%03d' $((10#$n))).webp"
done

# floor outlines go inline into the page (works when the page is opened straight from disk)
python3 - "$HERO_DIR/floors.json" "$HERE/index.html" <<'EOF'
import json, re, sys
data = json.dumps(json.load(open(sys.argv[1])), separators=(",", ":"))
page = open(sys.argv[2], encoding="utf-8").read()
page = re.sub(r'(<script id="floorsData" type="application/json">)(.*?)(</script>)',
              lambda m: m.group(1) + data + m.group(3), page, flags=re.S)
open(sys.argv[2], "w", encoding="utf-8").write(page)
EOF
echo "web assets updated in $HERE/assets"
