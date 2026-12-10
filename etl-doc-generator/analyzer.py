import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads(Path(__file__).with_name('config.json').read_text())
OUT = ROOT / 'ETL_Documentation'

def label(s):
    return re.sub(r'[^\w .:/()-]', '_', str(s))[:150]

def name(n):
    if isinstance(n, ast.Name): return n.id
    if isinstance(n, ast.Attribute): return name(n.value) + '.' + n.attr
    if isinstance(n, ast.Call): return name(n.func) + '()'
    return '?'

def scan(p):
    t = ast.parse(p.read_text(encoding='utf-8-sig'), filename=str(p))
    imports, calls, classes, steps, tables, states = [], [], [], [], [], []
    for n in ast.walk(t):
        if isinstance(n, ast.Import): imports.extend(a.name for a in n.names)
        if isinstance(n, ast.ImportFrom):
            base = n.module or ''
            if n.level:
                pkg = p.relative_to(ROOT).parts[:-n.level]
                base = '.'.join((*pkg, *([base] if base else [])))
            imports.extend([base] + [base+'.'+a.name for a in n.names])
        if isinstance(n, ast.Call):
            fn = name(n.func); calls.append((n.lineno, fn))
            if fn.split('.')[-1] in {'table','saveAsTable','insertInto'} and n.args and isinstance(n.args[0],ast.Constant) and isinstance(n.args[0].value,str):
                v=n.args[0].value
                if re.fullmatch(r'[\w.$]+',v): tables.append(v)
            for k in n.keywords:
                if k.arg=='dbtable' and isinstance(k.value,ast.Constant) and isinstance(k.value.value,str) and re.fullmatch(r'[\w.$]+',k.value.value): tables.append(k.value.value)
        if isinstance(n, ast.ClassDef):
            attrs=sorted({x.attr for x in ast.walk(n) if isinstance(x,ast.Attribute) and isinstance(x.value,ast.Name) and x.value.id=='self' and isinstance(x.ctx,ast.Store)})
            classes.append({'name':n.name,'bases':[name(b) for b in n.bases],'methods':[x.name for x in n.body if isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef))],'attributes':attrs})
        if isinstance(n,(ast.Assign,ast.AnnAssign)):
            targets=n.targets if isinstance(n,ast.Assign) else [n.target]
            if any(re.search(r'(status|state)$',name(x),re.I) for x in targets) and isinstance(n.value,ast.Constant) and isinstance(n.value.value,str) and re.fullmatch(r'[A-Za-z_ ]{1,40}',n.value.value): states.append(n.value.value)
    def walk(body, depth=0):
        for n in body:
            desc=type(n).__name__
            if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)): desc+=' '+n.name
            elif isinstance(n,(ast.Assign,ast.AnnAssign,ast.Expr,ast.Return)):
                value=n.value
                if value is not None: desc+=' '+', '.join(name(x.func) for x in ast.walk(value) if isinstance(x,ast.Call))
            elif isinstance(n,(ast.If,ast.While)): desc+=' condition (see source)'
            steps.append((n.lineno,depth,desc))
            for field in ('body','orelse','finalbody'):
                child=getattr(n,field,[])
                if isinstance(child,list) and child:
                    if field!='body': steps.append((n.lineno,depth,field))
                    walk(child,depth+1)
            for h in getattr(n,'handlers',[]):
                steps.append((h.lineno,depth,'Exception handler')); walk(h.body,depth+1)
    walk(t.body)
    return dict(imports=sorted(set(imports)),calls=sorted(calls),classes=classes,steps=steps,tables=sorted(set(tables)),states=sorted(set(states)))

def rel(p): return p.relative_to(ROOT).as_posix()
def graph(nodes, edges, direction='TD'):
    return '\n'.join(['flowchart '+direction]+[f'    N{i}["{label(v)}"]' for i,v in enumerate(nodes)]+[f'    N{a} --> N{b}' for a,b in edges])
def generate(p, closure, data, deps):
    files=[p]+sorted(closure-{p}); ids={x:i for i,x in enumerate(files)}
    d=data[p]; edges=sorted((ids[x],ids[y]) for x in files for y in deps[x] if y in ids)
    diagrams={'dependency':graph([rel(x) for x in files],edges,'LR')}
    # Lexical outline, not a runtime control-flow graph.
    steps=d['steps']; nodes=['Source outline']+[f'L{ln} {s}' for ln,depth,s in steps]; links=[]; stack=[0]
    for i,(_,depth,_) in enumerate(steps,1):
        stack=stack[:depth+1]; links.append((stack[-1],i)); stack.append(i)
    diagrams['flowchart']=graph(nodes,links)
    cl=[(x,c) for x in files for c in data[x]['classes']]; lines=['classDiagram']; cmap={}
    for i,(x,c) in enumerate(cl):
        cmap.setdefault(c['name'],[]).append(i); lines.append(f'    class C{i}["{label(c["name"])}"]')
        lines.extend(f'    C{i} : +{label(a)}' for a in c['attributes']); lines.extend(f'    C{i} : +{label(m)}()' for m in c['methods'])
    for i,(x,c) in enumerate(cl):
        for b in c['bases']:
            candidates=cmap.get(b,[])
            if len(candidates)==1 and candidates[0]!=i: lines.append(f'    C{candidates[0]} <|-- C{i} : inferred')
    if not cl: lines.append('    class NoClassesDetected')
    diagrams['class_diagram']='\n'.join(lines)
    lines=['sequenceDiagram','    participant P as Pipeline source','    participant U as Call sites','    Note over P,U: Lexical order only - not runtime sequence']
    lines.extend(f'    P->>U: L{ln} {label(fn)}' for ln,fn in d['calls']); diagrams['sequence_diagram']='\n'.join(lines)
    states=sorted({s for x in files for s in data[x]['states']}); diagrams['state_diagram']='\n'.join(['stateDiagram-v2']+[f'    state "{label(s)}" as S{i}' for i,s in enumerate(states or ['No explicit states detected'])])
    tables=sorted({s for x in files for s in data[x]['tables']}); diagrams['er_diagram']='\n'.join(['erDiagram']+[f'    E{i}["{label(s)}"]' for i,s in enumerate(tables or ['No literal tables detected'])])
    tech=[]
    for token,title in [('pyspark','Spark'),('oracle','Oracle'),('kafka','Kafka'),('airflow','Airflow'),('datalake','Data lake'),('minio','MinIO'),('hdfs','HDFS')]:
        if any(token in s.lower() for x in files for s in data[x]['imports']+[fn for _,fn in data[x]['calls']]): tech.append(title+' (reference)')
    diagrams['architecture']=graph([p.stem]+tech,[(0,i) for i in range(1,len(tech)+1)],'LR')
    lines=['mindmap','  root((Pipeline))']+[f'    M{i}[{label(rel(x))}]' for i,x in enumerate(files)]; diagrams['mindmap']='\n'.join(lines)
    groups={'Read':{'read','load','jdbc','table'},'Transform':{'filter','where','select','join','withColumn','groupBy','agg'},'Write':{'save','saveAsTable','insertInto','write'}}
    blocks=[g for g,methods in groups.items() if any(fn.split('.')[-1] in methods for x in files for _,fn in data[x]['calls'])]; diagrams['block_diagram']='\n'.join(['block-beta',f'  columns {max(1,len(blocks))}']+[f'  B{i}["{b}"]' for i,b in enumerate(blocks or ['No recognized stages'])])
    folder=OUT/p.stem; folder.mkdir(parents=True,exist_ok=True); dest=folder/'diagrams'; dest.mkdir(exist_ok=True)
    readme=[f'# {p.stem}','', 'Static analysis; diagrams are evidence inventories, not verified runtime behavior.','', '[AI algorithm (when generated)](algorithm.md) | [Static outline](algorithm_static.md) | [Analysis JSON](analysis.json) | [Dependencies](common_dependencies.md)']
    for key,value in diagrams.items():
        (dest/(key+'.mmd')).write_text(value+'\n',encoding='utf-8'); readme.extend(['', '## '+key.replace('_',' ').title(),'','```mermaid',value,'```'])
    (folder/'README.md').write_text('\n'.join(readme)+'\n',encoding='utf-8')
    algorithm=['# Source-derived algorithm','', 'Lexical outline; function definitions are not executions. Conditions and expressions are referenced rather than copied to avoid exposing literals.','']
    for x in files:
        algorithm.extend(['## '+rel(x),'']+[f'{"  "*depth}- L{ln}: {s}' for ln,depth,s in data[x]['steps']]+[''])
    (folder/'algorithm_static.md').write_text('\n'.join(algorithm),encoding='utf-8')
    (folder/'common_dependencies.md').write_text('# Resolved dependencies\n\n'+'\n'.join(f'- `{rel(x)}` imports `{rel(y)}`' for x in files for y in sorted(deps[x]))+'\n',encoding='utf-8')
    (folder/'analysis.json').write_text(json.dumps({rel(x):data[x] for x in files},indent=2)+'\n',encoding='utf-8')

def main():
    pipelines=sorted((ROOT/'src/Scripts').glob('*.py')); common=sorted((ROOT/'common').rglob('*.py'))
    if not pipelines: raise SystemExit('No pipeline files found')
    files=pipelines+common; data={p:scan(p) for p in files}; index={'.'.join(p.relative_to(ROOT).with_suffix('').parts):p for p in files}
    for p in files:
        if p.name=='__init__.py': index['.'.join(p.relative_to(ROOT).parts[:-1])]=p
    deps={p:set() for p in files}
    for p in files:
        for imp in data[p]['imports']:
            for candidate in (imp, '.'.join((*p.relative_to(ROOT).parts[:-1],imp))):
                if candidate in index and index[candidate]!=p: deps[p].add(index[candidate])
    OUT.mkdir(exist_ok=True)
    selected=[p for p in pipelines if p.name not in CFG['exclude_files']]
    for p in selected:
        seen=set(); todo=[p]
        while todo:
            x=todo.pop()
            if x not in seen: seen.add(x); todo.extend(deps[x]-seen)
        generate(p,seen,data,deps)
    (OUT/'README.md').write_text('# ETL documentation\n\n'+'\n'.join(f'- [{p.stem}]({p.stem}/README.md)' for p in selected)+'\n',encoding='utf-8')
    dest=OUT/'Common'; dest.mkdir(exist_ok=True)
    (dest/'common_dependencies.md').write_text('# Common modules\n\n'+'\n'.join(f'- `{rel(p)}`: '+', '.join(rel(x) for x in sorted(deps) if p in deps[x]) for p in common)+'\n',encoding='utf-8')
    (OUT/'analysis_errors.json').write_text('{}\n',encoding='utf-8')
    print(f'Generated {len(selected)} pipeline reports')
if __name__=='__main__': main()
