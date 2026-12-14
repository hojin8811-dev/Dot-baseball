#!/bin/sh
cd /workspace/work-kbb-v89 || exit 1
python3 -m http.server 8789 --bind 127.0.0.1 >/tmp/http8789.log 2>&1 &
SRV=$!
sleep 1.2
TIER=$1 WINP=$2 PLAY=1 LD_LIBRARY_PATH=/workspace/syslibs/usr/lib/x86_64-linux-gnu timeout 280 python3 tools/sim_v89.py
RC=$?
kill $SRV 2>/dev/null
exit $RC
