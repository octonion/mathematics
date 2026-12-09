"""Regenerate the curated exact-arithmetic Wilson/Hurwitz-Lerch experiment."""
import json
from pathlib import Path
from wilson_paired_probe import (F, constants, moments, probe, approximant_from_polys,
                                paired_metrics)
from wilson_coupled_probe import probe as coupled_probe
from wilson_stieltjes_probe import stieltjes_pade


def main():
    precision = 700
    x, y = constants(precision)
    results = []
    for p, alpha, r, ns in [
        (1,5,F(1),[4,8,12,32]),
        (0,2,F(1),[4,8,12,32,64]),
        (0,2,F(1,2),[8,16,32]),
        (0,2,F(2),[8,16,32]),
    ]:
        for n in ns:
            item=probe(n,int(n*r),p,F(alpha),x,y)
            item["kind"]="independent_wilson_pade_type"
            results.append(item)
    for n in [4,8,12,16,24]:
        num,den=stieltjes_pade(n)
        ax=approximant_from_polys(n,F(1),num,den)
        ay=approximant_from_polys(n,F(1,2),num,den)
        item=paired_metrics(n,ax,ay,x,y)
        item.update({"kind":"true_stieltjes_pade","degree":n})
        results.append(item)
    for alpha in [2,0]:
        for n in [4,8,12]:
            results.append(coupled_probe(n,n,F(alpha),x,y,True))
    document={
        "source":"https://arxiv.org/abs/2606.15132",
        "description":"Paired and genuinely coupled-square approximants to X=Phi(-1,3,1)=3*zeta(3)/4 and Y=Phi(-1,3,1/2)=pi^3/4.",
        "arithmetic":"All rational approximants, integer coefficient triples, polynomial coefficients, and common contents are exact fractions/integers.",
        "numerical_caution":"Logarithmic error diagnostics use 700-digit Decimal arithmetic, not certified intervals; no asymptotic impossibility claim follows from finite cases.",
        "target":"tau=X/Y=3*zeta(3)/pi^3; primitive eliminant is B*tau-A with gcd(A,B)=1.",
        "normalization":"All reported growth rates are natural logarithms divided by tail-shift n, not determinant dimension squared.",
        "precision_digits":precision,
        "first_moments":[str(a) for a in moments(7)],
        "results":results,
    }
    path=Path(__file__).with_name("wilson_results.json")
    path.write_text(json.dumps(document,indent=2,sort_keys=True)+"\n")
    print(str(path.resolve()))
    print("cases:",len(results))


if __name__=="__main__":
    main()
