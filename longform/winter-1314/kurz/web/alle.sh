#!/bin/bash
# rendert die drei Hochkant-Shorts nacheinander
cd "$(dirname "$0")"; for k in a b c; do K=$k node video.js 4 > video_$k.log 2>&1; echo "$k $?" >> alle.log; done; echo fertig >> alle.log
