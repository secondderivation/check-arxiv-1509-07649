# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == 'ede42ce9e77ca9f20400b39f161dd650131707e3b0efa0db258c5272ccf9aac9', 'input fingerprint')
data = json.loads(raw)
check(len(data['rows'])==118,'row count')
for n,row in enumerate(data['rows'],1):
    sig,ap,eff,central=map(float,row)
    check(abs(sig*(eff/(2*ap))**(-.04)-central)<=.5,f'row {n}')
print('118 central dispersions within 0.5 km/s')
print('PASS: selected summary calculations')
