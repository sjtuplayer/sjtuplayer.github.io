#!/usr/bin/env python3
"""Check homepage data integrity and local links without network or dependencies."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, sys
ROOT=Path(__file__).resolve().parent.parent
class Page(HTMLParser):
 def __init__(self): super().__init__(); self.refs=[];self.ids=[];self.headings=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='h1':self.headings+=1
  for k in ['href','src','poster','data-src']:
   if k in a:self.refs.append(a[k])
p=Page(); p.feed((ROOT/'index.html').read_text())
errors=[]
for ref in p.refs:
 if not ref.strip(): errors.append('Empty reference')
 u=urlsplit(ref)
 if u.scheme or u.netloc:continue
 if u.path:
  f=ROOT/unquote(u.path.lstrip('/'))
  if not f.exists():errors.append('Missing local resource '+str(f))
  if f.is_dir() and not (f/'index.html').is_file():errors.append('Missing directory index '+str(f))
 elif u.fragment and u.fragment not in p.ids:errors.append('Missing anchor '+u.fragment)
if len(p.ids)!=len(set(p.ids)):errors.append('Duplicate IDs')
if p.headings!=1:errors.append('Expected one h1')
d=json.loads((ROOT/'data/homepage.json').read_text())
page=(ROOT/'index.html').read_text()
if page.count('class="paper"')!=len(d['papers']):errors.append('Generated paper count differs from data')
if len({paper['title'] for paper in d['papers']})!=len(d['papers']):errors.append('Duplicate paper titles')
from html import escape
for paper in d['papers']:
 if escape(paper['title']) not in page:errors.append('Paper missing from HTML '+paper['title'])
 if not paper['authors_html']:errors.append('Missing authors '+paper['title'])
 if len({(l['label'],l['url']) for l in paper['links']})!=len(paper['links']):errors.append('Duplicate resource '+paper['title'])
for item in d['news']:
 if item['html'] not in page:errors.append('News missing from HTML '+item.get('date',item.get('year','')))
for honor in d['honors']:
 title,year=honor.rsplit(',',1)
 if escape(title.strip()) not in page:errors.append('Honor missing from HTML '+title)
if 'https://arxiv.org/abs/2512.13465' not in (ROOT/'index.html').read_text():errors.append('Missing corrected PoseAnything link')
# Regressions for the current academic homepage.
if d['news'] != sorted(d['news'], key=lambda n:n.get('date',n.get('year','')), reverse=True):errors.append('News is not newest first')
if 'additional_acceptances' in d:errors.append('Acceptance announcements must be merged into news')
if 'More acceptances' in page or 'additional-acceptances' in page:errors.append('Separate acceptance section reintroduced')
news_section=page.split('<section id="news"',1)[1].split('</section>',1)[0]
for title in ['Omni-Customizer','CineDance','SuperSVG++','PAGE']:
 if title not in news_section:errors.append('Acceptance missing from News '+title)
for job in d.get('experience', []):
 for key in ['organization','role','description']:
  if escape(job[key]) not in page:errors.append('Missing experience field '+job[key])
experience_section=page.split('<section id="experience"',1)[1].split('</section>',1)[0]
for expected in ['2026.12 – Present','2026.04 – 2026.11','Research Scientist','ByteDance Seed · Seedance']:
 if expected not in experience_section:errors.append('Missing Seedance experience '+expected)
for paper in d['papers']:
 if paper.get('status') == 'preprint' and (paper['venue'] != 'arXiv' or not paper.get('arxiv_id')):
  errors.append('Preprint must have an explicit arXiv identity '+paper['id'])
 if paper['id'] == 'paper-omni-customizer' and paper['venue'] != 'ICLR 2027':errors.append('Omni-Customizer venue regression')
coworld=next((paper for paper in d['papers'] if paper['id']=='paper-coworld'),None)
if not coworld or coworld.get('arxiv_id')!='2612.11927' or coworld.get('status')!='preprint':errors.append('Missing verified CoWorld preprint')
for required in ['Publications &amp; Preprints','Ph.D. Student','Shanghai Jiao Tong University','Prof. Ran Yi','首届混元学者']:
 if required not in page:errors.append('Missing requested profile/content '+required)
for removed in ['Project Demos','href="#selected"','Research opportunities.','Our group welcomes self-motivated research interns','首届中国电子学会']:
 if removed in page:errors.append('Removed text reintroduced '+removed)
if errors:
 print('\n'.join(errors));sys.exit(1)
print(f'PASS — {len(d["papers"])} publications, {len(d["news"])} news items, {len(d["honors"])} honors. All {len(p.refs)} homepage references pass local checks. Remote URL availability is outside this test.')
