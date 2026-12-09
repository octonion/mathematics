"""Package the completed computational experiment without large caches."""
from datetime import datetime
import hashlib
import json
from pathlib import Path
import zipfile

ROOT=Path(__file__).resolve().parent
REPO=ROOT.parent/'ramsey-upper-bounds-2026'
OUT=ROOT.parent.parent/'outputs'
OUT.mkdir(exist_ok=True)

def read(name):return json.loads((ROOT/name).read_text())
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

baselines=[read(f'{s}_m8_n108_full_audit.json') for s in ('copt','mosek')]
attempts=[]
for m in (8,9):
    for s in ('copt','mosek'):
        stem=f'{s}_m{m}_n107_r16_97_gpu0_beta'
        if m==9 and s=='copt':
            attempts.append(dict(solver=s,order=m,benchmark=read('copt_m9_cpu_benchmark.json')))
            continue
        entry=dict(solver=s,order=m,solver_result=read(stem+'.json'),certification=read(stem+'_certification.json'))
        extra=ROOT/(stem+'_eigen_certification.json')
        if extra.exists():entry['eigen_refinement']=json.loads(extra.read_text())
        attempts.append(entry)
payload=dict(experiment='R(3,17) upper bound: reproduce 108 and attempt 107',date='2026-11-30',
             upstream_commit='fe0bf16760a377128a11cc3dca80ce2e9abc2d4c',
             hardware='AMD Ryzen 9 5950X, 16 cores / 32 threads, approximately 128 GB RAM',
             solvers=['COPT 8.0.7','MOSEK 12.0.1 BETA'],
             model_sizes=[dict(order=8,graph_types=410,variables=902,equalities=62,inequalities=590,psd_blocks=117,largest_psd_block=177),
                          dict(order=9,graph_types=1897,variables=2389,equalities=72,inequalities=590,psd_blocks=225,largest_psd_block=650)],
             baseline_108=baselines,attempts_107=attempts,
             negative_controls=read('checker_negative_controls.json'),
             premises={'108':'R(3,16) <= 98 and the upstream published Ramsey / edge-count premises',
                       '107':'R(3,16) <= 97 and the same remaining premises; 97 was sourced from the literature, not proved here'},
             interpretation='Only an exact positive Farkas gap plus a regenerated-model audit counts as a certificate. Failure to obtain one does not prove the relaxation feasible or the bound impossible. Certificate gaps are scale dependent.',
             gpu_trial='COPT order-nine GPU and CPU runs were stopped after slow initial iterations; the substantive order-nine search uses MOSEK on CPU.')
payload['additional_certification_attempts']=[json.loads(p.read_text()) for p in sorted(ROOT.glob('*deficiency_certification.json'))]
payload['additional_certification_attempts'] += [json.loads(p.read_text()) for p in sorted(ROOT.glob('*420seconds_eigen_certification.json'))]
payload['refinement_failures']=[json.loads(p.read_text()) for p in sorted(ROOT.glob('*eigen_refinement*.json'))]
payload['edge_bound_strengthening']=dict(method='Exact recursive degree-deficiency dual inequalities',
                                       improved_entries=len(read('deficiency_bounds.json')['improved_bounds']),
                                       example={'k':16,'n':96,'old':261,'new':699},
                                       proof_checker='deficiency_bounds.checked_table',
                                       negative_controls=read('deficiency_negative_controls.json'))
if (ROOT/'bundle_verification.json').exists():payload['bundle_verification']=read('bundle_verification.json')
files=[ROOT/x['certificate'] for x in baselines]
payload['certificate_sha256']={p.name:sha(p) for p in files}
(OUT/'ramsey-r317-results.json').write_text(json.dumps(payload,indent=2)+'\n')
README='''R(3,17) computational experiment — 2026-11-30

RESULTS
See ramsey-r317-results.json for outcomes, exact gaps, solver statuses and timings.
The two 108 certificates were discovered by fresh full SDP solves. COPT additionally
used an LP over its computed eigenvector directions; both used scalar LP refinement.
Neither selected certificate reuses the published PSD matrices.

VERIFICATION
The .dual files contain integer PSD matrices, exact dyadic factors and rational
Farkas multipliers. verify_generated.py uses the Python standard library, regenerates
the graph/flag family, checks every selected row and bound against the exact model,
recomputes all PSD contractions, and invokes the upstream exact arithmetic checker.
This audits the computational certificate; published mathematical input bounds and
the validity of the underlying flag identities remain mathematical premises.
Four negative controls alter an aggregate, a row, a variable bound and a PSD matrix.

REPRODUCTION
Extract this archive keeping the two directories as siblings. To verify the saved
proofs without a solver, compile the generator and run, from ramsey-pilot/:
  g++ -O3 -std=c++17 -fopenmp ../ramsey-upper-bounds-2026/src/gen_flag_family.cpp -o gen_flag_family
  python3 verify_generated.py mosek_m8_n108_r16_98_gpu0_beta.dual --m 8 --n 108 --predecessor 98
  python3 verify_generated.py copt_m8_n108_r16_98_gpu0_beta_eigen.dual --m 8 --n 108 --predecessor 98

For fresh searches run bash reproduce.sh. This assumes the workstation's COPT and
MOSEK installations and licenses, NumPy and SciPy. A fresh numerical solve need not
return an identical witness. Cached models and generated flag binaries are omitted
from this archive; reproduction creates roughly a gigabyte of intermediate data.
The 107 solves use R(3,16)<=97. The beta normalization fixes the dual constant to one
and applies a small PSD trace penalty to make the numerical margin easier to resolve.
Certification removes that numerical penalty and evaluates the original exact model.
Trace-normalized and unsuccessful scaling experiments are retained in the logs.

ADDITIONAL STRENGTHENING
deficiency_bounds.py generates rational proofs of 243 improved edge-count bounds
relative to the sparse table/fallback in the upstream model. These are model input
improvements, not claims of new published records. checked_table() validates each
recursive proof. An order-eight SDP using them was also tested; see its *_deficiency*
logs and certification JSON. The final checker accepts --strengthened only after
validating these proofs. The separate backelin_screen scratch experiment was not
used in either 108 certificate or the primary 107 search.

SOURCES
https://github.com/brian-egra/ramsey-upper-bounds-2026
Pinned commit: fe0bf16760a377128a11cc3dca80ce2e9abc2d4c
https://www.combinatorics.org/ds1
https://arxiv.org/html/1410.1843v1
https://arxiv.org/abs/1210.5826

No new exact value of R(3,17) is asserted. A certificate for 107, if found, would prove
an upper bound of 107, not equality with 107.
'''
(ROOT/'README.txt').write_text(README)
selected=[ROOT/name for name in ('full_sdp.py','certify_sdp.py','verify_generated.py',
          'polish_eigen.py','deficiency_bounds.py','checker_negative_controls.py',
          'package_results.py','reproduce.sh','README.txt')]+files
for suffix in ('*.json','*.log'):
    selected.extend(p for p in ROOT.glob(suffix)
                    if p.name.startswith(('copt_m','mosek_m','build_m9','checker_','deficiency_','bundle_verification'))
                    and 'seeded_control' not in p.name)
upstream=[REPO/'verify.py',REPO/'check_dual.py',REPO/'README.md',*REPO.glob('LICENSE*'),
          *[REPO/'src'/x for x in ('gen_flag_family.cpp','exact_model_stdlib.py','full_from_scratch_audit.py')]]
with zipfile.ZipFile(OUT/'ramsey-r317-experiment.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    z.write(OUT/'ramsey-r317-results.json','ramsey-r317-results.json')
    for p in selected:z.write(p,'ramsey-pilot/'+p.name)
    for p in upstream:
        if p.exists():z.write(p,'ramsey-upper-bounds-2026/'+str(p.relative_to(REPO)))
print(json.dumps(dict(results=str(OUT/'ramsey-r317-results.json'),archive=str(OUT/'ramsey-r317-experiment.zip'))))
