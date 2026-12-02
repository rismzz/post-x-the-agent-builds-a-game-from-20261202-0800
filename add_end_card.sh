#!/bin/sh
# Lay make.fun's referral end card over the last 2.5 s of clip.mp4 and type
# our own referral code (aa4mcy45) into its field — the press pack's own
# ffmpeg recipe (https://make.fun/press/llms.txt, "Putting the card on a video").
# 9:16 numbers from today's press-manifest.json referral_card.fields["9:16"]
# (caret x=210 y=1232 w=5 h=78, centre_y=1271, font 62px, rest 1.433 s).
set -e
cd "$(dirname "$0")"
CLIP=clip.mp4 CODE=aa4mcy45 FONT=JetBrainsMono-Bold.ttf
W=1080 H=1920 CARD=card-9x16.webm LEN=2.5 REST=1.433 CX=210 CY=1232 CW=5 CH=78 MID=1271 SIZE=62
HOLD=0
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$CLIP")
T=$(awk "BEGIN{print $D+$HOLD-$LEN}")
ffmpeg -y -v error -i "$CLIP" -c:v libvpx-vp9 -i "$CARD" -filter_complex "
[0:v]scale=$W:$H:force_original_aspect_ratio=increase,crop=$W:$H,setsar=1,fps=60,tpad=stop_mode=clone:stop_duration=$HOLD,format=yuva420p,split[clip][soft];
[soft]gblur=sigma=28,eq=saturation=0.35,fade=t=in:st=$T:d=0.8:alpha=1[soft];
[clip][soft]overlay[bg];
[1:v]format=yuva420p,setpts=PTS-STARTPTS+$T/TB[card];
[bg][card]overlay=eof_action=pass,
drawbox=x=$CX-2:y=$CY-2:w=$CW+4:h=$CH+4:color=white:t=fill:enable='gte(t,$T+$REST)',
drawtext=fontfile=$FONT:text=$CODE:fontsize=$SIZE:fontcolor=0x191419:x=$CX:y=$MID-(ascent-descent)/2:enable='gte(t,$T+$REST)'[v]" \
  -map '[v]' -map '0:a?' -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -movflags +faststart game.mp4
echo "wrote game.mp4"
ffprobe -v error -show_entries format=duration,size -of default=nw=1 game.mp4
