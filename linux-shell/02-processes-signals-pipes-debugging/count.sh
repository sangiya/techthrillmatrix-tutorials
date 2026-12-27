#!/usr/bin/env bash
# Count the errors in shop.log
set -euo pipefail

grep "ERROR" shop.log |
  cut -d " " -f 4- |
  sort |
  uniq -c |
  sort -rn
