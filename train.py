"""Generate a self-contained nearest-centroid lesson and check its predictions."""
import json
from pathlib import Path
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neighbors import NearestCentroid
from sklearn.metrics import confusion_matrix

x,y=load_digits(return_X_y=True)
train,test=train_test_split(np.arange(len(y)),test_size=.25,stratify=y,random_state=23)
assert set(train).isdisjoint(test)
model=NearestCentroid().fit(x[train],y[train])
centers=model.centroids_.round(6)
distances=((x[test,None,:]-centers)**2).sum(axis=2)
pred=distances.argmin(axis=1)
assert np.array_equal(pred,model.predict(x[test]))
cm=confusion_matrix(y[test],pred)
assert cm.sum()==len(test)
print('Train',len(train),'Test',len(test),'Correct',cm.trace(),'Accuracy',cm.trace()/len(test))
print(cm)
examples=[]
for digit in range(10):
    for correct in (True,False):
        idx=np.flatnonzero((y[test]==digit)&((pred==digit)==correct))
        if len(idx):
            if digit==1 and not correct: idx=idx[pred[idx]==2]
            i=idx[0]
            examples.append([digit,int(pred[i]),x[test[i]].astype(int).tolist()])
payload=dict(centers=centers.tolist(),examples=examples,matrix=cm.tolist())
Path('index.html').write_text(Path('template.html').read_text().replace('MODEL_HERE',json.dumps(payload)))
