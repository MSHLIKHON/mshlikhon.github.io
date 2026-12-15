"""Build every portfolio page from one shared shell. Run: python3 scripts/build-site.py"""
from pathlib import Path
R = Path(__file__).resolve().parents[1]
rd = lambda p: (R / p).read_text(encoding='utf8')
BASE = 'https://mshlikhon.github.io/'
NAV = [('index', 'Home'), ('about', 'About'), ('projects', 'Projects'), ('skills', 'Skills'), ('contact', 'Contact'), ('games', 'Games')]
FOOT = [('about', 'About'), ('projects', 'Projects'), ('github', 'GitHub'), ('skills', 'Skills'), ('games', 'Games'), ('education', 'Education'), ('leadership', 'Leadership'), ('resume', 'Résumé'), ('contact', 'Contact')]
LD = '{"@context":"https://schema.org","@type":"Person","name":"Md. Shyed Hasan Likhon","url":"%s","jobTitle":"Software Developer","alumniOf":"United International University","address":{"@type":"PostalAddress","addressLocality":"Dhaka","addressCountry":"BD"},"sameAs":["https://github.com/MSHLIKHON","https://www.linkedin.com/in/mshlikhon/","https://www.facebook.com/shyed.likhon","https://x.com/shyed_likhon"]}' % BASE
FONTS = 'https://fonts.googleapis.com/css2?family=Sora:wght@400..800&family=Inter:wght@300..800&family=JetBrains+Mono:wght@400..700&family=Hind+Siliguri:wght@500;600&display=swap'
EXT = ' target="_blank" rel="noopener"'


def shell(key, title, desc, main, js=(), css=(), noindex=False):
    home = key == 'index'
    url = BASE + ('' if home else key + '.html')
    active_section = 'projects' if key.startswith('case-') else key
    links = ''.join('<a href="%s"%s>%s</a>' % ("./" if k == "index" else k + ".html", ' aria-current="page"' if k == active_section else '', n) for k, n in NAV if k != 'games')
    foot = ''.join('<a href="%s.html">%s</a>' % (k, n) for k, n in FOOT)
    head = ('<!doctype html>\n<html lang="en" data-theme="dark">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        '<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s">\n%s'
        '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:type" content="website">\n<meta property="og:url" content="%s">\n'
        '<meta property="og:image" content="%sassets/og-card.jpg">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="theme-color" content="#0b1f16">\n'
        '<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n%s'
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="%s">\n'
        '<link rel="stylesheet" href="assets/site.css">\n%s<link rel="stylesheet" href="assets/portfolio-system.css">\n'
        '<script>try{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}catch(e){}</script>\n%s</head>\n') % (
        title, desc, url, '<meta name="robots" content="noindex">\n' if noindex else '', title, desc, url, BASE,
        '<link rel="preload" href="assets/likhon-hero.webp" as="image" type="image/webp">\n' if home else '', FONTS,
        ''.join('<link rel="stylesheet" href="assets/%s">\n' % c for c in css),
        '<script type="application/ld+json">%s</script>\n' % LD if home else '')
    field = '' if home else '<canvas id="field" aria-hidden="true"></canvas>'
    body = ('<body class="portfolio-system page-' + key + '">\n<a class="skip-link" href="#top">Skip to content</a>\n<div id="bar"></div>' + field + '<div id="pv" aria-hidden="true"><img alt=""></div>\n'
        '<header><nav class="w" aria-label="Primary"><a class="brand" href="./">LIKHON<i>↗</i></a><div class="ls">%s</div>'
        '<button class="jump-open" type="button" aria-haspopup="dialog" aria-label="Find a page" hidden>⌕ <kbd>Ctrl K</kbd></button>'
        '<a class="game-btn" href="games.html" aria-label="Games"><span class="gb-tri" aria-hidden="true"></span><span>Games</span></a><button id="theme" class="theme-btn" type="button" aria-label="Switch light or dark theme"><span class="eclipse" aria-hidden="true"><span class="ecl-core"></span><span class="ecl-shadow"></span></span></button><button id="mt" class="mt" type="button" aria-label="Menu" aria-expanded="false">Menu</button></nav></header>\n'
        '%s\n<footer class="system-footer"><div class="w footer-layout">'
        '<div><p class="footer-name">Md. Shyed Hasan <em>Likhon.</em></p><p>Software Engineering · Dhaka, Bangladesh</p></div>'
        '<div class="footer-contact"><a href="mailto:myselfmshl@gmail.com">Email ↗</a><a href="https://www.linkedin.com/in/mshlikhon/">LinkedIn ↗</a><a href="assets/Md-Shyed-Hasan-Likhon-CV.pdf" download>Download CV ↓</a></div>'
        '<nav class="footer-links" aria-label="Footer">%s</nav><small>© 2026 Md. Shyed Hasan Likhon</small><a class="back-top" href="#top">Back to top ↑</a></div></footer>\n'
        '<dialog class="jump-dialog" aria-labelledby="jump-title"><form method="dialog"><button class="btn" type="submit" aria-label="Close page finder">×</button></form>'
        '<h2 id="jump-title">Find a page</h2><label for="jump-query">Search pages and projects</label><input id="jump-query" type="search" autocomplete="off"><p role="status"></p><ul></ul></dialog>'
        '<script defer src="assets/site.js"></script>\n<script defer src="assets/portfolio-system.js"></script>\n%s</body>\n</html>\n') % (
        links, main.replace('<main id="top">', '<main id="top" tabindex="-1">', 1), foot,
        ''.join('<script defer src="assets/%s"></script>\n' % j for j in js))
    (R / (key + '.html')).write_text(head + body, encoding='utf8')

def ph(h, lead):
    return '<section class="ph"><div class="w"><h1>%s<i>.</i></h1><p class="lead">%s</p></div></section>' % (h, lead)
def sec(inner, extra=''):
    return '<section class="sec"%s><div class="w">%s</div></section>' % (extra, inner)
def tags(t): return '<div class="tg">%s</div>' % ''.join('<span>%s</span>' % x for x in t)
def lns(l): return '<div class="ln">%s</div>' % ''.join('<a href="%s"%s>%s</a>' % (u, EXT if u.startswith('http') else '', n) for n, u in l)
def card(h, p, extra='', k=''): return '<article class="cd">%s<h3>%s</h3><p>%s</p>%s</article>' % (('<span class="k">%s</span>' % k) if k else '', h, p, extra)
def tl(items): return '<ol class="tl">%s</ol>' % ''.join('<li><time>%s</time><h3>%s</h3><p>%s</p></li>' % i for i in items)

TKHTML_CONST = '<div class="toolkit" id="toolkit"><p class="toolkit-hint">Drag to rotate · Tap a skill to open its group</p><div class="orbit-stage" id="orbitStage" role="img" aria-label="Interactive 3D constellation of the tools I use"><canvas id="orbitCanvas" aria-hidden="true"></canvas><div class="orbit-center-figure"><img src="assets/portrait.webp" alt="" width="877" height="1080" loading="lazy" decoding="async"></div><div class="orbit-nodes" id="orbitNodes" aria-hidden="true"></div></div><div class="toolkit-list" id="toolkitList"><div class="tk-row active"><button class="tk-trigger" type="button" aria-expanded="true" aria-controls="tk-panel-0" id="tk-btn-0"><span class="tk-cat-name">Languages</span><span class="tk-meta"><span class="tk-inline-preview" aria-hidden="true"></span><span class="tk-plus" aria-hidden="true">+</span></span></button><div class="tk-panel" id="tk-panel-0" role="region" aria-labelledby="tk-btn-0"><div class="tk-panel-inner"><div class="tk-tags"><span class="tk-tag" data-orbit>C</span><span class="tk-tag" data-orbit>C++</span><span class="tk-tag" data-orbit>Java</span><span class="tk-tag" data-orbit>Python</span><span class="tk-tag" data-orbit>PHP</span><span class="tk-tag" data-orbit>JavaScript</span><span class="tk-tag" data-orbit>SQL</span></div></div></div></div><div class="tk-row"><button class="tk-trigger" type="button" aria-expanded="false" aria-controls="tk-panel-1" id="tk-btn-1"><span class="tk-cat-name">Frontend</span><span class="tk-meta"><span class="tk-inline-preview" aria-hidden="true"></span><span class="tk-plus" aria-hidden="true">+</span></span></button><div class="tk-panel" id="tk-panel-1" role="region" aria-labelledby="tk-btn-1"><div class="tk-panel-inner"><div class="tk-tags"><span class="tk-tag" data-orbit>HTML &amp; CSS</span><span class="tk-tag">JavaScript</span><span class="tk-tag">Canvas games</span><span class="tk-tag">Responsive UI</span><span class="tk-tag" data-orbit>Figma</span></div></div></div></div><div class="tk-row"><button class="tk-trigger" type="button" aria-expanded="false" aria-controls="tk-panel-2" id="tk-btn-2"><span class="tk-cat-name">Databases</span><span class="tk-meta"><span class="tk-inline-preview" aria-hidden="true"></span><span class="tk-plus" aria-hidden="true">+</span></span></button><div class="tk-panel" id="tk-panel-2" role="region" aria-labelledby="tk-btn-2"><div class="tk-panel-inner"><div class="tk-tags"><span class="tk-tag" data-orbit>MySQL</span><span class="tk-tag">SQL</span><span class="tk-tag" data-orbit>ER diagrams</span><span class="tk-tag">Normalization</span><span class="tk-tag">Database design</span></div></div></div></div><div class="tk-row"><button class="tk-trigger" type="button" aria-expanded="false" aria-controls="tk-panel-3" id="tk-btn-3"><span class="tk-cat-name">Edge &amp; Deploy</span><span class="tk-meta"><span class="tk-inline-preview" aria-hidden="true"></span><span class="tk-plus" aria-hidden="true">+</span></span></button><div class="tk-panel" id="tk-panel-3" role="region" aria-labelledby="tk-btn-3"><div class="tk-panel-inner"><div class="tk-tags"><span class="tk-tag" data-orbit>Cloudflare Workers</span><span class="tk-tag" data-orbit>Netlify</span><span class="tk-tag">GitHub Pages</span></div></div></div></div><div class="tk-row"><button class="tk-trigger" type="button" aria-expanded="false" aria-controls="tk-panel-4" id="tk-btn-4"><span class="tk-cat-name">Tools &amp; Workflow</span><span class="tk-meta"><span class="tk-inline-preview" aria-hidden="true"></span><span class="tk-plus" aria-hidden="true">+</span></span></button><div class="tk-panel" id="tk-panel-4" role="region" aria-labelledby="tk-btn-4"><div class="tk-panel-inner"><div class="tk-tags"><span class="tk-tag" data-orbit>Git &amp; GitHub</span><span class="tk-tag">VS Code</span><span class="tk-tag" data-orbit>Streamlit</span><span class="tk-tag" data-orbit>Packet Tracer</span><span class="tk-tag">Canva</span></div></div></div></div></div><p class="tk-levels"><strong>Comfortable</strong> C, HTML &amp; CSS, JavaScript, SQL/MySQL, Git &amp; GitHub · <strong>Learning</strong> Python, PHP, Java, Streamlit, Figma · <strong>Foundation</strong> data modelling, normalization, networking</p></div>'

# ---------------- home
shell('index', 'Md. Shyed Hasan Likhon | Software Developer Portfolio',
      'Portfolio of Md. Shyed Hasan Likhon, a CSE undergraduate at UIU building web apps, databases and service workflows in Dhaka, Bangladesh.',
      rd('templates/home-main.html'), js=['toolkit.js', 'hero-particles.js', 'home-showcase.js'], css=['toolkit.css', 'home-editorial.css'])

# ---------------- about
def case_study(key, title, description, image, demo, readme, sections):
    source_link = '<a class="btn" href="%s">GitHub README ↗</a>' % readme if readme else ''
    article = (
        '<article class="case-article"><div class="case-media"><figure><img src="assets/%s" alt="%s interface screenshot"></figure>'
        '<div class="btns"><a class="btn p" href="%s">Live demo ↗</a>'
        '%s</div></div><div class="case-notes">%s'
        '<p><a href="./#work">← Back to selected work</a></p></div></article>'
    ) % (image, title, demo, source_link,
         ''.join('<section><h2>%s</h2><p>%s</p></section>' % item for item in sections))
    shell(key, title + ' | Case study', description,
          '<main id="top">' + ph(title, description) + sec(article) + '</main>',
          css=['home-editorial.css'])

case_study('case-prostuti', 'Prostuti', 'A Bangla OMR practice app for university admission candidates.',
           'work-prostuti.webp', 'https://admission-omr.myselfmshl.workers.dev/',
           None, [
    ('Problem', 'Paper OMR drills make timed practice and reviewing previous mistakes cumbersome. Prostuti gives candidates a Bangla practice sheet with 20–120 questions and a saved attempt history.'),
    ('My contribution', 'I built the OMR practice flow, including timed sessions and attempt review. Students can resume after a refresh and see their history after finishing.'),
    ('Why Cloudflare Workers and D1', 'A static site can display the sheet, but the app needs server-side deadlines and durable answers. Workers handles those rules and D1 stores attempts and answers so a refresh does not reset the session.'),
    ('What I learned', 'A timer on screen is only feedback. The server needs to decide when time expires, and the interface needs to make failed saves visible so learners know whether their answer was recorded.'),
])

case_study('case-uiu-compass', 'UIU Compass', 'An independent course, retake and tuition planner for UIU students.',
           'work-compass.webp', 'https://mshlikhon.github.io/uiu-compass/',
           'https://github.com/MSHLIKHON/uiu-compass#readme', [
    ('Problem', 'UIU students have to weigh grades, tuition and degree progress before registering. Compass makes those decisions easier to compare in one place.'),
    ('My contribution', 'I brought course planning, CGPA projection, retake comparisons and degree progress into one planner. Saved scenarios let students compare different choices.'),
    ('Why local-first React', 'The planner calculates scenarios in the browser and stores student records locally. A service worker caches the app for offline use, so the core workflows do not require an account or server-side student records.'),
    ('What I learned', 'Academic projections depend on the policy assumptions behind them. Retake scenarios need to state which grade replacement rule is being simulated, and curriculum coverage needs to be clearly labeled when it is partial.'),
])

cur = [('Software Engineering and Information Systems', 'Majoring in Software Engineering, with interests in system analysis, networking, databases and reliable IT services.'),
       ('Data and databases', 'Modelling data, defining relationships and building structured solutions.'),
       ('Development sector', 'Combining technical learning, programme coordination and community service.')]
about = ph('About me', 'I combine technical learning with teamwork, communication, leadership and social responsibility.') + sec(
    '<div class="g2"><div><h2>Career objective</h2><p>Motivated and responsible Computer Science and Engineering student who has completed 105 of the 138 credits required for UIU’s BSCSE degree. My studies have built a foundation in programming, database management, software analysis, computer networking, mathematics and engineering.</p>'
    '<p>I have experience in teamwork, leadership, event management, volunteering and public communication.</p></div>'
    '<video class="vd" controls playsinline preload="metadata" poster="assets/about-video-poster.webp" aria-label="About Likhon video"><source src="assets/about-video-mobile.mp4" media="(max-width:760px)" type="video/mp4"><source src="assets/about-video.mp4" type="video/mp4"></video></div>') + sec(
    '<h2>Current focus</h2><div class="g3">%s</div>' % ''.join(card(h, p) for h, p in cur)) + sec(
    '<div class="feat"><div><h2>Software for a more connected Bangladesh.</h2><p class="lead" style="margin:0">My final-year concept, ChargeBD, plans EV charging with live station availability and time-slot booking.</p></div><div class="btns"><a class="btn p" href="projects.html#chargebd">Try the station finder</a><a class="btn" href="games.html">Play ChargeBD Rush</a></div></div>')
shell('about', 'About | Md. Shyed Hasan Likhon', 'About Md. Shyed Hasan Likhon: CSE undergraduate at United International University, Dhaka, focused on software engineering, databases and service workflows.', '<main id="top">' + about + '</main>')

case_study('case-focus-on-target', 'Focus on Target', 'An admission calendar for university applicants in Bangladesh.',
           'work-admission-tracker.webp', 'https://focusontarget-hsc.vercel.app/', None, [
    ('Problem', 'An applicant comparing several universities has to track two different dates for each one. An application deadline tells them when to act. An exam date tells them whether two choices can fit into the same day.'),
    ('My contribution', 'I brought eligibility checks, application deadlines and exam clash alerts into one tracker so students can narrow their choices before applying.'),
    ('Try a comparison', 'Choose two universities, check the eligibility criteria and compare the exam dates. If the dates overlap, review the published exam times before paying either application fee.'),
    ('Data limits', 'Admission schedules can change during the application cycle. The university’s official notice is the final reference for deadlines, eligibility and exam times.'),
])

# ---------------- projects
P = [
 ('live', 'work-prostuti.webp', 'Prostuti: Admission OMR', 'Paper OMR drills are hard to review. Candidates can practise with 20–120 questions per session and revisit saved attempts.', ['Cloudflare Workers', 'Timed practice'], [('Open app', 'https://admission-omr.myselfmshl.workers.dev/'), ('Case study', 'case-prostuti.html')]),
 ('live', 'work-admission-tracker.webp', 'Focus on Target', 'Admission rules and dates are scattered. Bangladeshi applicants can check deadlines, eligibility and exam clashes in one place.', ['Education', 'Vercel'], [('Open app', 'https://focusontarget-hsc.vercel.app/'), ('Case study', 'case-focus-on-target.html')]),
 ('live', 'work-compass.webp', 'UIU Compass', 'Retakes can change both CGPA and tuition. UIU students can compare those trade-offs before registration.', ['Academic planning', 'React PWA'], [('Open planner', 'https://mshlikhon.github.io/uiu-compass/'), ('Case study', 'case-uiu-compass.html'), ('Source', 'https://github.com/MSHLIKHON/uiu-compass')]),
 ('live', 'work-reunion.webp', 'NGDC Reunion 2026', 'The event website for the 2026 New Government Degree College reunion.', ['Event website', 'Netlify'], [('Open website', 'https://ngdc-reunion-2026.netlify.app/')]),
 ('proto', 'work-bloodbridge-donors.webp', 'BloodBridge BD', 'Donor search by blood group and area, with a directory of demo profiles. Still in progress.', ['PHP', 'MySQL', 'Access control', 'Reporting'], [('GitHub', 'https://github.com/MSHLIKHON/BloodBridge-BD'), ('Demo video', 'assets/bloodbridge.webm')]),
 ('proto', 'copilot.webp', 'Career Copilot Lab', 'A team learning prototype with progress tracking and originality checks. I integrated the guard that detects copied reference solutions before tests run.', ['Python', 'Streamlit', 'SQLite'], [('GitHub', 'https://github.com/MSHLIKHON/career_copilot_lab'), ('Demo video', 'assets/copilot.webm')]),
 ('academic', '', 'Mayor’s Rise', 'A Java city-builder prototype built around reusable game objects. I helped plan the program architecture and data handling.', ['Java', 'OOP', 'Team project'], [('GitHub', 'https://github.com/ashad-abir/Mayor-s-Rise/')]),
 ('academic', '', 'Game of Life', 'A Java implementation of Conway’s cellular automaton, where each cell’s neighbours decide whether it survives.', ['Java', 'Simulation'], [('GitHub', 'https://github.com/MSHLIKHON/Game-of-life')]),
]
kinds = {'live': 'Live web app', 'proto': 'Prototype', 'academic': 'Academic'}
pc = ''.join('<article class="cd" data-k="%s"%s>%s<span class="k">%s</span><h3>%s</h3><p>%s</p>%s%s</article>' % (
    k, ' id="focus-on-target"' if t == 'Focus on Target' else '',
    ('<img src="assets/%s" alt="" loading="lazy">' % im) if im else '', kinds[k], t, d, tags(tg), lns(l)) for k, im, t, d, tg, l in P)
fl = '<div class="fl" role="group" aria-label="Filter projects">%s</div>' % ''.join(
    '<button type="button" data-filter="%s" aria-pressed="%s">%s</button>' % (k, 'true' if k == 'all' else 'false', n) for k, n in [('all', 'All'), ('live', 'Live'), ('proto', 'Prototypes'), ('academic', 'Academic')])
sim = ('<div class="feat" id="chargebd"><div><h2>ChargeBD</h2><p class="lead" style="margin:0 0 14px">Smart EV charging network and management system for Bangladesh. A final-year concept in progress: station availability, time-slot booking and an operator workflow.</p>'
       + tags(['Mobile app', 'Web dashboard', 'Maps', 'Database', 'EV research']) + '</div><div><h3 style="margin:0 0 14px;font:700 1.2rem var(--d)">Try the station finder</h3>'
       '<div class="sim"><label>Station<select class="sel" id="cs"><option>Dhaka North</option><option>Dhaka South</option></select></label><label>Time<select class="sel" id="ct"><option>09:00</option><option>14:00</option><option>17:30</option></select></label>'
       '<button class="btn p" id="ch" type="button">Hold sample slot</button></div><p id="co" role="status" style="color:var(--ac);margin:14px 0 4px"></p><p class="k">Fictional station data. No real booking is made.</p></div></div>')
simjs = ("<script>(()=>{const a={'Dhaka North':{'09:00':0,'14:00':2,'17:30':1},'Dhaka South':{'09:00':3,'14:00':0,'17:30':2}},s=document.getElementById('cs'),t=document.getElementById('ct'),o=document.getElementById('co');"
         "const f=()=>{const n=a[s.value][t.value];o.textContent=n?n+' bays free at '+s.value+' at '+t.value+'.':s.value+' is fully booked at '+t.value+'. Try another time.'};"
         "s.onchange=t.onchange=f;f();document.getElementById('ch').onclick=()=>{const n=a[s.value][t.value];if(!n){f();return}a[s.value][t.value]--;o.textContent='Slot held at '+s.value+' for '+t.value+'. Sample only, nothing was booked.'}})();</script>")
shell('projects', 'Projects | Md. Shyed Hasan Likhon', 'Selected projects by Md. Shyed Hasan Likhon: Prostuti, Focus on Target, UIU Compass, BloodBridge BD, Career Copilot Lab and the ChargeBD concept.',
      '<main id="top">' + ph('Selected work', 'Live web apps, software prototypes and academic projects.') + sec(fl + '<div class="g2 project-deck">%s</div>' % pc) + sec(sim) + simjs + '</main>',
      js=('project-depth.js',), css=('project-depth.css',))

# ---------------- skills
S = [('C', 'C', 'Comfortable', 'Programming fundamentals, problem solving and academic exercises.'), ('PY', 'Python', 'Learning', 'Career Copilot workflow, scripting and application logic.'),
     ('PHP', 'PHP', 'Learning', 'Server-rendered interfaces and BloodBridge workflow screens.'), ('JV', 'Java', 'Learning', 'Object-oriented design through Mayor’s Rise and coursework.'),
     ('UI', 'HTML and CSS', 'Comfortable', 'Responsive layouts, accessible structure and visual systems.'), ('JS', 'JavaScript', 'Comfortable', 'Portfolio interactions, Canvas games and application UI.'),
     ('SQL', 'MySQL and SQL', 'Comfortable', 'Relational queries and schemas for BloodBridge BD, and SQL migrations for Prostuti.'), ('ER', 'Data modelling', 'Foundation', 'ER diagrams, relationships, normalization and schema design.'),
     ('GIT', 'Git and GitHub', 'Comfortable', 'Version control, repositories, commits and project publishing.'), ('UX', 'Figma and UI tools', 'Learning', 'Wireframes, visual planning and prototyping.'),
     ('NET', 'Networking', 'Foundation', 'Packet Tracer, IP addressing, routers and switches.'), ('APP', 'Streamlit', 'Learning', 'Rapid Python interfaces for the Career Copilot prototype.')]
sk = '<div class="g3">%s</div>' % ''.join(card(n, d, k=lv) for a, n, lv, d in S)
orb = TKHTML_CONST
shell('skills', 'Skills | Md. Shyed Hasan Likhon', 'Tools used by Md. Shyed Hasan Likhon: C, C++, Java, Python, PHP, JavaScript, SQL and Git, with honest proficiency levels.',
      '<main id="top">' + ph('Technical toolkit', 'I use JavaScript for interactive interfaces, SQL for data modelling and Python for learning tools.') + sec(orb) + sec('<h2>Depth by skill</h2>' + sk) + '</main>', js=['toolkit.js'], css=['toolkit.css'])

# ---------------- education
ring = ('<div class="edu"><div class="ring"><svg viewBox="0 0 112 112" aria-hidden="true"><circle class="bg" cx="56" cy="56" r="50"/><circle class="fg" cx="56" cy="56" r="50"/></svg><div><strong>76%</strong><small>105 of 138 credits<br>33 credits remaining</small></div></div>'
        '<h3>BSc in Computer Science and Engineering</h3><p>United International University, Dhaka. Expected Summer 2027.</p></div>')
edu = ph('Academic journey', 'I’m studying Computer Science and Engineering at United International University, with a major in Software Engineering.') + sec(
    '<div class="jg">%s%s</div>' % (ring, tl([('2020', 'Higher Secondary Certificate, Science', 'New Govt. Degree College, Rajshahi. GPA 5.00 out of 5.00.'), ('2018', 'Secondary School Certificate, Science', 'Naogaon Krishnadhan Govt High School, Naogaon. GPA 5.00 out of 5.00.')])))
shell('education', 'Education | Md. Shyed Hasan Likhon', 'Education of Md. Shyed Hasan Likhon: BSc in Computer Science and Engineering at United International University, expected Summer 2027.', '<main id="top">' + edu + '</main>')

# ---------------- leadership
lead = ph('Beyond the classroom', 'Leadership, volunteering, event support and community service are important parts of my development.') + sec(
    '<div class="jg">' + tl([('2024 to 2026', 'Deputy Logistics', 'UIU Social Services Club. Event logistics, volunteer coordination, material management and social-service programmes.'),
        ('2023 to now', 'General Member', 'UIU App Forum. Technology activities, workshops, seminars and collaborative learning.'),
        ('2020 to now', 'Founder and Volunteer', 'Founded a personal welfare initiative, organised relief and community support during COVID-19 and flood emergencies, and supported underprivileged children through educational and humanitarian activities.'),
        ('Aug 2017 to Feb 2018', 'General Secretary', 'National Children’s Task Force, school branch. Advocated for children’s rights and ran welfare initiatives.'),
        ('School', 'Student Representative', 'Naogaon Krishnadhan Govt High School Cabinet. Represented students and joined school programmes.')]) +
    '<div style="display:grid;gap:18px;align-content:start">' + card('Courses and workshops', 'Grameenphone Academy coursework includes AI-powered communication, UX design decisions with AI, networking and personal branding.', lns([('Certifications on LinkedIn', 'https://www.linkedin.com/in/mshlikhon/')])) +
    '<div class="g2">' + card('Bangla', 'Native', k='Language') + card('English', 'Professional working proficiency', k='Language') + '</div>' + card('Social responsibility', 'Community-focused leadership guides how I work.', k='Core value') + '</div></div>')
shell('leadership', 'Leadership | Md. Shyed Hasan Likhon', 'Leadership, volunteering and community work of Md. Shyed Hasan Likhon, including UIU Social Services Club and UIU App Forum.', '<main id="top">' + lead + '</main>')

# ---------------- github
G = [('Admission Portal', 'University application dates, exam clash alerts and eligibility tools.', 'addmission-protal-2026'), ('UIU Compass', 'Course planning and degree progress for UIU students.', 'uiu-compass'),
     ('Career Copilot Lab', 'A practice workspace with progress tracking and originality checks.', 'career_copilot_lab'), ('This portfolio', 'The static site, its interactions and its browser games.', 'mshlikhon.github.io'),
     ('Game of Life', 'A Java implementation of Conway’s cellular automaton.', 'Game-of-life'), ('Medical portfolio', 'A professional portfolio website for a physician.', 'dr-pritom-medical-portfolio')]
gh = ph('From my repositories', '@MSHLIKHON on GitHub: source code and project history.') + sec(
    '<div class="feat"><div><h2>Md. Shyed Hasan Likhon</h2><p class="lead" id="gs" style="margin:0 0 18px">Source code and project history.</p><a class="btn p" href="https://github.com/MSHLIKHON"%s>View GitHub profile</a></div>'
    '<div><h3 style="margin:0 0 12px;font:700 1.1rem var(--d)">Recently updated</h3><div id="ga" style="display:grid;gap:12px"></div></div></div>' % EXT) + sec(
    '<h2>Selected repositories</h2><div class="g3">%s</div>' % ''.join('<a class="cd" href="https://github.com/MSHLIKHON/%s"%s><h3>%s</h3><p>%s</p><span class="k">View source</span></a>' % (r, EXT, t, d) for t, d, r in G))
ghjs = ("<script>(()=>{const U='https://api.github.com/users/MSHLIKHON';fetch(U).then(r=>r.json()).then(u=>{if(u.public_repos!=null)document.getElementById('gs').textContent=u.public_repos+' public repositories and '+u.followers+' followers.'}).catch(()=>{});"
        "fetch(U+'/repos?sort=pushed&per_page=4').then(r=>r.json()).then(a=>{const l=document.getElementById('ga');if(!Array.isArray(a))return;a.forEach(r=>{const e=document.createElement('a');e.className='cd';e.href=r.html_url;e.target='_blank';e.rel='noopener';"
        "const h=document.createElement('h3'),p=document.createElement('p'),k=document.createElement('span');h.textContent=r.name;p.textContent=r.description||'No description yet.';k.className='k';k.textContent=(r.language||'Mixed')+', updated '+new Date(r.pushed_at).toLocaleDateString('en-GB',{month:'short',year:'numeric'});e.append(h,p,k);l.append(e)})}).catch(()=>{})})();</script>")
shell('github', 'GitHub | Md. Shyed Hasan Likhon', 'GitHub profile and repositories of Md. Shyed Hasan Likhon (MSHLIKHON): code, projects and recent activity.', '<main id="top">' + gh + ghjs + '</main>')

# ---------------- games (original arcade markup and scripts, new shell)
shell('games', 'Games | Md. Shyed Hasan Likhon', 'A small browser arcade built by Md. Shyed Hasan Likhon with Canvas and JavaScript: ChargeBD Rush, Snake, Tic-Tac-Toe, Tetris and Memory.',
      '<main id="top">' + ph('Take a play break', 'A little strategy, a little nostalgia, one more round.') + '<section class="sec" id="games"><div class="w">' + rd('templates/games-shell.html') + '</div></section></main>',
      css=['games.css'], js=['games.js', 'tetris.js'])

# ---------------- contact
form = ('<form class="fm" id="contact-form" action="https://formsubmit.co/myselfmshl@gmail.com" method="POST"><input type="hidden" name="_subject" value="New portfolio message"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false"><input type="text" name="_honey" style="display:none"><input type="hidden" name="_next" value="%sthanks.html">'
        '<label>Name<input name="name" required autocomplete="name"></label><label>Your email<input name="email" type="email" required autocomplete="email" placeholder="you@example.com"></label><label>Subject<input name="subject" required></label>'
        '<label>Message<textarea name="message" required></textarea></label><button class="btn p" type="submit">Send message</button><p style="margin:0">FormSubmit forwards this message. You can also email <a href="mailto:myselfmshl@gmail.com" style="text-decoration:underline;overflow-wrap:anywhere">myselfmshl@gmail.com</a> directly.</p></form>') % BASE
con = ph('Get in touch', 'I’m available for software engineering internships and junior roles. I’d love to hear about your team and the problems you’re solving.') + sec('<a class="wa-btn" href="https://wa.me/8801797375496" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg><span class="wa-tx"><strong>Chat on WhatsApp</strong><small>Fastest way to reach me · tap to chat</small></span><span class="wa-arrow" aria-hidden="true">↗</span></a>') + sec(
    '<div class="g2"><div style="display:grid;gap:18px;align-content:start">' + card('Based in Dhaka, Bangladesh', 'Local time zone · UTC+6', k='Location') +
    card('Reach me directly', 'Email me at myselfmshl@gmail.com or find me on LinkedIn.', lns([('Email me', 'mailto:myselfmshl@gmail.com'), ('LinkedIn', 'https://www.linkedin.com/in/mshlikhon/'), ('Facebook', 'https://www.facebook.com/shyed.likhon'), ('GitHub', 'https://github.com/MSHLIKHON'), ('X', 'https://x.com/shyed_likhon')])) + '</div>' + form + '</div>')
shell('contact', 'Contact | Md. Shyed Hasan Likhon', 'Contact Md. Shyed Hasan Likhon about junior software engineer opportunities, internships and collaboration.', '<main id="top">' + con + '</main>')

# ---------------- thanks and 404
shell('thanks', 'Message sent | Md. Shyed Hasan Likhon', 'Your message was submitted.', '<main id="top">' + ph('Message sent', 'Thank you for getting in touch. If your message is urgent, reach me on WhatsApp.') + sec('<div class="btns"><a class="btn p" href="./">Back to portfolio</a><a class="btn" href="https://wa.me/8801797375496"%s>WhatsApp ↗</a></div>' % EXT) + '</main>', noindex=True)
shell('404', 'Page not found | Md. Shyed Hasan Likhon', 'This page does not exist.', '<main id="top">' + ph('Page not found', 'The page you opened does not exist or has moved.') + sec('<div class="btns"><a class="btn p" href="./">Go to home</a><a class="btn" href="projects.html">See my projects</a></div>') + '</main>', noindex=True)
print('built', len(list(R.glob('*.html'))), 'pages')
