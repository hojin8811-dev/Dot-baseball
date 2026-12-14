#!/bin/sh
# v86 검수 러너 — 로컬 서버(8785) + 스크립트 실행 · LIVE=1 이면 라이브 · VW/VH 로 화면 크기
cd /workspace/work-kbb-v86 || exit 1
python3 -m http.server 8785 --bind 127.0.0.1 >/tmp/http8785.log 2>&1 &
SRV=$!
sleep 1.2
curl -s -o /dev/null -w 'server %{http_code}\n' http://127.0.0.1:8785/index.html
LD_LIBRARY_PATH=/workspace/syslibs/usr/lib/x86_64-linux-gnu timeout 900 python3 "$@"
RC=$?
kill $SRV 2>/dev/null
exit $RC
