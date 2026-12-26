#!/bin/bash
# Devī Māhātmya page: build the program, or the data, with the shared reader pinned (by commit) in reader.json.
#   ./build.sh app N                              → out/dm-app-vN.txt   (text/ + the reader)
#   ./build.sh data V PT7 PADA_CSV VOCAB_SQLITE   → out/dm-*-vV.txt     (export/export_dm.py with export/corrections/*)
#   ./build.sh mwfull V VOCAB_SQLITE              → out/dm-mwfull-vV.txt (the shortened Monier-Williams entries in full)
#   ./build.sh tr V PT7                           → out/dm-tr-vV.txt     (Dutt's and Wortham's translations, from translations/)
#   ./build.sh par IN OUT VIDYUT_DATA             → out/dm-book1-vOUT.txt, out/dm-book1-dict-vOUT.txt: site/ version IN with
#                                                   declension and conjugation tables (vidyut 0.4.0 and its data)
#   ./build.sh senses IN OUT VOCAB_SQLITE         → out/dm-book1-senses-vOUT.txt: the senses Monier-Williams cites from the
#                                                   Devī Māhātmya or the Mārkaṇḍeya Purāṇa, for the words of site/ version IN
# READER_DIR=<path> uses a local checkout of sanskrit-reader instead of the pinned tag (for working on the reader).
# A built file that already exists in site/ must come out identical; a new one is copied into site/ by hand when released.
set -e
cd "$(dirname "$0")"
if [ -z "$READER_DIR" ]; then
  REPO=$(python3 -c "import json; print(json.load(open('reader.json'))['repo'])")
  COMMIT=$(python3 -c "import json; print(json.load(open('reader.json'))['commit'])")
  if [ ! -f .reader/.commit ] || [ "$(cat .reader/.commit)" != "$COMMIT" ]; then
    rm -rf .reader && git init -q .reader && git -C .reader fetch -q --depth 1 "https://github.com/$REPO" "$COMMIT" \
      && git -C .reader checkout -q FETCH_HEAD && echo "$COMMIT" > .reader/.commit
  fi
  READER_DIR=.reader
fi
export READER_DIR=$(cd "$READER_DIR" && pwd)
case "$1" in
  app)  "$READER_DIR/build/build_app.sh" text "$2" out ;;
  data) CORR=$(ls export/corrections/*.csv | paste -sd, -)${CORR:+,$CORR} python3 export/export_dm.py "$3" "$4" "$5" out "$2"
        cp out/stats.json text/stats.json ;;
  mwfull) D=$(python3 -c "import json; r=json.load(open('text/release.json')); print(r.get('dict') or r['words'])")
        python3 export/export_mwfull.py "site/dm-book1-dict-v$D.txt" "$3" out "$2" ;;
  tr)   python3 export/export_tr.py "$3" out "$2" ;;
  senses) python3 export/export_senses.py "site/dm-book1-v$2.txt" "site/dm-book1-dict-v$2.txt" "$4" out "$3"
        python3 -c "import json; s=json.load(open('text/stats.json')); s.update(json.load(open('out/senses_stats.json'))); json.dump(s, open('text/stats.json','w'), ensure_ascii=False, indent=1)" ;;
  par)  python3 export/export_par.py "site/dm-book1-v$2.txt" "site/dm-book1-dict-v$2.txt" "$4" out "$3"
        python3 -c "import json; s=json.load(open('text/stats.json')); s.update(json.load(open('out/par_stats.json'))); json.dump(s, open('text/stats.json','w'), ensure_ascii=False, indent=1)" ;;
  *)    echo "usage: ./build.sh app N | ./build.sh data V PT7 PADA_CSV VOCAB_SQLITE | ./build.sh mwfull V VOCAB_SQLITE | ./build.sh tr V PT7 | ./build.sh par IN OUT VIDYUT_DATA | ./build.sh senses IN OUT VOCAB_SQLITE"; exit 1 ;;
esac
for f in out/dm-*.txt; do
  [ -f "site/$(basename "$f")" ] && { cmp -s "$f" "site/$(basename "$f")" && echo "same as site/: $(basename "$f")" || echo "DIFFERS from site/: $(basename "$f")"; }
done
