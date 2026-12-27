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
