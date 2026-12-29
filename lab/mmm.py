"""Small geo-panel MMM. Run with Python 3.10+ and NumPy. No network."""
import argparse, csv, json
from datetime import date,timedelta
from pathlib import Path
import numpy as np

MEDIA=['search','social','jobs','partnerships']
def write(path,rows):
    with open(path,'w',encoding='utf8',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0]);out.writeheader();out.writerows(rows)

def stock(x,d):
    result=x.astype(float).copy()
    for i in range(1,len(x)):
        result[i]+=d*result[i-1]
    return result

def simulate():
    rng=np.random.default_rng(42)
    rows=[]
    for i in range(12):
        t=np.arange(130)
        w=2*np.pi*t/52
        demand=rng.normal(size=len(t))
        spend=np.round(rng.lognormal(10.2,.65,(len(t),4))*(.8+i/25))
        a=stock(spend,np.array([.15,.42,.3,.2]))
        lift=a/(a+[32000,52000,46000,40000])@[45,37,29,17]
        outcome=65+5*i+8*np.sin(w)+3*np.cos(w)+.09*t+6*demand+lift+rng.normal(0,4,len(t))
        for k in t:
            rows.append(dict(geo=f'G{i+1:02}',week=str(date(2023,1,2)+timedelta(weeks=int(k))),
                        demand=round(demand[k],5),activations=round(outcome[k]),**dict(zip(MEDIA,spend[k].astype(int).tolist()))))
    return rows

def fit(rows):
    geos=sorted({r['geo'] for r in rows})
    dates=sorted({date.fromisoformat(r['week']) for r in rows})
    T=len(dates)
    if T<78 or not geos or any(b-a!=timedelta(days=7) for a,b in zip(dates,dates[1:])):
        raise ValueError('This demo requires at least 78 consecutive weeks.')
    data={(r['geo'],date.fromisoformat(r['week'])):r for r in rows}
    if len(data)!=len(rows) or len(data)!=len(geos)*T:
        raise ValueError('Supply one row per geo and week with identical date coverage.')
    grid=[data[g,d] for g in geos for d in dates]
    arr=np.array([[float(r[k]) for k in MEDIA+['activations','demand']] for r in grid])
    if not np.isfinite(arr).all() or (arr[:,:5]<0).any(): raise ValueError('Invalid data')
    spend=arr[:,:4].reshape(len(geos),T,4)
    t=np.tile(np.arange(T),len(geos)); y=arr[:,4]
    X=np.column_stack([np.repeat(np.eye(len(geos)),T,axis=0),t/T,np.sin(2*np.pi*t/52),np.cos(2*np.pi*t/52),arr[:,5]])
    train=t<T-26; val=(t>=T-26)&(t<T-13); hold=t>=T-13
    def wape(pred,idx):
        den=y[idx].sum()
        if den<=0:raise ValueError('No outcome in evaluation window')
        return float(np.abs(y[idx]-pred[idx]).sum()/den)
    def model(d,m,mask):
        a=np.vstack([stock(group,d) for group in spend])
        half=a[mask].mean(axis=0)*m
        if (half<=0).any() or (a[mask].std(axis=0)==0).any(): raise ValueError('No variation')
        hill=a/(a+half)
        design=np.column_stack([X,hill])
        b=np.linalg.lstsq(design[mask],y[mask],rcond=None)[0]
        return design@b,b[-4:],half,hill
    # Tune common carryover and half-saturation multiplier only on validation.
    err,d,m=min((wape(model(d,m,train)[0],val),d,m) for d in [0,.15,.3,.45,.6,.75] for m in [.5,.8,1,1.3,1.8])
    pred,b,half,hill=model(d,m,~hold)
    baseline=X@np.linalg.lstsq(X[~hold],y[~hold],rcond=None)[0]
    report=dict(geos=len(geos),weeks=T,holdout=str(dates[-13]),end=str(dates[-1]),wape=wape(pred,hold),
                baseline=wape(baseline,hold),decay=d,multiplier=m,validation=err,condition=float(np.linalg.cond(np.corrcoef(hill[~hold].T))))
    media=[]
    for i,name in enumerate(MEDIA):
        contribution=float((hill[hold,i]*b[i]).sum())
        cost=float(arr[hold,i].sum())
        media.append(dict(channel=name,coefficient=float(b[i]),half_stock=float(half[i]),spend=cost,modeled_effect=contribution,
                        cost_per_modeled_activation=cost/contribution if contribution>0 else None))
    actual=[]
    for u in range(T-13,T):
        mask=t==u
        actual.append(dict(week=str(dates[u]),actual=float(y[mask].sum()),prediction=float(pred[mask].sum()),baseline=float(baseline[mask].sum())))
    return dict(report=report,media=media,weekly=actual)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--input',type=Path,help='Private weekly CSV. Output is written to a new directory.')
    parser.add_argument('--out',type=Path,default=Path('demo'))
    args=parser.parse_args()
    if args.input:
        if args.out==Path('demo') or args.out.exists():parser.error('Use --out NEW_PRIVATE_DIRECTORY')
        with args.input.open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
    else:rows=simulate()
    results=fit(rows)
    results['mode']='user input' if args.input else 'synthetic'
    args.out.mkdir(parents=True,exist_ok=True)
    if not args.input:write(args.out/'synthetic.csv',rows)
    for k in ['weekly','media']:write(args.out/(k+'.csv'),results[k])
    (args.out/'results.json').write_text(json.dumps(results,indent=2,allow_nan=False),encoding='utf8')
    print(results['report'])
