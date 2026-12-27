#!/usr/bin/env bash
# Run: bash test.sh
cd "$(dirname "$0")"

check() {
  if [ "$2" = "$3" ]; then echo "$1: OK"; else echo "$1: WRONG"; fi
}

bash worker.sh > worker.log &
pid=$!
sleep 1
kill "$pid"
wait "$pid"
check "exit code" "$?" 0
check "work file is gone" "$(ls work.tmp 2>/dev/null)" ""

first=$(bash count.sh | head -1 | xargs)
check "most errors" "$first" "2 no card"
rm -f worker.log
