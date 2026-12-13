#!/bin/sh
# v83b 검수 러너 — 로컬 서버(8784) + 스크립트 실행 · LIVE=1 이면 라이브 · VW/VH 로 화면 크기
cd /workspace/work-kbb-v83b || exit 1
python3 -m http.server 8784 --bind 127.0.0.1 >/tmp/http8784.log 2>&1 &
SRV=$!
sleep 1.2
curl -s -o /dev/null -w 'server %{http_code}\n' http://127.0.0.1:8784/index.html
LD_LIBRARY_PATH=/workspace/syslibs/usr/lib/x86_64-linux-gnu timeout 285 python3 "$@"
RC=$?
kill $SRV 2>/dev/null
exit $RC
