import re,sys,glob,os
src=os.path.expanduser('~/Projects/agentreadyinbound-astro/src/content/levels')
spec=open(os.path.expanduser('~/Projects/agent-ready-inbound-spec/SPEC.md')).read()
readme=open(os.path.expanduser('~/Projects/agent-ready-inbound-spec/README.md')).read()
bad=0
for f in sorted(glob.glob(src+'/*.md')):
    fm=open(f).read().split('---')[1]
    get=lambda k: re.search(r'^'+k+r': (.*)$',fm,re.M).group(1).strip()
    name,test,passing=get('name'),get('test'),get('passing')
    for label,doc in (('SPEC',spec),('README',readme)):
        ok_t=test in doc; ok_p=passing in doc
        if label=='SPEC':
            ok_t=f'**Test question (Normative):** {test}' in spec
            ok_p=f'**Passing line (Normative):** {passing}' in spec
        print(f"{name:13}{label:7} test={'OK' if ok_t else 'DRIFT'} passing={'OK' if ok_p else 'DRIFT'}")
        bad+= (not ok_t)+(not ok_p)
print('drift count',bad); sys.exit(bad)
