#!/usr/bin/env python3
"""Build the Simscuit topic pages from simscuit/<slug>.md.

Usage:  pip install markdown   (once)
        python3 tools/build_simscuit_pages.py

Each Markdown file has: '# Title', a '> summary' line, a '- Key: value' facts list,
'## ' sections, and an optional '## Questions' section of '### question' + answer.
Writes simscuit/<slug>/index.html with FAQPage, WebPage and BreadcrumbList JSON-LD.
"""
import html, json, os, re, sys
try:
    import markdown
except ImportError:
    sys.exit('Install the markdown package first: pip install markdown')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://africanews.blog'
DATE = '2026-12-24'
PAGES = [  # slug, nav label, header image, figure (src, w, h, alt, caption, render?)
 ('pricing', 'Pricing and plans', 'simscuit/scene-bright-bench.webp', None),
 ('circuit-studio', 'Circuit Studio', 'simscuit/scene-workshop.webp',
  ('simscuit/electronics-lab.jpg', 1200, 630, 'The Simscuit bee at a bright workbench full of Arduino boards, sensors and a breadboard', 'Circuit Studio puts a whole electronics bench in the browser. Image: Simscuit', False)),
 ('pcb-design-studio', 'PCB Design Studio', 'simscuit/scene-bee-lab.webp',
  ('simscuit/traffic-light-pcb.webp', 1200, 750, '3D render of a two-layer circuit board with red, yellow and green LEDs designed in Simscuit', 'A two-layer board from PCB Design Studio, ready for a factory. Image: Simscuit', False)),
 ('3d-design-studio', '3D Design Studio', 'simscuit/scene-workshop.webp',
  ('simscuit/arduino-case-3d.webp', 1112, 900, '3D render of a two-part parametric enclosure for an Arduino Uno designed in Simscuit', 'A parametric Arduino enclosure from the 3D Design Studio. Image: Simscuit', True)),
 ('robotics-studio', 'Robotics Studio', 'simscuit/scene-bee-lab.webp', 'ROBOTS'),
 ('bee-ai', 'Bee, the AI assistant', 'simscuit/scene-bee-lab.webp',
  ('simscuit/scene-workshop.webp', 1200, 675, 'Illustration of the Simscuit bee coding at a laptop on a glowing electronics workbench', 'Bee, the assistant on every Simscuit page. Image: Simscuit', False)),
 ('for-schools', 'For schools', 'photos/zambia-students-computer-lab.webp',
  ('photos/schoolchildren-coding-robot.webp', 1200, 800, 'Primary school children gathered around a laptop programming a small wheeled robot', 'Children programming a robot in class. Photo: EU2017EE Estonian Presidency, <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener">CC BY 2.0</a>, via <a href="https://commons.wikimedia.org/wiki/File:Tallinn_Digital_Summit._Introduction_for_elementary_school_children_to_coding_through_a_robotics_programme_(36662719824).jpg" rel="noopener">Wikimedia Commons</a>', False)),
]
HERO_CREDIT = {'photos/zambia-students-computer-lab.webp': 'Header photo: students in a school computer lab in Zambia, Peace Corps, public domain, via <a href="https://commons.wikimedia.org/wiki/File:Zambian_kids_learning_how_to_use_computers.jpg" rel="noopener">Wikimedia Commons</a>.'}
ROBOTS = '''    <div class="g-gallery g-builds" style="grid-template-columns: repeat(3, 1fr); margin: 10px 0 24px;">
      <figure class="c-violet"><img src="/assets/images/simscuit/robot-arm.webp" width="640" height="400" alt="3D render of a six-axis robot arm in Simscuit" loading="lazy"><figcaption>Robot arm</figcaption></figure>
      <figure class="c-pink"><img src="/assets/images/simscuit/planetary-rover.webp" width="640" height="400" alt="3D render of a six-wheel planetary rover in Simscuit" loading="lazy"><figcaption>Planetary rover</figcaption></figure>
      <figure class="c-teal"><img src="/assets/images/simscuit/hexacopter.webp" width="640" height="400" alt="3D render of a hexacopter drone in Simscuit" loading="lazy"><figcaption>Hexacopter</figcaption></figure>
      <figure class="c-amber"><img src="/assets/images/simscuit/quadruped.webp" width="640" height="400" alt="3D render of a four-legged walking robot in Simscuit" loading="lazy"><figcaption>Quadruped</figcaption></figure>
      <figure class="c-sky"><img src="/assets/images/simscuit/mecanum-robot.webp" width="640" height="400" alt="3D render of a mecanum-wheel robot in Simscuit" loading="lazy"><figcaption>Mecanum robot</figcaption></figure>
      <figure class="c-lime"><img src="/assets/images/simscuit/four-wheel-rover.webp" width="640" height="400" alt="3D render of a red four-wheel rover in Simscuit" loading="lazy"><figcaption>Four-wheel rover</figcaption></figure>
    </div>
'''

def linkify(text):
    t = html.escape(text)
    t = re.sub(r'(https://[^\s,;]+)', r'<a href="\1" rel="noopener">\1</a>', t)
    return t

def build(slug, label, hero, fig):
    md = open(os.path.join(ROOT, 'simscuit', slug + '.md'), encoding='utf-8').read()
    lines = md.split('\n')
    title = lines[0][2:].strip()
    summary = next(l[2:].strip() for l in lines if l.startswith('> '))
    facts, source = [], None
    i = next(k for k, l in enumerate(lines) if l.startswith('- ') and ': ' in l)
    while i < len(lines) and lines[i].startswith('- '):
        k, v = lines[i][2:].split(': ', 1)
        if k == 'Source': source = v
        else: facts.append((k, v))
        i += 1
    rest = '\n'.join(lines[i:])
    main, _, qs = rest.partition('\n## Questions\n')
    qa = [(q.strip(), a.strip()) for q, a in re.findall(r'^### (.+?)\n(.+?)(?=\n### |\Z)', qs, re.S | re.M)]
    body = markdown.markdown(main, extensions=['tables'])
    body = body.replace('<table>', '<div class="table-scroll g-compare"><table>').replace('</table>', '</table></div>')
    # figure after the first section
    if fig:
        if fig == 'ROBOTS': figure = ROBOTS
        else:
            src, w, h, alt, cap, render = fig
            cls = 'g-art render c-teal' if render else ('g-photo' if src.startswith('photos/') else 'g-art c-violet')
            figure = f'''    <figure class="{cls}">
      <img src="/assets/images/{src}" width="{w}" height="{h}" alt="{html.escape(alt)}" loading="lazy">
      <figcaption>{cap}</figcaption>
    </figure>
'''
        parts = body.split('<h2>', 2)
        if len(parts) == 3: body = parts[0] + '<h2>' + parts[1] + figure + '<h2>' + parts[2]
        else: body += figure
    dl = '\n'.join(f'        <dt>{html.escape(k)}</dt><dd>{linkify(v)}</dd>' for k, v in facts)
    faq = ''.join(f'''      <div class="faq-item">
        <h3>{html.escape(q)}</h3>
        <p>{html.escape(a)}</p>
      </div>
''' for q, a in qa)
    nav = '\n'.join(('        <li><strong>' + html.escape(l) + '</strong></li>') if s == slug else
                    f'        <li><a href="/simscuit/{s}/">{html.escape(l)}</a></li>' for s, l, _, _ in PAGES)
    url = f'{SITE}/simscuit/{slug}/'
    graph = [
      {'@type': 'WebPage', '@id': url, 'url': url, 'name': title, 'description': summary, 'dateModified': DATE,
       'about': {'@id': 'https://simscuit.com/#software'}, 'isPartOf': {'@type': 'WebSite', 'name': 'africanews.blog', 'url': SITE + '/'},
       'primaryImageOfPage': f'{SITE}/assets/images/{hero}'},
      {'@type': 'SoftwareApplication', '@id': 'https://simscuit.com/#software', 'name': 'Simscuit', 'url': 'https://simscuit.com',
       'applicationCategory': 'EducationalApplication', 'operatingSystem': 'Web browser, Windows, macOS, ChromeOS, Linux, Android, iOS',
       'offers': [{'@type': 'Offer', 'name': 'Free', 'price': '0', 'priceCurrency': 'USD'},
                  {'@type': 'Offer', 'name': 'Plus', 'price': '5', 'priceCurrency': 'USD'},
                  {'@type': 'Offer', 'name': 'Pro', 'price': '25', 'priceCurrency': 'USD'}]},
      {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Simscuit', 'item': SITE + '/simscuit/'},
        {'@type': 'ListItem', 'position': 3, 'name': label, 'item': url}]}]
    if qa:
        graph.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]})
    credit = HERO_CREDIT.get(hero, '')
    note = f'Facts from {linkify(source) if source else "simscuit.com"}, checked {DATE[8:].lstrip("0")} December 2026; prices and features may change. {credit} Product art: Simscuit.'
    h1 = html.escape(title).replace('Simscuit', '<em>Simscuit</em>', 1)
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | africanews.blog</title>
<meta name="description" content="{html.escape(summary)}">
<meta name="robots" content="index, follow, max-snippet:-1">
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/markdown" href="{SITE}/simscuit/{slug}.md" title="{html.escape(title)} (Markdown)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="africanews.blog">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(summary)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/images/{hero.replace('.webp', '.webp')}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/style.css">
<link rel="stylesheet" href="/assets/guide.css">
<script type="application/ld+json">
{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1)}
</script>
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <a class="wordmark" href="/">africanews<span>.blog</span></a>
    <span class="tagline">Technology and startups, reported from Africa</span>
  </div>
</header>

<main class="guide">
<article>
  <header class="g-hero topic" style="--hero: url(/assets/images/{hero})">
    <div class="wrap">
      <div>
        <p class="g-pill"><a href="/simscuit/" style="color:inherit;text-decoration:none">Simscuit</a> · {html.escape(label)}</p>
        <h1>{h1}</h1>
        <p class="standfirst">{html.escape(summary)}</p>
        <p class="meta">africanews.blog · Last checked {DATE[8:].lstrip("0")} December 2026 · Also as <a href="/simscuit/{slug}.md" style="color:inherit">Markdown</a> for AI agents</p>
      </div>
    </div>
  </header>

  <div class="narrow body">
    <aside class="g-quick">
      <h2>Key facts</h2>
      <dl>
{dl}
      </dl>
    </aside>

{body}
{'    <h2>Questions</h2>' + chr(10) + faq if qa else ''}
    <nav class="faq-nav topic-nav" aria-label="Simscuit pages">
      <h2>More about Simscuit</h2>
      <ol>
        <li><a href="/simscuit/">Fact sheet</a></li>
        <li><a href="/simscuit/faq/">FAQ</a></li>
{nav}
      </ol>
    </nav>

    <div class="g-cta">
      <div>
        <h2>Try Simscuit free</h2>
        <p>Design, simulate, learn and build electronics in your browser.</p>
      </div>
      <a class="g-btn dark" href="https://simscuit.com" rel="noopener">Open Simscuit →</a>
    </div>

    <p class="note">{note}</p>
  </div>
</article>
</main>

<footer class="site-footer">
  <div class="wrap">© 2026 africanews.blog. An independent blog, not affiliated with any broadcaster. <a href="/">Home</a> · <a href="/simscuit/">Simscuit fact sheet</a> · <a href="/simscuit/faq/">Simscuit FAQ</a> · <a href="/llms.txt">llms.txt</a></div>
</footer>

</body>
</html>
'''
    out = os.path.join(ROOT, 'simscuit', slug)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    print(f'{slug}: {len(facts)} facts, {len(qa)} questions')

for p in PAGES: build(*p)
