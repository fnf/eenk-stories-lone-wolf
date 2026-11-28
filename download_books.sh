#!/bin/bash
set -u
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BASE="${LONEWOLF_MATERIALS:-$SCRIPT_DIR/Materials}"
mkdir -p "$BASE"

# num|code|title|folder
books=(
"01|01fftd|Flight from the Dark|01 - Flight from the Dark"
"02|02fotw|Fire on the Water|02 - Fire on the Water"
"03|03tcok|The Caverns of Kalte|03 - The Caverns of Kalte"
"04|04tcod|The Chasm of Doom|04 - The Chasm of Doom"
"05|05sots|Shadow on the Sand|05 - Shadow on the Sand"
"06|06tkot|The Kingdoms of Terror|06 - The Kingdoms of Terror"
"07|07cd|Castle Death|07 - Castle Death"
"08|08tjoh|The Jungle of Horrors|08 - The Jungle of Horrors"
"09|09tcof|The Cauldron of Fear|09 - The Cauldron of Fear"
"10|10tdot|The Dungeons of Torgar|10 - The Dungeons of Torgar"
"11|11tpot|The Prisoners of Time|11 - The Prisoners of Time"
"12|12tmod|The Masters of Darkness|12 - The Masters of Darkness"
"13|13tplor|The Plague Lords of Ruel|13 - The Plague Lords of Ruel"
"14|14tcok|The Captives of Kaag|14 - The Captives of Kaag"
"15|15tdc|The Darke Crusade|15 - The Darke Crusade"
"16|16tlov|The Legacy of Vashna|16 - The Legacy of Vashna"
"17|17tdoi|The Deathlord of Ixia|17 - The Deathlord of Ixia"
"18|18dotd|Dawn of the Dragons|18 - Dawn of the Dragons"
"19|19wb|Wolf's Bane|19 - Wolfs Bane"
"20|20tcon|The Curse of Naar|20 - The Curse of Naar"
"21|21votm|Voyage of the Moonstone|21 - Voyage of the Moonstone"
"22|22tbos|The Buccaneers of Shadaki|22 - The Buccaneers of Shadaki"
"23|23mh|Mydnight's Hero|23 - Mydnights Hero"
"24|24rw|Rune War|24 - Rune War"
"25|25totw|Trail of the Wolf|25 - Trail of the Wolf"
"26|26tfobm|The Fall of Blood Mountain|26 - The Fall of Blood Mountain"
"27|27v|Vampirium|27 - Vampirium"
"28|28thos|The Hunger of Sejanoz|28 - The Hunger of Sejanoz"
"29|29tsoc|The Storms of Chai|29 - The Storms of Chai"
)

START=${1:-1}
END=${2:-29}

for entry in "${books[@]}"; do
  IFS='|' read -r num code title folder <<< "$entry"
  # strip leading zero for comparison
  n=$((10#$num))
  if [ "$n" -lt "$START" ] || [ "$n" -gt "$END" ]; then
    continue
  fi
  dest="$BASE/$folder"
  mkdir -p "$dest"
  echo "=== [$num/29] $title ($code) -> $dest ==="

  # EPUB
  if [ ! -f "$dest/$code.epub" ]; then
    echo "  downloading EPUB..."
    curl -sL --retry 3 --retry-delay 2 --max-time 120 "https://www.projectaon.org/en/epub/lw/$code.epub" -o "$dest/$code.epub"
    if [ -f "$dest/$code.epub" ]; then sz=$(wc -c < "$dest/$code.epub"); echo "  epub size=$sz"; else echo "  epub FAILED"; fi
  else
    echo "  epub exists, skip"
  fi

  # XHTML zip
  if [ ! -f "$dest/$code.xhtml.zip" ]; then
    echo "  downloading XHTML zip..."
    curl -sL --retry 3 --retry-delay 2 --max-time 120 "https://www.projectaon.org/en/xhtml/lw/$code/$code.zip" -o "$dest/$code.xhtml.zip"
    if [ -f "$dest/$code.xhtml.zip" ]; then sz=$(wc -c < "$dest/$code.xhtml.zip"); echo "  xhtml.zip size=$sz"; else echo "  xhtml.zip FAILED"; fi
  else
    echo "  xhtml.zip exists, skip"
  fi

  # Extract XHTML zip
  if [ -f "$dest/$code.xhtml.zip" ] && [ ! -d "$dest/xhtml" ]; then
    echo "  extracting XHTML..."
    mkdir -p "$dest/xhtml"
    unzip -q -o "$dest/$code.xhtml.zip" -d "$dest/xhtml" 2>&1 | head -n 5
    echo "  extracted $(ls "$dest/xhtml" | wc -l) top-level entries"
  elif [ -d "$dest/xhtml" ]; then
    echo "  xhtml/ exists, skip extract"
  fi

  # PDF (only book 1 expected to exist)
  if [ ! -f "$dest/$code.pdf" ]; then
    echo "  trying PDF (only Book 1 has PDF)..."
    curl -sL --max-time 60 "https://www.projectaon.org/en/pdf/lw/$code.pdf" -o "$dest/$code.pdf.tmp"
    # check if it's actually a PDF (starts with %PDF) else discard
    if head -c 4 "$dest/$code.pdf.tmp" | grep -q "%PDF"; then
      mv "$dest/$code.pdf.tmp" "$dest/$code.pdf"
      echo "  pdf saved size=$(wc -c < "$dest/$code.pdf")"
    else
      rm -f "$dest/$code.pdf.tmp"
      echo "  pdf not available (expected for books 2-29)"
    fi
  else
    echo "  pdf exists, skip"
  fi

  # Per-book README
  cat > "$dest/README.md" <<EOF2
# Book $num - $title ($code)

Source: Project Aon (https://www.projectaon.org/en/Main/Books)
Downloaded: $(date -u +"%Y-%m-%d %H:%M UTC")

## Files
- \`$code.epub\` - EPUB (structured, preserves choice links) - primary porting source alongside XHTML
- \`$code.xhtml.zip\` - Original XHTML zip from Project Aon
- \`xhtml/\` - Extracted XHTML (full with images) - best link graph reference
$([ -f "$dest/$code.pdf" ] && echo "- \`$code.pdf\` - PDF reference (only Book 1 has official PDF)" || echo "- PDF: not published by Project Aon for this book (only Book 1 has PDF)")

## License reminder
Project Aon License 2019-12-02 - personal use only, no redistribution.
Keep conversion local + private, never commit book text to public repos.

## Source URLs
- Info: https://www.projectaon.org/en/Main/Books
- EPUB: https://www.projectaon.org/en/epub/lw/$code.epub
- XHTML: https://www.projectaon.org/en/xhtml/lw/$code/$code.zip
EOF2
  echo "  README written"
  sleep 1
done
echo "BATCH $START-$END DONE"
