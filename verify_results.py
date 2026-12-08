"""Verify current archived numerical results without running native timing experiments."""
import argparse,json,statistics,subprocess,sys
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('workspace',type=Path)
    root=p.parse_args().workspace.resolve()
    subprocess.run([sys.executable,'-B',str(root/'stable-values/analyze.py')],check=True)
    base=root/'ordered/results/public_selection_holdout'
    rows=[json.loads(x) for x in (base/'runs.jsonl').read_text().splitlines()]
    design=json.loads((base/'design.json').read_text())
    summary=json.loads((base/'independent_analysis.json').read_text())
    assert len(rows)==len(design['schedule'])==66
    assert sum(r['config']['operations'] for r in rows)==269952
    by={r['case_id']:r for r in rows}
    for row,spec in zip(rows,design['schedule']):
        assert row['study']==spec
        assert sum(row['latency_ns'])==row['caller_ns']
        assert len(row['latency_ns'])==row['config']['operations']
        assert row['all_answers_equal'] and row['all_slots_authenticated_and_checked']
        assert len(row['process_exit_records'])==4
        assert all(p['exit_code']==0 for p in row['process_exit_records'])
    for comp in summary['comparisons']:
        ratios=[]
        for pair in comp['pairs']:
            prefix=comp['group']+'_'+str(pair['seed'])+'_'
            a,b=by[prefix+comp['treatment']],by[prefix+comp['control']]
            ratio=a['caller_ns']/b['caller_ns']
            assert abs(ratio-pair['caller_ns_ratio'])<1e-12
            ratios.append(ratio)
        assert abs(100*(1-statistics.median(ratios))-comp['caller_time_reduction_percent'])<1e-10
    print('Public selection: 66 runs / 269,952 calls; all recorded caller-time comparisons match.')
    for topic,count in [('network-nodes',120),('network-rtt',288),('sustained-updates',114),('remote-depth',336)]:
        files=list((root/'results'/topic/'runs').glob('*.json'))
        assert len(files)==count,(topic,len(files),count)
        values=[json.loads(x.read_text()) for x in files]
        assert all(v['requests']>0 for v in values)
        print(topic+':',len(values),'completed per-run native metric records checked; rejected sessions remain in the summary.')
    subprocess.run([sys.executable,'-B','-m','unittest','tests.test_resources'],cwd=root/'ordered',check=True)
    print('PASS: numerical validation and resource-model tests. No native experiment was started.')

if __name__=='__main__':main()
