"""Builds the OM Enterprises pages from shared parts.

Run from the site folder:  python3 tools/build.py
Edit the text here, run it, and every page gets the same header and footer.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rooms import ROOMS, VB
from urllib.parse import quote
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://omenterprisesi.netlify.app/'
PHONE1, PHONE2 = '9594105903', '8779240990'
EMAIL1, EMAIL2 = 'omenterprises8779@gmail.com', 'laxmangharat7@gmail.com'
ADDRESS = 'Flat No. 1211, Rehab Bldg No. 3, B wing, near Northern Heights, S V Road, Dahisar (E), Mumbai 400068'
ADDRESS_MR = 'फ्लॅट नं. 1211, रिहॅब बिल्डिंग नं. 3, बी विंग, नॉर्दर्न हाइट्सजवळ, एस. व्ही. रोड, दहिसर (पूर्व), मुंबई 400068'
MAP = ('https://www.google.com/maps/embed?pb=!1m16!1m12!1m3!1d15066.664517803969!2d72.85669058900355!3d19.253377169495543'
       '!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!2m1!1sFlat%20No.1211%2C%20Rehab%20Bld%20No.%203%20B%20%2F%20wing%2C%20Dahisar%20(E)'
       '%2C%20Mumbai%20-%20400068!5e0!3m2!1sen!2sin!4v1764762930356!5m2!1sen!2sin')
_dims = {}


def img(name, alt, cls='', lazy=True, sizes=None, eager_hi=False):
    path = os.path.join(ROOT, 'images', name)
    if name not in _dims:
        with Image.open(path) as im:
            _dims[name] = im.size
    w, h = _dims[name]
    attrs = f'src="images/{quote(name)}" alt="{alt}" width="{w}" height="{h}"'
    if lazy:
        attrs += ' loading="lazy" decoding="async"'
    if eager_hi:
        attrs += ' fetchpriority="high"'
    if cls:
        attrs += f' class="{cls}"'
    return f'<img {attrs}>'


WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.1.7a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def head(lang, title, desc, path, extra=''):
    alt = ''
    if path in ('', 'mr.html'):
        alt = (f'<link rel="alternate" hreflang="en" href="{SITE}">\n'
               f'<link rel="alternate" hreflang="mr" href="{SITE}mr.html">\n')
    fonts = 'family=Sora:wght@500;600;700&family=Inter:wght@400;500;600'
    if lang == 'mr':
        fonts += '&family=Mukta:wght@400;500;600;700'
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
{alt}<meta property="og:type" content="website">
<meta property="og:site_name" content="OM Enterprises">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}images/og-image.jpg">
<meta property="og:image:secure_url" content="{SITE}images/og-image.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="OM Enterprises: painting, waterproofing and building repair for housing societies in Mumbai since 2013">
<meta property="og:locale" content="{'mr_IN' if lang == 'mr' else 'en_IN'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}images/og-image.jpg">
<meta name="theme-color" content="#1c130b">
<link rel="icon" href="images/logo.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/om.css">
{extra}</head>
'''


NAV = {
    'en': [('index.html', 'Home'), ('about.html', 'About'), ('services.html', 'Services'), ('projects.html', 'Projects'), ('colour-studio.html', 'Colour studio'), ('contact.html', 'Contact')],
    'mr': [('mr.html', 'मुख्यपृष्ठ'), ('about.html', 'आमच्याबद्दल'), ('services.html', 'सेवा'), ('projects.html', 'प्रोजेक्ट्स'), ('colour-studio.html', 'रंग स्टुडिओ'), ('contact.html', 'संपर्क')],
}


def header(lang, current, light=False):
    links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV[lang])
    other = '<a class="lang" href="index.html" lang="en">English</a>' if lang == 'mr' else '<a class="lang" href="mr.html" lang="mr">मराठी</a>'
    cta = 'मोफत इन्स्पेक्शन' if lang == 'mr' else 'Free inspection'
    home = 'mr.html' if lang == 'mr' else 'index.html'
    body_cls = ' class="page-light"' if light else ''
    return f'''<body{body_cls}>
<a class="skip" href="#main">{"मुख्य मजकुराकडे जा" if lang == "mr" else "Skip to content"}</a>
<div class="progress" aria-hidden="true"></div>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="{home}" aria-label="OM Enterprises home">{img("logo.jpg", "OM Enterprises, Painting &amp; Civil Contractors", lazy=False)}</a>
    <nav class="nav" id="nav" aria-label="Main">{links}{other}<a class="btn btn-primary head-cta" href="{home}#visit">{cta}</a></nav>
    <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="{"मेनू" if lang == "mr" else "Menu"}"><i></i></button>
  </div>
</header>
<main id="main">
'''


def footer(lang):
    if lang == 'mr':
        t = dict(cta='तुमच्या इमारतीला नवं रूप देऊया.', btn='मोफत साइट इन्स्पेक्शन', about='2013 पासून मुंबई आणि गुजरातमधील हाऊसिंग सोसायट्या आणि व्यावसायिक इमारतींसाठी दुरुस्ती, वॉटरप्रूफिंग आणि पेंटिंग.',
                 pages='पानं', services='सेवा', contact='संपर्क', addr=ADDRESS_MR, hours='सोम–शनि, सकाळी 9 ते संध्याकाळी 6',
                 s=['स्ट्रक्चरल दुरुस्ती', 'वॉटरप्रूफिंग', 'पेंटिंग आणि कोटिंग', 'फ्लोअरिंग आणि प्लंबिंग'], rights='सर्व हक्क राखीव.')
    else:
        t = dict(cta="Let's give your building a second life.", btn='Book a free site inspection', about='Restoration, waterproofing and painting for housing societies and commercial buildings across Mumbai and Gujarat, since 2013.',
                 pages='Pages', services='Services', contact='Contact', addr=ADDRESS, hours='Mon–Sat, 9 AM to 6 PM',
                 s=['Structural repair', 'Waterproofing', 'Painting &amp; coatings', 'Flooring &amp; plumbing'], rights='All rights reserved.')
    home = 'mr.html' if lang == 'mr' else 'index.html'
    pages = ''.join(f'<li><a href="{h}">{n}</a></li>' for h, n in NAV[lang][1:])
    svcs = ''.join(f'<li><a href="services.html">{n}</a></li>' for n in t['s'])
    return f'''</main>
<footer class="foot">
  <div class="wrap">
    <div class="foot-cta" data-rv>
      <h2>{t["cta"]}</h2>
      <div class="row" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-primary" href="{home}#visit">{t["btn"]} {ARROW}</a><a class="btn btn-wa" href="https://wa.me/91{PHONE1}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a></div>
    </div>
    <div class="foot-grid">
      <div><a class="brand" href="{home}">{img("logo.jpg", "OM Enterprises")}</a><p>{t["about"]}</p></div>
      <div><h4>{t["pages"]}</h4><ul>{pages}</ul></div>
      <div><h4>{t["services"]}</h4><ul>{svcs}</ul></div>
      <div><h4>{t["contact"]}</h4><ul>
        <li><a href="tel:+91{PHONE1}">+91 {PHONE1[:5]} {PHONE1[5:]}</a> · <a href="tel:+91{PHONE2}">{PHONE2[:5]} {PHONE2[5:]}</a></li>
        <li><a href="mailto:{EMAIL1}">{EMAIL1}</a></li>
        <li>{t["addr"]}</li><li>{t["hours"]}</li></ul></div>
    </div>
    <div class="foot-base"><span>© <span data-year>2026</span> OM Enterprises, Mumbai. {t["rights"]}</span><span>Website by <a href="https://ingoviq.vercel.app/" target="_blank" rel="noopener">INGOVIQ AI</a></span></div>
  </div>
</footer>
<script src="assets/om.js" defer></script>
</body>
</html>
'''


def faq_html(items):
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)


def visit_form(lang):
    if lang == 'mr':
        L = dict(k='मोफत साइट इन्स्पेक्शन', h='तुमच्या इमारतीची मोफत तपासणी बुक करा', p='फॉर्म भरा. तुमची माहिती भरलेलं WhatsApp उघडेल, आणि आम्ही लगेच उत्तर देऊ.',
                 pts=['आमच्या सिव्हिल इंजिनिअरकडून तपासणी', 'वेळापत्रकासह स्पष्ट लेखी कोटेशन', 'कोणतंही शुल्क नाही, कोणतंही बंधन नाही'],
                 name='तुमचं नाव', phone='फोन', soc='सोसायटी / इमारत', area='परिसर', area_ph='उदा. बोरिवली पश्चिम', work='कोणतं काम हवं आहे',
                 works=['पेंटिंग', 'वॉटरप्रूफिंग', 'स्ट्रक्चरल / सिव्हिल दुरुस्ती', 'फ्लोअरिंग किंवा प्लंबिंग', 'संपूर्ण इमारत दुरुस्ती', 'नक्की माहीत नाही, तपासणी करा'],
                 note='आणखी काही?', note_ph='गळती, भेगा, किती विंग्स…', err='कृपया तुमचं नाव आणि फोन नंबर भरा.', send='WhatsApp वर पाठवा', small=f'+91 {PHONE1} वर WhatsApp उघडेल.')
    else:
        L = dict(k='Free site inspection', h='Book a free inspection of your building', p='Fill in the form. WhatsApp opens with your details filled in, so we can reply quickly.',
                 pts=['Inspection by our civil engineer', 'Clear written quote with timeline', 'No charge, no obligation'],
                 name='Your name', phone='Phone', soc='Society / building', area='Area', area_ph='e.g. Borivali West', work='Work needed',
                 works=['Painting', 'Waterproofing', 'Structural / civil repair', 'Flooring or plumbing', 'Full building restoration', 'Not sure, please inspect'],
                 note='Anything else?', note_ph='Leakage, cracks, number of wings…', err='Please add your name and phone number.', send='Send on WhatsApp', small=f'Opens WhatsApp to +91 {PHONE1}.')
    opts = ''.join(f'<option>{w}</option>' for w in L['works'])
    pts = ''.join(f'<li>{x}</li>' for x in L['pts'])
    return f'''<section class="band" id="visit"><div class="wrap">
  <div class="visit" data-rv>
    {img("IMG 12.jpeg", "")}
    <div class="visit-grid">
      <div><div class="kicker">{L["k"]}</div><h2>{L["h"]}</h2><p class="lead" style="color:#e2d2bf">{L["p"]}</p><ul class="points">{pts}</ul></div>
      <form class="form" data-wa novalidate>
        <label>{L["name"]}<input name="name" autocomplete="name" required></label>
        <label>{L["phone"]}<input name="phone" type="tel" autocomplete="tel" required></label>
        <label>{L["soc"]}<input name="society"></label>
        <label>{L["area"]}<input name="area" placeholder="{L["area_ph"]}"></label>
        <label class="full">{L["work"]}<select name="work">{opts}</select></label>
        <label class="full">{L["note"]}<textarea name="note" rows="3" placeholder="{L["note_ph"]}"></textarea></label>
        <p class="full err" hidden>{L["err"]}</p>
        <button class="btn btn-wa full" type="submit">{WA_SVG}{L["send"]}</button>
        <small class="full">{L["small"]}</small>
      </form>
    </div>
  </div>
</div></section>
'''


# ---------------------------------------------------------------- content
CLIENTS = ['Shraddha Heights, Borivali', 'Shraddha Elite, Borivali', 'Zen Gardens, Kandivali', 'ZEN 11, Dahisar East', 'Rashmi Heights, Kandivali West',
           'Ashirwad Bldg CHS (Kapadia Group)', 'Dotom Sapphire, Malad', 'Dr Gambers CHS, Malad West', 'Mrudul Heights CHS, I.C. Colony',
           'Saffron Peace, I.C. Colony', 'Pawandham Complex, Borivali', 'Aekveera Regency', 'Shiv Solitaire Garments Hub', 'Green Hedges']
BRANDS = ['Asian Paints', 'Birla Opus', 'Dulux', 'Kansai Nerolac', 'Dr. Fixit', 'BASF', 'Sunanda']

PROJECTS = [  # file, name, place, category
    ('zen-gardens-kandivali.jpg', 'Zen Gardens', 'Kandivali', 'res'),
    ('shraddha-heights-borivali.jpg', 'Shraddha Heights', 'Borivali', 'res'),
    ('Shraddha Elite.jpg', 'Shraddha Elite', 'Borivali', 'res'),
    ('ZEN 11 Dahisar East.jpg', 'ZEN 11', 'Dahisar East', 'res'),
    ('Rashmi Heights Kandivali West.jpg', 'Rashmi Heights', 'Kandivali West', 'res'),
    ('dotom-sapphire-malad.jpg', 'Dotom Sapphire', 'Malad', 'res'),
    ('Ashirwad Bldg.jpg', 'Ashirwad Bldg CHS', 'M/S. Kapadia Group', 'res'),
    ('IMG 15.jpeg', 'Mrudul Heights CHS', 'I.C. Colony, Borivali West', 'res'),
    ('IMG 14.jpeg', 'H. Rishabraj, Saffron Peace', 'I.C. Colony, Borivali West', 'res'),
    ('valsad-villas-gujarat.jpg', 'Private Villas', 'Valsad, Gujarat', 'guj'),
    ('temple-borivali.jpg', 'Temple Restoration', 'Borivali', 'com'),
    ('pawandham-complex.jpg', 'Pawandham Complex', 'Borivali', 'com'),
    ('Shiv Solitaire Garments Hub.jpg', 'Shiv Solitaire Garments Hub', 'Commercial', 'com'),
    ('industrial-coating-work.jpg', 'Green Hedges', 'Painting &amp; commercial repairs', 'com'),
    ('Dr Gambers CHS Malad West.jpg', 'Dr Gambers CHS', 'Malad West', 'com'),
    ('Aekveera Regency.jpeg', 'Aekveera Regency', 'Repair &amp; painting', 'com'),
]
MORE = ['IMG 1.jpg', 'IMG 2.jpg', 'IMG 3.jpg', 'IMG 4.jpg', 'IMG 5.jpg', 'IMG 6.jpeg', 'IMG 7.jpeg', 'IMG 8.jpeg', 'IMG 9.jpeg',
        'IMG 10.jpeg', 'IMG 11.jpeg', 'IMG 12.jpeg', 'IMG 13.jpeg', 'IMG 16.jpeg', 'IC COLONY 1.jpg', 'IC COLONY 2.jpg']


def home(lang):
    mr = lang == 'mr'
    T = {
        'en': dict(
            title='OM Enterprises: Painting, Waterproofing &amp; Building Repair in Mumbai',
            desc='Building restoration, waterproofing and painting for Mumbai housing societies since 2013. 100+ skilled painters. Free site inspection.',
            eyebrow='Painting &amp; civil contractors · Mumbai · Since 2013',
            h1='Restoring Mumbai’s buildings <em>since 2013.</em>',
            sub='Specialists in restoration, waterproofing, painting and civil solutions for housing societies and commercial buildings. Founded by Laxman A. Gharat.',
            b1='Book a free site inspection', b2='See our projects', cue='Scroll',
            stats=[('12', '+', 'years in business, since 2013'), ('15', '', "years of the founder's experience"), ('7', '', 'project managers &amp; civil engineers'), ('100', '+', 'skilled painters on our team')],
            sk='How we restore a building', sh='From the first crack to the final coat.', sl='Every building we take on goes through the same careful steps. Scroll through them.',
            steps=[
                ('01', 'Inspect', 'Our civil engineer walks the building: cracks, leakage points, the terrace and the condition of the plaster and paint.', ['Free site visit', 'Problems noted floor by floor'], 'Aekveera Regency.jpeg', 'Aekveera Regency'),
                ('02', 'Repair', 'We fix the structure first, so the finish lasts.', ['Polymer treatment, structural repair', 'Jacketing and steel reinforcement', 'Injection grouting, plaster and joint filling'], 'Dr Gambers CHS Malad West.jpg', 'Dr Gambers CHS, Malad West'),
                ('03', 'Waterproof', 'Terrace and exterior waterproofing, including waterproofing without breaking the existing surface, so the monsoon stays outside.', ['Terrace and exterior waterproofing', 'Membrane application'], 'IMG 9.jpeg', 'Our site, during work'),
                ('04', 'Paint', 'Primer, then interior, exterior, texture or epoxy coating by our own painters, with brands like Asian Paints, Dulux, Birla Opus and Kansai Nerolac.', ['Interior &amp; exterior painting', 'Texture and epoxy coatings'], 'Rashmi Heights Kandivali West.jpg', 'Rashmi Heights, Kandivali West'),
                ('05', 'Hand over', 'A final walkthrough with the society committee, and the site left clean.', ['Walkthrough with the committee', 'Clean site, on time'], 'IMG 12.jpeg', 'Finished towers'),
            ],
            pk='Pick a part of the building', ph='Tap the building. See what we do there.', pl='Like choosing a floor in a new tower: pick a spot and see the work we do for it.',
            pick=[
                dict(t='Terrace', x=50, y=4, h='Terrace waterproofing', l=['Terrace waterproofing for leak-free top floors', 'Membrane application', 'Waterproofing without breaking existing tiles where suitable']),
                dict(t='Outer walls', x=22, y=42, h='Exterior painting &amp; texture', l=['Exterior painting with trusted brands', 'Texture coatings for outer walls', 'Exterior waterproofing (without breaking)']),
                dict(t='Structure', x=47, y=66, h='Civil repairs &amp; structural strengthening', l=['Polymer treatment and structural repair', 'Jacketing and steel reinforcement', 'Injection grouting, plaster, coping, joint filling']),
                dict(t='Ground &amp; pipes', x=72, y=93, h='Flooring &amp; plumbing', l=['Paver blocks, interlocking, Kota, granite, marble, tiles', 'Concreting', 'Repair and replacement of A.C. and G.I. plumbing pipes']),
            ],
            ck='Our services', ch='Everything a building needs, from one team.', cl='One contractor for repair, waterproofing, painting and finishing work.', call='All services',
            cards=[('01', 'Civil repairs &amp; structural strengthening', 'Polymer treatments, structural repairs, jacketing, steel reinforcement and injection grouting.', 'IMG 9.jpeg'),
                   ('02', 'Waterproofing solutions', 'Terrace and exterior waterproofing, including without breaking, and membrane application.', 'IMG 6.jpeg'),
                   ('03', 'Painting &amp; texture coatings', 'Interior, exterior, decorative and industrial paint, texture and epoxy coatings.', 'IMG 4.jpg'),
                   ('04', 'Flooring &amp; plumbing', 'Paver blocks, tiles, granite, marble, concreting and complete plumbing.', 'pawandham-complex.jpg')],
            mk='The Mumbai monsoon test', mh='Waterproof before the rain finds the cracks.', ml='Move through the season. Watch what water does to an untreated wall, and why a waterproofed one stays dry.',
            mlab='Rain', mwall1='Untreated wall', mwall2='Waterproofed wall', mnote='An illustration of how water damages walls, not a lab test.', mt=['March', 'August'],
            prk='Selected projects', prh='Buildings we have restored.', prl='Housing societies, towers and commercial buildings across Mumbai and Gujarat.', pra='View all projects',
            fk='Founder', fh='Laxman A. Gharat', fp=['Laxman A. Gharat founded OM Enterprises in 2013 and still leads every project as its key person and manager.', 'With 15 years of experience, he has built a team of engineers, project managers and 100+ painters, many of whom have been with the firm for over 11 years.'],
            fb='We work with', fa='Our story',
            prok='How we work', proh='One clear process, from the first visit to handover.',
            proc=[('Free inspection', 'Our engineer checks cracks, leaks and the terrace.'), ('Written quote', 'Scope, materials and timeline in writing.'), ('Repair', 'Structure and plaster fixed first.'), ('Waterproofing', 'Terrace and outer walls sealed.'), ('Painting', 'Primer, then the final coats.'), ('Handover', 'Walkthrough with the committee.')],
            qk='Questions', qh='Frequently asked questions.', ql='Not answered here? Call or WhatsApp us on +91 95941 05903.',
            faq=[('Is the site inspection really free?', 'Yes. Our engineer visits your building, checks it and explains what work is needed. There is no charge and no obligation.'),
                 ('Do you work with housing societies?', "Yes, most of our work is for co-operative housing societies and residential towers. We present the scope and quote to the society committee and work around residents' daily routine."),
                 ('How long does a project take?', "It depends on the building's size and condition. After the inspection we give you a written timeline along with the quote."),
                 ('Can you work during the monsoon?', 'Inspection, planning and interior work can go on. Exterior painting and terrace waterproofing are best done in dry weather, so we plan them before or after the rains.'),
                 ('What does "waterproofing without breaking" mean?', 'For many terraces and walls we can waterproof without breaking the existing tiles or plaster. Our engineer tells you during the inspection whether it suits your building.'),
                 ('Which paint brands do you use?', 'We work with trusted brands including Asian Paints, Dulux, Birla Opus and Kansai Nerolac, and Dr. Fixit, BASF and Sunanda for repairs and waterproofing.'),
                 ('Do you give a warranty?', 'Warranty terms depend on the work and materials chosen. We write them clearly in the quote so the society knows exactly what is covered.')],
        ),
        'mr': dict(
            title='OM Enterprises | मुंबईतील पेंटिंग, वॉटरप्रूफिंग आणि इमारत दुरुस्ती',
            desc='OM Enterprises, दहिसर (पूर्व), मुंबई: 2013 पासून हाऊसिंग सोसायट्यांसाठी इमारत दुरुस्ती, स्ट्रक्चरल रिपेअर, वॉटरप्रूफिंग आणि पेंटिंग. 100+ कुशल पेंटर्स. मोफत साइट इन्स्पेक्शन.',
            eyebrow='पेंटिंग आणि सिव्हिल कॉन्ट्रॅक्टर्स · मुंबई · 2013 पासून',
            h1='2013 पासून मुंबईच्या इमारतींना <em>नवं रूप.</em>',
            sub='हाऊसिंग सोसायट्या आणि व्यावसायिक इमारतींसाठी दुरुस्ती, वॉटरप्रूफिंग, पेंटिंग आणि सिव्हिल कामांचे तज्ज्ञ. संस्थापक: लक्ष्मण ए. घरत.',
            b1='मोफत साइट इन्स्पेक्शन बुक करा', b2='आमचे प्रोजेक्ट्स पहा', cue='खाली स्क्रोल करा',
            stats=[('12', '+', 'वर्षांचा अनुभव, 2013 पासून'), ('15', '', 'वर्षांचा संस्थापकांचा अनुभव'), ('7', '', 'प्रोजेक्ट मॅनेजर्स आणि सिव्हिल इंजिनिअर्स'), ('100', '+', 'कुशल पेंटर्सची टीम')],
            sk='आम्ही इमारत कशी दुरुस्त करतो', sh='पहिल्या भेगेपासून शेवटच्या कोटपर्यंत.', sl='आमच्याकडे येणारी प्रत्येक इमारत याच काळजीपूर्वक टप्प्यांतून जाते. स्क्रोल करून पहा.',
            steps=[
                ('01', 'तपासणी', 'आमचे सिव्हिल इंजिनिअर संपूर्ण इमारत तपासतात: भेगा, गळतीच्या जागा, टेरेस, प्लास्टर आणि रंगाची स्थिती.', ['मोफत साइट भेट', 'मजल्यानुसार समस्यांची नोंद'], 'Aekveera Regency.jpeg', 'Aekveera Regency'),
                ('02', 'दुरुस्ती', 'आधी स्ट्रक्चर मजबूत करतो, म्हणजे फिनिश जास्त काळ टिकतं.', ['पॉलिमर ट्रीटमेंट, स्ट्रक्चरल रिपेअर', 'जॅकेटिंग आणि स्टील रिइन्फोर्समेंट', 'इंजेक्शन ग्राउटिंग, प्लास्टर, जॉइंट फिलिंग'], 'Dr Gambers CHS Malad West.jpg', 'Dr Gambers CHS, मालाड पश्चिम'),
                ('03', 'वॉटरप्रूफिंग', 'टेरेस आणि बाहेरच्या भिंतींचं वॉटरप्रूफिंग, सध्याची फरशी किंवा प्लास्टर न तोडताही, म्हणजे पावसाचं पाणी बाहेरच राहतं.', ['टेरेस आणि बाहेरील वॉटरप्रूफिंग', 'मेम्ब्रेन ॲप्लिकेशन'], 'IMG 9.jpeg', 'काम सुरू असताना आमची साइट'),
                ('04', 'पेंटिंग', 'आधी प्रायमर, मग आमच्याच पेंटर्सकडून आतील, बाहेरील, टेक्सचर किंवा इपॉक्सी कोटिंग. Asian Paints, Dulux, Birla Opus, Kansai Nerolac सारखे ब्रँड्स.', ['आतील आणि बाहेरील पेंटिंग', 'टेक्सचर आणि इपॉक्सी कोटिंग'], 'Rashmi Heights Kandivali West.jpg', 'Rashmi Heights, कांदिवली पश्चिम'),
                ('05', 'हँडओव्हर', 'सोसायटी कमिटीसोबत अंतिम पाहणी, आणि साइट स्वच्छ करून सुपूर्द.', ['कमिटीसोबत पाहणी', 'स्वच्छ साइट, वेळेत'], 'IMG 12.jpeg', 'पूर्ण झालेल्या इमारती'),
            ],
            pk='इमारतीचा भाग निवडा', ph='इमारतीवर टॅप करा. तिथे आम्ही काय करतो ते पहा.', pl='नव्या टॉवरमध्ये मजला निवडावा तसं: एखादी जागा निवडा आणि तिथलं आमचं काम पहा.',
            pick=[
                dict(t='टेरेस', x=50, y=4, h='टेरेस वॉटरप्रूफिंग', l=['वरच्या मजल्यांसाठी गळतीमुक्त टेरेस वॉटरप्रूफिंग', 'मेम्ब्रेन ॲप्लिकेशन', 'योग्य असल्यास फरशी न तोडता वॉटरप्रूफिंग']),
                dict(t='बाहेरच्या भिंती', x=22, y=42, h='बाहेरील पेंटिंग आणि टेक्सचर', l=['विश्वासू ब्रँड्ससह बाहेरील पेंटिंग', 'बाहेरच्या भिंतींसाठी टेक्सचर कोटिंग', 'न तोडता बाहेरील वॉटरप्रूफिंग']),
                dict(t='स्ट्रक्चर', x=47, y=66, h='सिव्हिल दुरुस्ती आणि स्ट्रक्चरल मजबुतीकरण', l=['पॉलिमर ट्रीटमेंट आणि स्ट्रक्चरल रिपेअर', 'जॅकेटिंग आणि स्टील रिइन्फोर्समेंट', 'इंजेक्शन ग्राउटिंग, प्लास्टर, कोपिंग, जॉइंट फिलिंग']),
                dict(t='जमीन आणि पाइप्स', x=72, y=93, h='फ्लोअरिंग आणि प्लंबिंग', l=['पेव्हर ब्लॉक, इंटरलॉकिंग, कोटा, ग्रॅनाइट, मार्बल, टाइल्स', 'काँक्रिटिंग', 'A.C. आणि G.I. प्लंबिंग पाइप्सची दुरुस्ती आणि बदल']),
            ],
            ck='आमच्या सेवा', ch='इमारतीला लागणारं सगळं, एकाच टीमकडून.', cl='दुरुस्ती, वॉटरप्रूफिंग, पेंटिंग आणि फिनिशिंगसाठी एकच कॉन्ट्रॅक्टर.', call='सर्व सेवा',
            cards=[('01', 'सिव्हिल दुरुस्ती आणि स्ट्रक्चरल मजबुतीकरण', 'पॉलिमर ट्रीटमेंट, स्ट्रक्चरल रिपेअर, जॅकेटिंग, स्टील रिइन्फोर्समेंट आणि इंजेक्शन ग्राउटिंग.', 'IMG 9.jpeg'),
                   ('02', 'वॉटरप्रूफिंग', 'टेरेस आणि बाहेरील वॉटरप्रूफिंग, न तोडताही, आणि मेम्ब्रेन ॲप्लिकेशन.', 'IMG 6.jpeg'),
                   ('03', 'पेंटिंग आणि टेक्सचर कोटिंग', 'आतील, बाहेरील, डेकोरेटिव्ह आणि इंडस्ट्रियल पेंट, टेक्सचर आणि इपॉक्सी कोटिंग.', 'IMG 4.jpg'),
                   ('04', 'फ्लोअरिंग आणि प्लंबिंग', 'पेव्हर ब्लॉक, टाइल्स, ग्रॅनाइट, मार्बल, काँक्रिटिंग आणि संपूर्ण प्लंबिंग.', 'pawandham-complex.jpg')],
            mk='मुंबईच्या पावसाची परीक्षा', mh='पाऊस भेगा शोधण्याआधीच वॉटरप्रूफिंग करा.', ml='ऋतू पुढे सरकवा. वॉटरप्रूफिंग नसलेल्या भिंतीचं पाण्यामुळे काय होतं, आणि वॉटरप्रूफ केलेली भिंत कोरडी का राहते ते पहा.',
            mlab='पाऊस', mwall1='वॉटरप्रूफिंग नसलेली भिंत', mwall2='वॉटरप्रूफ केलेली भिंत', mnote='पाणी भिंतींचं कसं नुकसान करतं याचं हे केवळ उदाहरण आहे, प्रयोगशाळेतील चाचणी नाही.', mt=['मार्च', 'ऑगस्ट'],
            prk='निवडक प्रोजेक्ट्स', prh='आम्ही नव्यासारख्या केलेल्या इमारती.', prl='मुंबई आणि गुजरातमधील हाऊसिंग सोसायट्या, टॉवर्स आणि व्यावसायिक इमारती.', pra='सर्व प्रोजेक्ट्स पहा',
            fk='संस्थापक', fh='लक्ष्मण ए. घरत', fp=['लक्ष्मण ए. घरत यांनी 2013 मध्ये OM Enterprises सुरू केली, आणि आजही प्रत्येक प्रोजेक्टचे मुख्य व्यक्ती आणि मॅनेजर म्हणून ते स्वतः लक्ष देतात.', '15 वर्षांच्या अनुभवातून त्यांनी इंजिनिअर्स, प्रोजेक्ट मॅनेजर्स आणि 100+ पेंटर्सची टीम उभी केली आहे. यातील अनेक जण 11 वर्षांहून अधिक काळ फर्मसोबत आहेत.'],
            fb='आम्ही यांच्यासोबत काम करतो', fa='आमची कहाणी',
            prok='आमची कामाची पद्धत', proh='पहिल्या भेटीपासून हँडओव्हरपर्यंत एक स्पष्ट प्रक्रिया.',
            proc=[('मोफत तपासणी', 'इंजिनिअर भेगा, गळती आणि टेरेस तपासतात.'), ('लेखी कोटेशन', 'कामाची व्याप्ती, मटेरियल आणि वेळापत्रक लेखी.'), ('दुरुस्ती', 'आधी स्ट्रक्चर आणि प्लास्टर.'), ('वॉटरप्रूफिंग', 'टेरेस आणि बाहेरच्या भिंती सील.'), ('पेंटिंग', 'प्रायमर, मग अंतिम कोट.'), ('हँडओव्हर', 'कमिटीसोबत पाहणी.')],
            qk='प्रश्न', qh='नेहमी विचारले जाणारे प्रश्न.', ql='उत्तर इथे नाही? +91 95941 05903 वर कॉल किंवा WhatsApp करा.',
            faq=[('साइट इन्स्पेक्शन खरंच मोफत आहे का?', 'हो. आमचे इंजिनिअर इमारतीला भेट देऊन तपासणी करतात आणि कोणतं काम हवं ते समजावून सांगतात. कोणतंही शुल्क नाही आणि कुठलंही बंधन नाही.'),
                 ('तुम्ही हाऊसिंग सोसायट्यांचं काम करता का?', 'हो, आमची बहुतांश कामं को-ऑपरेटिव्ह हाऊसिंग सोसायट्या आणि रहिवासी इमारतींसाठी असतात. कामाची व्याप्ती आणि कोटेशन सोसायटी कमिटीसमोर मांडतो आणि रहिवाशांच्या दिनक्रमाचा विचार करून काम करतो.'),
                 ('काम किती दिवसांत होतं?', 'हे इमारतीचा आकार आणि स्थितीवर अवलंबून असतं. इन्स्पेक्शननंतर कोटेशनसोबत लेखी वेळापत्रक देतो.'),
                 ('पावसाळ्यात काम होतं का?', 'इन्स्पेक्शन, नियोजन आणि आतील कामं होऊ शकतात. बाहेरचं पेंटिंग आणि टेरेस वॉटरप्रूफिंग कोरड्या हवामानात उत्तम होतं, म्हणून ते पावसाळ्याआधी किंवा नंतर नियोजित करतो.'),
                 ('"न तोडता वॉटरप्रूफिंग" म्हणजे काय?', 'अनेक टेरेस आणि भिंतींचं वॉटरप्रूफिंग सध्याची फरशी किंवा प्लास्टर न तोडता करता येतं. ही पद्धत तुमच्या इमारतीला योग्य आहे का, हे इंजिनिअर इन्स्पेक्शनमध्ये सांगतात.'),
                 ('तुम्ही कोणते पेंट ब्रँड्स वापरता?', 'Asian Paints, Dulux, Birla Opus आणि Kansai Nerolac सारखे विश्वासू ब्रँड्स, आणि दुरुस्ती व वॉटरप्रूफिंगसाठी Dr. Fixit, BASF आणि Sunanda.'),
                 ('तुम्ही वॉरंटी देता का?', 'वॉरंटीच्या अटी कामाच्या प्रकारावर आणि मटेरियलवर अवलंबून असतात. त्या कोटेशनमध्ये स्पष्ट लिहितो, म्हणजे सोसायटीला काय कव्हर आहे ते नेमकं कळतं.')],
        ),
    }[lang]
    ld = {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": "OM Enterprises",
        "description": "Building restoration, structural repair, waterproofing, painting, flooring and plumbing contractors for housing societies and commercial buildings in Mumbai and Gujarat.",
        "url": SITE, "logo": SITE + "images/logo.jpg", "image": SITE + "images/og-image.jpg", "foundingDate": "2013",
        "founder": {"@type": "Person", "name": "Laxman A. Gharat"}, "telephone": ["+91-" + PHONE1, "+91-" + PHONE2], "email": EMAIL1,
        "address": {"@type": "PostalAddress", "streetAddress": "Flat No. 1211, Rehab Bldg No. 3, B wing, near Northern Heights, S V Road, Dahisar (E)", "addressLocality": "Mumbai", "addressRegion": "Maharashtra", "postalCode": "400068", "addressCountry": "IN"},
        "areaServed": ["Dahisar", "Borivali", "Kandivali", "Malad", "Mumbai", "Gujarat"], "openingHours": "Mo-Sa 09:00-18:00",
        "knowsAbout": ["Building restoration", "Structural repair", "Injection grouting", "Jacketing", "Terrace waterproofing", "Exterior waterproofing", "Painting", "Texture coating", "Epoxy coating", "Flooring", "Plumbing"],
    }
    path = 'mr.html' if mr else ''
    out = head(lang, T['title'], T['desc'], path, f'<link rel="preload" as="image" href="images/hero-bg.jpg">\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')
    out += header(lang, 'mr.html' if mr else 'index.html')
    stats = ''.join(f'<li><b><span data-count="{n}">{n}</span><sup>{s}</sup></b><span>{l}</span></li>' for n, s, l in T['stats'])
    steps = ''.join(f'<div class="story-step"><div class="n">{n} / 05</div><h3>{h}</h3><p>{p}</p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>' for n, h, p, li, _, _ in T['steps'])
    figs = ''.join(f'<figure>{img(f, c, lazy=(i > 0))}<figcaption>{c}</figcaption></figure>' for i, (_, _, _, _, f, c) in enumerate(T['steps']))
    cards = ''.join(f'<a class="card" href="services.html">{img(f, "")}<div class="in"><div class="num">{n}</div><h3>{h}</h3><p>{p}</p><span class="link">{"अधिक पहा" if mr else "Learn more"}</span></div></a>' for n, h, p, f in T['cards'])
    strip = ''.join(f'<figure>{img(f, n + ", " + pl)}<figcaption>{n}<span>{pl}</span></figcaption></figure>' for f, n, pl, _ in PROJECTS[:9])
    mq = ''.join(f'<span>{c}</span>' for c in CLIENTS)
    brands = ''.join(f'<span>{b}</span>' for b in BRANDS)
    proc = ''.join(f'<li><h4>{h}</h4><p>{p}</p></li>' for h, p in T['proc'])
    out += f'''
<section class="hero">
  <div class="hero-media">{img("hero-bg.jpg", "", lazy=False, eager_hi=True)}</div>
  <div class="wrap hero-inner">
    <div class="eyebrow fade-up" style="--d:.05s"><b></b>{T["eyebrow"]}</div>
    <h1 class="split-words">{T["h1"]}</h1>
    <p class="fade-up" style="--d:.7s">{T["sub"]}</p>
    <div class="row fade-up" style="--d:.85s"><a class="btn btn-primary" href="#visit">{T["b1"]} {ARROW}</a><a class="btn btn-ghost" href="projects.html">{T["b2"]}</a></div>
  </div>
  <div class="scroll-cue" aria-hidden="true">{T["cue"]}<i></i></div>
</section>

<section class="stats"><div class="wrap"><ul data-rv>{stats}</ul></div></section>

<section class="band story" id="story"><div class="wrap">
  <div class="head" style="margin-bottom:0"><div data-rv><div class="kicker">{T["sk"]}</div><h2>{T["sh"]}</h2><p class="lead">{T["sl"]}</p></div></div>
  <div class="story-grid">
    <div class="story-steps">{steps}</div>
    <div class="story-pin"><div class="story-frame"><div class="story-bar">{"<i><b></b></i>" * 5}</div>{figs}</div></div>
  </div>
</div></section>

<section class="band cream" id="pick"><div class="wrap pick">
  <div class="pick-photo" data-rv="img">{img("IMG 6.jpeg", "A tower finished by OM Enterprises")}</div>
  <div>
    <div data-rv><div class="kicker">{T["pk"]}</div><h2>{T["ph"]}</h2><p class="lead">{T["pl"]}</p></div>
    <div class="pick-tabs" role="group" aria-label="{T["pk"]}"></div>
    <div class="pick-panel" aria-live="polite"></div>
  </div>
  <script type="application/json" id="pick-data">{json.dumps(T["pick"], ensure_ascii=False)}</script>
</div></section>

<section class="band" id="services"><div class="wrap">
  <div class="head"><div data-rv><div class="kicker">{T["ck"]}</div><h2>{T["ch"]}</h2><p class="lead">{T["cl"]}</p></div><a class="btn btn-ghost" href="services.html" data-rv>{T["call"]} {ARROW}</a></div>
  <div class="cards rv-auto">{cards}</div>
</div></section>

<section class="band dark" id="monsoon"><div class="wrap monsoon-grid">
  <div data-rv>
    <div class="kicker">{T["mk"]}</div><h2 style="color:#fff">{T["mh"]}</h2><p class="lead">{T["ml"]}</p>
    <div class="clock" id="rainm">{T["mt"][0]}</div>
    <label for="rain" class="muted" style="font-weight:600">{T["mlab"]}: <output id="rainv" for="rain"></output></label>
    <input class="range" id="rain" type="range" min="0" max="100" value="35">
    <div class="ticks"><span>{T["mt"][0]}</span><span>{T["mt"][1]}</span></div>
    <p class="muted" style="font-size:13.5px;margin-top:14px">{T["mnote"]}</p>
  </div>
  <div class="rainbox" data-rv><div class="wall a"><div class="damp" id="damp"></div><span>{T["mwall1"]}</span></div><div class="wall b"><span>{T["mwall2"]}</span></div><canvas id="rc"></canvas></div>
</div></section>

<section class="band" id="projects"><div class="wrap">
  <div class="head"><div data-rv><div class="kicker">{T["prk"]}</div><h2>{T["prh"]}</h2><p class="lead">{T["prl"]}</p></div>
    <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap"><div class="strip-nav" data-strip="strip1"><button type="button" data-dir="prev" aria-label="Previous">←</button><button type="button" data-dir="next" aria-label="Next">→</button></div><a class="btn btn-ghost" href="projects.html">{T["pra"]} {ARROW}</a></div></div>
  <div class="strip" id="strip1" data-rv>{strip}</div>
</div></section>

<div class="marquee" aria-label="Clients"><div class="marquee-track">{mq}{mq}</div></div>

<section class="band sand" id="founder"><div class="wrap founder">
  <div class="founder-photo" data-rv="img">{img("laxman-gharat-founder.jpg", T["fh"])}</div>
  <div data-rv><div class="kicker">{T["fk"]}</div><h2>{T["fh"]}</h2>{"".join(f'<p class="lead">{p}</p>' for p in T["fp"])}
    <p style="font-weight:600;margin:24px 0 0">{T["fb"]}</p><div class="brands">{brands}</div>
    <p style="margin-top:26px"><a class="link" href="about.html">{T["fa"]}</a></p></div>
</div></section>

<section class="band" id="process"><div class="wrap">
  <div class="head"><div data-rv><div class="kicker">{T["prok"]}</div><h2>{T["proh"]}</h2></div></div>
  <ol class="process rv-auto">{proc}</ol>
</div></section>

<section class="band cream" id="faq"><div class="wrap faq-layout">
  <div data-rv><div class="kicker">{T["qk"]}</div><h2>{T["qh"]}</h2><p class="lead">{T["ql"]}</p></div>
  <div class="faq rv-auto">{faq_html(T["faq"])}</div>
</div></section>
'''
    out += visit_form(lang)
    out += footer(lang)
    return out


def page_hero(crumb, h1, p, photo):
    return f'''<section class="page-hero">{img(photo, "", lazy=False, eager_hi=True)}<div class="wrap">
  <div class="crumbs fade-up"><a href="index.html">Home</a> / {crumb}</div>
  <h1 class="split-words">{h1}</h1><p class="fade-up" style="--d:.6s">{p}</p></div></section>
'''


def about():
    out = head('en', 'About OM Enterprises | Since 2013, Dahisar (E), Mumbai', 'Founded in 2013 by Laxman A. Gharat, OM Enterprises restores, waterproofs and paints housing societies and commercial buildings across Mumbai and Gujarat.', 'about.html')
    out += header('en', 'about.html')
    out += page_hero('About', 'Our journey &amp; leadership.', 'Committed to quality construction and civil solutions since 2013.', 'IMG 12.jpeg')
    tl = [('2013', 'Founding of OM Enterprises', 'The firm is started by Laxman A. Gharat.'),
          ('Since 2013', 'Building expertise', 'Focus on restoration of R.C.C. structures, waterproofing, plumbing, painting and construction activities.'),
          ('11+ years', 'Team longevity', 'Many talented and enthusiastic employees have been with OM Enterprises for over 11 years.'),
          ('Ongoing', 'Key partners', 'Working with major brands like Asian Paints, Birla Opus, Dulux, Kansai Nerolac and Dr. Fixit.')]
    tlh = ''.join(f'<div><b>{a}</b><div><h3>{b}</h3><p class="lead" style="margin:0">{c}</p></div></div>' for a, b, c in tl)
    brands = ''.join(f'<span>{b}</span>' for b in BRANDS)
    out += f'''
<section class="band"><div class="wrap founder">
  <div class="founder-photo" data-rv="img">{img("laxman-gharat-founder.jpg", "Laxman A. Gharat, Founder")}</div>
  <div data-rv><div class="kicker">Founder</div><h2>Laxman A. Gharat</h2>
    <p class="lead">Laxman A. Gharat is the young and self-motivated founder of OM Enterprises, which he established in 2013. He is the key person and current manager of the firm.</p>
    <p class="lead">The firm has established relationships with major paint companies, including Asian Paints, Birla Opus, Dulux and Kansai Nerolac.</p>
    <div class="brands">{brands}</div></div>
</div></section>

<section class="stats" style="margin:0 0 20px"><div class="wrap"><ul data-rv>
  <li><b><span data-count="12">12</span><sup>+</sup></b><span>years in business</span></li><li><b><span data-count="15">15</span></b><span>years of the founder's experience</span></li>
  <li><b><span data-count="7">7</span></b><span>project managers &amp; civil engineers</span></li><li><b><span data-count="100">100</span><sup>+</sup></b><span>skilled painters</span></li></ul></div></section>

<section class="band cream"><div class="wrap">
  <div class="head"><div data-rv><div class="kicker">Our journey</div><h2>Started in 2013, built on trust.</h2><p class="lead">We started in 2013 and have grown steadily, building a reputation for excellence and structural expertise.</p></div></div>
  <div class="timeline rv-auto">{tlh}</div>
</div></section>

<section class="band"><div class="wrap">
  <div class="head"><div data-rv><div class="kicker">What drives us</div><h2>Mission, vision and values.</h2></div></div>
  <div class="mvv rv-auto">
    <div><h3><i>🎯</i>Mission</h3><p>We provide superior products and services that satisfy customer needs, with a high level of ethics, teamwork and professionalism, and a caring attitude towards employees and customers.</p></div>
    <div><h3><i>👁️</i>Vision</h3><p>We manage by our business values to provide a safe, productive, fulfilling work environment for employees, legendary service for customers and enhanced value for all stakeholders, with stable and strategic growth.</p></div>
    <div><h3><i>⭐</i>Core values</h3><ul><li><b>Ethical:</b> doing the right thing, honesty, integrity and fair work.</li><li><b>Success:</b> achieving targeted goals and recognising everyone's achievements.</li><li><b>Commitment:</b> a caring attitude, loyalty and a shared desire to succeed.</li></ul></div>
  </div>
</div></section>
'''
    out += visit_form('en') + footer('en')
    return out


ROOM_ICONS = {
    'colour-studio.html#living': ('Living room', '<path d="M3 11V8a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v3M2 11h20v6H2zM5 17v2M19 17v2"/>'),
    'colour-studio.html#dining': ('Dining room', '<path d="M3 10h18M5 10v9M19 10v9M8 6h8M12 6V3"/>'),
    'colour-studio.html#kitchen': ('Kitchen', '<path d="M4 3h16v18H4zM4 10h16M9 6h2M9 14v3"/>'),
    'colour-studio.html#bedroom': ('Master bedroom', '<path d="M3 18V7M3 13h18v5M21 18v-5a3 3 0 0 0-3-3H10v3M6 11h2"/>'),
    'colour-studio.html#kids': ('Kids bedroom', '<path d="M12 3l2.5 5 5.5.8-4 3.9.9 5.5L12 15.6 7.1 18.2 8 12.7 4 8.8l5.5-.8z"/>'),
    'colour-studio.html#guest': ('Guest bedroom', '<path d="M4 21V5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v16M9 21v-6h6v6M9 8h.01M15 8h.01"/>'),
}


def services():
    out = head('en', 'Services | Structural Repair, Waterproofing &amp; Painting | OM Enterprises', 'Civil repairs and structural strengthening, terrace and exterior waterproofing, painting and texture coatings, industrial and epoxy coatings, flooring and plumbing for housing societies and commercial buildings in Mumbai.', 'services.html')
    out += header('en', 'services.html')
    out += page_hero('Services', 'Painting, plumbing &amp; civil solutions.', 'End-to-end work for every structure: housing societies, towers, commercial complexes, hospitals, schools and theatres.', 'IMG 4.jpg')
    res = [('Structural repair', 'Polymer treatments, structural repairing, jacketing and steel reinforcement.'),
           ('Civil repairs', 'Plastering, coping, China chip fixing, brick work, separation joint filling and injection grouting.'),
           ('Waterproofing', 'Terrace waterproofing, exterior waterproofing (without breaking) and membrane application.'),
           ('Painting &amp; coatings', 'Interior and exterior painting, decorative paint and texture coatings, with trusted brands like Asian Paints, Dulux, Birla Opus and Kansai Nerolac.'),
           ('Flooring', 'Interlocking and paver blocks, chequered tiles, Kota, granite, marble, tiles and concreting.'),
           ('Plumbing', 'Complete plumbing solutions, including repair and replacement of A.C. and G.I. pipes.')]
    com = [('Restoration &amp; repair', 'Full commercial complex repairing and restoration of R.C.C. structures.'),
           ('Industrial coatings', 'Specialised industrial coating and epoxy coating for durable, high-performance surfaces.'),
           ('Waterproofing', 'Waterproofing for large industrial and commercial rooftops and structures.'),
           ('Flooring', 'Specialised concreting and industrial flooring.'),
           ('Finishing work', 'Finishing work within budget while safeguarding the building structure.'),
           ('Structural integrity', 'Polymers, rust removal and rust passivation with brands like Sunanda, BASF and Dr. Fixit.')]
    dl = lambda L: ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in L)
    rooms = ''.join(f'<a href="{h}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>{n}</a>' for h, (n, p) in ROOM_ICONS.items())
    out += f'''
<section class="band" style="padding-bottom:0"><div class="wrap">
  <div class="svc"><div class="svc-photo" data-rv="img">{img("zen-gardens-kandivali.jpg", "Zen Gardens, Kandivali")}</div>
    <div data-rv><div class="kicker">Residential projects</div><h2>For co-operative housing societies.</h2><p class="lead">Quality restoration and repair for long-term structural strength and a building that looks new again.</p><dl>{dl(res)}</dl></div></div>
  <div class="svc flip"><div class="svc-photo" data-rv="img">{img("Shiv Solitaire Garments Hub.jpg", "Shiv Solitaire Garments Hub")}</div>
    <div data-rv><div class="kicker">Commercial projects</div><h2>For complexes, hospitals, schools and theatres.</h2><p class="lead">High standards for structural work and specialised industrial finishes.</p><dl>{dl(com)}</dl></div></div>
</div></section>

<section class="band cream" id="colour"><div class="wrap">
  <div class="head"><div data-rv><div class="kicker">Colour studio</div><h2>Try colours on a room before we paint.</h2><p class="lead">Pick a room, tap a wall or a piece of furniture, and try shades.</p></div><a class="btn btn-primary" href="colour-studio.html" data-rv>Open the Colour Studio {ARROW}</a></div>
  <div class="rooms rv-auto">{rooms}</div>
</div></section>

<section class="band"><div class="wrap">
  <div class="head"><div data-rv><div class="kicker">How we work</div><h2>One clear process, from the first visit to handover.</h2></div></div>
  <ol class="process rv-auto"><li><h4>Free inspection</h4><p>Our engineer checks cracks, leaks and the terrace.</p></li><li><h4>Written quote</h4><p>Scope, materials and timeline in writing.</p></li><li><h4>Repair</h4><p>Structure and plaster fixed first.</p></li><li><h4>Waterproofing</h4><p>Terrace and outer walls sealed.</p></li><li><h4>Painting</h4><p>Primer, then the final coats.</p></li><li><h4>Handover</h4><p>Walkthrough with the committee.</p></li></ol>
</div></section>
'''
    out += visit_form('en') + footer('en')
    return out


def projects():
    out = head('en', 'Projects | OM Enterprises, Mumbai &amp; Gujarat', 'Completed and ongoing OM Enterprises projects: housing societies, towers and commercial buildings across Dahisar, Borivali, Kandivali, Malad and Gujarat.', 'projects.html')
    out += header('en', 'projects.html')
    out += page_hero('Projects', 'Our completed &amp; ongoing projects.', 'Building restoration, structural repair and finishing across Mumbai and Gujarat.', 'IMG 14.jpeg')
    figs = ''.join(f'<figure data-cat="{c}">{img(f, n + ", " + pl)}<figcaption>{n}<span>{pl}</span></figcaption></figure>' for f, n, pl, c in PROJECTS)
    figs += ''.join(f'<figure data-cat="site">{img(f, "OM Enterprises site photo")}<figcaption>From our sites<span>Mumbai</span></figcaption></figure>' for f in MORE)
    out += f'''
<section class="band"><div class="wrap">
  <div class="head"><div data-rv><div class="kicker">Portfolio</div><h2>{len(PROJECTS) + len(MORE)} photographs from our work.</h2><p class="lead">Co-op housing societies and new residential towers, larger complexes and specialised structures. Tap a photo to see it larger.</p></div></div>
  <div class="filters" role="group" aria-label="Filter projects"><button type="button" data-f="all" aria-pressed="true">All</button><button type="button" data-f="res" aria-pressed="false">Residential</button><button type="button" data-f="com" aria-pressed="false">Commercial</button><button type="button" data-f="guj" aria-pressed="false">Gujarat</button><button type="button" data-f="site" aria-pressed="false">From our sites</button></div>
  <div class="gallery">{figs}</div>
</div></section>
<div class="lightbox" hidden role="dialog" aria-modal="true" aria-label="Photo"><div><img src="" alt=""><p></p></div><button type="button" class="lb-x" aria-label="Close">×</button><button type="button" class="lb-p" aria-label="Previous">←</button><button type="button" class="lb-n" aria-label="Next">→</button></div>
'''
    out += visit_form('en') + footer('en')
    return out


def contact():
    out = head('en', 'Contact | OM Enterprises, Dahisar (E), Mumbai', f'Contact OM Enterprises, Dahisar (E), Mumbai: +91 {PHONE1}. Book a free site inspection for painting, waterproofing or structural repair.', 'contact.html')
    out += header('en', 'contact.html')
    out += page_hero('Contact', 'Let’s start a conversation.', 'Ready to discuss your structural repair, waterproofing or painting needs.', 'IMG 3.jpg')
    out += f'''
<section class="band"><div class="wrap contact-grid">
  <div data-rv>
    <div class="kicker">Head office</div><h2>Talk to us.</h2>
    <p class="lead">Reach us during working hours or send an email anytime. We reply promptly and clearly.</p>
    <div class="ccards">
      <div class="ccard"><i>📞</i><div><b>Phone</b><a href="tel:+91{PHONE1}">+91 {PHONE1}</a> (primary)<br><a href="tel:+91{PHONE2}">+91 {PHONE2}</a></div></div>
      <div class="ccard"><i>💬</i><div><b>WhatsApp</b><a href="https://wa.me/91{PHONE1}" target="_blank" rel="noopener">+91 {PHONE1}</a></div></div>
      <div class="ccard"><i>✉️</i><div><b>Email</b><a href="mailto:{EMAIL1}">{EMAIL1}</a><br><a href="mailto:{EMAIL2}">{EMAIL2}</a></div></div>
      <div class="ccard"><i>📍</i><div><b>Address</b>{ADDRESS}</div></div>
      <div class="ccard"><i>🕘</i><div><b>Working hours</b>Monday – Saturday, 9:00 AM to 6:00 PM</div></div>
    </div>
  </div>
  <div data-rv>
    <form class="form" action="https://formsubmit.co/{EMAIL1}" method="POST">
      <h3 class="full" style="margin:0">Send us a message</h3>
      <label>Your name<input name="name" autocomplete="name" required></label>
      <label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
      <label class="full">Email<input name="email" type="email" autocomplete="email" required></label>
      <label class="full">Service<select name="service"><option>Painting</option><option>Waterproofing</option><option>Structural / civil repair</option><option>Flooring or plumbing</option><option>Commercial project</option><option>Other</option></select></label>
      <label class="full">Message<textarea name="message" rows="4" required></textarea></label>
      <input type="hidden" name="_captcha" value="false"><input type="hidden" name="_template" value="table"><input type="hidden" name="_subject" value="New enquiry from the OM Enterprises website">
      <button class="btn btn-primary full" type="submit">Send message {ARROW}</button>
      <small class="full">Goes to {EMAIL1}. For a faster reply, WhatsApp us.</small>
    </form>
    <div class="map"><iframe src="{MAP}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="OM Enterprises on Google Maps" allowfullscreen></iframe></div>
  </div>
</div></section>
'''
    out += footer('en')
    return out


SHADES = [
    ('Warm', 'उबदार', [('Ivory Cream', '#F5EBDD'), ('Sandstone', '#E8D3B5'), ('Peach Blush', '#F2C4B0'), ('Apricot Glow', '#F4C095'), ('Saffron', '#E9A23B'), ('Mustard', '#D4A537'), ('Terracotta', '#C8643B'), ('Burnt Orange', '#B9531F')]),
    ('Cool', 'थंड', [('Mist Blue', '#CFE0E8'), ('Sea Breeze', '#8FB8C9'), ('Mint', '#CDE6D3'), ('Sage', '#A8B89A'), ('Lavender', '#C9C2DE'), ('Teal', '#2F7F86'), ('Slate Blue', '#5B708A'), ('Navy', '#24364F')]),
    ('Neutral', 'न्यूट्रल', [('Pure White', '#FAFAF7'), ('Linen', '#EFE9E0'), ('Pebble Grey', '#CFCAC2'), ('Mushroom', '#BDB0A2'), ('Warm Grey', '#A79F95'), ('Taupe', '#8C7B6B'), ('Charcoal', '#3D3B39'), ('Off Black', '#222222')]),
    ('Wood &amp; accents', 'लाकूड आणि ॲक्सेंट', [('Oak', '#C49A6C'), ('Teak', '#8A5A3B'), ('Walnut', '#5C3D2E'), ('Rose', '#D98A8F'), ('Plum', '#6E3B5C'), ('Emerald', '#2E7D5B'), ('Royal Blue', '#2F4FA0'), ('Antique Gold', '#C9A24D')]),
]
PRESETS = {
    'warm': dict(n='Warm Mumbai', mr='उबदार मुंबई', back='#F2C4B0', side='#F5EBDD', ceiling='#FAFAF7', floor='#C49A6C', accents=['#C8643B', '#E9A23B', '#8A5A3B', '#F5EBDD']),
    'coastal': dict(n='Coastal', mr='समुद्रकिनारा', back='#8FB8C9', side='#EFE9E0', ceiling='#FAFAF7', floor='#D6C7B4', accents=['#24364F', '#FAFAF7', '#2F7F86', '#CDE6D3']),
    'earthy': dict(n='Earthy', mr='मातीचे रंग', back='#A8B89A', side='#E8D3B5', ceiling='#F5EBDD', floor='#8A5A3B', accents=['#B9531F', '#5C3D2E', '#D4A537', '#EFE9E0']),
    'classic': dict(n='Classic white', mr='क्लासिक पांढरा', back='#FAFAF7', side='#EFE9E0', ceiling='#FFFFFF', floor='#BDB0A2', accents=['#3D3B39', '#CFCAC2', '#8C7B6B', '#FAFAF7']),
    'bold': dict(n='Bold feature wall', mr='ठळक फीचर वॉल', back='#24364F', side='#EFE9E0', ceiling='#FAFAF7', floor='#C49A6C', accents=['#C9A24D', '#FAFAF7', '#6E3B5C', '#E9A23B']),
}
ROOM_SVG_ICON = {
    'living': '<path d="M3 11V8a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v3M2 11h20v6H2zM5 17v2M19 17v2"/>',
    'dining': '<path d="M3 10h18M5 10v9M19 10v9M8 6h8M12 6V3"/>',
    'kitchen': '<path d="M4 3h16v18H4zM4 10h16M9 6h2M9 14v3"/>',
    'bedroom': '<path d="M3 18V7M3 13h18v5M21 18v-5a3 3 0 0 0-3-3H10v3M6 11h2"/>',
    'kids': '<path d="M12 3l2.5 5 5.5.8-4 3.9.9 5.5L12 15.6 7.1 18.2 8 12.7 4 8.8l5.5-.8z"/>',
    'guest': '<path d="M4 21V5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v16M9 21v-6h6v6M9 8h.01M15 8h.01"/>',
}


def colour_studio():
    out = head('en', 'Colour Studio | Try paint colours on a room | OM Enterprises', 'Try paint colours on six rooms before OM Enterprises paints your home: walls, ceiling, floor and furniture, with named shades and ready colour schemes. Send your choice on WhatsApp.', 'colour-studio.html')
    out += header('en', 'colour-studio.html', light=True)
    tabs = ''.join(f'<button type="button" role="tab" data-room="{rid}" aria-selected="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ROOM_SVG_ICON[rid]}</svg>{en}</button>' for rid, en, _, _ in ROOMS)
    tpls = ''.join(f'<template id="room-{rid}"><svg viewBox="{VB}" role="img" aria-label="{en} colour preview">{fn()}</svg></template>' for rid, en, _, fn in ROOMS)
    groups = ''.join('<div class="sw-group"><p>%s</p><div class="sw-row">%s</div></div>' % (g, ''.join(f'<button type="button" class="sw" data-c="{c}" data-name="{n}" style="background:{c}" title="{n}" aria-label="{n}" aria-pressed="false"></button>' for n, c in L)) for g, _, L in SHADES)
    presets = ''.join(f'<button type="button" data-preset="{k}"><span>{"".join(f"<i style=background:{c}></i>" for c in [v["back"], v["floor"]] + v["accents"][:2])}</span>{v["n"]}</button>' for k, v in PRESETS.items())
    out += f'''
<section class="band cream" style="padding-top:120px"><div class="wrap">
  <div class="head" style="margin-bottom:28px"><div data-rv><div class="kicker">Colour studio</div><h1 style="font-size:clamp(34px,5vw,60px);font-weight:700">Try colours on a room before we paint.</h1><p class="lead">Pick a room, tap a wall or a piece of furniture, then tap a shade. Like what you see? Send it to us on WhatsApp.</p></div></div>
  <div class="studio" id="studio">
    <div class="st-main">
      <div class="st-rooms" role="tablist" aria-label="Rooms">{tabs}</div>
      <div class="st-canvas" aria-live="polite"></div>
      <div class="st-hint"><span>Tip: tap any surface in the room to select it.</span><span>Undo: Ctrl + Z</span></div>
    </div>
    <div class="st-panel">
      <div><h3>1. Choose a surface</h3><div class="st-surfaces" role="group" aria-label="Surfaces"></div></div>
      <div class="st-now"><div><small style="color:var(--muted)">Painting now</small><br><b class="st-sel"></b></div><label>Any colour<input type="color" id="st-custom" value="#ffffff" aria-label="Pick any colour"></label></div>
      <div><h3>2. Tap a shade</h3>{groups}</div>
      <div><h3>Ready colour schemes</h3><div class="st-presets">{presets}</div></div>
      <div class="st-actions">
        <button type="button" class="btn btn-ghost" data-act="undo">↶ Undo</button>
        <button type="button" class="btn btn-ghost" data-act="reset">Reset room</button>
        <button type="button" class="btn btn-primary" data-act="png">Download image</button>
        <button type="button" class="btn btn-wa" data-act="wa">{WA_SVG}Send on WhatsApp</button>
      </div>
      <p class="st-note">Colours on screen are close to, but not the same as, real paint. We help you choose the final shade on site with brand shade cards.</p>
    </div>
  </div>
  {tpls}
  <script type="application/json" id="st-presets">{json.dumps(PRESETS)}</script>
</div></section>
'''
    out += visit_form('en') + footer('en').replace('<script src="assets/om.js" defer></script>', '<script src="assets/om.js" defer></script>\n<script src="assets/studio.js" defer></script>')
    return out


OLD_ROOMS = {'livingroom.html': 'living', 'dining-room.html': 'dining', 'kitchen.html': 'kitchen', 'bedroom.html': 'bedroom', 'kids-room.html': 'kids', 'guest-room.html': 'guest'}


def redirect(target):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Colour Studio | OM Enterprises</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{target}"><meta http-equiv="refresh" content="0; url={target}">
<script>location.replace("{target}")</script></head><body><p>Moved to the <a href="{target}">Colour Studio</a>.</p></body></html>
'''


if __name__ == '__main__':
    pages = {'index.html': home('en'), 'mr.html': home('mr'), 'about.html': about(), 'services.html': services(),
             'projects.html': projects(), 'contact.html': contact(), 'colour-studio.html': colour_studio()}
    pages.update({f: redirect('colour-studio.html#' + r) for f, r in OLD_ROOMS.items()})
    for name, html in pages.items():
        with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as fh:
            fh.write(html)
        print('wrote', name, len(html))
