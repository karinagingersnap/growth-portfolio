from mmm import simulate,fit,stock
import numpy as np
assert np.allclose(stock(np.array([100,0,0]),.5),[100,50,25])
r=simulate()
s=fit(r)
assert len(r)==1560 and len(s['weekly'])==13
assert 0<s['report']['wape']<s['report']['baseline']
assert all(x['modeled_effect']>0 for x in s['media'])
for bad in [r[1:],r+[r[0]]]:
    try: fit(bad)
    except ValueError: pass
    else: raise AssertionError('Malformed panel accepted')
print('Model validation passed')
