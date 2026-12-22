"""Portfolio sections assembled from the site catalogue, public work and CV."""
from html import escape

GH = 'https://github.com/MSHLIKHON/'
WEB = 'https://mshlikhon.github.io/'
roles = [
    ('2024 – 2026', 'Deputy Logistics', 'UIU Social Services Club', 'I coordinated volunteers, organised supplies and supported community events.'),
    ('2023 – Present', 'General Member', 'UIU App Forum', 'I take part in technical workshops, seminars and peer learning sessions.'),
    ('2020 – Present', 'Founder & Volunteer', 'Personal Social Welfare Initiative', 'I organised flood and pandemic relief and supported children with educational supplies.'),
    ('Aug 2017 – Feb 2018', 'General Secretary', 'National Children’s Task Force · School branch', 'I advocated for children’s rights and helped organise welfare activities.'),
    ('School years', 'Student Representative', 'Naogaon Krishnadhan Government High School Cabinet', 'I brought student concerns to the cabinet and helped organise school programmes.'),
]

def portfolio(projects):
    entries = []
    for i in [2,0,1,3,4,5,6,7]:
        kind, image, name, detail, tech, links = projects[i]
        if i == 1:
            links = links + [('Repo',GH+'addmission-protal-2026')]
        entries.append((dict(live='Web',proto='Lab',academic='Academic')[kind],name,detail,links,image,' · '.join(tech)))
    for kind, name, detail, links, tag in [
        ('Tools','Scenario Fetch','A fetch wrapper for testing interface states without runtime dependencies.',[('Playground',WEB+'scenario-fetch/'),('Repo',GH+'scenario-fetch')],'Developer tool'),
        ('Tools','Pasteplain','Clean pasted text in Node.js or a browser without adding external dependencies.',[('npm','https://www.npmjs.com/package/pasteplain'),('Repo',GH+'pasteplain')],'Text utility'),
        ('Web','Dr. Pritom Ghosh','A responsive medical portfolio with accessible navigation, saved themes and reduced motion.',[('Source',GH+'dr-pritom-medical-portfolio')],'Medical portfolio'),
        ('Lab','ChargeBD','My final-year concept for finding EV charging stations and reserving time slots. The demo uses fictional stations.',[('Try simulation','projects.html#chargebd')],'Interactive concept'),
        ('Academic','Fire-fighting robot','I helped assemble, test and demonstrate a sensor-driven robot with motors and a microcontroller.',[],'Electronics lab'),
        ('Academic','Earthquake emergency management','I designed a relational schema and ER diagram for shelters, rescue information, affected areas and user records.',[],'Database design'),
        ('Academic','Smart waste recycling','I mapped requirements, user roles and collection workflows for a recycling system in Bangladesh.',[],'System analysis'),
        ('Lab','Browser arcade','Five browser games including ChargeBD Rush, Snake, Tic-Tac-Toe, Tetris and Memory.',[('Play','games.html')],'JavaScript · Canvas'),
        ('Web','Personal portfolio','This site combines a Python page builder with accessible HTML, CSS and JavaScript.',[('Source',GH+'mshlikhon.github.io')],'GitHub Pages'),
        ('Tools','GitHub profile','A generated profile page built from structured project data and custom artwork.',[('Source',GH+'MSHLIKHON')],'Python · SVG'),
    ]:
        entries.append((kind,name,detail,links,'',tag))
    entries.append(('Web','MessPoint','A Bangla app for shared households to track meals, grocery bills and deposits, then settle up each month.',[], 'messpoint.png','Python · Shared expenses'))
    filters = ''.join(f'<button data-category="{k}" aria-pressed="{str(k=="All").lower()}">{k} <sup>{sum(k=="All" or e[0]==k for e in entries)}</sup></button>' for k in ['All','Web','Tools','Lab','Academic'])
    rows = []
    for n,(kind,name,detail,links,image,tag) in enumerate(entries,1):
        art = f'<button class="zoom" aria-label="Expand {name}"><img src="assets/{image}" loading="lazy" alt="{name} preview"></button>' if image else f'<span class="number">{n:02}</span>'
        actions = ''.join(f'<a href="{url}">{title} ↗</a>' for title,url in links)
        if name == 'MessPoint':
            art = '<img class="messmark" src="assets/messpoint.png" alt="">'
            actions = '<button data-demo="meal">Try meal calculator →</button>'
        actions = actions.replace('<a href="assets/bloodbridge.webm">Demo video ↗</a>', '<button data-demo="blood">▶ Watch demo</button>').replace('<a href="assets/copilot.webm">Demo video ↗</a>', '<button data-demo="career">▶ Watch demo</button>')
        rows.append(f'<article data-kind="{kind}" id="work-{n}">{art}<div><small>{tag}</small><h3>{name}</h3><p>{detail}</p><div class="ln">{actions}</div></div></article>')
    rows.insert(0, rows.pop())
    return filters, ''.join(rows), [e[1] for e in entries]

def timeline():
    return ''.join(f'<div class="job"><small>{date}</small><h3>{escape(title)}</h3><strong>{org}</strong><p>{detail}</p></div>' for date,title,org,detail in roles)

def toolkit(project_names):
    categories = {
        'Programming': [
            ('javascript','JavaScript',55,'Built interactive planner views, Canvas games and this site’s keyboard search.',[1,16,17]),
            ('python','Python',56,'Integrated a check for copied reference solutions before tests run. I also generate this portfolio with Python.',[6,17,19]),
            ('java','Java',52,'Used object-oriented design in a team city builder and neighbour rules in a cellular simulation.',[7,8]),
            ('c','C',78,'Practised control flow, functions and problem solving in programming coursework.',[]),
            ('cplusplus','C++',None,'Coursework in programming and problem solving.',[]),
        ],
        'Web & interfaces': [
            ('react','React',None,'Combined course selection, retake scenarios and tuition estimates in a local-first planner.',[1]),
            ('html5','HTML & CSS',76,'Built responsive layouts with semantic navigation, keyboard controls and reduced-motion support.',[11,17]),
            ('php','PHP',54,'Worked on server-rendered donor search and staff workflows using demo records.',[5]),
            ('streamlit','Streamlit',46,'Worked with a Python interface for tracking learning progress and reviewing solutions.',[6]),
            ('cloudflare','Workers',None,'Enforced exam deadlines on the server and stored practice attempts with D1.',[2]),
        ],
        'Data & design': [
            ('mysql','MySQL & SQL',61,'Used relational queries for donor search and SQL migrations for practice sessions.',[5,2]),
            ('sqlite','SQLite',None,'Worked with the local database behind a team learning prototype.',[6]),
            ('ER','Data modelling',48,'Designed an ER diagram, table relationships and schema for emergency shelters and rescue records.',[14]),
            ('figma','Figma',58,'Practised visual planning, wireframing and interface prototyping.',[]),
            ('git','Git & GitHub',72,'Versioned source code, published projects and maintained repositories.',[1,5,6,17]),
            ('IP','Networking',50,'Configured basic routers, switches and IP addresses in Cisco Packet Tracer.',[]),
        ]
    }
    buttons, panels = [], []
    for title, items in categories.items():
        buttons.append(f'<h3>{title}</h3><div class="skillgrid">')
        for icon,label,level,detail,ids in items:
            key=len(panels)
            img=f'<img src="assets/tech/{icon}.svg" width="25" height="25" alt="">' if icon.islower() else f'<b>{icon}</b>'
            meter=f'<progress value="{level}" max="100" aria-label="Estimated proficiency"></progress><small>{level}%</small>' if level else '<small>Applied</small>' if ids else '<small>Coursework</small>'
            buttons.append(f'<button data-proof="{key}" aria-controls="sample-{key}" aria-pressed="{str(key==0).lower()}">{img}<span>{escape(label)}</span>{meter}</button>')
            state='' if not key else 'hidden'
            actions=''.join(f'<a href="#work-{i}">{project_names[i-1]} ↗</a>' for i in ids)
            panels.append(f'<div class="proof" id="sample-{key}" {state}><h3>{escape(label)}</h3><p>{detail}</p><div class="ln">{actions}</div></div>')
        buttons.append('</div>')
    return '<div class="skill-display"><div class="evidence" aria-live="polite">'+''.join(panels)+'</div>'+''.join(buttons)+'</div><p class="extras">Also familiar with VS Code, Canva, Word, Excel and PowerPoint. Coursework includes algorithms, data structures, computer architecture and introductory AI.</p>'

def achievements():
    from pathlib import Path
    import json
    from datetime import date
    records = json.loads(Path(__file__).with_name('certificates.json').read_text())
    workshops = [
        ('pathao.png', 'Art for Awareness · Road Safety', 'Pathao', 'May 2026', '1ct38TWwAAxOstUyKSTcS_jGtDn3PqmHx'),
        ('unbolt.jpg', 'Business Analytics with Power BI', 'Unbolt Academy', 'Jun 2026', '1ekrtgCgZZohU-6U2e_4YYe-VER2AUErb'),
        ('uiu.png', 'Professional Skills Development Program 4.0', 'United International University', 'Apr 2026', '1IJIYQJFRFSokVeE1RZ4iOoleBhs7Aoch'),
        ('prime.png', 'Financial Inclusion · Engaging and Inspiring Youth in Banking', 'Prime Bank', '2025', '1BlVW02AZ9vT-TtYkxiqpKb7cWzSBxqrg'),
    ]
    cards = []
    for image,title,issuer,issued,key in workshops:
        cards.append(('workshop',image,title,issuer,issued,f'https://drive.google.com/file/d/{key}/view'))
    for issued,key,title in records:
        cards.append(('course',key+'.jpg',title,'Grameenphone Academy',date.fromisoformat(issued).strftime('%b %Y'),f'assets/credentials/{key}.pdf'))
    return ''.join(
        f'<a data-type="{kind}" data-issuer="{escape(org)}" data-date="{issued}" href="{url}" target="_blank" rel="noopener" title="{escape(title)}"><img loading="lazy" src="assets/credentials/{image}" alt="{escape(title)}"></a>'
        for kind,image,title,org,issued,url in cards)

def calendar():
    from pathlib import Path
    import json
    from datetime import date
    activity = json.loads(Path(__file__).with_name('activity.json').read_text())
    weeks = activity['weeks']
    cells = []
    for w in weeks:
        days = []
        for day in w['contributionDays']:
            count = day['contributionCount']
            level = sum(count >= n for n in (1,3,6,10))
            days.append(f'<i data-level="{level}" title="{day["date"]} · {count}"></i>')
        cells.append('<div>'+''.join(days)+'</div>')
    start,end = [date.fromisoformat(weeks[n]['contributionDays'][n]['date']) for n in (0,-1)]
    return f'<div class="stats"><strong>{activity["totalContributions"]:,} contributions</strong><small>{start:%d %b %Y} – {end:%d %b %Y}</small></div><div class="heat" aria-hidden="true">{"".join(cells)}</div>'
