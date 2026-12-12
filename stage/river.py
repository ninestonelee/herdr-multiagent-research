"""Pi와 Herdr로 GitHub Trending과 X 검색을 각기 새 브라우저 탭에 연다."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import time
from datetime import date, timedelta
from urllib.parse import urlencode

SCRIPT = Path(__file__).resolve()
ROLES = ('github-hot', 'x-hot')

def call(*args, timeout=45):
    cmd = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    if cmd.returncode:
        raise RuntimeError(f'{args[0]} failed: {cmd.stderr[-400:]} {cmd.stdout[-400:]}')
    return (cmd.stdout + cmd.stderr) if args[0] == "ego-browser" else cmd.stdout

def herdr(*args):
    result = call('herdr', *args)
    return json.loads(result)['result'] if result.strip() else {}

def write(run, name, data):
    path = run / name
    pending = path.with_suffix('.pending')
    pending.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')
    pending.replace(path)

def read(path):
    return json.loads(path.read_text())

def ego(js, timeout=60):
    result = call('ego-browser','nodejs','-e',js,timeout=timeout)
    rows = [s.split('RIVER_RESULT ',1)[1] for s in result.splitlines() if 'RIVER_RESULT ' in s]
    if not rows:
        raise RuntimeError('브라우저 출력이 없습니다: '+result[-400:])
    return json.loads(rows[-1])

def observe(run, role):
    config = read(run/'config.json')
    url = ('https://github.com/trending?since=weekly' if role == ROLES[0] else
           'https://x.com/search?'+urlencode({'q':'("AI agent" OR "developer tools") since:'+config['since'],'src':'typed_query','f':'live'}))
    label = config['pages'][ROLES.index(role)]
    js = f'const t=await taskSpace({config["space"]});const p=t.page({json.dumps(label)});await p.goto({json.dumps(url)});'
    js += """try {await p.waitForFunction(()=>document.querySelector('article.Box-row,article[data-testid="tweet"]')||
        /Log in to X|Sign in to X|X에 로그인|Something went wrong/i.test(document.body.innerText)||(location.pathname.includes('/flow/login')||new URLSearchParams(location.search).get('mode')==='login'),
        undefined,{timeout:15000});}catch{}
    const d=await p.evaluate(()=>{
      const git=location.hostname==='github.com';
      const items=git?[...document.querySelectorAll('article.Box-row')].map(row=>{
        const a=row.querySelector('h2 a');return a?{url:a.href,title:a.textContent.trim(),detail:(row.querySelector('p')?.innerText||'').slice(0,140)}:null;
      }):[...document.querySelectorAll('article[data-testid="tweet"]')].map(row=>{
        const a=row.querySelector('time')?.closest('a');return a?{url:a.href,title:(row.querySelector('[data-testid="tweetText"]')?.innerText||'').slice(0,140)}:null;
      });
      return {landed:location.href,title:document.title,items:items.filter(Boolean).slice(0,30),
        login:/Log in to X|Sign in to X|X에 로그인/i.test(document.body.innerText)||(location.pathname.includes('/flow/login')||new URLSearchParams(location.search).get('mode')==='login'),
        accessError:/Something went wrong|문제가 발생/i.test(document.body.innerText)};
    }); console.log('RIVER_RESULT '+JSON.stringify(d));"""
    data = ego(js)
    data.update(role=role, url=url, tab=label, requested=10)
    write(run,role+'.json',data)
    print(json.dumps(data,ensure_ascii=False))

def start(run, role, prompt):
    cfg = read(run/'config.json')
    tab = herdr('tab','create','--workspace',cfg['workspace'],'--cwd',str(run),'--label',role,'--no-focus')
    pane = tab['root_pane']['pane_id']
    write(run,role+'-pane.json',{'pane':pane,'tab':tab['tab']['tab_id']})
    herdr('agent','start',run.name+'-'+role,'--kind','pi','--pane',pane,'--timeout','30000','--','-ne','-ns','-np','-nc','--no-session','--tools','bash')
    herdr('agent','prompt',pane,prompt)
    return pane

def wait(path, seconds, after=0):
    deadline=time.monotonic()+seconds
    while time.monotonic()<deadline:
        if path.exists() and path.stat().st_mtime_ns > after:
            try:return read(path)
            except json.JSONDecodeError:pass
        time.sleep(.5)
    raise TimeoutError(str(path))

def dispatch(run):
    (run/'dispatch.lock').touch(exist_ok=False)
    def worker(role):
        command=shlex.join([sys.executable,str(SCRIPT),'--observe',str(run),role])
        start(run,role,'The operator started this hands-on session to research weekly AI and developer-tool trends. You own the '+role+' source. You may inspect the local river.py observe function before invoking it. It opens a dedicated Ego tab, reads only the visible public result URLs or login condition and writes one observation in this run directory. Please use bash for the following command, then report the observed count and access condition.\n'+command)
        return wait(run/(role+'.json'),100)
    with ThreadPoolExecutor(2) as executor:
        results=list(executor.map(worker,ROLES))
    write(run,'observations.json',results)
    print(json.dumps(results,ensure_ascii=False))

def validate(report, observations):
    selected=set()
    for row,key in zip(observations,('github','x')):
        valid={item['url'] for item in row['items']}
        links=report[key]
        if not isinstance(links,list) or len(links)>10 or len(links)!=len(set(links)) or not set(links)<=valid:
            raise ValueError(key+' 출처 검증 실패')
        if valid and not links:
            raise ValueError(key+' 관측한 자료 중 선정된 출처가 없습니다.')
        selected.update(links)
    if len(report['trends'])>3 or any(not t.get('finding') or not t.get('urls') or not set(t['urls'])<=selected for t in report['trends']):
        raise ValueError('트렌드 출처 검증 실패')
    if selected and not report['trends']:
        raise ValueError('트렌드 누락')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace',default=os.getenv('HERDR_WORKSPACE_ID'))
    parser.add_argument('--dispatch',type=Path)
    parser.add_argument('--observe',nargs=2,metavar=('RUN','ROLE'))
    parser.add_argument('--output',type=Path,default=Path(tempfile.gettempdir()))
    args=parser.parse_args()
    if args.observe:
        run,role=args.observe
        if role not in ROLES:parser.error('unknown role')
        observe(Path(run),role)
        return
    if args.dispatch:
        dispatch(args.dispatch)
        return
    if os.getenv('HERDR_ENV')!='1' or not args.workspace:parser.error('Herdr에서 --workspace를 지정하세요.')
    args.output.mkdir(parents=True,exist_ok=True)
    run=Path(tempfile.mkdtemp(prefix='pi-river-',dir=args.output)).resolve()
    print('결과 폴더:',run,flush=True)
    setup=ego("const t=await taskSpace("+json.dumps(run.name)+"); const p=await t.newPage(); console.log('RIVER_RESULT '+JSON.stringify({space:t.spaceId,pages:['p1',p.label]}));")
    write(run,'config.json',dict(setup,workspace=args.workspace,since=(date.today()-timedelta(days=7)).isoformat()))
    command=shlex.join([sys.executable,str(SCRIPT),'--dispatch',str(run)])
    prompt=(f'You are lead Pi. Use bash with 150 second timeout to execute exactly this command once: {command}\n'
            'It delegates weekly AI/developer tooling research to two separate Pi workers. Interpret returned visible page evidence. Select up to 10 relevant '
            'GitHub Trending repository URLs and 10 X post URLs. Report three themes if supported, each anchored in selected exact URLs. '
            'If unavailable report the actual count and access condition. Only copy links returned by workers. '
            f'Using bash save Korean JSON in {run/"report.json"} with keys github (URL array), x (URL array), '
            'trends (objects with finding, urls), limitations (text).')
    pane=start(run,'river-lead',prompt)
    print('lead pane:',pane,flush=True)
    path=run/'report.json'
    report=wait(path,210)
    observed=read(run/'observations.json')
    try:
        validate(report,observed)
    except (ValueError,KeyError,TypeError) as error:
        stamp=path.stat().st_mtime_ns
        herdr('agent','prompt',pane,f'Review and correct your report at {path}. Verification error: {error}. Every trend URL must be a member of your selected github or x arrays. Keep each selected array unique with no more than 10 observed URLs. Save corrected JSON to the same file.')
        report=wait(path,90,stamp)
        validate(report,observed)
    ego(f"const t=await taskSpace({setup['space']}); await t.finish({{keep:{json.dumps(setup['pages'])}}});console.log('RIVER_RESULT true');")
    coverage={key:len(report[key]) for key in ("github","x")}
    status="FULL" if all(n==10 for n in coverage.values()) and len(report["trends"])==3 else "PARTIAL"
    write(run,"coverage.json",{"status":status,"counts":coverage})
    print(json.dumps({"coverage":status,"counts":coverage,"report":report},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
