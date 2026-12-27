#!/usr/bin/env bash
# A small program that works until you stop it.

clean_up() {
  echo "Stop: I save my work"
  rm -f work.tmp
  exit 0
}
trap clean_up TERM INT

touch work.tmp
while true; do
  echo "working"
  sleep 1
done
