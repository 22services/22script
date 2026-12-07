#!/bin/bash
# Compte les mots dits et liste les lignes par angle d'un script généré
f="$1"
pandoc "$f" -t plain | sed -n '/^HOOK/,/^ANNEXES/p' | grep -E '^[0-9]{2} ' | sed 's/^[0-9]* *//' | wc -w | sed 's/^/mots dits : /'
pandoc "$f" -t plain | grep -A6 -m1 "^  Bloc" | tail -4
