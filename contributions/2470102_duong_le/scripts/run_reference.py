"""Run reference case only. No official submission produced."""
import json,hashlib,csv
from pathlib import Path
import sys

# Paths adapted for the repository layout; numerical code is unchanged.
R=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'src'))
import numpy as np, networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from solver_reference import *
# Exact source mapping and loader, taken from teacher notebook (code is extracted below).
exec((R/'src'/'SOURCE_LOADER.py').read_text(encoding='utf-8'))
G,y=get_problem('2470102',R/'notebooks'/'public_cases.json');cases=json.loads((R/'notebooks'/'public_cases.json').read_text())['cases'];cid=assign_mssv_to_case('2470102',cases);positions=nx.get_node_attributes(G,'pos'); B,w,L=graph_matrices(G,y)
assert cid=='20260003';assert len(y)==32 and len(w)==77
assert np.allclose(L,L.T) and np.allclose(L@np.ones(len(y)),0) and np.linalg.eigvalsh(L)[0]>=-1e-10
X={'RAW':y}; report={};hist={}
for m,(lam,delta) in CONFIG.items():
    x,info=solve_ref(m,y,B,w,L,lam,delta); assert info['converged'] and np.isfinite(x).all(); X[m]=x; hist[m]=info.pop('history'); report[m]={**info,'lambda':lam,'delta':delta if m=='M3' else None,'energy':float(x@L@x),'rms_change':float(np.sqrt(np.mean((x-y)**2))),'mae_change':float(np.mean(abs(x-y))),'objective':objective(m,x,y,B,w,L,lam,delta)}
    assert report[m]['objective']<=objective(m,y,y,B,w,L,lam,delta)+1e-6
assert abs(X['M1'].sum()-y.sum())<1e-9 and min(X['M1'])>=min(y)-1e-9 and max(X['M1'])<=max(y)+1e-9
# 3-node analytical crosscheck
b=np.array([[1,-1,0],[0,1,-1.]]); w0=np.ones(2); l=b.T@b; yt=np.array([0.,6.,0.]); exact={'M1':[1.5,3,1.5],'M2':[0,.5,0],'M3':[.5,1,.5],'M4':[1,4,1]}
for m,t in exact.items():
    x,info=solve_ref(m,yt,b,w0,l,1,1);assert info['converged'] and np.allclose(x,t,atol=2e-5),(m,x,info)
    x,_=solve_ref(m,yt,b,w0,l,0,1);assert np.allclose(x,yt)
# independently check GD M1 on mapped graph, educational direct comparison
lam=.5; H=np.eye(len(y))+lam*L; step=1/np.linalg.eigvalsh(H)[-1];x=y.copy();h=[]
for k in range(10000):
    h.append(objective('M1',x,y,B,w,L,lam,.5));g=H@x-y
    if np.linalg.norm(g,np.inf)<1e-8:break
    x-=step*g
assert np.allclose(x,X['M1'],atol=1e-7);hist['M1_GD']=h
report['M1']['gd_iterations']=k
out={'case_id':cid,'reference_mssv':'2470102','n':len(y),'edges':len(w),'weight_min':float(min(w)),'weight_max':float(max(w)),'raw_energy':float(y@L@y),'models':report,'note':'Observed case, hidden truth unknown. RMS change is not scoring RMSE.'};(R/'results'/'REFERENCE_RESULTS.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
with (R/'results'/'REFERENCE_PREDICTIONS_NOT_SUBMISSION.csv').open('w',newline='') as f:
 wr=csv.writer(f);wr.writerow(['node_id','observed_y','M1','M2','M3','M4']);wr.writerows(zip(range(len(y)),*(X[k] for k in ['RAW','M1','M2','M3','M4'])))
P=R/'figures';P.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(1,2,figsize=(10,4.4),layout='constrained');lo=min(min(v) for v in X.values());hi=max(max(v) for v in X.values())
for a,key,title in zip(ax,['RAW','M3'],['Quan sát y','Huber M3 (tham khảo)']):
 nx.draw_networkx_edges(G,positions,ax=a,alpha=.3);nodes=nx.draw_networkx_nodes(G,positions,node_color=X[key],vmin=lo,vmax=hi,cmap='viridis',node_size=160,ax=a);nx.draw_networkx_labels(G,positions,font_size=7,ax=a);a.set_title(title);a.axis('off')
fig.colorbar(nodes,ax=ax,shrink=.8,label='Giá trị tín hiệu');fig.suptitle('Case 20260003 — cùng thang màu, không có tín hiệu thật');fig.savefig(P/'08_case_network.png',dpi=170);plt.close(fig)
fig,ax=plt.subplots(figsize=(10,4),layout='constrained');
for key,v in X.items():ax.plot(range(len(y)),v,label=key,marker='o',ms=2.7,alpha=.85)
ax.set(xlabel='node_id (không phải khoảng cách không gian)',ylabel='Giá trị',title='Quan sát và nghiệm bốn mô hình — case tham khảo');ax.legend(ncol=5);ax.grid(alpha=.2);fig.savefig(P/'09_signals.png',dpi=170);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4),layout='constrained');
for key in ['M1_GD','M2','M3','M4']:
 a=np.array(hist[key]);gap=np.maximum(np.abs(a-a[-1]),1e-12);ax.semilogy(range(len(a)),gap,label=key)
ax.set(xlabel='Vòng lặp',ylabel='|J(k) − J(cuối)|',title='Diễn biến giá trị mục tiêu (không phải chứng nhận hội tụ)');ax.legend();ax.grid(alpha=.2);fig.savefig(P/'10_convergence.png',dpi=170);plt.close(fig)
import pandas as pd
f=pd.read_csv(R/'results'/'TRAIN_GRID.csv'); g=f[(f.model=='M3_Huber_Lap') & (f.lam>0)].pivot(index='delta',columns='lam',values='mean_rmse');fig,ax=plt.subplots(figsize=(9,4),layout='constrained');im=ax.imshow(g.values,aspect='auto',cmap='viridis_r');ax.set_xticks(range(len(g.columns)),[str(v) for v in g.columns]);ax.set_yticks(range(len(g.index)),[str(v) for v in g.index]);ax.set(xlabel='λ',ylabel='δ',title='Huber: RMSE trung bình TRAIN V2.1 (96 mô phỏng)');fig.colorbar(im,ax=ax);
for i in range(len(g.index)):
 for j in range(len(g.columns)):ax.text(j,i,f'{g.values[i,j]:.3f}',ha='center',va='center',fontsize=8,color='white' if g.values[i,j]>(g.values.min()+g.values.max())/2 else 'black')
fig.savefig(P/'11_train_heatmap.png',dpi=170);plt.close(fig)
print(json.dumps(out,indent=2));print('PASS: four case solves, four exact examples, four lambda=0, M1 GD, graph checks')
