# -*- coding: utf-8 -*-
"""MP3 → WAV (16kHz/24kHz mono PCM)，供微信语音条使用
用法: py -3.11 mp3_to_wav.py <输入.mp3> <输出.wav> [采样率]
"""
import sys
import av

inp = sys.argv[1]
outp = sys.argv[2]
rate = int(sys.argv[3]) if len(sys.argv) > 3 else 24000

container = av.open(inp)
stream = container.streams.audio[0]

resampler = av.AudioResampler(format='s16', layout='mono', rate=rate)

out = av.open(outp, 'w')
out_stream = out.add_stream('pcm_s16le', rate=rate)
out_stream.layout = 'mono'

frames = 0
for frame in container.decode(stream):
    for rf in resampler.resample(frame):
        rf.pts = None
        for packet in out_stream.encode(rf):
            out.mux(packet)
        frames += 1

for packet in out_stream.encode(None):
    out.mux(packet)

out.close()
container.close()
print(f'frames={frames} rate={rate}')
