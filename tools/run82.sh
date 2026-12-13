#!/bin/sh
cd /workspace/work-kbb-v82 || exit 1
python3 -m http.server 8782 --bind 127.0.0.1 >/tmp/http8782.log 2>&1 &
SRV=$!
sleep 1.2
curl -s -o /dev/null -w 'server %{http_code}\n' http://127.0.0.1:8782/index.html
LD_LIBRARY_PATH=/workspace/syslibs/usr/lib/x86_64-linux-gnu timeout 290 python3 "$@"
RC=$?
kill $SRV 2>/dev/null
exit $RC
