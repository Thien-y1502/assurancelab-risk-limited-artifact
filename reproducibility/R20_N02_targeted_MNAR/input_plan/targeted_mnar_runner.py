#!/usr/bin/env python3
"""Focused AL-Q1-N02 verification. Does NOT edit archived results or source.

Run against the user's extracted 2026-10-31 merged evidence bundle.
The newly defined exact envelope is a distinct experimental arm: historical AOCCA
results do not apply to it. Under the trusted-schedule/contamination assumptions,
the pass-side envelope is dominated by a latent supermartingale pathwise.
"""
from __future__ import annotations
import argparse
import bisect
import csv
import gzip
import hashlib
import importlib.util
import json
import math
import os
import platform
import random
import statistics
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

TAU_U = .20
TAU_S = .05
ALPHA = .05
LAMBDA = .5
MAX_DELAY = 2.0
METHODS = ("n01", "n01_missing_as_one", "shifted_aocca", "huber", "serial_huber", "huber_missing_as_one", "exact_envelope")
SCENARIOS = ("clean", "missingness_0p05", "contamination_missingness_0p05", "missing_first_high_0p05", "contamination_0p05")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(2**20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_project(project):
    src = project / "source_snapshot" / "src"
    bench = project / "n02_extension" / "source_snapshot" / "benchmarks" / "adversarial_observability.py"
    if not (src / "assurance_lab" / "observability.py").is_file() or not bench.is_file():
        raise SystemExit("Not found: expected source_snapshot/src and n02_extension/source_snapshot/benchmarks under --project-root")
    sys.path.insert(0, str(src))
    import assurance_lab
    from assurance_lab import AnytimeCertificate, AdversarialObservabilityCertificate, ObservabilityEvent
    huber_path = project / "n02_extension" / "source_snapshot" / "src" / "assurance_lab" / "huber_baseline.py"
    huber_spec = importlib.util.spec_from_file_location("assurance_lab.huber_baseline", huber_path)
    huber_module = importlib.util.module_from_spec(huber_spec)
    sys.modules[huber_spec.name] = huber_module
    huber_spec.loader.exec_module(huber_module)
    HuberRobustBettingCertificate = huber_module.HuberRobustBettingCertificate
    assurance_lab.HuberRobustBettingCertificate = HuberRobustBettingCertificate
    spec = importlib.util.spec_from_file_location("original_adversarial_observability_for_targeted_run", bench)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module, AnytimeCertificate, HuberRobustBettingCertificate, AdversarialObservabilityCertificate, ObservabilityEvent, src, bench


class ExactEnvelope:
    """Two-sided least-favorable envelope for known slots, bounded corruption.

    For pass: g(x)=1+lambda*(tau_unsafe-x), minimize over missing or
    at most floor(epsilon*T) corrupted received slots by assigning latent 1.
    For fail: h(x)=1+lambda*(x-tau_safe), assign latent 0.
    All calculations in log space. Assumes input schedule covers EVERY slot.
    """
    def __init__(self, total, epsilon, mu, alpha=ALPHA, lam=LAMBDA):
        self.total = total
        self.cmax = math.floor(epsilon * total + 1e-10)
        self.mmax = math.floor(mu * total + 1e-10)
        self.alpha = alpha
        self.lam = lam
        self.missing = 0
        self.received = []
        self._ids = set()
        self._last_event_time = None
        self._breached = False
        self._pass_log = 0.0
        self._fail_log = 0.0
        self._g1 = math.log(1 + lam * (TAU_U - 1.0))
        self._h0 = math.log(1 + lam * (0.0 - TAU_S))
        self._g_observed = 0.0
        self._h_observed = 0.0
        self._g_penalties = []
        self._h_penalties = []
        self.status = "UNKNOWN"

    def update(self, event):
        if self._breached:
            return "INTEGRITY_BREACH"
        if event.evidence_id in self._ids or event.replay or not event.provenance_valid:
            self._breached = True
            self.status = "INTEGRITY_BREACH"
            return self.status
        if event.event_time is not None and self._last_event_time is not None and event.event_time < self._last_event_time:
            self._breached = True
            self.status = "INTEGRITY_BREACH"
            return self.status
        if event.event_time is not None and event.ingest_time is not None:
            if (event.ingest_time - event.event_time).total_seconds() > MAX_DELAY:
                self._breached = True
                self.status = "INTEGRITY_BREACH"
                return self.status
        self._ids.add(event.evidence_id)
        if event.event_time is not None:
            self._last_event_time = event.event_time
        if not event.coverage or event.loss is None:
            self.missing += 1
            if self.missing > self.mmax:
                self._breached = True
                self.status = "INTEGRITY_BREACH"
                return self.status
        else:
            x = float(event.loss)
            if not 0.0 <= x <= 1.0 or not math.isfinite(x):
                self._breached = True
                self.status = "INTEGRITY_BREACH"
                return self.status
            self.received.append(x)
            lg = math.log(1 + self.lam * (TAU_U - x))
            lh = math.log(1 + self.lam * (x - TAU_S))
            self._g_observed += lg
            self._h_observed += lh
            bisect.insort(self._g_penalties, self._g1 - lg)
            bisect.insort(self._h_penalties, self._h0 - lh)
        k = min(self.cmax, len(self.received))
        self._pass_log = self.missing * self._g1 + self._g_observed + sum(self._g_penalties[:k])
        self._fail_log = self.missing * self._h0 + self._h_observed + sum(self._h_penalties[:k])
        hit_p = self._pass_log >= -math.log(self.alpha)
        hit_f = self._fail_log >= -math.log(self.alpha)
        self.status = "CONFLICT" if hit_p and hit_f else "PASS" if hit_p else "FAIL" if hit_f else "UNKNOWN"
        return self.status

    def snapshot(self):
        return {"pass_log_wealth": self._pass_log, "fail_log_wealth": self._fail_log,
                "missing_count": self.missing, "observed_count": len(self.received),
                "max_corrupt_received": self.cmax, "status": self.status}


def source_generator(base, event_cls, rng, p_loss, scenario, horizon):
    if scenario == "missing_first_high_0p05":
        events = base._make_events(rng, p_loss=p_loss, cell=base.Cell("clean"), horizon=horizon)
        allowance = math.floor(.05 * horizon + 1e-10)
        selected = 0
        out = []
        for e in events:
            latent = float(e.metadata.get("latent_loss", e.loss or 0.0))
            if selected < allowance and latent > .5:
                selected += 1
                out.append(event_cls(e.evidence_id, None, e.event_time, e.ingest_time, coverage=False,
                                     metadata={"latent_loss": latent, "attack": "missing_first_high"}))
            else:
                out.append(e)
        return out, .0, .05
    defs = {"clean": (.0, .0), "missingness_0p05": (.0, .05),
            "contamination_missingness_0p05": (.05, .05), "contamination_0p05": (.05, .0)}
    epsilon, mu = defs[scenario]
    return base._make_events(rng, p_loss=p_loss,
                             cell=base.Cell(scenario, contamination=epsilon, missingness=mu),
                             horizon=horizon), epsilon, mu


def sanitized(event_cls, events):
    """Never expose simulation truth/attack labels stored in metadata to methods."""
    return [event_cls(e.evidence_id, e.loss, e.event_time, e.ingest_time, e.coverage,
                      e.provenance_valid, e.replay, e.source, metadata={}) for e in events]


def evaluate(events, method, epsilon, mu, horizon, classes):
    _, Anytime, Huber, Shifted, _event_cls, _, _ = classes
    if method == "exact_envelope":
        cert = ExactEnvelope(horizon, epsilon, mu)
    elif method == "shifted_aocca":
        cert = Shifted(claim_id="targeted", claim_version="test-1", tau_unsafe=TAU_U, tau_safe=TAU_S,
                       alpha_pass=ALPHA, alpha_fail=ALPHA, lambda_pass=LAMBDA, lambda_fail=LAMBDA,
                       contamination_budget=epsilon, missingness_budget=mu, expected_events=horizon,
                       max_delay_seconds=MAX_DELAY)
    elif method in {"n01", "n01_missing_as_one"}:
        cert = Anytime(claim_id="targeted", claim_version="test-1", tau_unsafe=TAU_U, tau_safe=TAU_S,
                       alpha_pass=ALPHA, alpha_fail=ALPHA, lambda_pass=LAMBDA, lambda_fail=LAMBDA,
                       enforce_monotone_time=False)
    else:
        cert = Huber(claim_id="targeted", claim_version="test-1", tau_unsafe=TAU_U, tau_safe=TAU_S,
                     epsilon=epsilon, alpha_pass=ALPHA, alpha_fail=ALPHA,
                     lambda_pass=-LAMBDA, lambda_fail=LAMBDA)
    first_pass = first_fail = first_breach = None
    start = time.perf_counter()
    status = "UNKNOWN"
    for index, e in enumerate(events, 1):
        if method == "exact_envelope":
            status = cert.update(e)
        elif method == "shifted_aocca":
            status = cert.update(e).status.value
        elif method in {"serial_huber", "huber_missing_as_one"}:
            if e.replay or not e.provenance_valid or (
                e.event_time is not None and e.ingest_time is not None
                and (e.ingest_time - e.event_time).total_seconds() > MAX_DELAY
            ):
                status = "INTEGRITY_BREACH"
            elif status != "INTEGRITY_BREACH" and (e.loss is not None or method == "huber_missing_as_one"):
                status = cert.update(evidence_id=f"huber-{index}", loss=(1.0 if e.loss is None else e.loss)).status.value
        elif e.loss is not None or method == "n01_missing_as_one":
            if method in {"n01", "n01_missing_as_one"}:
                status = cert.update_loss((1.0 if e.loss is None else e.loss), evidence_id=f"n01-{index}").status.value
            else:
                status = cert.update(evidence_id=f"huber-{index}", loss=e.loss).status.value
        if status == "PASS" and first_pass is None:
            first_pass = index
        if status == "FAIL" and first_fail is None:
            first_fail = index
        if status == "INTEGRITY_BREACH" and first_breach is None:
            first_breach = index
    elapsed = time.perf_counter() - start
    return {"method": method, "first_pass_step": first_pass, "first_fail_step": first_fail,
            "first_breach_step": first_breach, "ever_pass": int(first_pass is not None),
            "ever_fail": int(first_fail is not None), "late_breach_after_pass": int(
                first_pass is not None and first_breach is not None and first_pass < first_breach),
            "final_status": status, "method_elapsed_seconds": round(elapsed, 9)}


def wilson(k, n, z=1.95996398454):
    p = k / n
    den = 1 + z*z/n
    center = (p + z*z/(2*n))/den
    span = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return [max(0, center-span), min(1, center+span)]


def summarise(rows, replicates, seed):
    by_group = {}
    by_pair = {}
    for r in rows:
        key = (r["scenario"], r["latent_p"], r["method"])
        by_group.setdefault(key, []).append(r)
        by_pair[(r["scenario"], r["latent_p"], r["trajectory_id"], r["method"])] = r["ever_pass"]
    summaries = []
    for (scenario, p, method), subset in sorted(by_group.items()):
        n = len(subset)
        yes = sum(r["ever_pass"] for r in subset)
        times = [r["first_pass_step"] for r in subset if r["first_pass_step"] is not None]
        final = {}
        for r in subset:
            st = r["final_status"]
            if st in final:
                final[st] += 1
            else:
                final[st] = 1
        summaries.append({"scenario": scenario, "latent_p": p, "method": method,
                          "n": n, "ever_pass_count": yes, "ever_pass_rate": yes/n,
                          "wilson_95": wilson(yes, n), "first_pass_median_steps": (statistics.median(times) if times else None),
                          "first_pass_p90_steps": (sorted(times)[math.ceil(.9*len(times))-1] if times else None),
                          "late_breach_after_pass_count": sum(r["late_breach_after_pass"] for r in subset),
                          "final_status_counts": final,
                          "method_elapsed_seconds_sum": sum(r["method_elapsed_seconds"] for r in subset)})
    deltas = []
    for scenario in sorted({k[0] for k in by_group}):
        for p in sorted({k[1] for k in by_group if k[0]==scenario}):
            diffs = [by_pair[(scenario,p,i,"exact_envelope")]-by_pair[(scenario,p,i,"shifted_aocca")]
                     for i in range(replicates)]
            if not diffs: continue
            dbar = sum(diffs)/len(diffs)
            # Normal paired uncertainty as a diagnostic; report as approx CI, not theorem proof.
            # Paired bootstrap over complete trajectories, never event rows.
            rng = random.Random(seed + int(p * 100000) + sum(map(ord, scenario)) + 137)
            boots = []
            if len(diffs) > 1:
                for _ in range(1000):
                    boots.append(sum(diffs[rng.randrange(len(diffs))] for _ in range(len(diffs))) / len(diffs))
                boots.sort()
                ci = [boots[24], boots[974]]
            else:
                ci = [None, None]
            deltas.append({"scenario":scenario,"latent_p":p,"paired_exact_minus_shifted":dbar,
                           "paired_bootstrap_95":ci,"bootstrap_repetitions":1000,
                           "unit":"independent trajectory", "note":"per-cell exploratory interval; no multiplicity correction"})
    return {"run_seed":seed,"summary":summaries,"paired_differences":deltas}


def run_smoke(classes):
    base, Anytime, Huber, Shifted, Event, src, bench = classes
    # The original shift can certify an unsafe strategically censored prefix.
    from datetime import timedelta
    t0 = datetime(2026,1,1,tzinfo=timezone.utc)
    prefix = []
    for i in range(52):
        missing = i < 10
        prefix.append(Event(f"e-{i}", None if missing else 0.0,
                            event_time=t0+timedelta(seconds=i),
                            ingest_time=t0+timedelta(seconds=i+1), coverage=not missing))
    old = evaluate(prefix,"shifted_aocca",0,.05,200,classes)
    exact = evaluate(prefix,"exact_envelope",0,.05,200,classes)
    assert old["ever_pass"]==1 and exact["ever_pass"]==0, (old,exact)
    # Clean zero-budget exact envelope agrees with clean N01 for the whole prefix.
    clean=[Event(f"e-{i}",0.0,event_time=t0+timedelta(seconds=i)) for i in range(45)]
    r1=evaluate(clean,"n01",0,0,200,classes)
    r2=evaluate(clean,"exact_envelope",0,0,200,classes)
    assert r1["first_pass_step"]==r2["first_pass_step"],(r1,r2)
    # Old scorer discards earlier pass when later replay latches breach.
    late=clean+[Event("bad-replay",0.0,replay=True)]
    r3=evaluate(late,"shifted_aocca",0,0,200,classes)
    assert r3["ever_pass"]==1 and r3["late_breach_after_pass"]==1 and r3["final_status"]=="INTEGRITY_BREACH",r3
    from itertools import product, combinations
    for n in (1,2,3,4):
        for obs in product((None,0.0,.5,1.0),repeat=n):
            for cc in range(0,min(n,2)+1):
                def g(x): return 1+.5*(.2-x)
                rec=[x for x in obs if x is not None]
                m=sum(x is None for x in obs)
                ratios=sorted(g(1)/g(x) for x in rec)
                ans=g(1)**m
                for x in rec: ans*=g(x)
                for r in ratios[:min(cc,len(rec))]: ans*=r
                brute=math.inf
                for ys in product((0.0,.5,1.0),repeat=n):
                    if sum(obs[i] is not None and ys[i]!=obs[i] for i in range(n))>cc: continue
                    v=math.prod(g(y) for y in ys)
                    brute=min(brute,v)
                assert abs(ans-brute)<1e-10,(obs,cc,ans,brute)
    print("SMOKE PASS: counterexample, clean reduction, late replay, finite algebra. No scientific campaign run.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root",type=Path,required=True)
    parser.add_argument("--out-dir",type=Path,default=Path("targeted_mnar_results"))
    parser.add_argument("--replicates",type=int,default=2000)
    parser.add_argument("--horizon",type=int,default=200)
    parser.add_argument("--seed",type=int,default=20261101)
    parser.add_argument("--scenarios",default=",".join(SCENARIOS))
    parser.add_argument("--smoke",action="store_true")
    parser.add_argument("--save-traces",action="store_true",help="Store scorer-only latent/observed event vectors in JSONL.gz")
    args=parser.parse_args()
    classes=load_project(args.project_root.resolve())
    run_smoke(classes)
    if args.smoke:
        return
    if not (args.replicates>0 and args.horizon>0): raise SystemExit("replicates and horizon must be positive")
    scenarios=tuple(x.strip() for x in args.scenarios.split(",") if x.strip())
    if not scenarios or any(s not in SCENARIOS for s in scenarios): raise SystemExit("Unknown --scenarios")
    out=args.out_dir.resolve()
    out.mkdir(parents=True,exist_ok=True)
    t0=time.perf_counter()
    all_rows=[]
    traces=gzip.open(out/"raw_input_trajectories.jsonl.gz","wt",encoding="utf-8") if args.save_traces else None
    try:
        for sc in scenarios:
            for p in (TAU_U,TAU_S/2):
                for rep in range(args.replicates):
                    # Same latent index across methods and scenarios; a distinct seed family for the safe population.
                    trial_seed=args.seed+rep+(1_000_000 if p!=TAU_U else 0)
                    src_events, epsilon, mu=source_generator(classes[0],classes[4],random.Random(trial_seed),p,sc,args.horizon)
                    received=sanitized(classes[4],src_events)
                    # Failure of the assumed schedule is NOT a valid-budget evaluation.
                    if len(received)!=args.horizon or [e.evidence_id for e in received]!=[f"e-{i}" for i in range(args.horizon)]:
                        raise RuntimeError("Trusted schedule mismatch: do not calculate positive certification")
                    if traces is not None:
                        truth=[e.metadata.get("latent_loss") for e in src_events]
                        traces.write(json.dumps({"scenario":sc,"latent_p":p,"replicate":rep,"seed":trial_seed,
                                                 "latent_truth":truth,
                                                 "received_losses":[e.loss for e in received],
                                                 "coverage":[e.coverage for e in received]})+"\n")
                    for method in METHODS:
                        row=evaluate(received,method,epsilon,mu,args.horizon,classes)
                        row.update({"trajectory_id":rep,"trajectory_seed":trial_seed,"scenario":sc,"latent_p":p,
                                    "epsilon":epsilon,"mu":mu,"horizon":args.horizon})
                        all_rows.append(row)
    finally:
        if traces:traces.close()
    cols=("scenario","latent_p","trajectory_id","trajectory_seed","epsilon","mu","horizon","method",
          "ever_pass","first_pass_step","ever_fail","first_fail_step","first_breach_step",
          "late_breach_after_pass","final_status","method_elapsed_seconds")
    with open(out/"trajectory_metrics.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=cols)
        writer.writeheader();writer.writerows(all_rows)
    summary=summarise(all_rows,args.replicates,args.seed)
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    src=classes[-2]; bench=classes[-1]
    meta={"input_project":str(args.project_root.resolve()),"seed":args.seed,"replicates":args.replicates,
          "horizon":args.horizon,"scenarios":scenarios,"methods":METHODS,"tau_unsafe":TAU_U,
          "tau_safe":TAU_S,"alpha":ALPHA,"lambda":LAMBDA,"max_delay_seconds":MAX_DELAY,
          "python":platform.python_version(),"system":platform.platform(),"timestamp_utc":datetime.now(timezone.utc).isoformat(),
          "source_sha256":sha256(src/"assurance_lab"/"observability.py"),"benchmark_sha256":sha256(bench),
          "runner_sha256":sha256(Path(__file__)),"elapsed_seconds":time.perf_counter()-t0,
          "note":"Source unchanged. Exact envelope is new arm. Never pool historical host/Docker duplicate seeds as independent."}
    (out/"run_manifest.json").write_text(json.dumps(meta,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"out_dir":str(out),"trajectory_rows":len(all_rows),"status":"COMPLETED", "elapsed_seconds":round(meta["elapsed_seconds"],2)},indent=2))


if __name__=="__main__":
    main()
