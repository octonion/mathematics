"""Reject altered aggregates, model premises, and PSD matrices."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
from verify_generated import audit,ROOT

source=ROOT/'mosek_m8_n108_r16_98_gpu0_beta.dual'
original=source.read_text().splitlines()
results=[]
for name in ('aggregate','row','bound','psd'):
    lines=original.copy()
    if name=='aggregate':
        idx=lines.index('SDP_SUM')+3
        row=lines[idx].split();row[1]=str(int(row[1])-int(row[2]));lines[idx]=' '.join(row)
    elif name=='row':
        idx=lines.index('EQ_ROWS')+1
        row=lines[idx].split();row[0]=str(int(row[0])+(1 if int(row[2])>=0 else -1)*int(row[1]));lines[idx]=' '.join(row)
    elif name=='bound':
        idx=lines.index('BOUNDS')+1
        row=lines[idx].split();row[0]='-1';lines[idx]=' '.join(row)
    else:
        idx=lines.index('BLOCKS')+2
        row=lines[idx].split();row[0]='-1';lines[idx]=' '.join(row)
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        path=Path(td)/'altered.dual';path.write_text('\n'.join(lines)+'\n')
        try:
            with contextlib.redirect_stdout(io.StringIO()):audit(path,8,108,98)
        except AssertionError as e:results.append(dict(mutation=name,rejected=True,reason=str(e)[:200]))
        else:raise AssertionError(f'Invalid certificate accepted: {name}')
(ROOT/'checker_negative_controls.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results))
