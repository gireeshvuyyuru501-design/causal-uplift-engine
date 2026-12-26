import math, random, statistics, hashlib, json, sqlite3, tempfile, pathlib, collections, time, heapq, re, itertools, hmac
from statistics import mean, median

def result(metrics, chart, points, columns, rows, note):
    return dict(metrics=metrics, chart=chart, points=points, columns=columns, rows=rows, note=note)
def pct(x): return f'{100*x:.1f}%'
def f(x): return f'{x:.3f}'
def mae(a,b): return mean(abs(x-y) for x,y in zip(a,b))
def accuracy(a,b): return mean(x==y for x,y in zip(a,b))
def sigmoid(x): return 1/(1+math.exp(-max(-30,min(30,x))))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def percentile(a,q): return sorted(a)[min(len(a)-1,max(0,math.ceil(q*len(a))-1))]

def run(s):
    r=random.Random(151);rows=[];points=[]; effects=[]; n=250+s*80
    for group in range(5):
        t=[];c=[];eff=.035+.065*group
        for i in range(n):
            y=int(r.random()<.28+group*.035+(eff if i%2 else 0));(t if i%2 else c).append(y)
        delta=mean(t)-mean(c);effects.append(delta);rows.append((f'S{group+1}',len(t),len(c),pct(mean(c)),pct(mean(t)),round(delta*100,2)));points.append((f'S{group+1}',100*mean(c),100*mean(t)))
    assert all(-1<=v<=1 for v in effects)
    return result([('Randomized rows',str(n*5),'Balanced alternating assignment'),('Mean segment uplift',f'{100*mean(effects):.1f} pp','Treatment minus control'),('Best segment',f'S{effects.index(max(effects))+1}','Estimated heterogeneous effect'),('Largest lift',f'{100*max(effects):.1f} pp','Synthetic experiment')],('Conversion (%) by segment','Control','Treatment'),points,['Segment','Treated','Control n','Control rate','Treatment rate','Uplift pp'],rows,'Difference-in-means on randomized synthetic data. No observational causal identification, EconML or DoWhy.')
