import re,glob,json,os
games=['water-sort','gem-match','2048','retroban']
def row(p,v,t): return 2+games.index(p)*10+(0 if v=='a' else 5)+(t-1)
out=[]
for f in sorted(glob.glob('/home/claude/logs/*.md')):
    id=os.path.basename(f)[:-3]; m=re.match(r'(.+)_([ab])_trial(\d)',id); p,v,t=m.group(1),m.group(2),int(m.group(3))
    s=open(f).read()
    def g(k):
        r=re.findall(rf'^\**{k}\**:\s*\**\s*(\d+)',s,re.M); return int(r[-1]) if r else None
    out.append((id,row(p,v,t),g('ENGAGEMENT'),g('FUNCTIONALITY'),g('CONTINUE PLAYING')))
for o in out: print(*o)
