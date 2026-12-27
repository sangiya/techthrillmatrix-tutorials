# Linux Processes, Signals and Pipes

Start a program, stop it the right way, and count the errors in a log with small commands.

## What you will learn

- See and stop a running program
- Write a script that cleans up before it stops
- Connect small commands with a pipe
- Read an exit code

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id Microsoft.WSL`<br>`wsl --install -d Ubuntu` |
| macOS | `brew install bash` |
| Ubuntu | `sudo apt install bash procps` |

Official pages: <https://www.gnu.org/software/bash/manual/> and <https://learn.microsoft.com/windows/wsl>

## Theory

- **Process**: a program that is running now. Its number is the **PID**.
- **Signal**: a short message to a process. `kill` sends TERM (please stop). `kill -9` sends KILL (stop at once).
- **trap**: runs your function when a signal comes. KILL cannot be trapped.
- **Pipe** `|`: gives the output of one command to the next one.
- **Exit code** `$?`: 0 is good, every other number is an error. 137 is 128 + 9: the program was stopped with `kill -9`, in containers often because the memory was full.

## Code

`worker.sh`

```bash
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
```

A program that works until you stop it.

`shop.log`

```
INFO  order 1 paid
ERROR order 2 no card
INFO  order 3 paid
ERROR order 4 no money
ERROR order 5 no card
INFO  order 6 paid
```

The log of a small shop.

`count.sh`

```bash
#!/usr/bin/env bash
# Count the errors in shop.log
set -euo pipefail

grep "ERROR" shop.log |
  cut -d " " -f 4- |
  sort |
  uniq -c |
  sort -rn
```

`set -euo pipefail` stops the script at the first error.

`test.sh`

```bash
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
```

Three checks.

## Run it

```text
# All commands of the video, in order. Type them one by one.

# start and stop
bash worker.sh > worker.log &
jobs
ps -p $! -o pid,stat,comm
kill $!
cat worker.log

# exit code
ls menu.txt
echo $?

# pipes
grep "ERROR" shop.log
grep "ERROR" shop.log | wc -l
bash count.sh

# answers
sleep 100 &
kill %1

grep "INFO" shop.log | wc -l

sort -r shop.log | head -2
```

## Test it

```text
bash test.sh
exit code: OK
work file is gone: OK
most errors: OK
```

## Common mistakes

- `kill -9` first: the program cannot clean up. Use `kill`, wait, and only then `kill -9`.
- `uniq` without `sort`: equal lines that are not neighbours are counted as different.
- `grep` gives exit code 1 when it finds nothing. With `set -e`, the script stops there.

## Practice

1. Start `sleep 100` in the background, and stop it.
2. Count the lines with INFO in `shop.log`.
3. Show the first two lines, sorted from Z to A.

## Solutions

1. `sleep 100 &`, then `kill %1`.

2. `grep "INFO" shop.log | wc -l` gives 3.

3. `sort -r shop.log | head -2`

## Interview questions

**What is the difference between kill and kill -9?**
`kill` asks the program to stop, so it can clean up. `kill -9` stops it at once.

**What is exit code 137?**
128 + 9: somebody stopped the program with `kill -9`. In a container, often the memory was full.

**What is a pipe?**
It gives the output of one command to the next command.

## Next lesson

Kubernetes: keep an app running.
