#!/usr/bin/env python3
"""Control the game browser. Usage:
  ctl.py PORT open URL
  ctl.py PORT click X Y        (pixel coordinates in the 800x700 screenshot)
  ctl.py PORT key "ArrowLeft ArrowUp"   (space-separated key names, pressed in order)
  ctl.py PORT type TEXT
  ctl.py PORT scroll DY        (positive = down)
  ctl.py PORT wait SECONDS
  ctl.py PORT shot             (just take a screenshot)
  ctl.py PORT quit
Each command prints the path of a new screenshot taken after the action; view it with the Read tool."""
import sys, json, urllib.request
port=sys.argv[1]; c=sys.argv[2]; a={'cmd':c}
if c=='open': a['url']=sys.argv[3]
elif c=='click': a['x'],a['y']=float(sys.argv[3]),float(sys.argv[4])
elif c=='key': a['keys']=sys.argv[3]
elif c=='type': a['text']=sys.argv[3]
elif c=='scroll': a['dy']=float(sys.argv[3])
elif c=='wait': a['s']=sys.argv[3]
r=urllib.request.Request(f'http://127.0.0.1:{port}',data=json.dumps(a).encode(),method='POST')
print(urllib.request.urlopen(r,timeout=90).read().decode())
