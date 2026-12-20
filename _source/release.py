"""Build portable files. Optionally set SITE_URL or use the hosting provider URL."""
import os,re,shutil,runpy
from pathlib import Path
from urllib.parse import urlsplit
root=Path(__file__).resolve().parent.parent
os.chdir(root)
context=runpy.run_path('_source/build.py')
out=Path(os.getenv('OUTPUT_DIR','dist'))
out.mkdir(exist_ok=True,parents=True)
url=next((os.environ[key] for key in ('SITE_URL','CF_PAGES_URL','URL') if os.getenv(key)), '').rstrip('/')
if url and (not url.startswith('https://') or not re.fullmatch(r'https://[\w.-]+(?::\d+)?(?:/[\w.-]+)*',url)):
 raise ValueError('Use an HTTPS site URL')
demo=urlsplit(url).hostname in ('qasite.ru','www.qasite.ru','starscream001.github.io')
links=[]
for slug in ['index']+[item[0] for item in context['items']]:
 filename=slug+'.html'
 html=Path(filename).read_text()
 html=re.sub('<section class="wrap examples".*?</section>','',html,flags=re.S)
 html=html.replace('https://qasite.ru/', (url+'/') if url else '')
 if not demo:html=html.replace('noindex,follow','index,follow,max-image-preview:large')
 if url:
  link=url+'/'+('' if slug=='index' else filename)
  photo=url+'/sanitary/'+('hero' if slug=='index' else slug)+'.webp'
  links.append(link)
  html=html.replace('</head>',f'<link rel="canonical" href="{link}"><meta property="og:url" content="{link}"></head>')
 (out/filename).write_text(html)
shutil.copytree('sanitary',out/'sanitary',dirs_exist_ok=True,ignore=shutil.ignore_patterns("review*.webp"))
robots='User-agent: *\nAllow: /\n'
sitemap=out/'sitemap.xml'
if url and not demo:
 sitemap.write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{link}</loc></url>' for link in links)+'</urlset>')
 robots+='Sitemap: '+url+'/sitemap.xml\n'
else:sitemap.unlink(missing_ok=True)
(out/'robots.txt').write_text(robots)
