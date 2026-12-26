"""Recreate Figures 3, 4 and 9 from the released IEEE 57-bus records.

Run python scripts/plot_results.py from the project root. The script writes
PDFs and PNGs to generated/ under the working directory. Input records remain
unchanged. The plots reuse the original plotting routines, with two changes
to the inputs. Figure 4 reads the line 32 comparison from the public CSV.
Figure 9 checks the first trial against the original rows in the combined
deadline summary. Matplotlib 3.11.1 produced the manuscript PDFs.
"""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D


DATA = Path(__file__).resolve().parents[1] / "data"
TEAL, BLUE, ORANGE, GREY, PLUM = "#00736a", "#214965", "#b65718", "#687580", "#77478a"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8.5, "axes.labelcolor": "#293947",
    "axes.edgecolor": "#768692", "axes.spines.top": False, "axes.spines.right": False,
    "axes.titleweight": "bold", "axes.titlesize": 9.4, "axes.titlelocation": "left",
    "axes.axisbelow": True, "xtick.color": "#344855", "ytick.color": "#344855",
    "pdf.fonttype": 42, "legend.frameon": False, "savefig.facecolor": "white",
})


def records(name):
    with (DATA / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


def legend(axes, handles, columns):
    axes.set_axis_off()
    return axes.legend(handles=handles, loc="center", ncol=columns, fontsize=7.8,
                       borderpad=0, columnspacing=1.5, handlelength=2,
                       handletextpad=.45, labelspacing=.55)


def save(fig, panels, legends, output):
    # Deliberately keep the legend boxes completely outside all data axes.
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    boxes = [item.get_window_extent(renderer) for item in legends]
    for ax in panels:
        if not all(fig.bbox.contains(x, y) for x, y in ax.get_tightbbox(renderer).get_points()):
            raise ValueError(f"Plot labels outside figure in {output}")
    for i, box in enumerate(boxes):
        for ax in panels:
            if box.overlaps(ax.get_tightbbox(renderer)):
                raise ValueError(f"Legend overlaps plot or axis labels in {output}")
        if any(box.overlaps(other) for other in boxes[i + 1:]):
            raise ValueError(f"Neighboring legends overlap in {output}")
        if not all(fig.bbox.contains(x, y) for x, y in box.get_points()):
            raise ValueError(f"Legend outside figure in {output}")
    fig.savefig(output.with_suffix(".pdf"), metadata={"CreationDate": None})
    fig.savefig(output.with_suffix(".png"), dpi=240)
    plt.close(fig)


from matplotlib.ticker import StrMethodFormatter
from matplotlib.patches import Patch
INK="#18384b"
LIGHT="#e0e9ed"
plt.rcParams.update({"axes.titlesize":9.3, "axes.titlecolor":INK, "axes.titlepad":7, "xtick.labelsize":8,"ytick.labelsize":8,"axes.linewidth":.7,"xtick.major.size":3,"ytick.major.size":3})
def handle(c,l,m="o",ls="",sz=5):
    return Line2D([],[],ls=ls, marker=m,color=c,lw=1.5,ms=sz,label=l)
def values(rows,k):return np.array([float(r[k]) for r in rows])
def panels(w,h,widths,heights=(1,.17)):
    fig=plt.figure(figsize=(w,h),layout='constrained')
    grid=fig.add_gridspec(len(heights),len(widths),height_ratios=heights,width_ratios=widths)
    return fig,grid
def work_and_bounds(out):
    """Fig. 3. Plot the ablation over 104 comparisons and the timing study over 22 states."""
    data=records("factorial_summary.csv")
    times=records("timing_states.csv")
    assert len(data)==16 and len(set(r["seed"] for r in times))==len(times)==22
    fig,g=panels(8.25,3.30,[1.03,1],(1,.23))
    a,b=[fig.add_subplot(g[0,i]) for i in range(2)]
    keys=[]
    x=np.arange(4)
    for use,mode,name,c,sty,mark in [('False','joint','Resolved only · shared',ORANGE,'-','^'),('False','separate','Resolved only · separate',GREY,'--','x'),('True','joint','Island bounds · shared',TEAL,'-','o'),('True','separate','Island bounds · separate',BLUE,'--','s')]:
        rs=sorted([r for r in data if (r['physical'],r['setting'])==(use,mode)],key=lambda r:int(r['cap']))
        assert [int(r['cap']) for r in rs]==[64,256,1024,4096] and all(int(r['total'])==104 for r in rs)
        y=values(rs,'median_width')
        if mode=='joint':
            if use=='False':hi=y
            else:
                a.fill_between(x,y,hi,color="#e3f1ef",zorder=0)
                assert [int(r["decisions"]) for r in rs]==[0,0,11,47]
        line,=a.plot(x,y,label=name,color=c,ls=sty,lw=1.6,marker=mark,ms=7.1 if mark=='^' else 4.8,mfc='white' if mark=='^' else c)
        keys.append(line)
    a.set(xticks=x,xticklabels=["64","256","1,024","4,096"],ylim=(0,1900),yticks=[0,400,800,1200,1600],xlabel="Event expansions per alternative",ylabel="Median interval width (MW)",title="(a) Uncertainty in additional unserved load")
    a.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    a.grid(axis="y",color=LIGHT,lw=.6)
    a.annotate('',(2,hi[2]-48),(2,y[2]+58),arrowprops={'arrowstyle':'<->','lw':1.1,'color':TEAL})
    a.text(1.91,720,'Island supply\nconstraints',color=TEAL,fontsize=8,ha='right',va='center')
    metrics=['First decision','Last decision','CPU time','Expansions','Elapsed time','All above (11)','Mixed (6)','All within (5)']
    b.axhspan(4.6,7.56,color="#eef6f6",lw=0)
    b.axhline(4.6,color="#aac8c5",lw=.7)
    b.axvline(0,color=BLUE,lw=.8)
    for i,m in enumerate(['first','last','cpu','steps','wall','all above','mixed','all within']):
        v=values(times,m+'_saved_pct') if i<5 else values([r for r in times if r['profile']==m],'wall_saved_pct')
        if i>=5:assert len(v)==[11,6,5][i-5]
        lo,median,hi=np.percentile(v,[25,50,75])
        b.hlines(i,lo,hi,color='#81b1b5',lw=3)
        b.scatter(np.sort(v),i+np.linspace(-.18,.18,len(v)),s=12,facecolor='#88a5b5',edgecolor='white',linewidth=.35,zorder=2)
        b.scatter(median,i,s=27,marker='D',facecolor=TEAL,edgecolor="white",lw=.55,zorder=3)
        if i>=5:b.text(93,i,('<0.1%' if 0<median<.05 else f'{median:.1f}%'),color=TEAL,ha='right',va='center',fontsize=7.8,weight='bold')
    b.set(yticks=range(8),yticklabels=metrics,xlim=(-14,95),xticks=[0,20,40,60,80],ylim=(7.6,-.65),xlabel="Reduction relative to completion (%)",title="(b) Stopping at classification")
    b.grid(axis='x',color=LIGHT,lw=.6)
    key1=legend(fig.add_subplot(g[1,0]),keys,2)
    key2=legend(fig.add_subplot(g[1,1]),[handle('#88a5b5','State'),handle(TEAL,'Median','D'),Line2D([],[],color='#81b1b5',lw=3,label='Interquartile range'),Patch(facecolor='#eef6f6',edgecolor='#aac8c5',label='Elapsed time by group')],2)
    print("Fig. 3. At 1,024 shared-setting expansions, decisions with and without island bounds:",
          {r['physical']: int(r['decisions']) for r in data if r['cap']=='1024' and r['setting']=='joint'})
    save(fig,[a,b],[key1,key2],out/'work_and_bounds')

def shared_settings(out):
    """Fig. 4. Compare three aggregation rules and the losses at one common maximizer."""
    r=[s for s in records('setting_bounds.csv') if s['profile']=='equal']
    point = records("ieee57-line3.csv")
    if len(point) != 7 or len({(q["seed"], q["theta1"], q["theta2"]) for q in point}) != 1:
        raise ValueError("Expected seven contingencies at a single common setting.")
    match, = [q for q in r if q["seed"] == point[0]["seed"]
              and q["alternative"] == "no_switch" and q["proposal"] == "open_32"
              and q["observed"] == "3"]
    case = dict(at_peak=values(point, "difference_at_common_setting_MW"),
                max_by_outage=values(point, "individual_maximum_MW"),
                outages=[int(q["subsequent_outage"]) for q in point])
    z=np.stack([values(r,k) for k in ['separate','two','shared']],axis=1)
    assert len(z)==104 and np.all(np.diff(z,axis=1)<1e-7)
    assert list((z<=50).sum(0))==[0,7,36]
    ex=[float(match[k]) for k in ['separate','two','shared']]
    assert np.allclose([np.mean(case['max_by_outage']),np.mean(case['at_peak'])],[ex[0],ex[2]])
    fig,g=panels(8.25,3.18,[1.14,1],(1,.13))
    a,b=[fig.add_subplot(g[0,i]) for i in range(2)]
    a.axhspan(0,50,color='#e6f5ee')
    a.axhline(50,color=TEAL,lw=1,ls='--')
    a.plot(range(3),z.T,color="#7b96a9",lw=.58,alpha=.38)
    a.plot(range(3),ex,'o-',color=ORANGE,lw=2.3,ms=6,mec='white',mew=.9)
    for i,(v,k) in enumerate(zip(ex,(z <= 50).sum(0))):
        a.text(i,201,f'{k} cleared',color=TEAL if k else INK,weight='bold',fontsize=8,ha='center')
        a.annotate(f'{v:.1f}',(i,v),xytext=[(0,8),(0,8),(0,-15)][i],textcoords='offset points',ha='center',color='#994419',weight='bold',fontsize=8,bbox=dict(fc='white',lw=0,pad=.9,alpha=.91))
    a.set(title='(a) Upper bounds for the same 104 alternatives',xlim=(-.32,2.32),xticks=[0,1,2],xticklabels=['Separate','Two groups','Shared'],ylabel='Additional unserved load (MW)',ylim=(0,216),yticks=[0,50,100,150,200],xlabel='Relay settings across contingencies')
    assert z.max()<195 and z.min()>=-1e-6
    y=np.arange(7)
    lo,hi=map(np.asarray,[case['at_peak'],case['max_by_outage']])
    b.hlines(y,lo,hi,color='#a8bec8',lw=2.4)
    b.scatter(hi,y,edgecolor=ORANGE,marker='^',s=48,facecolors='white',lw=1.15,zorder=3)
    b.scatter(lo,y,color=TEAL,s=23,edgecolor="white",lw=.45,zorder=4)
    b.set(yticks=y,yticklabels=['None' if k==0 else f'Line {k}' for k in case['outages']],ylim=(6.55,-.55),xlabel='Additional unserved load (MW)',title='(b) Retaining line 32 versus opening it',xlim=(-12,330),xticks=[0,100,200,300])
    b.grid(axis='x',color=LIGHT,lw=.6)
    k1=legend(fig.add_subplot(g[1,0]),[handle(ORANGE,'Line 32 example','o','-'),Patch(fc='#e6f5ee',ec=TEAL,label='Within 50 MW')],2)
    k2=legend(fig.add_subplot(g[1,1]),[handle(TEAL,'Worst shared setting'),Line2D([],[],ls='',marker='^',color=ORANGE,mfc='white',ms=6,label='Own maximum')],2)
    print('Fig. 4. Clearances at 50 MW (separate, two groups, shared):', (z<=50).sum(axis=0).tolist())
    print(f'Line 32, common setting and mean of separate maxima: {lo.mean():.2f} and {hi.mean():.2f} MW')
    save(fig,[a,b],[k1,k2],out/'shared_settings')

def matched_review_times(out):
    """Fig. 9. Show first-trial decisions in panels a and b and repeat-trial times in c."""
    rows = records("receipt_times.csv")
    milestones = [r for r in records("alternative_summary.csv") if r["batch"] == "original"]
    if len(milestones) != 10:
        raise ValueError("Expected ten checkpoints for the original trial.")
    groups = {(r["state"], r["alternative"]) for r in rows}
    if len(groups) != 48 or len(rows) != 5 * len(groups):
        raise ValueError("Expected one time per alternative and reporting method")

    methods = {
        "paired": ("All paired bounds", "#00786d", "-"),
        "resolved": ("Resolved regions only", "#276aa1", "--"),
        "wait": ("Wait for completion", "#647386", "-."),
        "sobol": ("Sobol search", PLUM, ":"),
        "local": ("Global + local search", "#af581d", (0, (4, 1, 1, 1))),
    }
    def times(method, decision):
        return np.sort([float(r["median_seconds"]) for r in rows if r["method"] == method and
                        r["reference"] == decision and r["median_seconds"]])

    for row in milestones:
        for decision, field in (("exclude", "excluded"), ("clear", "cleared")):
            count = np.count_nonzero(times(row["rule"], decision) <= float(row["deadline"]))
            if count != int(row[field]):
                raise ValueError("A plotted curve differs from its recorded deadline count")
    for method, equivalent in [("wait", "paired"), ("resolved", "paired"), ("local", "sobol")]:
        np.testing.assert_array_equal(times(method, "clear"), times(equivalent, "clear"))

    fig,g=panels(8.65,3.42,[1.14,.86,1.08],(1,.30))
    a,b,c=[fig.add_subplot(g[0,i]) for i in range(3)]
    keys=[]
    for ax,dec,top,tit in [(a,'exclude',31,'(a) Exclusions'),(b,'clear',17,'(b) Clearances')]:
        for key,(lab,col,ls) in methods.items():
            if dec=='clear' and key not in ('paired','sobol'): continue
            series=times(key,dec)
            x=np.unique(np.r_[0,series[(series>=0)&(series<=3)],3.])
            line,=ax.step(x,np.searchsorted(series,x,side='right'),where='post',color=col,ls=ls,lw=1.65,label=lab)
            if dec=='exclude':keys.append(line)
        ax.axvline(1,color="#98abb8",ls=":",lw=.9)
        ax.set(ylim=(-.8,top+1),xlim=(0,3.03),xticks=[0,1,2,3],title=tit,xlabel='Elapsed time (s)',ylabel='Alternatives' if dec=='exclude' else None)
        ax.set_yticks([0,10,20,31] if dec=='exclude' else [0,5,10,17])
        ax.grid(axis='y',color=LIGHT,lw=.65)
    keys[0].set_label('Paired bounds')
    keys[1].set_label('Resolved only')
    keys[2].set_label('Completion')
    keys[4].set_label('Adaptive search')
    ka=legend(fig.add_subplot(g[1,:2]),keys,3)
    rr=[r for r in records('arrival_medians.csv') if float(r['reference_MW'])>50]
    ts=np.vstack([values(rr,k+'_s') for k in ('local','separate','paired')])
    best=ts.argmin(axis=0)
    assert np.bincount(best).tolist()==[22,7,2] and (ts[2]<ts[1]).sum()==18
    assert len(rr)==31 and np.isfinite(ts[1:]).all()
    c.fill_between([0,4],[0,4],0,color='#e7f4f1')
    c.plot([0,4],[0,4],ls='--',color='#7d949b',lw=1)
    c.text(.13,3.65,'Full range earlier',fontsize=7.25,color=BLUE)
    c.text(3.87,.22,'Paired earlier',ha='right',fontsize=7.25,color=TEAL)
    keys=[]
    for k,name,m,color in [(0,'Adaptive','o',ORANGE),(1,'Full range','s',BLUE),(2,'Paired','D',TEAL)]:
        c.scatter(ts[1,best==k],ts[2,best==k],marker=m,s=33 if k==2 else 22,facecolor=color,edgecolor="white",linewidth=.55,zorder=3)
        keys.append(handle(color,name,m))
    c.set(xlim=(0,4),ylim=(0,4),xticks=range(5),yticks=range(5),title='(c) Repeat · exclusions',xlabel='Full-range time (s)',ylabel='Paired time (s)')
    c.grid(color=LIGHT,lw=.48)
    kc=legend(fig.add_subplot(g[1,2]),keys,2)
    kc.set_title('First method to exclude',prop={'size':7.8,'weight':'bold'})
    print('Fig. 9. Earliest exclusions in repeat trial (adaptive, full range, paired):', np.bincount(best).tolist())
    save(fig,[a,b,c],[ka,kc],out/'matched_review_times')



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("generated"),
                        help="Destination for the six output files")
    output = parser.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    for plot in (work_and_bounds, shared_settings, matched_review_times):
        plot(output)


if __name__ == "__main__":
    main()
