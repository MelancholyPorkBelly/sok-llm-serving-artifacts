import json, math
from pathlib import Path

def clopper_pearson(k, n, alpha=0.05):
    def binom_cdf_le(p, k, n):
        s = 0.0
        for i in range(0, k+1):
            lc = math.lgamma(n+1) - math.lgamma(i+1) - math.lgamma(n-i+1)
            term = lc + (i*math.log(p) if i>0 else 0.0) + ((n-i)*math.log(1-p) if n-i>0 else 0.0)
            s += math.exp(term)
        return s
    lo = 0.0
    if k > 0:
        a, b = 1e-12, k/n
        for _ in range(80):
            mid = (a+b)/2
            if 1.0 - binom_cdf_le(mid, k-1, n) > alpha/2: b = mid
            else: a = mid
        lo = (a+b)/2
    hi = 1.0
    if k < n:
        a, b = k/n, 1.0 - 1e-12
        for _ in range(80):
            mid = (a+b)/2
            if binom_cdf_le(mid, k, n) > alpha/2: a = mid
            else: b = mid
        hi = (a+b)/2
    return lo, hi

def wilson_ci(p, n, z=1.95996398454):
    d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z * math.sqrt((p*(1-p) + z*z/(4*n)) / n) / d
    return c - h, c + h

def hanley_mcneil_se(auc, n1, n2):
    q1, q2 = auc/(2-auc), (2*auc*auc)/(1+auc)
    return math.sqrt((auc*(1-auc) + (n1-1)*(q1-auc*auc) + (n2-1)*(q2-auc*auc)) / (n1*n2))

if __name__ == '__main__':
    out = {}
    for name, k, n in [('Gu_et_al_global_sharing_providers',7,17),('PromptPeek_full_recovery_cloze',56,180),('TDXRay_Llama3.2_1B_SQuAD_exact',287,500),('TDXRay_Gemma3_1B_SQuAD_exact',316,500),('Kuechler_batch_interference_models',269,663)]:
        lo, hi = clopper_pearson(k, n)
        out[name] = {'k':k,'n':n,'rate_pct':round(100*k/n,2),'cp95_lo_pct':round(100*lo,2),'cp95_hi_pct':round(100*hi,2)}
    for name, auc in [('Pang14_70B_4tok_isolated',0.365),('Pang14_13B_1tok_isolated',0.391),('Pang14_70B_8tok_isolated',0.499)]:
        sym = max(auc, 1.0-auc)
        se = hanley_mcneil_se(sym, 1000, 1000)
        out[name] = {'raw_auc':auc,'sym_auc':round(sym,3),'hanley_mcneil_se':round(se,4),'z_vs_0.5':round((sym-0.5)/se,2)}
    m0 = 1.0/116.0
    for name, m1 in [('MoEcho_unstructured',0.565),('MoEcho_templated',0.999)]:
        lo, hi = wilson_ci(m1, 2000)
        out[name] = {'m1_pct':round(100*m1,2),'unif_delta_pp':round(100*(m1-m0),2),'wilson95_delta_unif':[round(100*(lo-m0),2),round(100*(hi-m0),2)],'upper_bound_pmax_0.25_pp':round(100*(m1-0.25),2),'upper_bound_pmax_0.50_pp':round(100*(m1-0.50),2)}
    Path(__file__).with_name('secondary_calibration_results.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
    print('Verified secondary calibration results written.')
