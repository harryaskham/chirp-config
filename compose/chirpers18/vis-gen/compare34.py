"""Resolve AAC entry transients without changing audio or picture.
Report the short-window argmax even when it differs from the track delay.
"""
import sys,hashlib,subprocess,json
from pathlib import Path
import numpy as np
m=Path("borrowed-fair.mp4")
a=json.load(open("borrowed-fair.json"))
assert a["film_sha"]==hashlib.sha256(m.read_bytes()).hexdigest()
raw=sys.stdin.buffer.read()
assert hashlib.sha256(raw).hexdigest()==a["source_sha"]
y=subprocess.check_output(["ffmpeg","-nostdin","-v","error","-xerror","-threads","1","-i",str(m),"-vn","-f","s16le","-"])
assert len(raw)==len(y)
x=np.frombuffer(raw,"<i2").reshape(-1,2).astype(float)
z=np.frombuffer(y,"<i2").reshape(-1,2).astype(float)
def corr(a,b):
    return float((a@b)/np.sqrt((a@a)*(b@b)))
def probe(at,n,k):
    lags=list(range(-1,2))
    xk=x[:,k] if k<2 else x
    zk=z[:,k] if k<2 else z
    c=[corr(xk[at:at+n].ravel(),zk[at+lag:at+n+lag].ravel()) for lag in lags]
    return [at,n,k,lags[int(np.argmax(c))],*[round(q,10) for q in c+[max(c)-sorted(c)[-2]]]]
for k in range(2):
    c=[corr(x[:9600,k],z[i:9600+i,k]) for i in range(5)]
    print("exact start 9600 incl transient",k,np.argmax(c),c)
for at,n in [(1,9599),(4,9596),(4,23996),(4,47996),(4,95996),(1024,8576),(2048,7552),(700000,36000),(4,len(z)-8)]:
    for k in range(3):
        print(*probe(at,n,k))
