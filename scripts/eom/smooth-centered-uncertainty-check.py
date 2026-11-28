"""Compare guard behavior on error-carrying retained cubics, without changing the solver."""
import argparse
import collections
import os
from pathlib import Path
import json
import subprocess

ROOT=Path(__file__).resolve().parents[2]
def build(args):
    source=(ROOT/'scripts/eom/smooth-reception-exact-pair-flight.cpp').read_text()
    before='s[j].emplace_back(a,b,coeff);'
    after='s[j].emplace_back(a,b,coeff,std::getenv("SURVEY_CUBIC_ERROR"),std::getenv("SURVEY_CUBIC_ERROR"));'
    assert source.count(before)==1
    wrapper=args.scratch/'flight-error-input.cpp'
    wrapper.write_text('#include <cstdlib>\n'+source.replace(before,after))
    programs={}
    for name,extra in [('ordinary',[]),('centered',[args.scratch/'ExactPairCenteredResearch.cpp'])]:
        exe=args.scratch/('errors-'+name)
        subprocess.run(['clang++','-std=c++20','-O3','-DNDEBUG','-ffp-contract=off','-I'+str(ROOT/'src/eom/include'),
            '-I/opt/homebrew/include',wrapper,*extra,args.archive,'-L/opt/homebrew/lib','-lmpfr','-lgmp','-o',exe],check=True)
        subprocess.run([exe,'--controls'],check=True)
        programs[name]=exe
    return programs

def evaluate(programs,path,err):
    rows=[]
    for name,f in programs.items():
        p=subprocess.run([f,'--ensemble-trace',path,'5e-9','+-','3'],env=dict(os.environ,SURVEY_CUBIC_ERROR=err),capture_output=True,text=True)
        rows.append((p.returncode,p.stdout,p.stderr))
    assert rows[0]==rows[1],(path,err,rows)
    rc,text,error=rows[0]
    if rc==0:return 'same-certified-census'
    for tag in ['caustic_route_required','root_cell_budget_exhausted','unresolved','support_boundary']:
        if tag in error:return tag
    return error.splitlines()[-1][:350]

def main(a):
    programs=build(a)
    # A width far below the root tolerance lets the stationary unit-age root
    # through with nonzero position uncertainty. Check both contain the exact root.
    f=a.scratch/'unit-error.dat'
    def static(start,end):
        return ' '.join([str(start),str(end),'1',*['0']*23])
    f.write_text(static(-4,-.25)+'\n'+static(-.25,0)+'\n')
    env=dict(os.environ,SURVEY_CUBIC_ERROR='1e-14')
    for exe in programs.values():
        p=subprocess.run([exe,'--ensemble-trace',f,'5e-9','+-','3'],env=env,capture_output=True,text=True,check=True)
        row=[line.split(',') for line in p.stdout.splitlines() if line.startswith('0,1,')][0]
        assert int(row[2])==1 and float(row[9])<=1<=float(row[10])
    print('Nonzero-error stationary unit-age control passed in both classifiers.',flush=True)
    results=[]
    for seed in range(6):
        for family in ['slow','random','join_near','join_tangent']:
            f=a.cases/f'{family}-{seed}.dat'
            for error in ['1e-14','1e-8']:
                results.append(dict(file=f.name,error=error,agreement=evaluate(programs,f,error)))
        print('Completed',len(results),'paired comparisons.',flush=True)
    a.out.write_text(json.dumps(results,indent=2)+'\n')
    print(dict(collections.Counter(r['agreement'] for r in results)))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--scratch',type=Path,required=True);p.add_argument('--archive',type=Path,required=True)
    p.add_argument('--cases',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    main(p.parse_args())
