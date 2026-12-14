#!/bin/sh
# v87 검수 러너 — 로컬 서버(8787) + 스크립트 실행 · LIVE=1 이면 라이브 · VW/VH 로 화면 크기 · PART=a/b/c
cd /workspace/work-kbb-v87 || exit 1
python3 -m http.server 8787 --bind 127.0.0.1 >/tmp/http8787.log 2>&1 &
SRV=$!
sleep 1.2
curl -s -o /dev/null -w 'server %{http_code}\n' http://127.0.0.1:8787/index.html
LD_LIBRARY_PATH=/workspace/syslibs/usr/lib/x86_64-linux-gnu timeout 900 python3 "$@"
RC=$?
kill $SRV 2>/dev/null
exit $RC
