"""Validate confirmed V3.1 manifest and build a pending-only plan; no model calls."""
import argparse,json,pathlib,sys
CAT=pathlib.Path(__file__).resolve().parents[1]/'references/catalog.json'
def prepare(m):
    c=json.loads(CAT.read_text(encoding='utf-8'))
    if not isinstance(m,dict) or m.get('version')!='V3.1' or m.get('review_status')!='confirmed' or m.get('batch_status')!='not_executed':
        raise ValueError('需使用已確認 V3.1 批量設定')
    sl=m.get('selected'); req=m.get('required'); opt=m.get('optional')
    if not isinstance(sl,list) or not all(isinstance(i,str) for i in sl) or len(sl)!=40 or len(set(sl))!=40 or not set(c['core']).issubset(sl) or not set(sl).issubset(c['core']+c['elective']):
        raise ValueError('需20必選及20個唯一合法自選')
    if req!=c['required'] or not isinstance(opt,list) or not all(isinstance(i,str) for i in opt) or len(opt)!=len(set(opt)) or not set(opt).issubset(c['optional']):
        raise ValueError('章節不合法')
    lang=m.get('output_language')
    if lang not in ('zh-Hant','zh-Hans') or m.get('language')!=lang:
        raise ValueError('語言不合法')
    return {'schema':'tcm-study-notes-queue-v1','language':lang,
            'status':'pending','confirmation':'manifest_checked_not_execution_authorization',
            'jobs':[{'disease':d,'sections':req+opt,'status':'pending','source_status':'needs_review'} for d in sl]}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest',type=pathlib.Path)
    p.add_argument('--out',required=True,type=pathlib.Path)
    a=p.parse_args()
    try:
        plan=prepare(json.loads(a.manifest.read_text(encoding='utf-8-sig')))
        # refuse overwriting an existing plan (it may include user progress)
        with a.out.open('x',encoding='utf-8') as f:json.dump(plan,f,ensure_ascii=False,indent=2);f.write('\n')
    except (OSError,ValueError,TypeError) as e:
        print(str(e),file=sys.stderr);return 1
    print(f"40 pending jobs; 0 generated: {a.out}");return 0
if __name__=='__main__':sys.exit(main())
