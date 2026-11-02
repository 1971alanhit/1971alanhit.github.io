with open(r'C:\Users\Administrator\.openclaw\workspace\build_pptx.py', 'rb') as f:
    data = f.read()
bad = b'\u5客\u5668'
good = b'\u5bb6\u5668'
data = data.replace(bad, good)
with open(r'C:\Users\Administrator\.openclaw\workspace\build_pptx.py', 'wb') as f:
    f.write(data)
print('fixed')
