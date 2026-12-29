import pandas as pd,numpy as np
POS='admiration amusement approval caring desire excitement gratitude joy love optimism pride relief'.split()
NEG='anger annoyance disappointment disapproval disgust embarrassment fear grief nervousness remorse sadness'.split()
AMB='confusion curiosity realization surprise'.split(); EMO=sorted(POS+NEG+AMB)+['neutral']
def load():
    d=pd.concat([pd.read_csv(f'data/go{i}.csv') for i in(1,2,3)],ignore_index=True)
    d['pos']=d[POS].max(axis=1); d['neg']=d[NEG].max(axis=1); d['amb']=d[AMB].max(axis=1); d['val']=d.pos-d.neg; d['unclear']=d.example_very_unclear.astype(int); return d
