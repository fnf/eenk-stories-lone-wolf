#!/bin/bash
set -u
slugs=(
"FlightFromTheDark"
"FireOnTheWater"
"TheCavernsOfKalte"
"TheChasmOfDoom"
"ShadowOnTheSand"
"TheKingdomsOfTerror"
"CastleDeath"
"TheJungleOfHorrors"
"TheCauldronOfFear"
"TheDungeonsOfTorgar"
"ThePrisonersOfTime"
"TheMastersOfDarkness"
"ThePlagueLordsOfRuel"
"TheCaptivesOfKaag"
"TheDarkeCrusade"
"TheLegacyOfVashna"
"TheDeathlordOfIxia"
"DawnOfTheDragons"
"WolfsBane"
"TheCurseOfNaar"
"VoyageOfTheMoonstone"
"TheBuccaneersOfShadaki"
"MydnightsHero"
"RuneWar"
"TrailOfTheWolf"
"TheFallOfBloodMountain"
"Vampirium"
"TheHungerOfSejanoz"
"TheStormsOfChai"
)
echo "num|slug|epub|pdf|xhtml_zip" > ./book_index.tsv
i=1
for slug in "${slugs[@]}"; do
  num=$(printf "%02d" $i)
  echo "[$num/29] $slug ..."
  curl -sL --retry 3 --retry-delay 2 "https://www.projectaon.org/en/Main/$slug" -o "./.page_$slug.html"
  epub=$(grep -oi "href='[^']*epub[^']*'" "./.page_$slug.html" | head -n 1 | sed "s/href='//;s/'//")
  pdf=$(grep -oi "href='[^']*\.pdf'" "./.page_$slug.html" | head -n 1 | sed "s/href='//;s/'//")
  xhtml=$(grep -oi "href='[^']*xhtml/lw/[^']*\.zip'" "./.page_$slug.html" | head -n 1 | sed "s/href='//;s/'//")
  echo "$num|$slug|$epub|$pdf|$xhtml" >> ./book_index.tsv
  echo "  epub=$epub"
  echo "  pdf=$pdf"
  echo "  xhtml=$xhtml"
  rm -f "./.page_$slug.html"
  i=$((i+1))
  sleep 1
done
echo "===DONE==="
cat ./book_index.tsv
