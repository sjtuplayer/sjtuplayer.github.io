#!/usr/bin/env python3
"""Build the academic homepage with Python's standard library."""
from pathlib import Path
from html import escape as e
from datetime import date
import json

ROOT = Path(__file__).resolve().parent.parent
d = json.loads((ROOT / 'data/homepage.json').read_text())
SCHOLAR = 'https://scholar.google.cz/citations?user=Jm5qsAYAAAAJ&hl=zh-CN&authuser=1'

def link(url, label, cls=''):
    return f'<a class="{cls}" href="{e(url, quote=True)}">{label}</a>'

def paper(p):
    resources = ' '.join(link(x['url'], e(x['label']), 'resource') for x in p['links'])
    summary = f'<details class="abstract"><summary>Summary</summary><p>{e(p["summary"])}</p></details>' if p['summary'] else ''
    venue = p['venue'] + (' · ' + p['year'] if p['year'] not in p['venue'] else '')
    if p.get('status') == 'preprint':
        venue = 'arXiv ' + p.get('arxiv_id', '') + ' · ' + p['year']
    title = link(p['url'], e(p['title'])) if p.get('url') else e(p['title'])
    if p.get('thumbnail'):
        media = f'<div class="paper-image"><img src="{p["thumbnail"]}" alt="" width="280" height="180" loading="lazy" decoding="async"></div>'
    else:
        media = f'<div class="paper-label" aria-hidden="true"><span>{e(p["venue"])}</span><strong>{e(p["title"].split(":")[0])}</strong></div>'
    return f'''<article class="paper" id="{p['id']}" data-category="{p['category']}" data-year="{p['year']}" data-status="{p.get('status', 'published')}">
    {media}
    <div class="paper-body"><h3>{title}</h3><p class="authors">{p['authors_html']}</p><p class="paper-meta">{e(venue)}</p><div class="resources">{resources}</div>{summary}</div></article>'''

def news(n):
    if n.get('date'):
        label = n['date'][:7].replace('-', '.')
        stamp = f'<time datetime="{n["date"]}">{label}</time>'
    else:
        stamp = f'<span class="news-year" title="Venue year, acceptance month unavailable">{e(n["year"])}</span>'
    return f'<li>{stamp}<div>{n["html"]}</div></li>'

page = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Teng Hu | 胡腾</title><meta name="author" content="Teng Hu">
<meta name="description" content="Teng Hu, Research Scientist at ByteDance Seed, working on Seedance, and a Ph.D. student at Shanghai Jiao Tong University advised by Prof. Ran Yi. Research in video generation, world models, and multimodal generative models.">
<meta name="theme-color" content="#ffffff"><meta property="og:title" content="Teng Hu | 胡腾"><meta property="og:description" content="Research and publications in computer vision and generative models."><meta property="og:type" content="website">
<link rel="icon" href="assets/home/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/home/academic.css"><script src="assets/home/academic.js" defer></script>
</head><body id="top"><a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="header-inner"><a class="wordmark" href="#top">Teng Hu</a><nav aria-label="Main navigation"><a href="#about">About</a><a href="#news">News</a><a href="#research">Papers</a><a href="#experience">Experience</a><a href="#honors">Honors & awards</a></nav></div></header>
<div class="page-layout"><aside class="profile" aria-label="Profile"><a class="portrait-link" href="images/me_3.jpg"><img class="portrait" src="assets/home/portrait.webp" alt="Teng Hu" width="220" height="309" fetchpriority="high"></a><h1>Teng Hu <span lang="zh">胡腾</span></h1><p class="profile-role">Research Scientist</p><p class="affiliation"><a href="https://seed.bytedance.com/">ByteDance Seed</a></p><p class="profile-lab">Seedance Team</p><div class="profile-academic"><p class="academic-degree">Ph.D. Student</p><p class="academic-school"><a href="https://www.sjtu.edu.cn/">Shanghai Jiao Tong University</a></p><p class="academic-advisor">Advisor · <a href="https://yiranran.github.io/">Prof. Ran Yi</a></p></div><ul class="profile-links"><li><a href="mailto:hu-teng@sjtu.edu.cn"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 6 9 7 9-7"/></svg>Email</a></li><li>'''
page += link(SCHOLAR, '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m2 8 10-5 10 5-10 5Z M6 10v6q6 5 12 0v-6 M22 8v9"/></svg>Google Scholar')
page += '''</li><li><a href="https://github.com/sjtuplayer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m8 7-5 5 5 5 M16 7l5 5-5 5 M14 4l-4 16"/></svg>GitHub</a></li></ul></aside>
<main id="main"><section id="about" aria-labelledby="about-title"><h2 id="about-title">About Me</h2><p>Hi! I am <strong>Teng Hu (胡腾)</strong>, a <strong>Research Scientist</strong> at <a href="https://seed.bytedance.com/">ByteDance Seed</a>, working on the <strong>Seedance</strong> team. My research focuses on <strong>video generation</strong>, <strong>world models</strong>, and <strong>multimodal generative models</strong>.</p><p>I am also a <strong>Ph.D. student in Computer Science</strong> at <strong>Shanghai Jiao Tong University (SJTU)</strong>, advised by <a href="https://yiranran.github.io/">Prof. Ran Yi</a> in the <a href="https://dmcv.sjtu.edu.cn/">Digital Media & Computer Vision Laboratory (DMCV)</a>.</p><p>My research is supported by the <strong>National Natural Science Foundation of China for Young Ph.D. Students</strong> (国家自然科学基金青年学生基础研究项目（博士生）). I was selected as an <strong>inaugural Hunyuan Scholar</strong> (首届混元学者).</p>
<h3 class="subheading">Research Interests</h3><ul class="interests"><li><strong>Controllable image and video generation</strong> — joint audio-video generation, customization, motion control, video editing, and long-form generation.</li><li><strong>World models</strong> — multi-agent interaction, interactive environments, long-horizon generation, and physical consistency.</li><li><strong>Multimodal understanding and efficient adaptation</strong> — cross-modal semantic alignment, instruction understanding, and parameter-efficient fine-tuning.</li></ul></section>
<section id="news" aria-labelledby="news-title"><h2 id="news-title">News</h2><ul class="news-list">'''
page += ''.join(news(n) for n in d['news'][:8])
page += '</ul><details class="older-news"><summary>Earlier updates</summary><ul class="news-list">' + ''.join(news(n) for n in d['news'][8:]) + '</ul></details></section>'
page += f'''<section id="research" aria-labelledby="research-title"><h2 id="research-title">Publications &amp; Preprints</h2><p class="publication-note">Published and accepted papers, together with publicly available arXiv preprints. See also {link(SCHOLAR, 'Google Scholar')}. <span>* Equal contribution</span></p><div class="research-tools" hidden><div class="status-filters" role="group" aria-label="Filter papers by publication status"><button type="button" data-status-filter="all" aria-pressed="true">All papers</button><button type="button" data-status-filter="published" aria-pressed="false">Published / Accepted</button><button type="button" data-status-filter="preprint" aria-pressed="false">arXiv</button></div><div class="filters" role="group" aria-label="Filter publications by topic">'''
for value, label in [('all', 'All topics'), ('generation', 'Image & video'), ('world', 'World models'), ('adaptation', 'Model adaptation'), ('graphics', 'Neural graphics'), ('anomaly', 'Anomaly detection'), ('vision', 'Efficient vision')]:
    page += f'<button type="button" data-filter="{value}" aria-pressed="{str(value == "all").lower()}">{label}</button>'
page += '''</div><label class="search"><span class="sr-only">Search papers</span><input type="search" id="paper-search" placeholder="Search papers…" autocomplete="off"></label></div><p id="result-count" class="result-count" role="status" hidden></p><div class="paper-list">'''
page += ''.join(paper(p) for p in d['papers'])
page += '''</div><div id="no-results" hidden><h3>No matching papers</h3><p>Try a different keyword or topic.</p><button type="button" id="reset-search">Clear filters</button></div></section>
'''
page += '<section id="experience" aria-labelledby="experience-title"><h2 id="experience-title">Experience</h2><div class="experience-list">'
for job in d.get('experience', []):
    dates = job['start'].replace('-', '.') + ' – ' + job['end'].replace('-', '.')
    page += f'<article class="experience-entry"><div class="experience-heading"><h3>{e(job["organization"])}</h3><p class="experience-dates">{dates}</p></div><p class="experience-role">{e(job["role"])}</p><p>{e(job["description"])}</p></article>'
page += '</div></section>'
page += '''<section id="honors" aria-labelledby="honors-title"><h2 id="honors-title">Honors & Awards</h2><ul class="honors-list">'''
for honor in d['honors']:
    title, year = honor.rsplit(',', 1)
    page += f'<li><span class="honor-year">{e(year.strip())}</span><span>{e(title.strip())}</span></li>'
page += '''</ul></section><footer><span>© Teng Hu · ByteDance Seed</span><a href="#top">Back to top ↑</a></footer></main></div></body></html>'''
(ROOT / 'index.html').write_text(page)
print(f'Built academic homepage with {len(d["papers"])} papers, {len(d["news"])} news items and {len(d["honors"])} honors.')
