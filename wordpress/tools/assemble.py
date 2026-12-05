import json,sys,os,re
T=sys.argv[1] if len(sys.argv)>1 else 'out/apana-astra-child'; os.makedirs('site',exist_ok=True)
pages=json.load(open(T+'/../pages.json'))
top=open(T+'/parts/shell-top.html').read(); bot=open(T+'/parts/shell-bottom.html').read()
head=open('/home/user/apana-insurance-preview/v2/index.html').read().split('<body>')[0]
head=re.sub(r'<style>.*?</style>','<link rel="stylesheet" href="/assets/apana.css">',head,flags=re.S)
for p in pages:
    c=p['content'].replace('<!-- wp:html -->','').replace('<!-- /wp:html -->','')
    d='site/'+('' if p['view']=='home' else p['slug'])
    os.makedirs(d,exist_ok=True)
    open(d+'/index.html','w').write(head+'<body data-apana-view="'+p['view']+'">\n'+top+c+bot+'<script>window.APANA_FORMS={url:"/ajax"}</script><script src="/assets/apana.js"></script></body></html>')
os.system('mkdir -p site/assets && cp '+T+'/assets/* site/assets/')
