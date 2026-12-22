set -eu
kill -TERM 1718840
for i in $(seq 1 80); do
 if ! ps -p 1718840 -o stat= | grep -Eq '^[^Z ]'; then break; fi
 sleep 1
done
exec bash ./serve.sh
