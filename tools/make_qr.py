# -*- coding: utf-8 -*-
import qrcode
import sys

url = sys.argv[1]
out = sys.argv[2]
img = qrcode.make(url)
img = img.resize((520, 520))
img.save(out)
print('saved', out, img.size)
