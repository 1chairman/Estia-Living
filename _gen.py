# -*- coding: utf-8 -*-
# ΕΣΤΙΑ — bilingual generator (EL -> ρίζα , EN -> en/)
import os, sys, urllib.parse
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import _content   # content layer: keeps Διαχείριση edits across redesigns

# ============================================================ SVG ICONS
def svg(inner, sw="1.8", cls=""):
    c = (' class="' + cls + '"') if cls else ''
    return ('<svg' + c + ' viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="' + sw +
            '" stroke-linecap="round" stroke-linejoin="round">' + inner + '</svg>')

CHEV  = svg('<path d="M6 9l6 6l6 -6"/>', cls="nav-chev")
FB    = svg('<path d="M7 10v4h3v7h4v-7h3l1 -4h-4v-2a1 1 0 0 1 1 -1h3v-4h-3a5 5 0 0 0 -5 5v2h-3"/>')
LI    = svg('<path d="M4 4m0 2a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2z"/><path d="M8 11l0 5"/><path d="M8 8l0 .01"/><path d="M12 16l0 -5"/><path d="M16 16v-3a2 2 0 0 0 -4 0"/>')
BURG  = svg('<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>')
PHOTO = svg('<path d="M15 8h.01"/><path d="M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12z"/><path d="M3 16l5 -5c.928 -.893 2.072 -.893 3 0l5 5"/><path d="M14 14l1 -1c.928 -.893 2.072 -.893 3 0l3 3"/>', sw="1.5")
CHK   = svg('<path d="M5 12l5 5l10 -10"/>')

IC_BILL   = svg('<path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16l-3 -2l-2 2l-2 -2l-2 2l-2 -2z"/><path d="M9 7h6"/><path d="M9 11h6"/><path d="M11 15h2"/>')
IC_CLEAN  = svg('<path d="M16 18a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2z"/><path d="M16 6a2 2 0 0 1 2 2a2 2 0 0 1 2 -2a2 2 0 0 1 -2 -2a2 2 0 0 1 -2 2z"/><path d="M9 18a6 6 0 0 1 6 -6a6 6 0 0 1 -6 -6a6 6 0 0 1 -6 6a6 6 0 0 1 6 6z"/>')
IC_SOFA   = svg('<path d="M5 11a2 2 0 0 1 2 2v2h10v-2a2 2 0 1 1 4 0v4a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-4a2 2 0 0 1 2 -2z"/><path d="M5 11v-5a3 3 0 0 1 3 -3h8a3 3 0 0 1 3 3v5"/><path d="M6 19v2"/><path d="M18 19v2"/>')
IC_STETH  = svg('<path d="M6 4h-1a1 1 0 0 0 -1 1v3.5a5.5 5.5 0 0 0 11 0v-3.5a1 1 0 0 0 -1 -1h-1"/><path d="M8 15a6 6 0 1 0 12 0v-3"/><path d="M20 10m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0"/>')
IC_WIFI   = svg('<path d="M12 18l.01 0"/><path d="M9.172 15.172a4 4 0 0 1 5.656 0"/><path d="M6.343 12.343a8 8 0 0 1 11.314 0"/><path d="M3.515 9.515c4.686 -4.687 12.284 -4.687 17 0"/>')
IC_SHIELD = svg('<path d="M12 3a12 12 0 0 0 8.5 3a12 12 0 0 1 -8.5 15a12 12 0 0 1 -8.5 -15a12 12 0 0 0 8.5 -3"/><path d="M9 12l2 2l4 -4"/>')
IC_GLOBE  = svg('<path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0"/><path d="M3.6 9h16.8"/><path d="M3.6 15h16.8"/><path d="M11.5 3a17 17 0 0 0 0 18"/><path d="M12.5 3a17 17 0 0 1 0 18"/>')
IC_DOC    = svg('<path d="M14 3v4a1 1 0 0 0 1 1h4"/><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2z"/>')
IC_KEY    = svg('<path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.936a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.936a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0z"/><path d="M15 9h.01"/>')
IC_HEART  = svg('<path d="M19.5 12.572l-7.5 7.428l-7.5 -7.428a5 5 0 1 1 7.5 -6.566a5 5 0 1 1 7.5 6.566"/>')
IC_USERS  = svg('<path d="M9 7m-4 0a4 4 0 1 0 8 0a4 4 0 1 0 -8 0"/><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/><path d="M21 21v-2a4 4 0 0 0 -3 -3.85"/>')
IC_ROCKET = svg('<path d="M4 13a8 8 0 0 1 7 7a6 6 0 0 0 3 -5a9 9 0 0 0 6 -8a3 3 0 0 0 -3 -3a9 9 0 0 0 -8 6a6 6 0 0 0 -5 3"/><path d="M7 14a6 6 0 0 0 -3 6a6 6 0 0 0 6 -3"/><path d="M15 9m-1 0a1 1 0 1 0 2 0a1 1 0 1 0 -2 0"/>')
IC_SEED   = svg('<path d="M12 10a6 6 0 0 0 -6 -6h-3v2a6 6 0 0 0 6 6h3"/><path d="M12 14a6 6 0 0 1 6 -6h3v1a6 6 0 0 1 -6 6h-3"/><path d="M12 20l0 -10"/>')
IC_MAIL   = svg('<path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10z"/><path d="M3 7l9 6l9 -6"/>')
IC_PHONE  = svg('<path d="M5 4h4l2 5l-2.5 1.5a11 11 0 0 0 5 5l1.5 -2.5l5 2v4a2 2 0 0 1 -2 2a16 16 0 0 1 -15 -15a2 2 0 0 1 2 -2"/>')
IC_PIN    = svg('<path d="M9 11a3 3 0 1 0 6 0a3 3 0 0 0 -6 0"/><path d="M17.657 16.657l-4.243 4.243a2 2 0 0 1 -2.827 0l-4.244 -4.243a8 8 0 1 1 11.314 0z"/>')

# ============================================================ HELPERS
def ph(label, sub="", cls=""):
    inner = PHOTO + '<span>' + label + '</span>'
    if sub:
        inner += '<small>' + sub + '</small>'
    return '<div class="img-ph ' + cls + '">' + inner + '</div>'

def imgtag(src, alt, lang, cls=""):
    p = '' if lang == 'el' else '../'
    return '<img class="ph-img ' + cls + '" src="' + p + urllib.parse.quote(src) + '" alt="' + alt + '" loading="lazy">'

def tick(text):
    return '<li>' + CHK + ' ' + text + '</li>'

def card(icon, title, body):
    return ('        <div class="card reveal"><div class="card-icon">' + icon + '</div><h3>' + title + '</h3><p>' + body + '</p></div>\n')

def mailto(role, lang):
    subj = urllib.parse.quote(('Αίτηση: ' if lang == 'el' else 'Application: ') + role)
    return 'mailto:estia.cohousing@gmail.com?subject=' + subj

# ============================================================ UI STRINGS
UI = {
 'el': {
  'brand': 'ΕΣΤΙΑ', 'brand_sub': 'ΖΟΥΜΕ ΜΑΖΙ',
  'home':'Αρχική','cohousing':'Συστέγαση','model':'Το μοντέλο μας',
  'technology':'Τεχνολογία','history':'Ιστορία του Cohousing','research':'Έρευνες & Τεκμηρίωση',
  'membership':'Γίνετε Μέλος','municipalities':'Για Δήμους','expats':'Για κατοίκους εξωτερικού',
  'about':'Ποιοι Είμαστε','aboutus':'Ποιοι Είμαστε','careers':'Καριέρα',
  'updates':'Ενημέρωση','news':'Νέα','blog':'Blog','contact':'Επικοινωνία',
  'menu':'Μενού',
  'f_tag':'Συνεργατική διαβίωση για ανθρώπους 60+ στην Αθήνα. Αυτονομία, κοινότητα και ποιότητα ζωής.',
  'f_explore':'Εξερεύνηση','f_company':'Η ΕΣΤΙΑ','f_contact':'Επικοινωνία',
  'f_form':'Φόρμα επικοινωνίας','f_bottom':'© 2026 ΕΣΤΙΑ · Αθήνα · Συνεργατική Διαβίωση 60+',
  'f_accessibility':'Προσβασιμότητα',
  'f_disclaimer':'Στην ΕΣΤΙΑ οι κοινότητες δεν αποτελούν μονάδες φροντίδας ή οίκο ευγηρίας, αλλά μια σύγχρονη πρόταση διαμονής και μια σύγχρονη μορφή συγκατοίκησης σε ένα όμορφο περιβάλλον.',
  'f_cookies':'Αυτός ο ιστότοπος δεν χρησιμοποιεί cookies.',
  'f_privacy':'Συλλέγουμε μόνο τα στοιχεία που συμπληρώνετε στη φόρμα επικοινωνίας και τα χρησιμοποιούμε αποκλειστικά για να επικοινωνήσουμε μαζί σας. Αν θέλετε να διαγράψουμε τα στοιχεία σας, στείλτε μας email στο estia.cohousing@gmail.com και θα το κάνουμε.',
 },
 'en': {
  'brand': 'ESTIA', 'brand_sub': 'LIVING TOGETHER',
  'home':'Home','cohousing':'Co-Housing','model':'Our Model',
  'technology':'Technology','history':'History of Cohousing','research':'Research & Evidence',
  'membership':'Membership','municipalities':'For Municipalities','expats':'For Expats/Retirees',
  'about':'About','aboutus':'About Us','careers':'Careers',
  'updates':'Updates','news':'News','blog':'Blog','contact':'Contact',
  'menu':'Menu',
  'f_tag':'Co-living for people 60+ in Athens. Autonomy, community and quality of life.',
  'f_explore':'Explore','f_company':'Company','f_contact':'Contact',
  'f_form':'Contact form','f_bottom':'© 2026 ESTIA · Athens · Senior Co-Living 60+',
  'f_accessibility':'Accessibility',
  'f_disclaimer':'ESTIA\'s communities are not elderly-care units or nursing homes, but a modern form of accommodation and co-living in a beautiful setting.',
  'f_cookies':'This website does not use cookies.',
  'f_privacy':'We collect only the details you submit through the contact form, and use them solely to get back to you. If you would like your details deleted, email us at estia.cohousing@gmail.com and we will do so.',
 },
}

# ============================================================ HEAD
def head(lang, p, title, desc):
    return ('<!DOCTYPE html>\n<html lang="' + lang + '">\n\n<head>\n'
    '  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
    '  <title>' + title + '</title>\n'
    '  <meta name="description" content="' + desc + '">\n'
    '  <link rel="icon" href="' + p + 'logo.svg" type="image/svg+xml">\n'
    '  <link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">\n'
    '  <link rel="stylesheet" href="' + p + 'styles.css?v=6">\n</head>\n\n<body>\n')

# ============================================================ NAV
def nav(lang, p, active, sub):
    U = UI[lang]
    def a(key, href, label):
        cls = "nav-link active" if active == key else "nav-link"
        return '<a href="' + href + '" class="' + cls + '">' + label + '</a>'
    def s(key, href, label):
        cls = "nav-sublink active" if sub == key else "nav-sublink"
        return '<a href="' + href + '" class="' + cls + '">' + label + '</a>'
    co_cls = "nav-link active" if active == "cohousing" else "nav-link"
    ab_cls = "nav-link active" if active == "about" else "nav-link"
    up_cls = "nav-link active" if active == "updates" else "nav-link"
    # language switch targets
    if lang == 'el':
        el_href, en_href = '#', 'en/' + CURRENT[0]
        el_a, en_a = 'active', ''
    else:
        el_href, en_href = '../' + CURRENT[0], '#'
        el_a, en_a = '', 'active'
    lang_switch = ('        <div class="lang-switch">\n'
        '          <a href="' + el_href + '" class="' + el_a + '" aria-label="Ελληνικά">ΕΛ</a>\n'
        '          <span>/</span>\n'
        '          <a href="' + en_href + '" class="' + en_a + '" aria-label="English">EN</a>\n'
        '        </div>\n')
    return (
    '  <header class="site-header">\n    <nav class="nav">\n'
    '      <a href="index.html" class="brand">\n'
    '        <img src="' + p + 'logo.svg" alt="' + U['brand'] + '">\n'
    '        <span class="brand-txt">' + U['brand'] + '<span>' + U['brand_sub'] + '</span></span>\n'
    '      </a>\n\n'
    '      <div class="nav-links" id="navLinks">\n'
    '        ' + a("home", "index.html", U['home']) + '\n'
    '        <div class="nav-dd">\n'
    '          <a href="cohousing.html" class="' + co_cls + '">' + U['cohousing'] + ' ' + CHEV + '</a>\n'
    '          <div class="nav-submenu">\n'
    '            ' + s("model", "cohousing.html", U['model']) + '\n'
    '            ' + s("technology", "technology.html", U['technology']) + '\n'
    '            ' + s("history", "history.html", U['history']) + '\n'
    '            ' + s("research", "research.html", U['research']) + '\n'
    '          </div>\n'
    '        </div>\n'
    '        ' + a("membership", "membership.html", U['membership']) + '\n'
    '        ' + a("municipalities", "municipalities.html", U['municipalities']) + '\n'
    '        ' + a("expats", "expats.html", U['expats']) + '\n'
    '        <div class="nav-dd">\n'
    '          <a href="about.html" class="' + ab_cls + '">' + U['about'] + ' ' + CHEV + '</a>\n'
    '          <div class="nav-submenu">\n'
    '            ' + s("aboutus", "about.html", U['aboutus']) + '\n'
    '            ' + s("careers", "careers.html", U['careers']) + '\n'
    '          </div>\n'
    '        </div>\n'
    '        <div class="nav-dd">\n'
    '          <a href="news.html" class="' + up_cls + '">' + U['updates'] + ' ' + CHEV + '</a>\n'
    '          <div class="nav-submenu">\n'
    '            ' + s("news", "news.html", U['news']) + '\n'
    '            ' + s("blog", "blog.html", U['blog']) + '\n'
    '          </div>\n'
    '        </div>\n'
    '        <a href="contact.html" class="nav-link nav-contact-m">' + U['contact'] + '</a>\n'
    '      </div>\n\n'
    '      <div class="nav-side">\n'
    '        <div class="socials">\n'
    '          <a href="https://www.facebook.com/profile.php?id=61590165540577" target="_blank" rel="noopener noreferrer" class="social fb" aria-label="Facebook">' + FB + '</a>\n'
    '          <a href="https://www.linkedin.com/company/estia-living-together" target="_blank" rel="noopener noreferrer" class="social li" aria-label="LinkedIn">' + LI + '</a>\n'
    '        </div>\n'
    + lang_switch +
    '        <span class="nav-divider"></span>\n'
    '        <a href="contact.html" class="btn btn-primary nav-cta" style="padding:0.62rem 1.3rem;">' + U['contact'] + '</a>\n'
    '        <button class="hamburger" id="hamburger" aria-label="' + U['menu'] + '" aria-expanded="false">' + BURG + '</button>\n'
    '      </div>\n'
    '    </nav>\n  </header>\n\n')

# ============================================================ FOOTER
def footer(lang, p):
    U = UI[lang]
    links = {
      'model':U['model'],'technology':U['technology'],'membership':U['membership'],
      'municipalities':U['municipalities'],'expats':U['expats'],'about':U['aboutus'],
      'careers':U['careers'],'news':U['news'],'blog':U['blog'],'research':U['research'],
    }
    return (
    '  <footer class="site-footer">\n    <div class="wrap">\n      <div class="footer-grid">\n'
    '        <div class="footer-brand">\n'
    '          <div class="brand" style="margin-bottom:0;">\n'
    '            <img src="' + p + 'logo.svg" alt="' + U['brand'] + '" style="height:34px;">\n'
    '            <span class="brand-txt">' + U['brand'] + '<span>' + U['brand_sub'] + '</span></span>\n'
    '          </div>\n'
    '          <p>' + U['f_tag'] + '</p>\n'
    '        </div>\n'
    '        <div class="footer-col">\n          <h4>' + U['f_explore'] + '</h4>\n'
    '          <a href="cohousing.html">' + links['model'] + '</a>\n'
    '          <a href="technology.html">' + links['technology'] + '</a>\n'
    '          <a href="membership.html">' + links['membership'] + '</a>\n'
    '          <a href="municipalities.html">' + links['municipalities'] + '</a>\n'
    '          <a href="expats.html">' + links['expats'] + '</a>\n'
    '        </div>\n'
    '        <div class="footer-col">\n          <h4>' + U['f_company'] + '</h4>\n'
    '          <a href="about.html">' + links['about'] + '</a>\n'
    '          <a href="careers.html">' + links['careers'] + '</a>\n'
    '          <a href="news.html">' + links['news'] + '</a>\n'
    '          <a href="blog.html">' + links['blog'] + '</a>\n'
    '          <a href="research.html">' + links['research'] + '</a>\n'
    '        </div>\n'
    '        <div class="footer-col">\n          <h4>' + U['f_contact'] + '</h4>\n'
    '          <a href="mailto:estia.cohousing@gmail.com">estia.cohousing@gmail.com</a>\n'
    '          <a href="contact.html">' + U['f_form'] + '</a>\n'
    '          <div class="socials" style="margin-top:0.8rem;">\n'
    '            <a href="https://www.facebook.com/profile.php?id=61590165540577" target="_blank" rel="noopener noreferrer" class="social fb" aria-label="Facebook">' + FB + '</a>\n'
    '            <a href="https://www.linkedin.com/company/estia-living-together" target="_blank" rel="noopener noreferrer" class="social li" aria-label="LinkedIn">' + LI + '</a>\n'
    '          </div>\n'
    '        </div>\n'
    '      </div>\n'
    '      <div class="footer-legal">\n'
    '        <p>' + U['f_disclaimer'] + '</p>\n'
    '        <p>' + U['f_privacy'] + '</p>\n'
    '        <p>' + U['f_cookies'] + '</p>\n'
    '      </div>\n'
    '      <div class="footer-bottom">\n'
    '        <p>' + U['f_bottom'] + '</p>\n'
    '        <p><a href="accessibility.html">' + U['f_accessibility'] + '</a> · estia.live</p>\n'
    '      </div>\n    </div>\n  </footer>\n\n'
    '  <script src="' + p + 'script.js"></script>\n</body>\n\n</html>\n')

# ============================================================ SHARED BLOCKS
def hero(eyebrow, title_html, sub, ctas, vlabel, vsub="", vcls="", img=None, lang="el", img2=None, vlabel2=""):
    if img and img2:
        visual = ('<div class="hero-duo">' + imgtag(img, vlabel, lang, 'duo-back')
                  + imgtag(img2, vlabel2, lang, 'duo-front') + '</div>')
    else:
        visual = imgtag(img, vlabel, lang, vcls) if img else ph(vlabel, vsub, vcls)
    eyebrow_html = ('          <p class="eyebrow">' + eyebrow + '</p>\n') if eyebrow else ''
    return ('  <section class="hero">\n    <div class="wrap">\n      <div class="hero-grid">\n'
    '        <div class="reveal">\n'
    + eyebrow_html +
    '          <h1 class="hero-title">' + title_html + '</h1>\n'
    '          <p class="hero-sub">' + sub + '</p>\n'
    '          <div class="hero-cta">' + ctas + '</div>\n'
    '        </div>\n'
    '        <div class="hero-visual reveal">' + visual + '</div>\n'
    '      </div>\n    </div>\n  </section>\n\n')

QFORM = 'https://forms.gle/GFJV8KbCtgnrNN6z8'
def qbtn(lang):
    label = 'Συμπληρώστε το ερωτηματολόγιο' if lang == 'el' else 'Fill in our questionnaire'
    return '<a href="' + QFORM + '" class="btn btn-olive" target="_blank" rel="noopener">' + label + '</a>'

def cta_band(title, text, ctas, lang="el"):
    return ('  <section class="section cta-band">\n    <div class="wrap">\n'
    '      <h2 class="h-lg reveal">' + title + '</h2>\n'
    '      <p class="reveal">' + text + '</p>\n'
    '      <div class="hero-cta reveal">' + ctas + ' ' + qbtn(lang) + '</div>\n'
    '    </div>\n  </section>\n\n')

def sechead(eyebrow, h_html, lead="", center=False, size="h-lg", hclass=""):
    c = " center" if center else ""
    hc = (" " + hclass) if hclass else ""
    lead_html = ('<p class="lead" style="margin-top:1rem;">' + lead + '</p>') if lead else ""
    return ('      <div class="sec-head' + c + ' reveal"><p class="eyebrow">' + eyebrow +
            '</p><h2 class="' + size + hc + '">' + h_html + '</h2>' + lead_html + '</div>\n')

# ============================================================ PAGE BODIES
CURRENT = ['index.html']  # set per page so nav lang-switch points to the twin

def body_home(lang):
    EL = lang == 'el'
    if EL:
        H = hero('',
            'Μετά τα 60,<br><em>η ζωή ανθίζει.</em>',
            'Αυτόνομη συστέγαση για ανθρώπους άνω των 60 — ένας ιδιωτικός χώρος, μέσα σε μια μικρή, δεμένη κοινότητα ανθρώπων που ταιριάζουν μεταξύ τους.',
            '<a href="membership.html" class="btn btn-primary">Γίνετε Μέλος</a> <a href="cohousing.html" class="btn btn-ghost">Γνωρίστε το μοντέλο</a> ' + qbtn(lang),
            'Το εξωτερικό του κτιρίου της ΕΣΤΙΑ', '', img='images/building-exterior.jpg', lang=lang,
            img2='images/common-building-1.jpg', vlabel2='Κοινόχρηστος χώρος υποδοχής')
        stats = [('8–12','Κάτοικοι ανά κοινότητα'),('40–60<span style="font-size:0.5em"> τ.μ.</span>','Συνολικός χώρος ανά άτομο'),
                 ('50+','Χρόνια cohousing διεθνώς'),('100%','All-inclusive μηνιαία συνδρομή')]
        mission_eye, mission_h = 'Η Αποστολή μας', 'Η μοναξιά δεν είναι <em>αναπόφευκτη.</em>'
        mission_p = ('<p>Η έλλειψη ποιοτικών σπιτιών σε ωραία τοποθεσία, η δύσκολη πρόσβαση σε υπηρεσίες υγείας και η μοναξιά της πόλης μάς έδωσαν το κίνητρο να δράσουμε.</p>'
                     '<p>Αποστολή μας είναι να μετατρέψουμε τις δεκαετίες μετά τα 60 στην πιο ποιοτική περίοδο της ζωής — με <strong>αυτονομία, ασφάλεια</strong> και χωρίς το άγχος της απομόνωσης.</p>')
        serv_eye, serv_h = 'Τι περιλαμβάνεται', 'Όλα όσα χρειάζεστε, <em>στον ίδιο χώρο.</em>'
        services = [
          (IC_BILL,'Κοινόχρηστα & Λογαριασμοί','Πλήρης κάλυψη ρεύματος, θέρμανσης, νερού και τηλεφωνίας. Καμία έκπληξη, καμία αγωνία.'),
          (IC_CLEAN,'Καθαριότητα','Επαγγελματικός καθαρισμός του διαμερίσματος κάθε εβδομάδα — το σπίτι πάντα φρέσκο.'),
          (IC_SOFA,'Κοινόχρηστοι Χώροι','Σαλόνι, βιβλιοθήκη, κήπος και χώρος για μπάρμπεκιου — εκεί όπου γεννιούνται οι φιλίες.'),
          (IC_STETH,'Οικογενειακός γιατρός, μία φορά τον μήνα','Προαιρετικά, συντονίζουμε την επίσκεψη ενός οικογενειακού γιατρού μία ημέρα κάθε μήνα. Όποιος θέλει εξετάζεται στον χώρο του, το ίδιο απόγευμα με τους υπόλοιπους — γλιτώνοντας χρόνο, μετακινήσεις και κόστος.'),
          (IC_WIFI,'Υψηλές Ταχύτητες Σύνδεσης','Οπτική ίνα σε όλους τους χώρους — για να μένετε κοντά σε όσους αγαπάτε.'),
          (IC_SHIELD,'Διαρκής Υποστήριξη Ασφάλειας','Συστήματα προστασίας και ασφάλειας προσαρμοσμένα στις προσωπικές ανάγκες — γιατί η ασφάλεια δεν διαπραγματεύεται.'),
        ]
        vis_eye, vis_h = 'Το Όραμά μας', 'Να μεγαλώνεις σημαίνει <em>να συνδέεσαι βαθύτερα.</em>'
        pillars = [('Σύνδεση','Σχεδιάζουμε χώρους όπου οι τυχαίες συναντήσεις γίνονται φιλίες, και οι φιλίες οικογένεια.'),
                   ('Αξιοπρέπεια','Κάθε κάτοικος είναι ανεξάρτητος, και ταυτόχρονα μέλος μιας δραστήριας κοινότητας. Παράλληλα απολαμβάνει το σπίτι, τη ζεστασιά και τη δροσιά που αξίζει σε κάποιον που έχει δουλέψει μια ζωή.'),
                   ('Κοινός σκοπός','Σε κάθε σπίτι συναντιώνται άνθρωποι που ταιριάζουν, με κοινά ενδιαφέροντα και ανάγκες. Αυτό είναι που κάνει μια κοινότητα να δουλεύει.')]
        cta = ('Θέλετε να μάθετε περισσότερα;','Αφήστε τα στοιχεία σας και θα επικοινωνήσουμε μαζί σας για να σας εξηγήσουμε αναλυτικά το μοντέλο, το κόστος και τις διαθέσιμες θέσεις.',
               '<a href="contact.html" class="btn btn-primary">Επικοινωνήστε μαζί μας</a> <a href="membership.html" class="btn btn-ghost">Δείτε πώς γίνεστε μέλος</a>')
        mvis = ('Κάτοικοι της ΕΣΤΙΑ στον κήπο της κοινότητας','')
        intro_eye = 'ΕΣΤΙΑ — Ζούμε Μαζί'
        intro_h = 'Ένας νέος τρόπος να ζείτε <em>μετά τα 60.</em>'
        intro_p = ('<p>Η ΕΣΤΙΑ είναι μια σύγχρονη μορφή διαμονής και συγκατοίκησης για ανθρώπους άνω των 60. Ο καθένας ζει στο δικό του, πλήρως ιδιωτικό διαμέρισμα· γύρω του, κοινόχρηστοι χώροι και μια μικρή κοινότητα ανθρώπων που επέλεξε να ζει δίπλα του.</p>'
                   '<p>Δεν είναι οίκος ευγηρίας ούτε μονάδα φροντίδας. Είναι ένα κανονικό σπίτι — με κοινή κουζίνα και τραπεζαρία, κήπο, χώρους για παρέα και δημιουργία — όπου η καθημερινότητα γίνεται πιο εύκολη και λιγότερο μοναχική. Οι υπηρεσίες, η συντήρηση και οι λογαριασμοί καλύπτονται με ένα ενιαίο μηνιαίο κόστος, ώστε να μένει χρόνος για αυτά που πραγματικά μετράνε.</p>'
                   '<p>Κάθε κοινότητα συντίθεται με προσοχή, ώστε να βρεθείτε ανάμεσα σε ανθρώπους με κοινά ενδιαφέροντα, ρυθμό και αξίες.</p>')
    else:
        H = hero('',
            'After 60,<br><em>life blossoms.</em>',
            'Independent co-living for people over 60 — your own private space, inside a small, close-knit community of people who truly fit together.',
            '<a href="membership.html" class="btn btn-primary">Become a Member</a> <a href="cohousing.html" class="btn btn-ghost">See the model</a> ' + qbtn(lang),
            'The exterior of the ESTIA building', '', img='images/building-exterior.jpg', lang=lang,
            img2='images/common-building-1.jpg', vlabel2='A welcoming shared space')
        stats = [('8–12','Residents per community'),('40–60<span style="font-size:0.5em"> m²</span>','Total space per person'),
                 ('50+','Years of cohousing worldwide'),('100%','All-inclusive monthly fee')]
        mission_eye, mission_h = 'Our Mission', 'Loneliness is not <em>inevitable.</em>'
        mission_p = ('<p>The shortage of quality homes in beautiful locations, the difficulty of accessing healthcare, and the loneliness of city life gave us the drive to act.</p>'
                     '<p>Our mission is to turn the decades after 60 into the most fulfilling period of life — with <strong>autonomy, safety</strong> and without the anxiety of isolation.</p>')
        serv_eye, serv_h = "What's included", 'Everything you need, <em>in one place.</em>'
        services = [
          (IC_BILL,'Utilities & Bills','Full coverage of electricity, heating, water and telephony. No surprises, no worries.'),
          (IC_CLEAN,'Cleaning','Professional cleaning of your apartment every week — a home that always feels fresh.'),
          (IC_SOFA,'Shared Spaces','Lounge, library, garden and a barbecue area — where friendships are born.'),
          (IC_STETH,'Family doctor, once a month','Optionally, we coordinate a visit from a family doctor one day each month. Anyone who wishes is seen in their own space, the same evening as the others — saving time, travel and cost.'),
          (IC_WIFI,'High-Speed Connectivity','Fibre throughout — so you stay close to the people you love.'),
          (IC_SHIELD,'Ongoing Safety Support','Protection and safety systems adapted to personal needs — because safety is non-negotiable.'),
        ]
        vis_eye, vis_h = 'Our Vision', 'Growing older means <em>connecting more deeply.</em>'
        pillars = [('Connection','We design spaces where chance encounters become friendships, and friendships become family.'),
                   ('Dignity','Every resident is independent and, at the same time, part of an active community — enjoying the home, the warmth and the comfort that someone who has worked a lifetime deserves.'),
                   ('Common purpose','In each home live people who suit one another, with shared interests and needs. That is what makes a community work.')]
        cta = ('Want to learn more?','Leave your details and we will get in touch to walk you through the model, the cost and the available places.',
               '<a href="contact.html" class="btn btn-primary">Get in touch</a> <a href="membership.html" class="btn btn-ghost">See how to join</a>')
        mvis = ('ESTIA residents in the community garden','')
        intro_eye = 'ESTIA — Living Together'
        intro_h = 'A new way to live <em>after 60.</em>'
        intro_p = ('<p>ESTIA is a modern form of accommodation and shared living for people over 60. Each person lives in their own, fully private apartment; around them are shared spaces and a small community of people who have chosen to live alongside them.</p>'
                   '<p>It is not a nursing home or a care unit. It is an ordinary home — with a shared kitchen and dining room, a garden, and spaces to gather and create — where daily life becomes easier and less lonely. Services, maintenance and bills are covered by a single monthly cost, so there is time left for what truly matters.</p>'
                   '<p>Each community is put together with care, so that you find yourself among people who share your interests, your pace and your values.</p>')

    stats_html = ""
    for num, lab in stats:
        stats_html += '        <div class="stat reveal"><div class="stat-num">' + num + '</div><div class="stat-label">' + lab + '</div></div>\n'
    serv_html = ""
    for ic, t, d in services:
        serv_html += card(ic, t, d)
    pil_html = ""
    for t, d in pillars:
        pil_html += '        <div class="pillar reveal"><h3>' + t + '</h3><p>' + d + '</p></div>\n'

    return (H +
     '  <section class="section tight cream">\n    <div class="wrap">\n      <div class="stats">\n' + stats_html + '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section warm">\n    <div class="wrap">\n'
     '      <div class="intro-split">\n'
     '        <div class="intro-head reveal"><p class="eyebrow">' + intro_eye + '</p><h2 class="h-lg">' + intro_h + '</h2></div>\n'
     '        <div class="prose intro-prose reveal">' + intro_p + '</div>\n'
     '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section">\n    <div class="wrap">\n      <div class="split">\n'
     '        <div class="split-text reveal">\n          <p class="eyebrow">' + mission_eye + '</p>\n'
     '          <h2 class="h-lg">' + mission_h + '</h2>\n'
     '          <div class="prose" style="margin-top:1.5rem;">' + mission_p + '</div>\n        </div>\n'
     '        <div class="split-visual reveal">' + imgtag('images/community-life.jpg', mvis[0], lang) + '</div>\n'
     '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section warm">\n    <div class="wrap">\n' + sechead(serv_eye, serv_h) +
     '      <div class="cards">\n' + serv_html + '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section">\n    <div class="wrap">\n' + sechead(vis_eye, vis_h, hclass="vis-head") +
     '      <div class="pillars">\n' + pil_html + '      </div>\n    </div>\n  </section>\n\n' +
     cta_band(*cta, lang))

def body_cohousing(lang):
    EL = lang == 'el'
    if EL:
        H = hero('Συστέγαση / Co-Housing','Το μοντέλο<br><em>μας.</em>',
            'Ένας ιδιωτικός χώρος, με όλη την άνεση και την ιδιωτικότητα του σπιτιού σας — και κοινόχρηστοι χώροι που δημιουργούν την ενεργή κοινότητα για να μοιράζεστε την ημέρα σας.',
            '<a href="membership.html" class="btn btn-primary">Γίνετε Μέλος</a> <a href="contact.html" class="btn btn-ghost">Ρωτήστε μας</a>',
            'Κοινόχρηστος χώρος της ΕΣΤΙΑ','', img='images/κοινόχρηστος χώρος 1.jpg', lang=lang)
        priv = ('Ο ιδιωτικός σας χώρος','Δικό σας σπίτι, <em>όχι δωμάτιο.</em>',
            '<p>Κάθε κάτοικος έχει <strong>21 τ.μ. αποκλειστικά δικά του</strong>: υπνοδωμάτιο με κρεβάτι, δικό του μπάνιο, γραφείο και ντουλάπες. Μοιράζεστε ένα άνετο σαλονάκι με καναπέ και κουζίνα με ακόμη ένα άτομο — κάποιον που ταιριάζει μαζί σας ή έναν δικό σας φίλο.</p>',
            [ '21 τ.μ. ιδιωτικός χώρος ανά άτομο','Δικό σας μπάνιο, γραφείο και ντουλάπες',
              'Κοινό σαλονάκι & κουζίνα με ένα ακόμη άτομο ή φίλο σας',
              '<span><strong>Για ζευγάρια</strong><br>27 τ.μ. με διπλό κρεβάτι — ολόκληρο το διαμέρισμα (~50 τ.μ.) δικό τους</span>'],
            'Ενδεικτική απεικόνιση','ιδιωτικό μπάνιο με προσβασιμότητα','images/μπάνιο 2.jpg','')
        shared = ('Κοινόχρηστοι χώροι','Η καρδιά της <em>κοινότητας.</em>',
            '<p>Στον κάτω όροφο βρίσκεται η καρδιά του σπιτιού: χώροι για να συναντιέστε, να χαλαρώνετε και να περνάτε όμορφα, όποτε το θελήσετε.</p>',
            ['Σαλόνι & βιβλιοθήκη','Εξωτερικός χώρος για μπάρμπεκιου & μαζώξεις','Κήπος','Ιδιωτικός χώρος στάθμευσης','Αίθουσα άθλησης / εκγύμνασης'],
            'Ενδεικτική απεικόνιση','κοινόχρηστο σαλόνι / κήπος','images/κοινόχρηστος δωματίων 3.jpg')
        gal_eye, gal_h = 'Απεικονίσεις χώρων', 'Έτσι τους <em>οραματιζόμαστε.</em>'
        gal_lead = 'Οι παρακάτω εικόνες είναι ενδεικτικές απεικονίσεις των χώρων που σχεδιάζουμε — για να πάρετε μια ιδέα. Με τον καιρό θα προσθέσουμε πραγματικές φωτογραφίες.'
        gal_lbl = 'Render'
        cta = ('Σας ενδιαφέρει μια θέση;','Μάθετε πώς γίνεστε μέλος της κοινότητας — από την πρώτη γνωριμία μέχρι τη μετακόμιση.',
               '<a href="membership.html" class="btn btn-primary">Δείτε πώς γίνεστε μέλος</a> <a href="history.html" class="btn btn-ghost">Ιστορία του Cohousing</a>')
    else:
        H = hero('Co-Housing','Our<br><em>model.</em>',
            'Your own private space, with all the comfort and privacy of a home — and, right beside it, a warm community and shared areas to share your day.',
            '<a href="membership.html" class="btn btn-primary">Become a Member</a> <a href="contact.html" class="btn btn-ghost">Ask us</a>',
            'ESTIA shared space','', img='images/κοινόχρηστος χώρος 1.jpg', lang=lang)
        priv = ('Your private space','A home of your own, <em>not a room.</em>',
            '<p>Each resident has <strong>21 m² entirely their own</strong>: a bedroom, their own bathroom, a study and wardrobes. You share a comfortable lounge with a sofa and a kitchen with one other person — someone who fits with you, or a friend of yours.</p>',
            [ '21 m² of private space per person','Your own bathroom, study and wardrobes',
              'A shared lounge & kitchen with one other person or a friend',
              '<span><strong>For couples</strong><br>27 m² with a double bed — the whole apartment (~50 m²) is theirs</span>'],
            'Indicative render','private accessible bathroom','images/μπάνιο 2.jpg','')
        shared = ('Shared spaces','The heart of the <em>community.</em>',
            '<p>Downstairs is the heart of the home: spaces to meet, relax and enjoy yourself, whenever you feel like it.</p>',
            ['Lounge & library','Outdoor area for barbecues & gatherings','Garden','Private parking','Gym / exercise room'],
            'Indicative render','shared lounge / garden','images/κοινόχρηστος δωματίων 3.jpg')
        gal_eye, gal_h = 'Renders of the spaces', 'This is how we <em>envision them.</em>'
        gal_lead = 'The images below are indicative renders of the spaces we are designing — to give you an idea. Over time we will add real photos.'
        gal_lbl = 'Render'
        cta = ('Interested in a place?','Find out how to join the community — from the first conversation to moving in.',
               '<a href="membership.html" class="btn btn-primary">See how to join</a> <a href="history.html" class="btn btn-ghost">History of Cohousing</a>')

    def block(data, warm=False, reverse=False):
        eye, h, prose, ticks, vl, vs, im = data[:7]
        imcls = data[7] if len(data) > 7 else "tall"
        ticks_html = "".join('            ' + tick(x) + '\n' for x in ticks)
        sec = 'section warm' if warm else 'section'
        rev = ' reverse' if reverse else ''
        return ('  <section class="' + sec + '">\n    <div class="wrap">\n      <div class="split' + rev + '">\n'
            '        <div class="split-text reveal">\n          <p class="eyebrow">' + eye + '</p>\n'
            '          <h2 class="h-lg">' + h + '</h2>\n'
            '          <div class="prose" style="margin-top:1.3rem;">' + prose + '</div>\n'
            '          <ul class="ticks">\n' + ticks_html + '          </ul>\n        </div>\n'
            '        <div class="split-visual reveal">' + (imgtag(im, vl, lang, imcls) if im else ph(vl, vs, "tall")) + '</div>\n'
            '      </div>\n    </div>\n  </section>\n\n')

    # Δύο ομάδες: τι βλέπετε μέσα στο διαμέρισμα, και τι έξω από αυτό.
    # Η τελευταία εικόνα κάθε ομάδας πιάνει όλο το πλάτος (βλ. .gallery στο CSS).
    GAL_IN = [
      ('images/υπνοδωμάτιο 1.jpg', 'Ιδιωτικό υπνοδωμάτιο', 'A private bedroom'),
      ('images/bedroom-1.jpg', 'Υπνοδωμάτιο με γραφείο και ντουλάπες', 'Bedroom with a study and wardrobes'),
      ('images/δωμάτιο 2.jpg', 'Υπνοδωμάτιο με έξοδο στον κήπο', 'Bedroom opening onto the garden'),
      ('images/μπάνιο 1.jpg', 'Ιδιωτικό μπάνιο με προσβασιμότητα', 'A private, accessible bathroom'),
      ('images/shared-suite-1.jpg', 'Κοινό σαλόνι και κουζίνα δύο σουιτών', 'Lounge and kitchen shared by two suites'),
      ('images/κοινόχρηστος δωματίων 2.jpg', 'Κοινόχρηστος χώρος διαμερίσματος', 'The apartment\u2019s shared living space'),
      ('images/κοινόχρηστος δωματίων 4.jpg', 'Κοινόχρηστος χώρος σε φωτεινή παλέτα', 'A shared space in a lighter palette'),
    ]
    GAL_OUT = [
      ('images/common-building-2.jpg', 'Σαλόνι υποδοχής του κτιρίου', 'The building\u2019s lounge'),
      ('images/κοινόχρηστος κτηρίου 3.jpg', 'Κοινόχρηστος χώρος του κτιρίου', 'A shared area of the building'),
      ('images/common-building-1.jpg', 'Κοινόχρηστο κτίριο', 'The common building'),
      ('images/garden-1.jpg', 'Ο κήπος', 'The garden'),
      ('images/garden-2.jpg', 'Κήπος με λεβάντα και νερό', 'Garden with lavender and water'),
      ('images/building-exterior.jpg', 'Το κτίριο απ\u2019 έξω', 'The building from outside'),
      ('images/building-exterior-2.jpg', 'Η όψη του κτιρίου από τον δρόμο', 'The building seen from the street'),
    ]
    gi_h1 = 'Μέσα στο διαμέρισμα' if EL else 'Inside the apartment'
    gi_h2 = 'Οι κοινόχρηστοι χώροι και ο περίγυρος' if EL else 'Shared spaces and surroundings'

    def gal_block(title, imgs):
        out = '      <h3 class="gal-head reveal">' + title + '</h3>\n      <div class="gallery">\n'
        for src, a_el, a_en in imgs:
            out += '        ' + imgtag(src, a_el if EL else a_en, lang) + '\n'
        return out + '      </div>\n'

    gallery = gal_block(gi_h1, GAL_IN) + gal_block(gi_h2, GAL_OUT)

    return (H + block(priv) + block(shared, warm=True, reverse=True) +
     '  <section class="section">\n    <div class="wrap">\n' + sechead(gal_eye, gal_h, gal_lead) + gallery +
     '    </div>\n  </section>\n\n' + cta_band(*cta, lang))

def body_technology(lang):
    EL = lang == 'el'
    if EL:
        H = hero('Συστέγαση / Co-Housing','Η τεχνολογία<br><em>πίσω από την κοινότητα.</em>',
            "Μια κοινότητα δουλεύει όταν οι άνθρωποι ταιριάζουν. Γι' αυτό στην ΕΣΤΙΑ η τεχνολογία δεν είναι αυτοσκοπός — είναι το εργαλείο που φέρνει τους σωστούς ανθρώπους κοντά.",
            '<a href="contact.html" class="btn btn-primary">Επικοινωνία</a> <a href="cohousing.html" class="btn btn-ghost">Το μοντέλο μας</a>',
            'Κοινόχρηστος χώρος','το εργαστήρι','', 'images/textile-atelier.jpg', lang)
        eye, h = 'Τι χρησιμοποιούμε', 'Πέντε πυλώνες <em>τεχνολογίας.</em>'
        items = [
         ('Έξυπνο Σπίτι','Αυτοματισμοί φωτισμού, θέρμανσης και ασφάλειας που κάνουν την καθημερινότητα απλή, άνετη και ασφαλή.'),
         ('Βιωσιμότητα','Ενεργειακή αναβάθμιση, ηλιακή ενέργεια και αντλίες θερμότητας — χαμηλότερο κόστος και μικρότερο αποτύπωμα.'),
         ('Αντιστοίχιση με την Κοινότητα','Ειδικό λογισμικό (υπό ανάπτυξη) που σας προτείνει και σας εντάσσει στην κοινότητα που σας ταιριάζει, με βάση τα ενδιαφέροντα, τις αξίες και το υπόβαθρό σας — η καρδιά του μοντέλου μας.'),
         ('Αναφορά & Ενημέρωση','Πλατφόρμα κεντρικής ενημέρωσης και αναφοράς παραπόνων — που μπορεί να αξιοποιηθεί και από άλλους παρόχους, συνδρομητές και πολυκατοικίες.'),
         ('Αλγόριθμος Περιοχής','Επιλογή της καταλληλότερης περιοχής με βάση τις ανάγκες των ανθρώπων που έχουν εκδηλώσει ενδιαφέρον.'),
        ]
        note = '<p><strong>Σημείωση:</strong> μέρος του λογισμικού βρίσκεται ακόμη υπό ανάπτυξη και θα ανακοινωθεί σύντομα.</p>'
        cta = ('Θέλετε να μάθετε περισσότερα;','Επικοινωνήστε μαζί μας και θα σας εξηγήσουμε πώς η τεχνολογία κάνει τη διαφορά.',
               '<a href="contact.html" class="btn btn-primary">Επικοινωνία</a> <a href="cohousing.html" class="btn btn-ghost">Το μοντέλο μας</a>')
    else:
        H = hero('Co-Housing','The technology<br><em>behind the community.</em>',
            'A community works when the people fit together. That is why, at ESTIA, technology is never the goal in itself — it is the tool that brings the right people together.',
            '<a href="contact.html" class="btn btn-primary">Contact</a> <a href="cohousing.html" class="btn btn-ghost">Our model</a>',
            'Shared space','the atelier','', 'images/textile-atelier.jpg', lang)
        eye, h = 'What we use', 'Five pillars <em>of technology.</em>'
        items = [
         ('Smart Home','Lighting, heating and safety automation that makes everyday life simple, comfortable and secure.'),
         ('Sustainability','Energy upgrades, solar power and heat pumps — lower costs and a smaller footprint.'),
         ('Community Matching','Dedicated software (in development) that recommends and places you in the community that fits you best, based on your interests, values and background — the heart of our model.'),
         ('Reporting & Info','A central information and complaint-reporting platform — one that other providers, subscribers and apartment buildings could use too.'),
         ('Location Algorithm','Choosing the most suitable area based on the needs of the people who have expressed interest.'),
        ]
        note = '<p><strong>Note:</strong> part of the software is still in development and will be announced soon.</p>'
        cta = ('Want to know more?','Get in touch and we will explain how technology makes the difference.',
               '<a href="contact.html" class="btn btn-primary">Contact</a> <a href="cohousing.html" class="btn btn-ghost">Our model</a>')
    cards = "".join(card(CHK, t, d) for t, d in items)
    return (H + '  <section class="section warm">\n    <div class="wrap">\n' + sechead(eye, h) +
     '      <div class="cards">\n' + cards + '      </div>\n'
     '      <div class="callout reveal" style="margin-top:3rem;">' + note + '</div>\n'
     '    </div>\n  </section>\n\n' + cta_band(*cta, lang))

def body_membership(lang):
    EL = lang == 'el'
    if EL:
        H = hero('Συμμετοχή','Γίνετε <em>Μέλος.</em>',
            'Από την πρώτη γνωριμία μέχρι τη μετακόμιση — ένα όμορφο ταξίδι αλληλεπίδρασης.',
            '<a href="contact.html" class="btn btn-primary">Επικοινωνία</a> <a href="cohousing.html" class="btn btn-ghost">Γνωρίστε το μοντέλο</a>',
            'Φωτογραφία','στιγμή καλωσορίσματος', img='images/κοινόχρηστος κτηρίου 3.jpg', lang=lang)
        eye, h = 'Τα βήματα', 'Πώς γίνεστε <em>μέλος.</em>'
        steps = [
         ('Αρχική Επικοινωνία','Αφήνετε τα στοιχεία σας μέσω της φόρμας ή μας καλείτε στο τηλέφωνο.'),
         ('Ενημέρωση','Σας εξηγούμε το μοντέλο και ακούμε τις δικές σας ερωτήσεις.'),
         ('Γνωριμία από Κοντά','Γνωριζόμαστε καλύτερα — συζητάμε τα ενδιαφέροντα, τις ανάγκες και τον τρόπο ζωής που επιθυμείτε.'),
         ('Δημιουργία Κοινότητας','Δημιουργούμε τις κοινότητες σύμφωνα με τις επιθυμίες σας και τα κοινά ενδιαφέροντα.'),
         ('Διαδικασίες','Ολοκληρώνονται όλες οι απαραίτητες διαδικασίες.'),
         ('Μετακόμιση','Μετακομίζετε στο νέο σας σπίτι και γνωρίζετε την κοινότητά σας.'),
        ]
        prop = ('Αξιοποίηση Περιουσίας','Το παλιό σας σπίτι <em>δουλεύει για εσάς.</em>',
            '<p>Δεν χρειάζεται να πουλήσετε. Αν το επιθυμείτε, αναλαμβάνουμε την <strong>ανακαίνιση και την ενοικίαση</strong> του προηγούμενου σπιτιού σας, ώστε να σας αποφέρει ένα σημαντικό μηνιαίο εισόδημα.</p>',
            'Οι όροι της αξιοποίησης εξαρτώνται από πολλούς παράγοντες και διαμορφώνονται από κοινού, κατόπιν μελέτης και προσωπικής επικοινωνίας μαζί σας.',
            'Φωτογραφία','ανακαινισμένο διαμέρισμα')
        cta = ('Έτοιμοι να ξεκινήσετε;','Αφήστε τα στοιχεία σας και κάνουμε το πρώτο βήμα μαζί.',
               '<a href="contact.html" class="btn btn-primary">Επικοινωνία</a> <a href="cohousing.html" class="btn btn-ghost">Γνωρίστε το μοντέλο</a>')
    else:
        H = hero('Joining','Become<br><em>a Member.</em>',
            'From the first conversation to moving in — a simple, human journey, with no pressure.',
            '<a href="contact.html" class="btn btn-primary">Contact</a> <a href="cohousing.html" class="btn btn-ghost">See the model</a>',
            'Photo','a moment of welcome', img='images/κοινόχρηστος κτηρίου 3.jpg', lang=lang)
        eye, h = 'The steps', 'How you <em>become a member.</em>'
        steps = [
         ('Initial Contact','You leave your details through the form, or you call us on the phone.'),
         ('Information','We explain the model and listen to your own questions.'),
         ('Meeting in Person','We get to know each other better — your interests, your needs and the lifestyle you are looking for.'),
         ('Building the Community','We form the communities around your wishes and shared interests.'),
         ('The Formalities','All the necessary procedures are completed.'),
         ('Moving In','You move into your new home and get to know your community.'),
        ]
        prop = ('Making Your Property Work','Your old home <em>working for you.</em>',
            '<p>You do not need to sell. If you wish, we take on the <strong>renovation and the renting</strong> of your previous home, so that it earns you a meaningful monthly income.</p>',
            'The terms of this arrangement depend on a number of factors and are shaped together with you, after a study and a personal conversation.',
            'Photo','a renovated apartment')
        cta = ('Ready to begin?','Leave your details and we take the first step together.',
               '<a href="contact.html" class="btn btn-primary">Contact</a> <a href="cohousing.html" class="btn btn-ghost">See the model</a>')
    steps_html = ""
    for i, (t, d) in enumerate(steps, 1):
        steps_html += '        <div class="step reveal"><div class="step-num">' + str(i) + '</div><div><h3>' + t + '</h3><p>' + d + '</p></div></div>\n'
    pe, ph_h, pp, pc, pvl, pvs = prop
    return (H +
     '  <section class="section">\n    <div class="wrap">\n' + sechead(eye, h) +
     '      <div class="steps">\n' + steps_html + '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section warm">\n    <div class="wrap">\n      <div class="split">\n'
     '        <div class="split-text reveal">\n          <p class="eyebrow">' + pe + '</p>\n'
     '          <h2 class="h-lg">' + ph_h + '</h2>\n'
     '          <div class="prose" style="margin-top:1.3rem;">' + pp + '</div>\n'
     '          <div class="callout reveal"><p>' + pc + '</p></div>\n        </div>\n'
     '        <div class="split-visual reveal">' + imgtag('images/ανακαίνιση 1.jpg', pvs, lang) + '</div>\n'
     '      </div>\n    </div>\n  </section>\n\n' + cta_band(*cta, lang))

def body_municipalities(lang):
    EL = lang == 'el'
    if EL:
        H = hero('Για Δήμους','Μια λύση για τους<br><em>δημότες σας.</em>',
            'Ο Δήμος διαθέτει ένα ακίνητο για την ανάπτυξη μιας κοινότητας, ενώ εμείς αναλαμβάνουμε την ανακαίνιση και την κατάλληλη διαμόρφωσή του, παρέχοντας στον δήμο συγκεκριμένες θέσεις για δημότες του.',
            '<a href="contact.html" class="btn btn-primary">Επικοινωνήστε μαζί μας</a>',
            'Το κτίριο της κοινότητας','δημοτικό κτίριο','tall','images/κτίριο εξωτερικό 1.jpg',lang)
        split = ('Η συνεργασία','Μια συμφωνία <em>που ωφελεί όλους.</em>',
            '<p>Πολλοί δήμοι διαθέτουν ακίνητα που παραμένουν αναξιοποίητα, ενώ αρκετοί ηλικιωμένοι συμπολίτες μας αντιμετωπίζουν δυσκολίες στην εξεύρεση προσιτής στέγασης ή και μένουν σε ακίνητα με κακές συνθήκες. Μετατρέπουμε αυτή την πρόκληση σε μια ευκαιρία κοινωνικής προσφοράς, αξιοποιώντας δημοτικά ακίνητα για τη δημιουργία σύγχρονων, αξιοπρεπών και φιλόξενων χώρων κατοίκησης, με ουσιαστικό όφελος τόσο για τους δημότες όσο και για την τοπική κοινωνία.</p>',
            ['Ο δήμος διαθέτει το ακίνητο — χωρίς κεφαλαιακή δαπάνη.','Εμείς αναλαμβάνουμε την ανακαίνιση και τη λειτουργία.',
             'Ο δήμος διατηρεί δικαίωμα προτεραιότητας στη διάθεση θέσεων κατοίκησης προς τους δημότες του.','Το κτίριο αναβαθμίζεται και αξιοποιείται ξανά.'],
            'Απεικόνιση','κοινόχρηστος χώρος')
        beye, bh = 'Οφέλη για τον δήμο', 'Κοινωνικό όφελος, <em>μηδενικό κόστος.</em>'
        benefits = [('Κατοικία για δημότες','Θέσεις για τους δημότες μεγαλύτερης ηλικίας που ενδιαφέρονται για μια ενεργή και αυτόνομη καθημερινότητα.'),
                    ('Αξιοποίηση ακινήτου','Ένα ανενεργό κτίριο μεταμορφώνεται σε ζωντανή κοινότητα.'),
                    ('Κοινωνικό αποτύπωμα','Μια πρωτοβουλία που απαντά στις προκλήσεις της δημογραφικής γήρανσης και τοποθετεί στο επίκεντρο τον άνθρωπο και την κοινωνική αλληλεγγύη.')]
        cta = ('Είστε δήμος και ενδιαφέρεστε;','Επικοινωνήστε μαζί μας και θα σας παρουσιάσουμε αναλυτικά την πρόταση συνεργασίας.',
               '<a href="contact.html" class="btn btn-primary">Επικοινωνία</a>')
    else:
        H = hero('For Municipalities','A solution for your<br><em>residents.</em>',
            'The municipality provides a building for a new community, while we take on its renovation and fit-out, giving the municipality dedicated places for its own residents.',
            '<a href="contact.html" class="btn btn-primary">Get in touch</a>',
            'The community building','municipal building','tall','images/κτίριο εξωτερικό 1.jpg',lang)
        split = ('The partnership','An agreement <em>that benefits everyone.</em>',
            '<p>Many municipalities own buildings that sit unused, while many older residents struggle to find affordable housing or live in poor conditions. We turn that challenge into an opportunity for social good — using municipal buildings to create modern, dignified and welcoming places to live, with real benefit for residents and the wider community alike.</p>',
            ['The municipality provides the building — with no capital outlay.','We take on the renovation and the operation.',
             'The municipality retains a right of priority in allocating housing places to its own residents.','The building is upgraded and put back to use.'],
            'Illustration','a shared space')
        beye, bh = 'Benefits for the municipality', 'Social benefit, <em>at zero cost.</em>'
        benefits = [('Housing for residents','Places for older residents looking for an active, independent everyday life.'),
                    ('Property put to use','A dormant building is transformed into a living community.'),
                    ('Social footprint','An initiative that answers the challenges of demographic ageing, putting people and social solidarity at its heart.')]
        cta = ('Are you a municipality and interested?','Get in touch and we will present the partnership proposal in full.',
               '<a href="contact.html" class="btn btn-primary">Contact</a>')
    se, sh, sp, sticks, svl, svs = split
    ticks_html = "".join('            ' + tick(x) + '\n' for x in sticks)
    bcards = "".join(card(CHK, t, d) for t, d in benefits)
    return (H +
     '  <section class="section">\n    <div class="wrap">\n      <div class="split">\n'
     '        <div class="split-text reveal">\n          <p class="eyebrow">' + se + '</p>\n'
     '          <h2 class="h-lg">' + sh + '</h2>\n'
     '          <div class="prose" style="margin-top:1.3rem;">' + sp + '</div>\n'
     '          <ul class="ticks">\n' + ticks_html + '          </ul>\n        </div>\n'
     '        <div class="split-visual reveal">' + imgtag('images/culinary-hub.jpg', svs, lang) + '</div>\n'
     '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section warm">\n    <div class="wrap">\n' + sechead(beye, bh, center=True) +
     '      <div class="cards">\n' + bcards + '      </div>\n    </div>\n  </section>\n\n' + cta_band(*cta, lang))

def body_expats(lang):
    EL = lang == 'el'
    if EL:
        H = hero('Για κατοίκους εξωτερικού · Μετακόμιση στην Ελλάδα','Συνταξιοδότηση στην Ελλάδα,<br><em>μια νέα αρχή, όπως σας αξίζει.</em>',
            'Ονειρεύεστε να ζήσετε τα χρόνια της σύνταξης στον ήλιο της Μεσογείου; Σας υποδεχόμαστε σε μια έτοιμη κοινότητα — και αναλαμβάνουμε όλη τη μετακόμιση, από την πρώτη απόφαση μέχρι το κλειδί του δωματίου σας.',
            '<a href="#interest" class="btn btn-primary">Εκδήλωση Ενδιαφέροντος</a> <a href="cohousing.html" class="btn btn-ghost">Γνωρίστε το μοντέλο</a> ' + qbtn(lang),
            'Φωτογραφία','μεσογειακό τοπίο / κοινότητα', img='images/building-exterior.jpg', lang=lang)
        wye, wh = 'Γιατί η Ελλάδα', 'Ένας τόπος <em>με πολλές προοπτικές.</em>'
        why = [(IC_GLOBE,'Μεσογειακή ζωή','Ήλιος, φύση και φαγητό που όλοι ονειρεύονται.'),
               (IC_HEART,'Χαμηλότερο κόστος','Η καθημερινότητα στην Ελλάδα κοστίζει σημαντικά λιγότερο από τις περισσότερες χώρες της Δύσης.'),
               (IC_USERS,'Έτοιμη κοινότητα','Δεν ξεκινάτε από το μηδέν. Γνωρίζετε ανθρώπους με κοινές αξίες και παρόμοιο τρόπο ζωής.')]
        rye, rh = 'Υπηρεσίες Μετακόμισης', 'Από την απόφαση, <em>μέχρι το κλειδί.</em>'
        rlead = 'Αναλαμβάνουμε όλη τη διαδικασία και τη γραφειοκρατία, ώστε εσείς να ασχοληθείτε μόνο με το ωραίο κομμάτι: τη νέα σας ζωή.'
        steps = [
          ('Πρώτη Γνωριμία','Μια βιντεοκλήση για να καταλάβουμε τι ονειρεύεστε, τις ανάγκες σας και το χρονοδιάγραμμά σας.'),
          ('Άδεια Διαμονής & Χαρτιά','Σας καθοδηγούμε σε όλα τα απαραίτητα έγγραφα για να ζήσετε νόμιμα στην Ελλάδα:<br>• Έκδοση βίζας ή άδειας παραμονής (αν χρειάζεται)<br>• Καθοδήγηση για τα αποδεικτικά οικονομικών πόρων<br>• Συντονισμό για την ασφαλιστική κάλυψη και το έντυπο Ε1 (S1)<br>• Συντονισμό του ραντεβού και της εγγραφής στην αρμόδια αστυνομική υπηρεσία<br>• Υποστήριξη σε φορολογικά και πρακτικά ζητήματα'),
          ('ΑΦΜ, Τράπεζα & Ασφάλιση','Φορολογικό μητρώο, άνοιγμα τραπεζικού λογαριασμού και πρόσβαση σε υγειονομική κάλυψη — τα τακτοποιούμε μαζί.'),
          ('Μετακόμιση & Μεταφορά','Οργάνωση της μεταφοράς των πραγμάτων σας και όλα τα πρακτικά της εγκατάστασης.'),
          ('Εγκατάσταση & Γνωριμία','Το δωμάτιό σας είναι έτοιμο. Σας συστήνουμε στην κοινότητα και σας βοηθάμε να γνωρίσετε τη γειτονιά σας.'),
          ('Σας δίνουμε το κλειδί','Από εδώ και πέρα, είστε στο σπίτι σας.'),
        ]
        cye, ch = 'Κοινότητες ξένων', 'Δεν θα είστε <em>μόνοι.</em>'
        cprose = ('<p>Ταιριάζουμε ανθρώπους με κοινή γλώσσα, κουλτούρα και ενδιαφέροντα — ώστε να χτίζονται κοινότητες όπου ο καθένας νιώθει «σαν στο σπίτι του». '
                  'Αν θέλετε, μπορείτε να έρθετε μαζί με φίλους ή με μια ομάδα συμπατριωτών σας και να δημιουργήσετε τη δική σας κοινότητα.</p>')
        iye, ih = 'Εκδήλωση Ενδιαφέροντος', 'Πείτε μας <em>για εσάς.</em>'
        ilead = 'Αφήστε τα στοιχεία σας και θα επικοινωνήσουμε μαζί σας — στη γλώσσα σας.'
    else:
        H = hero('For Expats/Retirees · Relocating to Greece','Retire in Greece,<br><em>a new beginning you deserve.</em>',
            'Dreaming of spending your retirement years in the Mediterranean sun? We welcome you into a ready-made community — and we handle the whole move, from your first decision to the key to your room.',
            '<a href="#interest" class="btn btn-primary">Register Your Interest</a> <a href="cohousing.html" class="btn btn-ghost">See the model</a> ' + qbtn(lang),
            'Photo','Mediterranean landscape / community', img='images/building-exterior.jpg', lang=lang)
        wye, wh = 'Why Greece', 'A place <em>full of possibility.</em>'
        why = [(IC_GLOBE,'Mediterranean life','Sun, nature and food everyone dreams of.'),
               (IC_HEART,'A lower cost of living','Everyday life in Greece costs significantly less than in most Western countries.'),
               (IC_USERS,'A ready-made community','You don’t start from scratch. You meet people who share your values and a similar way of life.')]
        rye, rh = 'Relocation Services', 'From the decision, <em>to the key.</em>'
        rlead = 'We take on the entire process and the paperwork, so that you only have to deal with the good part: your new life.'
        steps = [
          ('First Conversation','A video call to understand what you are dreaming of, your needs and your timeline.'),
          ('Residence Permit & Paperwork','We guide you through all the documents you need to live in Greece legally:<br>• Issuing a visa or residence permit (if required)<br>• Guidance on proof of financial means<br>• Coordinating healthcare cover and the E1 / S1 form<br>• Arranging the appointment and registration with the relevant police authority<br>• Support with tax and practical matters'),
          ('Tax ID, Bank & Insurance','Tax registration, opening a bank account and access to healthcare cover — we sort them out together.'),
          ('Moving & Shipping','Organising the shipping of your belongings and all the practicalities of settling in.'),
          ('Settling In & Introductions','Your room is ready. We introduce you to the community and help you get to know your neighbourhood.'),
          ('We hand you the key','From here on, you are home.'),
        ]
        cye, ch = 'Expat communities', 'You will not be <em>on your own.</em>'
        cprose = ('<p>We match people who share a language, a culture and interests — so that communities form where everyone feels at home. '
                  'If you like, you can come together with friends or a group of fellow nationals and create a community of your own.</p>')
        iye, ih = 'Register Your Interest', 'Tell us <em>about you.</em>'
        ilead = 'Leave your details and we will get in touch — in your language.'
    # why cards
    why_cards = "".join(card(ic, t, d) for ic, t, d in why)
    # steps
    steps_html = ""
    for i, (t, d) in enumerate(steps, 1):
        steps_html += '        <div class="step reveal"><div class="step-num">' + str(i) + '</div><div><h3>' + t + '</h3><p>' + d + '</p></div></div>\n'
    form = expats_form(lang)
    return (H +
     '  <section class="section">\n    <div class="wrap">\n' + sechead(wye, wh, center=True) +
     '      <div class="cards">\n' + why_cards + '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section warm">\n    <div class="wrap">\n' + sechead(rye, rh, rlead) +
     '      <div class="steps">\n' + steps_html + '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section">\n    <div class="wrap">\n      <div class="split">\n'
     '        <div class="split-text reveal">\n          <p class="eyebrow">' + cye + '</p>\n'
     '          <h2 class="h-lg">' + ch + '</h2>\n'
     '          <div class="prose" style="margin-top:1.3rem;">' + cprose + '</div>\n        </div>\n'
     '        <div class="split-visual reveal">' + imgtag('images/garden-1.jpg', ('Φωτογραφία' if EL else 'Photo'), lang, "tall") + '</div>\n'
     '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section cream" id="interest">\n    <div class="wrap">\n' + sechead(iye, ih, ilead) + form +
     '    </div>\n  </section>\n\n')

def body_about(lang):
    EL = lang == 'el'
    if EL:
        H = hero('Η Ομάδα μας','Ποιοι<br><em>Είμαστε.</em>',
            'Δύο φίλοι με μια κοινή πεποίθηση: ότι τα χρόνια μετά τα 60 πρέπει να είναι πιο ουσιαστικά.',
            '<a href="contact.html" class="btn btn-primary">Επικοινωνία</a>',
            'Οι ιδρυτές','η ομάδα της ΕΣΤΙΑ','', 'images/ιδρυτές.jpg', lang)
        se, sh = 'Πώς ξεκινήσαμε', 'Από μια απλή <em>διαπίστωση.</em>'
        sp = '<p>Ζούμε περισσότερο — και οφείλουμε να ζούμε καλύτερα. Τα χρόνια της μέσης ηλικίας έχουν πάρει παράταση, με τους ανθρώπους να είναι πιο δραστήριοι, γεμάτοι σχέδια, αρνούμενοι να πατήσουν φρένο στην κοινωνική και προσωπική τους ζωή. Αυτή η νέα εποχή ζητά και νέες επιλογές στον τρόπο κατοίκησης.</p>'
        svl, svs = 'Φωτογραφία','η αρχή της ιδέας'
        vye, vh = 'Οι αξίες μας', 'Αυτά που <em>δεν διαπραγματευόμαστε.</em>'
        values = [('Σύνδεση','Πιστεύουμε ότι η μοναξιά είναι η μεγαλύτερη απειλή — και η σύνδεση το αντίδοτό της.'),
                  ('Αυτονομία','Σχεδιάζουμε για να κάνει ο κάθε άνθρωπος τα πράγματα μόνος του. Η αξιοπρέπεια πηγάζει από την ανεξαρτησία.'),
                  ('Αξιοπρέπεια','Κάθε κάτοικος είναι μέλος μιας κοινότητας — όχι ασθενής, όχι νούμερο.')]
        vnote = 'Να μεγαλώνεις σημαίνει <em>να συνδέεσαι βαθύτερα.</em>'
        tye, th = 'Η ομάδα μας', 'Οι άνθρωποι <em>πίσω από την ΕΣΤΙΑ.</em>'
        team = [('Χρήστος Χρόνης','Συνιδρυτής','Ο Χρήστος Χρόνης είναι συνιδρυτής της ΕΣΤΙΑ. Με καταγωγή από το Ναύπλιο, σπούδασε Φυσικοθεραπεία στο Πανεπιστήμιο Δυτικής Αττικής, με κλινικό ενδιαφέρον στη μυοσκελετική και γηριατρική φυσικοθεραπεία. Είναι μέλος του επιστημονικού τμήματος Φυσικοθεραπείας στην Ψυχική Υγεία του Πανελλήνιου Συλλόγου Φυσικοθεραπευτών. Το όραμά του συνοψίζεται σε μια φράση του Ν. Καζαντζάκη από την «Αναφορά στον Γκρέκο»: «Φτάσε όπου δεν μπορείς!»','images/χρήστος χρόνης.jpg'),('Φώτης Ξηνταρόπουλος','Συνιδρυτής','Ο Φώτης Ξηνταρόπουλος, με καταγωγή από το Ναύπλιο και το Άργος, είναι διπλωματούχος Ηλεκτρολόγος Μηχανικός και Μηχανικός Υπολογιστών του Εθνικού Μετσοβίου Πολυτεχνείου μετά από ένα χρόνο εκπαίδευσης στη Στρατιωτική Σχολή Αξιωματικών Σωμάτων στο Ιατρικό τμήμα. Έχει παρακολουθήσει μεταπτυχιακά προγράμματα στη διοίκηση επιχειρήσεων, στην εκπαίδευση και στα οικονομικά. Εργάστηκε για 4 χρόνια ως καθηγητής Τεχνολογίας στο Institut Le Rosey στην Ελβετία πριν επιστρέψει στην Ελλάδα. Επιθυμία του η δημιουργία αυτόνομων και βιώσιμων κοινοτήτων στην Ελλάδα και την Ευρώπη.<br><br><em>«Πᾶσά τε ἐπιστήμη χωριζομένη δικαιοσύνης καὶ τῆς ἄλλης ἀρετῆς πανουργία, οὐ σοφία φαίνεται»<br>— Μενέξενος, Πλάτωνας, 247α</em>','images/φώτης ξηνταρόπουλος.jpg')]
        cta = ('Ελάτε στην ομάδα μας','Χτίζουμε κάτι καινούργιο για την Ελλάδα. Αν μοιράζεστε το όραμά μας, θα χαρούμε να σας γνωρίσουμε.',
               '<a href="careers.html" class="btn btn-primary">Δείτε τις θέσεις μας</a>')
    else:
        H = hero('Our Team','Who<br><em>We Are.</em>',
            'Two friends with one shared belief: that the years after 60 should be more meaningful.',
            '<a href="contact.html" class="btn btn-primary">Contact</a>',
            'The founders','the ESTIA team','', 'images/ιδρυτές.jpg', lang)
        se, sh = 'How we started', 'From a simple <em>realisation.</em>'
        sp = '<p>We live longer — and we owe it to ourselves to live better. Middle age has been extended: people are more active, full of plans, and refuse to put the brakes on their social and personal lives. This new era calls for new choices in how we live, too.</p>'
        svl, svs = 'Photo','the beginning of the idea'
        vye, vh = 'Our values', 'The things we <em>will not compromise on.</em>'
        values = [('Connection','We believe loneliness is the greatest threat — and connection is its antidote.'),
                  ('Autonomy','We design so that each person can do things for themselves. Dignity flows from independence.'),
                  ('Dignity','Every resident is a member of a community — not a patient, not a number.')]
        vnote = 'Growing older means <em>connecting more deeply.</em>'
        tye, th = 'Our team', 'The people <em>behind ESTIA.</em>'
        team = [('Christos Chronis','Co-founder','Christos Chronis is a co-founder of ESTIA. Originally from Nafplio, he studied Physiotherapy at the University of West Attica, with a clinical focus on musculoskeletal and geriatric physiotherapy. He is a member of the Mental-Health Physiotherapy scientific section of the Panhellenic Physiotherapists Association. His vision is captured in a line by Nikos Kazantzakis from “Report to Greco”: “Reach what you cannot!”','images/χρήστος χρόνης.jpg'),('Fotios Xintaropoulos','Co-founder','Fotios Xintaropoulos, with roots in Nafplio and Argos, is a graduate Electrical & Computer Engineer of the National Technical University of Athens, after a year of training at the Military Academy of the Medical Corps. He has completed postgraduate programmes in business administration, education and economics. He worked for four years as a Technology teacher at Institut Le Rosey in Switzerland before returning to Greece. His aspiration is to create autonomous, sustainable communities in Greece and Europe.<br><br><em>“Knowledge divorced from justice and the rest of virtue appears as cunning, not wisdom.”<br>— Plato, Menexenus 247a</em>','images/φώτης ξηνταρόπουλος.jpg')]
        cta = ('Join our team','We are building something new for Greece. If you share our vision, we would love to meet you.',
               '<a href="careers.html" class="btn btn-primary">See our open roles</a>')
    vpills = "".join('        <div class="pillar reveal"><h3>' + t + '</h3><p>' + d + '</p></div>\n' for t, d in values)
    members = ""
    for m in team:
        n, r, b = m[:3]; im = m[3] if len(m) > 3 else None
        avatar = imgtag(im, n, lang, "avatar") if im else ph('Φωτογραφία' if EL else 'Photo')
        members += '        <div class="member reveal">' + avatar + '<h3>' + n + '</h3><p class="role">' + r + '</p><p>' + b + '</p></div>\n'
    return (H +
     '  <section class="section">\n    <div class="wrap">\n      <div class="split">\n'
     '        <div class="split-text reveal"><p class="eyebrow">' + se + '</p>\n'
     '          <h2 class="h-lg">' + sh + '</h2>\n'
     '          <div class="prose" style="margin-top:1.3rem;">' + sp + '</div>\n        </div>\n'
     '        <div class="split-visual reveal">' + imgtag('images/δωμάτιο γραφείο 1.jpg', svl, lang) + '</div>\n'
     '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section warm">\n    <div class="wrap">\n' + sechead(vye, vh) +
     '      <div class="pillars">\n' + vpills + '      </div>\n'
     '      <div class="callout reveal" style="margin-top:2.5rem;"><p>' + vnote + '</p></div>\n'
     '    </div>\n  </section>\n\n'
     '  <section class="section">\n    <div class="wrap">\n' + sechead(tye, th, center=True) +
     '      <div class="team">\n' + members + '      </div>\n    </div>\n  </section>\n\n' + cta_band(*cta, lang))

def body_careers(lang):
    EL = lang == 'el'
    if EL:
        H = hero('Καριέρα','Χτίζουμε κάτι καινούργιο.<br><em>Ελάτε μαζί μας.</em>',
            'Η ΕΣΤΙΑ φέρνει στην Ελλάδα ένα μοντέλο που αλλάζει τη ζωή ανθρώπων. Ψάχνουμε ανθρώπους που θέλουν να φτιάξουν κάτι ουσιαστικό από την αρχή — όχι απλώς μια δουλειά.',
            '<a href="#positions" class="btn btn-primary">Δείτε τις θέσεις</a> <a href="about.html" class="btn btn-ghost">Ποιοι Είμαστε</a>',
            'Ναύπλιο','η έδρα μας','', 'images/ναύπλιο.jpg', lang)
        wye, wh = 'Γιατί ΕΣΤΙΑ', 'Μια δουλειά <em>με νόημα.</em>'
        why = [(IC_HEART,'Πραγματικός αντίκτυπος','Η δουλειά σας βελτιώνει άμεσα την καθημερινότητα πραγματικών ανθρώπων.'),
               (IC_SEED,'Από το μηδέν','Μπαίνετε νωρίς, με λόγο στις αποφάσεις και χώρο να μεγαλώσετε μαζί με την εταιρία.'),
               (IC_ROCKET,'Ομάδα που μαθαίνει','Μικρή, φιλόδοξη ομάδα που δοκιμάζει, μαθαίνει γρήγορα και στηρίζει ο ένας τον άλλον.')]
        pye, ph_h = 'Ανοιχτές θέσεις', 'Ποιους <em>ψάχνουμε τώρα.</em>'
        jobs = [
          ('Υπεύθυνος/η Κοινότητας & Λειτουργίας','Πλήρης απασχόληση','Αθήνα',
           'Είστε το ανθρώπινο πρόσωπο της ΕΣΤΙΑ — φροντίζετε ώστε κάθε κοινότητα να λειτουργεί αρμονικά και κάθε κάτοικος να νιώθει σαν στο σπίτι του.',
           ['Υποδοχή και ένταξη (onboarding) των νέων κατοίκων.','Καθημερινή λειτουργία και συντονισμός των υπηρεσιών (καθαριότητα, γιατρός, συντήρηση).',
            'Υποστήριξη της αντιστοίχισης συγκατοίκων και της ζωής της κοινότητας.','Επίλυση ζητημάτων, διαμεσολάβηση και οργάνωση δραστηριοτήτων.'],
           ['Εμπειρία σε community management, hospitality, φροντίδα ή διαχείριση.','Εξαιρετική επικοινωνία, ενσυναίσθηση και οργανωτικότητα.',
            'Άνεση και σεβασμός στη σχέση με ανθρώπους 60+.','Άριστα ελληνικά και καλά αγγλικά.']),
          ('Υπεύθυνος/η Ανάπτυξης & Συνεργασιών','Πλήρης απασχόληση','Αθήνα',
           'Ανοίγετε πόρτες — βρίσκετε ακίνητα, χτίζετε συνεργασίες με δήμους και επενδυτές, και φέρνετε τους πρώτους κατοίκους.',
           ['Εντοπισμός και αξιολόγηση κατάλληλων ακινήτων.','Συνεργασίες με δήμους, φορείς και επενδυτές.',
            'Lead generation, marketing και χτίσιμο του pipeline κατοίκων (συμπ. ξένων συνταξιούχων).','Διαπραγματεύσεις και διαχείριση σχέσεων.'],
           ['Εμπειρία σε business development, sales, partnerships ή real estate.','Δίκτυο επαφών και άνεση στη διαπραγμάτευση.',
            'Προσανατολισμός στο αποτέλεσμα και αυτονομία.','Άριστα ελληνικά και αγγλικά.']),
          ('Μηχανικός Λογισμικού (Full-Stack) — Πλατφόρμα & Αντιστοίχιση','Πλήρης απασχόληση','Αθήνα / Remote',
           'Χτίζετε την τεχνολογική καρδιά της ΕΣΤΙΑ: το λογισμικό αντιστοίχισης ανθρώπων & κοινότητας, την πλατφόρμα ενημέρωσης και αναφοράς, και τον αλγόριθμο επιλογής περιοχής.',
           ['Σχεδιασμός και ανάπτυξη του λογισμικού αντιστοίχισης ανθρώπων & κοινότητας.','Πλατφόρμα κεντρικής ενημέρωσης και αναφοράς παραπόνων.',
            'Αλγόριθμος επιλογής περιοχής με βάση τις ανάγκες των ενδιαφερομένων.','Ανάπτυξη end-to-end (frontend + backend), με σεβασμό στα δεδομένα και την ιδιωτικότητα.'],
           ['Σταθερή εμπειρία full-stack (π.χ. JavaScript/TypeScript, Python, SQL).','Καθαρός κώδικας και προϊοντική σκέψη.',
            'Όρεξη για 0→1 ανάπτυξη σε περιβάλλον startup.','Ελληνικά ή/και αγγλικά.']),
        ]
        resp_t, req_t = 'Τι θα κάνετε', 'Τι ψάχνουμε'
        apply_t = 'Κάντε αίτηση'
        note = ('Δεν βρίσκετε τη θέση που σας ταιριάζει; Στείλτε μας το βιογραφικό σας στο '
                '<a href="mailto:estia.cohousing@gmail.com">estia.cohousing@gmail.com</a> — πάντα ψάχνουμε ξεχωριστούς ανθρώπους.')
        cta = ('Σας ενδιαφέρει;','Στείλτε μας το βιογραφικό σας και δυο λόγια για το ποιος είστε.',
               '<a href="mailto:estia.cohousing@gmail.com?subject=' + urllib.parse.quote('Αίτηση για θέση στην ΕΣΤΙΑ') + '" class="btn btn-primary">Στείλτε βιογραφικό</a> <a href="about.html" class="btn btn-ghost">Ποιοι Είμαστε</a>')
    else:
        H = hero('Careers','We are building something new.<br><em>Come build it with us.</em>',
            'ESTIA is bringing a life-changing model to Greece. We are looking for people who want to build something meaningful from the ground up — not just take a job.',
            '<a href="#positions" class="btn btn-primary">See the roles</a> <a href="about.html" class="btn btn-ghost">About Us</a>',
            'Nafplio','our home base','', 'images/ναύπλιο.jpg', lang)
        wye, wh = 'Why ESTIA', 'Work <em>that matters.</em>'
        why = [(IC_HEART,'Real impact','Your work directly improves the everyday lives of real people.'),
               (IC_SEED,'From the ground up','You join early, with a say in decisions and room to grow with the company.'),
               (IC_ROCKET,'A team that learns','A small, ambitious team that experiments, learns fast and has each other’s backs.')]
        pye, ph_h = 'Open roles', 'Who we are <em>hiring now.</em>'
        jobs = [
          ('Community & Operations Manager','Full-time','Athens',
           'You are the human face of ESTIA — making sure each community runs smoothly and every resident feels at home.',
           ['Welcoming and onboarding new residents.','Day-to-day operations and coordinating services (cleaning, doctor, maintenance).',
            'Supporting housemate matching and the life of the community.','Resolving issues, mediating, and organising activities.'],
           ['Experience in community management, hospitality, care or operations.','Excellent communication, empathy and organisation.',
            'Comfort and respect in working with people aged 60+.','Fluent Greek and good English.']),
          ('Partnerships & Growth Lead','Full-time','Athens',
           'You open doors — finding properties, building relationships with municipalities and investors, and bringing in the first residents.',
           ['Identifying and evaluating suitable properties.','Partnerships with municipalities, public bodies and investors.',
            'Lead generation, marketing and building the resident pipeline (including foreign retirees).','Negotiation and relationship management.'],
           ['Experience in business development, sales, partnerships or real estate.','A network of contacts and comfort with negotiation.',
            'Results-driven and self-directed.','Fluent Greek and English.']),
          ('Full-Stack Software Engineer — Platform & Matching','Full-time','Athens / Remote',
           'You build the technological heart of ESTIA: the matching software, the information & reporting platform, and the location-selection algorithm.',
           ['Designing and building the people-matching software.','A central information and complaint-reporting platform.',
            'A location-selection algorithm based on the needs of interested people.','End-to-end development (frontend + backend), with respect for data and privacy.'],
           ['Solid full-stack experience (e.g. JavaScript/TypeScript, Python, SQL).','Clean code and product thinking.',
            'Appetite for 0→1 building in a startup environment.','Greek and/or English.']),
        ]
        resp_t, req_t = 'What you’ll do', 'What we’re looking for'
        apply_t = 'Apply'
        note = ('Don’t see the role that fits you? Send us your CV at '
                '<a href="mailto:estia.cohousing@gmail.com">estia.cohousing@gmail.com</a> — we are always looking for exceptional people.')
        cta = ('Interested?','Send us your CV and a few words about who you are.',
               '<a href="mailto:estia.cohousing@gmail.com?subject=' + urllib.parse.quote('Application for a role at ESTIA') + '" class="btn btn-primary">Send your CV</a> <a href="about.html" class="btn btn-ghost">About Us</a>')
    why_cards = "".join(card(ic, t, d) for ic, t, d in why)
    jobs_html = ""
    for title, jtype, loc, intro, resp, req in jobs:
        resp_li = "".join('            ' + tick(x) + '\n' for x in resp)
        req_li = "".join('            ' + tick(x) + '\n' for x in req)
        jobs_html += (
          '        <div class="job reveal">\n'
          '          <div class="job-head">\n'
          '            <h3>' + title + '</h3>\n'
          '            <div class="job-tags"><span>' + jtype + '</span><span>' + loc + '</span></div>\n'
          '          </div>\n'
          '          <p class="job-intro">' + intro + '</p>\n'
          '          <div class="job-cols">\n'
          '            <div><h4>' + resp_t + '</h4><ul class="ticks">\n' + resp_li + '            </ul></div>\n'
          '            <div><h4>' + req_t + '</h4><ul class="ticks">\n' + req_li + '            </ul></div>\n'
          '          </div>\n'
          '          <a href="' + mailto(title, lang) + '" class="btn btn-primary">' + apply_t + '</a>\n'
          '        </div>\n')
    return (H +
     '  <section class="section">\n    <div class="wrap">\n' + sechead(wye, wh, center=True) +
     '      <div class="cards">\n' + why_cards + '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section warm" id="positions">\n    <div class="wrap">\n' + sechead(pye, ph_h) +
     '      <div class="jobs">\n' + jobs_html + '      </div>\n'
     '      <div class="callout reveal" style="margin-top:2.5rem;"><p>' + note + '</p></div>\n'
     '    </div>\n  </section>\n\n' + cta_band(*cta, lang))

def body_news(lang):
    EL = lang == 'el'
    if EL:
        eye, h = 'Ενημέρωση', 'Νέα<br><em>της ΕΣΤΙΑ.</em>'
        lead = 'Ανακοινώσεις, ορόσημα και εξελίξεις από την ομάδα μας.'
        note = 'Σύντομα τα πρώτα μας νέα.'
    else:
        eye, h = 'Updates', 'News<br><em>from ESTIA.</em>'
        lead = 'Announcements, milestones and developments from our team.'
        note = 'Our first news is coming soon.'
    return ('  <section class="section" style="padding-top:4rem;">\n    <div class="wrap">\n' +
     sechead(eye, h, lead, size="h-xl") +
     '      <div class="posts" data-list="news"></div>\n'
     '      <div class="callout reveal" data-empty="news" style="margin-top:2.5rem;"><p>' + note + '</p></div>\n'
     '    </div>\n  </section>\n\n')

def body_blog(lang):
    EL = lang == 'el'
    if EL:
        eye, h = 'Ενημέρωση', 'Blog &<br><em>Συμβουλές.</em>'
        lead = 'Άρθρα και συμβουλές για τους κατοίκους, αλλά και για όσους αναζητούν τη ζωή σε κοινότητα.'
        note = 'Σύντομα τα πρώτα μας άρθρα.'
    else:
        eye, h = 'Updates', 'Blog &<br><em>Tips.</em>'
        lead = 'Articles and advice for residents, and for anyone seeking life in community.'
        note = 'Our first articles are coming soon.'
    return ('  <section class="section" style="padding-top:4rem;">\n    <div class="wrap">\n' +
     sechead(eye, h, lead, size="h-xl") +
     '      <div class="posts" data-list="blog"></div>\n'
     '      <div class="callout reveal" data-empty="blog" style="margin-top:2.5rem;"><p>' + note + '</p></div>\n'
     '    </div>\n  </section>\n\n')

def interest_options(lang, expats=False):
    EL = lang == 'el'
    if EL:
        opts = [('','Επίλεξε...'),('resident','Για τον εαυτό μου'),('family','Για μέλος της οικογένειάς μου'),
                ('relocation','Μετακόμιση από το εξωτερικό'),('investor','Ως επενδυτής'),
                ('municipality','Ως δήμος'),('careers','Για δουλειά / καριέρα'),('other','Άλλο')]
    else:
        opts = [('','Choose...'),('resident','For myself'),('family','For a family member'),
                ('relocation','Relocating from abroad'),('investor','As an investor'),
                ('municipality','As a municipality'),('careers','A job / career'),('other','Other')]
    return "".join('<option value="' + v + '">' + l + '</option>' for v, l in opts)

def contact_form(lang, action_note=True):
    EL = lang == 'el'
    if EL:
        l_name, ph_name = 'Ονοματεπώνυμο', 'Αθανάσιος Παπαδόπουλος'
        l_age = 'Ηλικία'; l_phone = 'Τηλέφωνο'; ph_phone = '+30 69X XXX XXXX'
        l_email = 'Email (προαιρετικό)'; l_int = 'Πώς σας ενδιαφέρει;'
        l_msg = 'Σχόλια ή ερωτήσεις'; ph_msg = 'Πείτε μας τι σας ενδιαφέρει περισσότερο...'
        note = 'Τα στοιχεία σας χρησιμοποιούνται αποκλειστικά για επικοινωνία σχετικά με το πρόγραμμα ΕΣΤΙΑ. Δεν τα κοινοποιούμε σε τρίτους.'
        submit = 'Αποστολή Στοιχείων'
        ok_h, ok_p = 'Ευχαριστούμε!', 'Θα επικοινωνήσουμε μαζί σας σύντομα.'
    else:
        l_name, ph_name = 'Full name', 'John Smith'
        l_age = 'Age'; l_phone = 'Phone'; ph_phone = '+30 69X XXX XXXX'
        l_email = 'Email (optional)'; l_int = 'How are you interested?'
        l_msg = 'Comments or questions'; ph_msg = 'Tell us what interests you most...'
        note = 'Your details are used solely to contact you about the ESTIA programme. We never share them with third parties.'
        submit = 'Send My Details'
        ok_h, ok_p = 'Thank you!', 'We will be in touch soon.'
    return (
     '        <div class="reveal">\n'
     '          <form class="form" id="contactForm" action="https://formspree.io/f/mgonorkv" method="POST">\n'
     '            <div class="form-row">\n'
     '              <div class="field"><label for="name">' + l_name + '</label><input type="text" id="name" name="name" placeholder="' + ph_name + '" required></div>\n'
     '              <div class="field"><label for="age">' + l_age + '</label><input type="number" id="age" name="age" placeholder="65" min="55" max="95"></div>\n'
     '            </div>\n'
     '            <div class="form-row">\n'
     '              <div class="field"><label for="phone">' + l_phone + '</label><input type="tel" id="phone" name="phone" placeholder="' + ph_phone + '" required></div>\n'
     '              <div class="field"><label for="email">' + l_email + '</label><input type="email" id="email" name="email" placeholder="email@example.com"></div>\n'
     '            </div>\n'
     '            <div class="field"><label for="interest">' + l_int + '</label><select id="interest" name="interest">' + interest_options(lang) + '</select></div>\n'
     '            <div class="field"><label for="message">' + l_msg + '</label><textarea id="message" name="message" placeholder="' + ph_msg + '"></textarea></div>\n'
     '            <input type="text" name="_gotcha" style="display:none">\n'
     '            <input type="hidden" name="_language" value="' + lang + '">\n'
     '            <p class="form-note">' + note + '</p>\n'
     '            <button type="submit" class="submit-btn">' + submit + '</button>\n'
     '          </form>\n'
     '          <div class="success-msg" id="successMsg"><h3>' + ok_h + '</h3><p>' + ok_p + '</p></div>\n'
     '        </div>\n')

def expats_form(lang):
    # a focused variant reusing the same form component
    return '      <div class="contact-grid" style="grid-template-columns:1fr;max-width:760px;margin:0 auto;">\n' + contact_form(lang) + '      </div>\n'

def body_contact(lang):
    EL = lang == 'el'
    if EL:
        eye, h = 'Επικοινωνία', 'Ας τα πούμε<br><em>από κοντά.</em>'
        info_h = 'Θα χαρούμε να σας ακούσουμε.'
        info_p = 'Αφήστε τα στοιχεία σας και θα επικοινωνήσουμε μαζί σας για να σας εξηγήσουμε το μοντέλο, το κόστος και τις διαθέσιμες θέσεις.'
        phone_t = '699 944 8412'; loc_t = 'Αθήνα, Ελλάδα'
    else:
        eye, h = 'Contact', "Let's talk<br><em>in person.</em>"
        info_h = 'We would love to hear from you.'
        info_p = 'Leave your details and we will get in touch to walk you through the model, the cost and the available places.'
        phone_t = '699 944 8412'; loc_t = 'Athens, Greece'
    return ('  <section class="section" style="padding-top:4rem;">\n    <div class="wrap">\n' +
     sechead(eye, h, size="h-xl") +
     '      <div class="contact-grid">\n'
     '        <div class="contact-info reveal">\n'
     '          <h3>' + info_h + '</h3>\n'
     '          <p style="color:var(--muted);line-height:1.8;margin-bottom:1.5rem;">' + info_p + '</p>\n'
     '          <a href="mailto:estia.cohousing@gmail.com" class="info-row">' + IC_MAIL + ' estia.cohousing@gmail.com</a>\n'
     '          <a href="tel:+306999448412" class="info-row">' + IC_PHONE + ' ' + phone_t + '</a>\n'
     '          <div class="info-row">' + IC_PIN + ' ' + loc_t + '</div>\n'
     '        </div>\n' + contact_form(lang) +
     '      </div>\n    </div>\n  </section>\n\n')

def body_history(lang):
    EL = lang == 'el'
    def tl(year, text):
        return '        <div class="tl-item reveal"><div class="tl-year">' + year + '</div><div class="tl-text">' + text + '</div></div>\n'
    if EL:
        H = hero('Συστέγαση / Co-Housing','Ιστορία του<br><em>Cohousing.</em>',
            'Μια ιδέα με περισσότερα από πενήντα χρόνια ζωής — από τη Δανία του 1972 μέχρι τις σύγχρονες κοινότητες σε όλο τον κόσμο.',
            '<a href="research.html" class="btn btn-primary">Έρευνες & Τεκμηρίωση</a> <a href="cohousing.html" class="btn btn-ghost">Το μοντέλο μας</a>',
            'Cohousing','απεικόνιση κοινότητας','', 'images/σκίτσο 1.jpg', lang)
        s1e, s1h = 'Τι είναι', 'Ιδιωτικότητα και κοινότητα, <em>μαζί.</em>'
        s1p = ('<p>Ο όρος Συστέγαση / Cohousing περιγράφει έναν σύγχρονο τρόπο κατοίκησης που συνδυάζει την ιδιωτικότητα ενός ανεξάρτητου σπιτιού με τα οφέλη μιας μικρής, ενεργής κοινότητας. Κάθε κάτοικος διατηρεί τον προσωπικό του χώρο και την ανεξαρτησία του, ενώ παράλληλα μοιράζεται κοινόχρηστους χώρους και στιγμές της καθημερινότητας.</p>'
               '<p>Δεν πρόκειται για συγκατοίκηση, ούτε για μονάδα φροντίδας — αλλά για μια διαφορετική φιλοσοφία κατοίκησης, βασισμένη στην ελευθερία επιλογής και την αμοιβαία υποστήριξη.</p>')
        s2e, s2h = 'Από πού ξεκίνησε', 'Δανία, τέλη δεκαετίας <em>του 1960.</em>'
        tls = [('1960s','Οικογένειες στη Δανία αναζητούν έναν τρόπο ζωής που κρατά την ιδιωτικότητα του σπιτιού, χωρίς να χάνεται η καθημερινή ανθρώπινη επαφή.'),
               ('1972','Δημιουργείται η πρώτη οργανωμένη κοινότητα Cohousing έξω από την Κοπεγχάγη. Το μοντέλο εξαπλώνεται σε όλη τη Βόρεια Ευρώπη.'),
               ('Σήμερα','Μια ώριμη μορφή κατοίκησης με περισσότερα από 50 χρόνια εξέλιξης, διαδεδομένη σε πολλές χώρες του κόσμου.')]
        s3e, s3h = 'Senior Cohousing', 'Αυτονομία, χωρίς <em>απομόνωση.</em>'
        s3p = '<p>Με την αύξηση του προσδόκιμου ζωής, όλο και περισσότεροι άνθρωποι μετά τα 60 αναζήτησαν έναν τρόπο να συνεχίσουν να ζουν αυτόνομα, χωρίς να απομακρύνονται από την κοινωνική ζωή. Έτσι γεννήθηκε το Senior Cohousing. Σήμερα λειτουργούν εκατοντάδες τέτοιες κοινότητες στην Ευρώπη και τη Βόρεια Αμερική.</p>'
        reasons = ['Αυξάνεται το προσδόκιμο ζωής.','Ολοένα περισσότερα νοικοκυριά αποτελούνται από ένα ή δύο άτομα.',
                   'Αυξάνεται η ανάγκη για ουσιαστικές ανθρώπινες σχέσεις.','Αυξάνεται το κόστος κατοικίας.',
                   'Ολοένα περισσότεροι επιλέγουν ποιότητα ζωής με λιγότερη απομόνωση.']
        p4e, p4h = 'Παραδείγματα από τον κόσμο', 'Δοκιμασμένο, <em>εδώ και δεκαετίες.</em>'
        projs = [('Ισπανία','Trabensol','Κοινότητα senior cohousing κοντά στη Μαδρίτη, βασισμένη σε συνεταιριστικό μοντέλο και βιώσιμο σχεδιασμό.','https://trabensol.org/','Δείτε το έργο'),
                 ('Ηνωμένο Βασίλειο','Cannock Mill','Σύγχρονη κοινότητα cohousing στο Colchester, με έμφαση στην ενεργειακή αποδοτικότητα.','https://cannockmillcohousing.co.uk/','Δείτε το έργο'),
                 ('Διεθνώς','Cohousing Company','Πρωτοπόροι του μοντέλου, με δεκάδες κοινότητες σε πολλές χώρες.','https://www.cohousingco.com/','Δείτε το έργο')]
        g5e, g5h = 'Γιατί τώρα στην Ελλάδα', 'Η σειρά της <em>Ελλάδας, τώρα.</em>'
        g5p = '<p>Η σύγχρονη αυτή μορφή διαβίωσης έρχεται και στην Ελλάδα. Παρότι το Cohousing είναι διαδεδομένο στο εξωτερικό εδώ και πάνω από 50 χρόνια, στην Ελλάδα βρίσκεται ακόμη στα πρώτα του βήματα. Η ΕΣΤΙΑ δημιουργήθηκε για να φέρει αυτή τη διεθνώς δοκιμασμένη ιδέα στη χώρα μας, προσαρμοσμένη στις ανάγκες και την κουλτούρα της ελληνικής κοινωνίας.</p>'
        cta = ('Μάθετε περισσότερα','Δείτε τι δείχνουν οι διεθνείς μελέτες, ή το δικό μας μοντέλο.',
               '<a href="research.html" class="btn btn-primary">Έρευνες & Τεκμηρίωση</a> <a href="cohousing.html" class="btn btn-ghost">Το μοντέλο μας</a>')
    else:
        H = hero('Co-Housing','History of<br><em>Cohousing.</em>',
            'An idea more than fifty years in the making — from 1972 Denmark to modern communities across the world.',
            '<a href="research.html" class="btn btn-primary">Research & Evidence</a> <a href="cohousing.html" class="btn btn-ghost">Our model</a>',
            'Cohousing','a cohousing community','', 'images/σκίτσο 1.jpg', lang)
        s1e, s1h = 'What it is', 'Privacy and community, <em>together.</em>'
        s1p = ('<p>Cohousing describes a modern way of living that combines the privacy of an independent home with the benefits of a small, active community. Each resident keeps their own space and independence, while sharing common areas and everyday moments.</p>'
               '<p>It is neither a flatshare nor a care facility — but a different philosophy of living, built on freedom of choice and mutual support.</p>')
        s2e, s2h = 'Where it began', 'Denmark, the late <em>1960s.</em>'
        tls = [('1960s','Families in Denmark look for a way of living that keeps the privacy of a home without losing daily human contact.'),
               ('1972','The first organised Cohousing community is created outside Copenhagen. The model spreads across Northern Europe.'),
               ('Today','A mature form of living with more than 50 years of development, found in many countries around the world.')]
        s3e, s3h = 'Senior Cohousing', 'Autonomy, without <em>isolation.</em>'
        s3p = '<p>As life expectancy rose, more and more people past 60 sought a way to keep living independently without stepping away from social life. So Senior Cohousing was born. Today there are hundreds of such communities across Europe and North America.</p>'
        reasons = ['Life expectancy is rising.','More and more households are made up of one or two people.',
                   'The need for meaningful human relationships is growing.','The cost of housing is rising.',
                   'More and more people are choosing quality of life with less isolation.']
        p4e, p4h = 'Examples from around the world', 'Proven, <em>for decades.</em>'
        projs = [('Spain','Trabensol','A senior cohousing community near Madrid, built on a cooperative model and sustainable design.','https://trabensol.org/','View the project'),
                 ('United Kingdom','Cannock Mill','A modern cohousing community in Colchester, with a focus on energy efficiency.','https://cannockmillcohousing.co.uk/','View the project'),
                 ('International','Cohousing Company','Pioneers of the model, with dozens of communities in many countries.','https://www.cohousingco.com/','View the project')]
        g5e, g5h = 'Why now in Greece', "It is Greece's <em>turn, now.</em>"
        g5p = '<p>This modern form of living is now coming to Greece. Although Cohousing has been widespread abroad for over 50 years, in Greece it is still taking its first steps. ESTIA was created to bring this internationally tested idea to our country, adapted to the needs and culture of Greek society.</p>'
        cta = ('Learn more','See what the international studies show, or our own model.',
               '<a href="research.html" class="btn btn-primary">Research & Evidence</a> <a href="cohousing.html" class="btn btn-ghost">Our model</a>')
    tl_html = "".join(tl(y, t) for y, t in tls)
    reason_html = "".join('        <li>' + r + '</li>\n' for r in reasons)
    proj_html = ""
    for loc, name, desc, link, label in projs:
        proj_html += ('        <div class="proj reveal"><span class="loc">' + loc + '</span><h3>' + name + '</h3><p>' + desc +
                      '</p><a href="' + link + '" target="_blank" rel="noopener noreferrer">' + label + ' →</a></div>\n')
    return (H +
     '  <section class="section">\n    <div class="wrap">\n' + sechead(s1e, s1h) +
     '      <div class="prose reveal">' + s1p + '</div>\n    </div>\n  </section>\n\n'
     '  <section class="section warm">\n    <div class="wrap">\n' + sechead(s2e, s2h) +
     '      <div class="timeline">\n' + tl_html + '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section">\n    <div class="wrap">\n' + sechead(s3e, s3h) +
     '      <div class="prose reveal">' + s3p + '</div>\n'
     '      <ul class="reason-list reveal">\n' + reason_html + '      </ul>\n    </div>\n  </section>\n\n'
     '  <section class="section cream">\n    <div class="wrap">\n' + sechead(p4e, p4h) +
     '      <div class="proj-grid">\n' + proj_html + '      </div>\n    </div>\n  </section>\n\n'
     '  <section class="section">\n    <div class="wrap">\n' + sechead(g5e, g5h) +
     '      <div class="prose reveal">' + g5p + '</div>\n    </div>\n  </section>\n\n' + cta_band(*cta, lang))

def body_research(lang):
    EL = lang == 'el'
    def ref(cite, note, link, label):
        return ('        <div class="ref reveal"><p class="cite">' + cite + '</p><p class="note">' + note + '</p><a href="' + link + '" target="_blank" rel="noopener noreferrer">' + label + ' →</a></div>\n')
    refs = [
     ('Carrère, J., Reyes, A., Oliveras, L., et al. (2020). <em>The effects of cohousing model on people’s health and wellbeing: a scoping review.</em> Public Health Reviews, 41, 22.',
      'Η σημαντικότερη πηγή για υγεία, ευεξία, κοινωνική υποστήριξη και μοναξιά — θετικές συσχετίσεις, χωρίς όμως απόδειξη αιτίας–αποτελέσματος.' if EL else 'The key source on health, wellbeing, social support and loneliness — positive associations, but without proof of cause and effect.',
      'https://link.springer.com/article/10.1186/s40985-020-00138-1', 'Πλήρης μελέτη — Springer' if EL else 'Full study — Springer'),
     ('Rusinovic, K., van Bochove, M., & van de Sande, J. (2019). <em>Senior Co-Housing in the Netherlands: Benefits and Drawbacks for Its Residents.</em> IJERPH, 16(19), 3776.',
      'Ειδικά για senior co-housing — εξετάζει τα οφέλη αλλά και τις δυσκολίες.' if EL else 'Specifically on senior co-housing — examining both the benefits and the drawbacks.',
      'https://www.mdpi.com/1660-4601/16/19/3776', 'Πλήρης μελέτη — MDPI' if EL else 'Full study — MDPI'),
     ('Wang, J. & Hadjri, K. (2017). <em>The role of co-housing in building sustainable communities: Case studies from the UK.</em> E-BPJ, 2(6), 255–265.',
      'Case studies στο Ηνωμένο Βασίλειο — κοινωνική και περιβαλλοντική βιωσιμότητα.' if EL else 'UK case studies — social and environmental sustainability.',
      'https://eprints.whiterose.ac.uk/id/eprint/142062/', 'Πλήρης μελέτη — White Rose' if EL else 'Full study — White Rose'),
     ('Bianchi, L. & Costa, G. (2024). <em>Living together as a solidarity and generative practice.</em>',
      'Το co-housing ως μορφή συλλογικής κατοίκησης που ενισχύει την αλληλεγγύη και τη δημιουργία κοινοτήτων.' if EL else 'Co-housing as a collective form of living that strengthens solidarity and the creation of communities.',
      'https://www.tandfonline.com/doi/abs/10.1080/03906701.2024.2316509', 'Μελέτη — Taylor & Francis' if EL else 'Study — Taylor & Francis'),
     ('Marckmann, B., Gram-Hanssen, R. & Christensen, T. H. (2012). <em>Sustainable Living and Co-Housing.</em> Built Environment, 38(3).',
      'Σχέση μεταξύ κοινόχρηστων υποδομών, κοινωνικής ζωής και βιώσιμης κατοίκησης.' if EL else 'The relationship between shared infrastructure, social life and sustainable living.',
      'https://www.ingentaconnect.com/content/alex/benv/2012/00000038/00000003/art00007', 'Μελέτη — Ingenta' if EL else 'Study — Ingenta'),
    ]
    if EL:
        H = hero('Συστέγαση / Co-Housing','Έρευνες &<br><em>Τεκμηρίωση.</em>',
            'Τι δείχνουν οι διεθνείς επιστημονικές μελέτες για το Senior Cohousing — με διαφάνεια και σεβασμό στα δεδομένα.',
            '<a href="history.html" class="btn btn-primary">Ιστορία του Cohousing</a> <a href="cohousing.html" class="btn btn-ghost">Το μοντέλο μας</a>',
            'Cohousing','ζωή σε κοινότητα','', 'images/σκίτσο 2.jpg', lang)
        s1e, s1h = 'Τι δείχνουν οι μελέτες', 'Ενθαρρυντικά <em>ευρήματα.</em>'
        s1p = ('<p>Οι έρευνες των τελευταίων ετών δείχνουν ότι το Senior Cohousing μπορεί να προσφέρει σημαντικά οφέλη στην ποιότητα ζωής των ανθρώπων μεγαλύτερης ηλικίας. Η συνύπαρξη ιδιωτικού χώρου με κοινόχρηστους χώρους φαίνεται να ενισχύει την κοινωνική υποστήριξη, την αίσθηση του «ανήκειν» και την ασφάλεια, ενώ μπορούν να περιορίσουν το αίσθημα μοναξιάς.</p>'
               '<p>Το σημαντικότερο: το Co-Housing δεν σημαίνει ότι οι άνθρωποι εγκαταλείπουν την ιδιωτικότητα και την ανεξαρτησία τους. Αντίθετα, βασίζεται στην ισορροπία ανάμεσα στον προσωπικό χώρο και την κοινότητα.</p>')
        note = '<p><strong>Σημείωση διαφάνειας:</strong> Οι επιστημονικές μελέτες είναι ενθαρρυντικές, χωρίς όμως να επιτρέπουν ακόμη να αποδειχθεί ότι το Co-Housing από μόνο του προκαλεί καλύτερη υγεία. Παρουσιάζουμε τα ευρήματα όπως πραγματικά είναι.</p>'
        s2e, s2h = 'Οι επιστημονικές πηγές', 'Πού <em>βασιζόμαστε.</em>'
        cta = ('Μάθετε περισσότερα','Δείτε το δικό μας μοντέλο, ή την ιστορία του Cohousing.',
               '<a href="cohousing.html" class="btn btn-primary">Το μοντέλο μας</a> <a href="history.html" class="btn btn-ghost">Ιστορία του Cohousing</a>')
    else:
        H = hero('Co-Housing','Research &<br><em>Evidence.</em>',
            'What the international scientific studies show about Senior Cohousing — with transparency and respect for the data.',
            '<a href="history.html" class="btn btn-primary">History of Cohousing</a> <a href="cohousing.html" class="btn btn-ghost">Our model</a>',
            'Cohousing','community life','', 'images/σκίτσο 2.jpg', lang)
        s1e, s1h = 'What the studies show', 'Encouraging <em>findings.</em>'
        s1p = ('<p>Research in recent years shows that Senior Cohousing can offer significant benefits to the quality of life of older people. Pairing private space with shared areas appears to strengthen social support, the sense of belonging and safety, while it may reduce feelings of loneliness.</p>'
               '<p>Most importantly: Co-Housing does not mean people give up their privacy and independence. On the contrary, it rests on the balance between personal space and community.</p>')
        note = '<p><strong>A note on transparency:</strong> the scientific studies are encouraging, but they do not yet allow us to prove that Co-Housing on its own causes better health. We present the findings exactly as they are.</p>'
        s2e, s2h = 'The scientific sources', 'What we <em>build on.</em>'
        cta = ('Learn more','See our own model, or the history of Cohousing.',
               '<a href="cohousing.html" class="btn btn-primary">Our model</a> <a href="history.html" class="btn btn-ghost">History of Cohousing</a>')
    refs_html = "".join(ref(c, n, l, lb) for c, n, l, lb in refs)
    return (H +
     '  <section class="section">\n    <div class="wrap">\n' + sechead(s1e, s1h) +
     '      <div class="prose reveal">' + s1p + '</div>\n'
     '      <div class="callout reveal">' + note + '</div>\n    </div>\n  </section>\n\n'
     '  <section class="section warm">\n    <div class="wrap">\n' + sechead(s2e, s2h) +
     '      <div class="ref-list">\n' + refs_html + '      </div>\n    </div>\n  </section>\n\n' + cta_band(*cta, lang))

# ======================================================= ARTICLE TEMPLATE
# One template per language, written into news/ and blog/ so the relative
# paths are right. The Διαχείριση fills the data-a slots and saves the
# result as news/<slug>.html — the design stays here, the words stay there.
def article_head(lang, p, kind):
    U = UI[lang]
    return ('<!DOCTYPE html>\n<html lang="' + lang + '">\n\n<head>\n'
    '  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
    '  <title data-a="title-tag">' + U['brand'] + '</title>\n'
    '  <meta name="description" content="" data-a="desc">\n'
    '  <link rel="canonical" href="https://estia.live/" data-a="canonical">\n'
    '  <meta property="og:type" content="article">\n'
    '  <meta property="og:title" content="" data-a="og-title">\n'
    '  <meta property="og:description" content="" data-a="og-desc">\n'
    '  <meta property="og:image" content="" data-a="og-image">\n'
    '  <meta property="og:url" content="" data-a="og-url">\n'
    '  <meta name="twitter:card" content="summary_large_image">\n'
    '  <meta name="robots" content="index, follow" data-a="robots">\n'
    '  <link rel="icon" href="' + p + 'logo.svg" type="image/svg+xml">\n'
    '  <link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">\n'
    '  <link rel="stylesheet" href="' + p + 'styles.css?v=6">\n</head>\n\n<body>\n')


def article_template(lang, kind):
    """kind: 'news' | 'blog'. p is '../' (EL) or '../../' (EN)."""
    p = '../' if lang == 'el' else '../../'
    U = UI[lang]
    back = U['news'] if kind == 'news' else U['blog']
    all_label = ('Όλα τα νέα' if kind == 'news' else 'Όλα τα άρθρα') if lang == 'el' \
                else ('All news' if kind == 'news' else 'All articles')
    active = 'updates'
    html = article_head(lang, p, kind)
    html += nav(lang, p, active, kind)
    html += ('  <section class="section" style="padding-top:4rem;">\n'
             '    <div class="wrap" style="max-width:820px;">\n'
             '      <div class="sec-head reveal">\n'
             '        <p class="eyebrow" data-a="kicker">' + back + '</p>\n'
             '        <h1 class="h-xl" data-a="headline"></h1>\n'
             '        <p class="lead" data-a="dateline"></p>\n'
             '      </div>\n'
             '      <div class="article-hero reveal" data-a="hero"></div>\n'
             '      <div class="prose reveal" data-a="body"></div>\n'
             '      <div class="article-files reveal" data-a="files"></div>\n'
             '      <p style="margin-top:3rem;"><a href="' + p + kind + '.html" class="btn btn-ghost">&larr; '
             + all_label + '</a></p>\n'
             '    </div>\n  </section>\n\n')
    html += footer(lang, p)
    return html


def body_accessibility(lang):
    EL = lang == 'el'
    if EL:
        head_block = sechead('Προσβασιμότητα', 'Δήλωση <em>Προσβασιμότητας.</em>',
            'Θέλουμε ο ιστότοπος της ΕΣΤΙΑ να είναι εύχρηστος για όλους — ανεξάρτητα από τη συσκευή, την τεχνολογία ή τις ικανότητες του καθενός.')
        feats = ''.join([
          tick('Εργαλείο προσβασιμότητας σε κάθε σελίδα, με ρύθμιση μεγέθους κειμένου, λειτουργία υψηλής αντίθεσης και μείωση κίνησης.'),
          tick('Πλήρη πλοήγηση με το πληκτρολόγιο, με ορατή ένδειξη εστίασης και σύνδεσμο «Μετάβαση στο περιεχόμενο».'),
          tick('Αντιθέσεις χρωμάτων που πληρούν το επίπεδο AA.'),
          tick('Σεβασμό στη ρύθμιση του συστήματός σας για μειωμένη κίνηση.'),
          tick('Κείμενα σε καθαρή γλώσσα, με επαρκές μέγεθος και εναλλακτικό κείμενο στις εικόνες.'),
        ])
        body = ('      <div class="prose reveal">\n'
          '<h3>Η δέσμευσή μας</h3>'
          '<p>Σχεδιάζουμε και συντηρούμε αυτόν τον ιστότοπο ώστε να είναι προσβάσιμος σε όσο το δυνατόν περισσότερους ανθρώπους, συμπεριλαμβανομένων ατόμων με προβλήματα όρασης, ακοής, κινητικότητας ή αντίληψης. Για εμάς η προσβασιμότητα δεν είναι διεκπεραίωση· είναι κομμάτι του σκοπού μας, αφού απευθυνόμαστε κυρίως σε ανθρώπους άνω των 60.</p>'
          '<h3>Σε ποιο πρότυπο βασιζόμαστε</h3>'
          '<p>Στοχεύουμε στη συμμόρφωση με τις οδηγίες <strong>WCAG 2.1, επίπεδο AA</strong>, που αποτελούν και τη βάση του ευρωπαϊκού προτύπου <strong>EN 301 549</strong>. Ελέγχουμε τις σελίδες μας με αυτοματοποιημένα εργαλεία και με δοκιμές πλοήγησης από το πληκτρολόγιο.</p>'
          '<h3>Τι περιλαμβάνει ο ιστότοπος</h3>'
          '</div>\n'
          '      <ul class="ticks reveal">' + feats + '</ul>\n'
          '      <div class="prose reveal" style="margin-top:2.5rem;">\n'
          '<h3>Γνωστοί περιορισμοί</h3>'
          '<p>Παρά τις προσπάθειές μας, ορισμένα στοιχεία ενδέχεται να μην είναι ακόμη πλήρως προσβάσιμα — για παράδειγμα περιεχόμενο που ενσωματώνεται από τρίτες υπηρεσίες. Δουλεύουμε συνεχώς για τη βελτίωσή τους.</p>'
          '<h3>Επικοινωνία και ανατροφοδότηση</h3>'
          '<p>Αν συναντήσετε κάποιο εμπόδιο στη χρήση του ιστότοπου, θα θέλαμε πολύ να το μάθουμε. Στείλτε μας email στο <a href="mailto:estia.cohousing@gmail.com">estia.cohousing@gmail.com</a>, περιγράφοντας το πρόβλημα και, αν γίνεται, τη σελίδα και τη συσκευή που χρησιμοποιείτε. Θα σας απαντήσουμε το συντομότερο δυνατό και θα κάνουμε ό,τι μπορούμε για να το διορθώσουμε.</p>'
          '<p style="color:var(--muted);font-size:0.92rem;margin-top:2rem;">Τελευταία ενημέρωση: Δεκέμβριος 2026.</p>'
          '</div>\n')
    else:
        head_block = sechead('Accessibility', 'Accessibility <em>Statement.</em>',
            'We want the ESTIA website to be usable by everyone — whatever device, technology or ability you bring to it.')
        feats = ''.join([
          tick('An accessibility tool on every page, with text-size control, a high-contrast mode and reduced motion.'),
          tick('Full keyboard navigation, with a visible focus indicator and a “Skip to content” link.'),
          tick('Colour contrast that meets level AA.'),
          tick('Respect for your system’s reduced-motion setting.'),
          tick('Clear language, comfortable text sizes and alternative text on images.'),
        ])
        body = ('      <div class="prose reveal">\n'
          '<h3>Our commitment</h3>'
          '<p>We design and maintain this website so it can be used by as many people as possible, including people with visual, hearing, motor or cognitive difficulties. For us, accessibility is not a box to tick — it is part of our purpose, since we are here above all for people over 60.</p>'
          '<h3>The standard we follow</h3>'
          '<p>We aim to conform with the <strong>WCAG 2.1, level AA</strong> guidelines, which are also the basis of the European standard <strong>EN 301 549</strong>. We check our pages with automated tools and with keyboard-navigation testing.</p>'
          '<h3>What the site includes</h3>'
          '</div>\n'
          '      <ul class="ticks reveal">' + feats + '</ul>\n'
          '      <div class="prose reveal" style="margin-top:2.5rem;">\n'
          '<h3>Known limitations</h3>'
          '<p>Despite our efforts, some elements may not yet be fully accessible — for example content embedded from third-party services. We are continuously working to improve them.</p>'
          '<h3>Contact and feedback</h3>'
          '<p>If you run into any barrier while using the site, we would really like to hear about it. Email us at <a href="mailto:estia.cohousing@gmail.com">estia.cohousing@gmail.com</a>, describing the problem and, if you can, the page and device you were using. We will reply as soon as we can and do our best to fix it.</p>'
          '<p style="color:var(--muted);font-size:0.92rem;margin-top:2rem;">Last updated: December 2026.</p>'
          '</div>\n')
    return ('  <section class="section" style="padding-top:4rem;">\n'
            '    <div class="wrap" style="max-width:820px;">\n'
            + head_block + body +
            '    </div>\n  </section>\n\n')


# ============================================================ PAGE REGISTRY
PAGES = [
 ('index.html','home','', body_home,
  {'el':('ΕΣΤΙΑ — Ζούμε Μαζί · Συνεργατική Διαβίωση 60+ στην Αθήνα','Η ΕΣΤΙΑ φέρνει το μοντέλο senior cohousing στην Αθήνα: αυτόνομη συστέγαση για ανθρώπους 60+, με ιδιωτικό χώρο και μια δεμένη κοινότητα.'),
   'en':('ESTIA — Living Together · Senior Co-Living 60+ in Athens','ESTIA brings the senior cohousing model to Athens: independent co-living for people 60+, with private space and a close-knit community.')}),
 ('cohousing.html','cohousing','model', body_cohousing,
  {'el':('Το μοντέλο μας — ΕΣΤΙΑ · Συστέγαση / Co-Housing','Πώς λειτουργεί το μοντέλο της ΕΣΤΙΑ: ιδιωτικός χώρος 21 τ.μ. ανά άτομο με δικό σας μπάνιο και γραφείο, κοινόχρηστοι χώροι, κήπος και περισσότερα.'),
   'en':('Our Model — ESTIA · Co-Housing','How the ESTIA model works: 21 m² of private space per person with your own bathroom and study, shared areas, a garden and more.')}),
 ('technology.html','cohousing','technology', body_technology,
  {'el':('Τεχνολογία — ΕΣΤΙΑ','Η τεχνολογία της ΕΣΤΙΑ: έξυπνο σπίτι, βιωσιμότητα, αντιστοίχιση ανθρώπων με την κοινότητα και πλατφόρμα αναφοράς.'),
   'en':('Technology — ESTIA','The technology of ESTIA: smart home, sustainability, matching people to the right community, and a reporting platform.')}),
 ('membership.html','membership','', body_membership,
  {'el':('Γίνετε Μέλος — ΕΣΤΙΑ','Τα βήματα για να γίνετε μέλος της κοινότητας ΕΣΤΙΑ, και η δυνατότητα αξιοποίησης του προηγούμενου σπιτιού σας.'),
   'en':('Become a Member — ESTIA','The steps to join the ESTIA community, and the option to make your previous home work for you.')}),
 ('municipalities.html','municipalities','', body_municipalities,
  {'el':('Για Δήμους — ΕΣΤΙΑ','Συνεργασία με δήμους: διαθέτετε ακίνητο, εμείς το ανακαινίζουμε, και εξασφαλίζετε θέσεις για δικούς σας κατοίκους.'),
   'en':('For Municipalities — ESTIA','Partnership with municipalities: you provide a building, we renovate it, and you secure places for your own residents.')}),
 ('expats.html','expats','', body_expats,
  {'el':('Για κατοίκους εξωτερικού — ΕΣΤΙΑ','Συνταξιοδότηση στην Ελλάδα με την ΕΣΤΙΑ: έτοιμη κοινότητα και πλήρεις υπηρεσίες μετακόμισης — από την απόφαση μέχρι το κλειδί.'),
   'en':('For Expats/Retirees — ESTIA','Retire in Greece with ESTIA: a ready-made community and full relocation services — from your decision to the key.')}),
 ('about.html','about','aboutus', body_about,
  {'el':('Ποιοι Είμαστε — ΕΣΤΙΑ','Η ιστορία, οι αξίες και η ομάδα πίσω από την ΕΣΤΙΑ.'),
   'en':('About Us — ESTIA','The story, the values and the team behind ESTIA.')}),
 ('careers.html','about','careers', body_careers,
  {'el':('Καριέρα — ΕΣΤΙΑ','Ανοιχτές θέσεις εργασίας στην ΕΣΤΙΑ. Ελάτε να χτίσουμε μαζί το μέλλον της συνεργατικής διαβίωσης στην Ελλάδα.'),
   'en':('Careers — ESTIA','Open roles at ESTIA. Come build the future of co-living in Greece with us.')}),
 ('news.html','updates','news', body_news,
  {'el':('Νέα — ΕΣΤΙΑ','Τα νέα και οι ανακοινώσεις της ΕΣΤΙΑ.'),
   'en':('News — ESTIA','News and announcements from ESTIA.')}),
 ('blog.html','updates','blog', body_blog,
  {'el':('Blog — ΕΣΤΙΑ','Άρθρα και συμβουλές για τη ζωή σε κοινότητα και την τρίτη ηλικία.'),
   'en':('Blog — ESTIA','Articles and advice on community living and later life.')}),
 ('contact.html','contact','', body_contact,
  {'el':('Επικοινωνία — ΕΣΤΙΑ','Επικοινωνήστε με την ΕΣΤΙΑ — συμπληρώστε τη φόρμα και θα σας καλέσουμε.'),
   'en':('Contact — ESTIA','Get in touch with ESTIA — fill in the form and we will call you.')}),
 ('history.html','cohousing','history', body_history,
  {'el':('Ιστορία του Cohousing — ΕΣΤΙΑ','Η ιστορία του Cohousing — από τη Δανία του 1972 μέχρι τις σύγχρονες κοινότητες.'),
   'en':('History of Cohousing — ESTIA','The history of Cohousing — from 1972 Denmark to modern communities.')}),
 ('research.html','cohousing','research', body_research,
  {'el':('Έρευνες & Τεκμηρίωση — ΕΣΤΙΑ','Τι δείχνουν οι διεθνείς επιστημονικές μελέτες για το Senior Cohousing, με τις πηγές.'),
   'en':('Research & Evidence — ESTIA','What the international scientific studies show about Senior Cohousing, with the sources.')}),
 ('accessibility.html','','', body_accessibility,
  {'el':('Δήλωση Προσβασιμότητας — ΕΣΤΙΑ','Η δέσμευσή μας για έναν προσβάσιμο ιστότοπο: συμμόρφωση με WCAG 2.1 AA / EN 301 549, εργαλείο προσβασιμότητας και πώς να επικοινωνήσετε μαζί μας.'),
   'en':('Accessibility Statement — ESTIA','Our commitment to an accessible website: WCAG 2.1 AA / EN 301 549 conformance, an accessibility tool, and how to reach us.')}),
]

# ============================================================ BUILD
# Every page is generated, then marked with data-t keys, then refilled from
# content.json. That last step is what makes a redesign safe: whatever was
# written through the Διαχείριση survives, because it is applied AFTER the
# new design is built.
def build():
    content = _content.load()
    design = {'version': 1,
              'pages': [n for n, _a, _s, _b, _m in PAGES],
              'text': {'el': {}, 'en': {}},
              'images': {'el': {}, 'en': {}},
              'kind': {},
              'lists': {'el': {}, 'en': {}},
              'meta': {'el': {}, 'en': {}}}
    for lang in ('el', 'en'):
        p = '' if lang == 'el' else '../'
        outdir = ROOT if lang == 'el' else os.path.join(ROOT, 'en')
        os.makedirs(outdir, exist_ok=True)
        for name, active, sub, builder, meta in PAGES:
            CURRENT[0] = name
            title, desc = meta[lang]
            page = name[:-5]
            html = head(lang, p, title, desc) + nav(lang, p, active, sub) + builder(lang) + footer(lang, p)
            html = _content.annotate(html, page)

            # record the design's own copy, so the Διαχείριση can offer
            # "επαναφορά στο αρχικό" and show ΕΛ/EN side by side
            for k, v in _content.extract(html).items():
                if isinstance(v, dict) and 'src' in v:
                    src = v['src'][3:] if v['src'].startswith('../') else v['src']
                    design['images'][lang][k] = {'src': src, 'alt': v.get('alt', '')}
                else:
                    design['text'][lang][k] = v
            for k, kind in _content.kinds(html).items():
                design['kind'][k] = kind
            for k, inner in _content.lists(html).items():
                design['lists'][lang][k] = inner
            design['meta'][lang][page] = {'title': title, 'desc': desc}

            html = _content.refill(html, _content.values_for(content, lang, p))

            # Οι κάρτες των άρθρων μπαίνουν ΤΕΛΕΥΤΑΙΕΣ, μετά τη σήμανση:
            # έτσι δεν παίρνουν κλειδιά data-t (τα άρθρα τα επεξεργάζεται ο
            # δικός τους επεξεργαστής) και το design.json κρατά τα αρχικά
            # placeholders, ώστε η σελίδα να γυρίζει εκεί αν αδειάσει.
            html = _content.render_lists(html, lang, content, p)

            with open(os.path.join(outdir, name), 'w', encoding='utf-8') as f:
                f.write(html)
            print('wrote', lang, name, len(html))
    for lang in ('el', 'en'):
        for kind in ('news', 'blog'):
            d = os.path.join(ROOT, kind) if lang == 'el' else os.path.join(ROOT, 'en', kind)
            os.makedirs(d, exist_ok=True)
            CURRENT[0] = kind + '.html'
            with open(os.path.join(d, '_template.html'), 'w', encoding='utf-8') as f:
                f.write(article_template(lang, kind))
            print('wrote', lang, kind + '/_template.html')
    _content.save_design(design)
    print('wrote design.json  (%d keys x2 languages)' % len(design['text']['el']))
    print('DONE')


if __name__ == '__main__':
    build()
