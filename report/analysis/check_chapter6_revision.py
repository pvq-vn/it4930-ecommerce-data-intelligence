"""Audit Top K and the MacBook case against an extracted, hash-matched snapshot.

Run with .venv/bin/python report/analysis/check_chapter6_revision.py
--snapshot-root /path/to/extracted/snapshot. Writes evidence beside this script.
"""
import argparse
import hashlib,json,sys,math
from pathlib import Path
import pandas as pd
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--snapshot-root',type=Path,required=True)
args=parser.parse_args()
root=args.snapshot_root.resolve()
sys.path.insert(0,str(root))
from src.market_graph.market_opportunities import analyze_markets,evidence_profiles
from src.market_graph.market_exports import read_jsonl,file_hash
repo=Path(__file__).resolve().parents[2]
previous=json.loads((repo/'report/analysis/chapter6_checks.json').read_text())
paths={key:root/'data'/('market_graph' if key.startswith('market/') else 'processed')/key.split('/',1)[1] for key in previous['input_sha256']}
hashes={key:file_hash(path) for key,path in paths.items()}
assert hashes==previous['input_sha256'], 'Input snapshot differs'
snapshot=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()[:20]
assert snapshot==previous['snapshot_id']
p=paths
seg=pd.read_csv(p['market/canonical_products_segmented.csv'])
profiles=evidence_profiles(read_jsonl(p['market/canonical_listings.jsonl']),read_jsonl(p['processed/products_cleaned.jsonl']),read_jsonl(p['processed/products_processed.jsonl']),pd.read_csv(p['processed/listing_id_crosswalk.csv'],dtype=str,keep_default_na=False),read_jsonl(p['market/laptop_benchmarks.jsonl'])+read_jsonl(p['market/smartphone_benchmarks.jsonl']))
out={'source_commit':'5b8d0e70885cd963a78960910261b1f0aeb1f15a','snapshot_id':snapshot,'input_sha256':hashes,'context':{'audience':'retailer','target_retailer':'Viettel','top_k':5,'budget':None},'categories':{}}
for cat in ['laptop','smartphone']:
 a=analyze_markets(seg,profiles,audience='retailer',target_retailer='Viettel',category=cat,top_k=5,snapshot_id=snapshot)
 r=a.recommendations.merge(a.opportunities[['opportunity_id','opportunity_type','status']],on='opportunity_id',validate='many_to_one',suffixes=('','_opportunity'))
 assert r.groupby('opportunity_id').size().le(5).all()
 assert not r.duplicated(['opportunity_id','model_key']).any()
 groups={}
 for kind in ['hot','gap']:
  ops=a.opportunities.loc[a.opportunities.opportunity_type.eq(kind)&a.opportunities.status.eq('ready')]
  rr=r.loc[r.opportunity_type.eq(kind)]
  groups[kind]={'ready_opportunities':len(ops),'recommendation_rows':len(rr),'unique_models':rr.model_key.nunique(),'maximum_rows':len(ops)*5,'per_opportunity':rr.groupby('opportunity_id').size().to_dict()}
 assert sum(g['recommendation_rows'] for g in groups.values())==len(r)
 out['categories'][cat]={'groups':groups,'total_recommendation_rows':len(r),'total_unique_models':r.model_key.nunique()}
 if cat=='laptop':
  case=r.loc[r.listing_record_id.eq('4028f51e4ca9a55276e9012f96e945ec6b675c5abf85fb6f9d5304dceffa7c39')].iloc[0].to_dict()
  weights=json.loads(case['component_weights'])
  covered={k:w for k,w in weights.items() if pd.notna(case[k+'_fit'])}
  score=100*sum(w*case[k+'_fit'] for k,w in covered.items())/sum(covered.values())
  assert math.isclose(score,case['fit_score'],abs_tol=1e-10)
  assert math.isclose(sum(covered.values()),case['evidence_coverage'],abs_tol=1e-10)
  out['macbook_case']={key:case[key] for key in ['listing_record_id','opportunity_type','community_id','price_vnd','cpu_score','ram_gb','storage_gb','price_reference','cpu_reference','ram_reference','storage_reference','gpu_reference','price_fit','cpu_fit','gpu_fit','ram_fit','storage_fit','fit_score','evidence_coverage']}
  out['macbook_case']['weights']=weights
  out['macbook_case']['recomputed_fit']=score
assert hashes=={key:file_hash(path) for key,path in paths.items()}
def clean(v):
 if isinstance(v,dict): return {k:clean(x) for k,x in v.items()}
 if isinstance(v,list): return [clean(x) for x in v]
 if isinstance(v,float) and not math.isfinite(v): return None
 return v
result=clean(out)
(repo/'report/analysis/chapter6_revision_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
