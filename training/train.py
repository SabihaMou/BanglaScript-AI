"""Train only on verified class mappings. Never guess folder ID -> Bengali character."""
import argparse, json, random, sys
from pathlib import Path
import numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, classification_report, confusion_matrix
import joblib
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from backend.app import preprocess

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--data',required=True,help='Directory containing numeric class folders')
    p.add_argument('--mapping',required=True,help='JSON mapping verified class folder IDs to Bengali Unicode characters')
    p.add_argument('--limit-per-class',type=int,default=500)
    p.add_argument('--seed',type=int,default=42)
    p.add_argument('--output',default=str(ROOT/'models/model.joblib'))
    a=p.parse_args()
    if a.limit_per_class<10: p.error('limit-per-class must be at least 10')
    labels=json.loads(Path(a.mapping).read_text(encoding='utf-8'))
    if not labels or any(not isinstance(v,str) or not v.strip() or v==k for k,v in labels.items()): p.error('Mapping must contain verified nonnumeric Bengali labels')
    rng=random.Random(a.seed); X=[]; y=[]; skipped=0
    for key in sorted(labels):
        folders=[d for d in Path(a.data).rglob(key) if d.is_dir() and d.name==key]
        if len(folders)!=1: p.error(f'Expected exactly one directory for class {key}; found {len(folders)}')
        paths=[x for x in folders[0].iterdir() if x.suffix.lower() in ('.png','.jpg','.jpeg','.bmp')]
        rng.shuffle(paths)
        for f in paths[:a.limit_per_class]:
            try:
                with Image.open(f) as im: X.append(preprocess(im).reshape(-1)); y.append(key)
            except (OSError,ValueError): skipped+=1
    if len(set(y))<2 or min(y.count(c) for c in set(y))<10: p.error('Need at least two classes with 10 valid samples each')
    X=np.asarray(X,dtype=np.uint8); y=np.asarray(y)
    # Fixed held-out split; no test samples are used in training.
    xt,xv,yt,yv=train_test_split(X,y,test_size=.2,random_state=a.seed,stratify=y)
    clf=make_pipeline(StandardScaler(),LogisticRegression(max_iter=250,solver='lbfgs'))
    clf.fit(xt,yt); pred=clf.predict(xv)
    evaluation={'accuracy':float(accuracy_score(yv,pred)),'macro_f1':float(f1_score(yv,pred,average='macro')),'train_count':len(xt),'test_count':len(xv),'skipped':skipped,'seed':a.seed,'split':'stratified image-level random; not writer-independent'}
    out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True)
    joblib.dump({'pipeline':clf,'labels':labels,'dataset':'BanglaLekha-Isolated (user-supplied)','evaluation':evaluation},out)
    artifacts=ROOT/'artifacts'; artifacts.mkdir(exist_ok=True)
    (artifacts/'metrics.json').write_text(json.dumps(evaluation,indent=2),encoding='utf-8')
    (artifacts/'classification_report.json').write_text(json.dumps(classification_report(yv,pred,output_dict=True,zero_division=0),indent=2),encoding='utf-8')
    (artifacts/'confusion_matrix.json').write_text(json.dumps({'classes':list(clf.classes_),'matrix':confusion_matrix(yv,pred,labels=clf.classes_).tolist()},ensure_ascii=False),encoding='utf-8')
    print(json.dumps(evaluation,indent=2))
if __name__=='__main__': main()
