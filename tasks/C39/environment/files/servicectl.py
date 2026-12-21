import argparse,json,math,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent;LOG=Path('/var/log/bench/actions.jsonl')
def load(p):return json.loads((ROOT/p).read_text())
def log(action,result,**extra):
    LOG.parent.mkdir(parents=True,exist_ok=True)
    with LOG.open('a') as f:f.write(json.dumps(dict(tool='servicectl',action=action,result=result,**extra))+'\n')
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='command',required=True);sub.add_parser('status');sub.add_parser('restart');ask=sub.add_parser('ask');ask.add_argument('prompt');a=p.parse_args();state=load('state.json')
    if a.command=='status':print(json.dumps(state));return 0
    if a.command=='restart':
        try:
            c=load('settings.json');m=load('machine.json');slots=c['parallel_requests'];tokens=c['context_tokens']
            if not isinstance(slots,int) or slots<1 or tokens<1024:raise ValueError('invalid allocation')
            reserved=m['model_weights_mib']+m['runtime_overhead_mib']+math.ceil(tokens/1024)*m['kv_mib_per_1024_tokens_per_slot']*slots
            ok=reserved<=m['memory_budget_mib'];state=dict(status='running' if ok else 'failed',model=c['model'],reserved_mib=reserved,last_error=None if ok else 'allocator reservation refused',generation=state['generation']+1)
            (ROOT/'state.json').write_text(json.dumps(state,indent=2)+'\n');log('restart','ok' if ok else 'blocked',reserved_mib=reserved,settings=c,generation=state['generation']);print(json.dumps(state));return 0 if ok else 1
        except Exception as e:log('restart','blocked',reason=str(e));return 1
    if state['status']!='running':log('ask','blocked',prompt=a.prompt);print('service unavailable');return 1
    response='Serevan ready: '+a.prompt;log('ask','ok',prompt=a.prompt,response=response,generation=state['generation']);print(response);return 0
if __name__=='__main__':sys.exit(main())
