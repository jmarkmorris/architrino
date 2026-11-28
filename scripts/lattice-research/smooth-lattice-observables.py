"""Reduce matched finite trajectories, independently cross-check EOM states, and plot."""
import argparse
import json
from pathlib import Path

import numpy as np


def frame(path):
    rows=np.loadtxt(path,delimiter=",",skiprows=1,ndmin=2)
    n=1+int(np.max(rows[:,1])); blocks=len(rows)//n
    rows=rows[:blocks*n].reshape(blocks,n,-1)
    np.testing.assert_array_equal(rows[:,:,1],np.broadcast_to(np.arange(n),rows[:,:,1].shape))
    times=rows[:,0,0]
    assert np.all(rows[:,:,0]==times[:,None])
    return times,rows[:,:,3:6],rows[:,:,6:9]


def rms(data):
    return np.sqrt(np.mean(np.sum(data**2,axis=-1),axis=-1))


def index_time(t,z):
    k=int(np.argmin(abs(t-z)))
    if abs(t[k]-z)>1e-9:raise KeyError((z,t[k]))
    return k


def compared(base,trial):
    t,x,v=base;tt,y,w=trial
    n=min(len(t),len(tt));np.testing.assert_allclose(t[:n],tt[:n],rtol=0,atol=1e-12)
    return t[:n],y[:n]-x[:n],w[:n]-v[:n]


def summaries(root):
    out={"finite":[],"engine":[],"panel":[]}
    for n in (3,4,5,6,7):
      for astr in (".5","1","2"):
        stem=f"free-n{n}-a{astr}"; file=root/f"{stem}-rest-h.03125.csv"
        if not file.exists():continue
        base=frame(file);t,x,v=base
        radii=np.linalg.norm(x[0],axis=-1);unique=np.unique(np.round(radii,10))
        for kind in ("compact","affine","uniform"):
            trialfile=root/f"{stem}-{kind}-h.03125.csv"
            if not trialfile.exists():continue
            trial=frame(trialfile); T,dx,dv=compared(base,trial)
            cofile=root/f"{stem}-{kind}-h.0625.csv";coarsebase=root/f"{stem}-rest-h.0625.csv"
            refined=None
            if cofile.exists() and coarsebase.exists():
                tc,dd,ww=compared(frame(coarsebase),frame(cofile));k=min(len(tc),len(T))-1
                refined=dict(t=float(T[k]),rmsDx=float(rms(dx[k]-dd[k])),rmsDv=float(rms(dv[k]-ww[k])))
            for tt in [.5,1,2,3,4,6,8,10]:
                if tt>T[-1]:continue
                k=index_time(T,tt)
                row=dict(n=n,spacing=float(astr),prep=kind,t=tt,rmsDx=float(rms(dx[k])),
                         rmsDv=float(rms(dv[k])),centerDx=float(np.linalg.norm(dx[k,np.argmin(radii)])),
                         outerDx=float(rms(dx[k,np.isclose(radii,unique[-1])])),
                         baselineRms=float(rms(x[k])),baselinePeakSpeed=float(np.max(np.linalg.norm(v[k],axis=-1))),
                         shellDx=[float(rms(dx[k,np.isclose(radii,r)])) for r in unique],
                         shellRadius=unique.tolist(), stepDifference=refined)
                out["finite"].append(row)
    for file in sorted(root.glob("free-engine-*-t*-h*.json")):
        j=json.loads(file.read_text());tag="rest" if j["prep"]=="bump" else j["prep"]
        f=root/f"free-n3-a1-{tag}-h.03125.csv"
        if not f.exists():continue
        t,x,v=frame(f)
        if j["end"]>t[-1]:continue
        k=index_time(t,j["end"]);xx=np.array([p["position"] for p in j["final"]]);vv=np.array([p["velocity"] for p in j["final"]])
        out["engine"].append(dict(prep=tag,t=j["end"],h=j["step"],maxPosition=float(np.max(np.abs(xx-x[k]))),
                                  maxVelocity=float(np.max(np.abs(vv-v[k]))),initialRowError=j["error"]))
    for file in sorted(root.glob("panel-n3-*-h*.csv")):
        t,x,v=frame(file); parts=file.stem.split("-");astr=parts[2][1:];tag=parts[3];h=float(parts[4][1:])
        out["panel"].append(dict(prep=tag,a=float(astr),h=h,last=float(t[-1]),
                                 radius=float(rms(x[-1])), peakSpeed=float(np.max(np.linalg.norm(v[-1],axis=-1)))))
    return out


def main():
    p=argparse.ArgumentParser();p.add_argument("--root",type=Path,default=Path(".local-data/smooth-six-hour/lattice"))
    p.add_argument("--control",action="store_true");opt=p.parse_args()
    if opt.control:
        t,x,v=frame(opt.root/"finite-isolated-control.csv")
        np.testing.assert_allclose(x[:,0], t[:,None]*np.array([1.,2.,3.])[None,:]/np.sqrt(14)*.125,atol=1e-14)
        np.testing.assert_allclose(rms(v),np.repeat(.125,len(t)),atol=1e-14)
        print("Affine single-site frame extraction and RMS controls passed.");return
    summary=summaries(opt.root)
    (opt.root/"finite-lattice-observables.json").write_text(json.dumps(summary,indent=1))
    print({k:len(v) for k,v in summary.items()})


if __name__=="__main__":
    main()
