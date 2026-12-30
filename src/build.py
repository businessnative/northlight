# -*- coding: utf-8 -*-
"""Northlight – static site generator. One content module (content.py), one stylesheet, plain JavaScript.
usage: cd src && python3 build.py            → out/northlight/
Pages are plain HTML with relative links, so out/northlight opens from disk and deploys to any static host."""
import html, json, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(__file__))
import content as C

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
DST = os.path.join(ROOT, "out", "northlight")
FONTS = [("Fraunces", "fraunces", [(400, "normal"), (400, "italic"), (500, "normal")]),
         ("Manrope", "manrope", [(400, "normal"), (500, "normal"), (600, "normal"), (700, "normal")])]
THEME = "#E3E7EC"
SHOW_DEMO_NOTE = True     # the footer says the practice is fictional; switch off only for a real client's content
e = html.escape


def paras(items):
    return "\n".join(f"<p>{t}</p>" for t in items)


# ---------- brand mark: a ring with a point of light at its top – the north point of a compass. Round and quiet;
# on hover the point glows.
FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#1B2A41"/>'
           '<text x="32" y="45" text-anchor="middle" font-family="Georgia,serif" font-size="38" font-weight="600" fill="#F4F6F8">N</text></svg>')


def brand(cls="brand"):
    return f'<a class="{cls}" href="@@index.html" aria-label="{C.BRAND} – főoldal"><span>{C.BRAND}</span></a>'


# ---------- icons: two-tone line drawings (i-a ink, i-b accent). Each one shows what the programme is about and
# moves by its own meaning on hover (theme.css). pathLength="1" lets them draw in on scroll; --k orders the strokes.
def _p(d, cls, k=0):
    return f'<path class="{cls}" pathLength="1" style="--k:{k}" d="{d}"/>'


def _c(cx, cy, r, cls, k=0):
    return f'<circle class="{cls}" pathLength="1" style="--k:{k}" cx="{cx}" cy="{cy}" r="{r}"/>'


def _ic_uj_vezeto():
    # a calendar page; on hover the rings lift and the tick is drawn again: the first hundred days, one by one
    return (_p("M12 18h40v36H12z", "i-a", 0) + _p("M12 28h40", "i-a", 1)
            + f'<g class="nv-ring">{_p("M22 12v10", "i-a", 1)}{_p("M42 12v10", "i-a", 1)}</g>'
            + _p("M23 41l6 6 12-13", "i-b nv-tick", 2))


def _ic_karrier():
    # steps up to a door; on hover the door opens
    return (_p("M8 54h12V44h12V34h12", "i-a", 0) + _p("M44 54V14h12v40", "i-a", 1) + _p("M4 54h56", "i-a", 1)
            + f'<g class="kr-door">{_p("M44 14l8 4v32l-8 4", "i-b", 2)}</g>' + _c(49.5, 35, 1.2, "i-b", 3))


def _ic_vezetoi():
    # a ridge with a flag on the summit; on hover the flag rises and waves
    return (_p("M4 54l17-24 8 10 9-14 22 28z", "i-a", 0)
            + f'<g class="vz-flag">{_p("M38 26V8", "i-b", 1)}{_p("M38 9h12l-3.5 4.5L50 18H38", "i-b vz-cloth", 2)}</g>')


def _ic_csapat():
    # three people joined by one line; on hover they move closer and the shared line fills in
    return (f'<path class="i-f cs-tri" d="M32 22L17 44h30z"/>' + _p("M32 22L17 44h30z", "i-b cs-link", 3)
            + f'<g class="cs-n1">{_c(32, 16, 6, "i-a", 0)}</g><g class="cs-n2">{_c(14, 47, 6, "i-a", 1)}</g>'
            f'<g class="cs-n3">{_c(50, 47, 6, "i-a", 2)}</g>')


def _ic_egy_alkalom():
    # a clock face; on hover the hand sweeps ninety minutes
    return (_c(32, 34, 21, "i-a", 0) + _p("M32 9V5M27 5h10", "i-a", 1)
            + f'<g class="ea-hand">{_p("M32 34V20", "i-b", 2)}</g>' + _p("M32 34h9", "i-a", 2)
            + '<circle class="i-d" cx="32" cy="34" r="2.2"/>')


def _ic_tapasztalat():
    # a briefcase; on hover the handle lifts
    return (_p("M8 24h48v28H8z", "i-a", 0) + _p("M8 36h48", "i-b", 1) + _p("M28 34v5h8v-5", "i-b", 2)
            + f'<g class="tp-handle">{_p("M24 24v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6", "i-a", 1)}</g>')


def _ic_keret():
    # a written agreement: a page with lines and a signature tick; on hover the tick is signed again
    return (_p("M16 8h22l10 10v38H16z", "i-a", 0) + _p("M38 8v10h10", "i-a", 1)
            + _p("M23 27h18M23 34h18M23 41h10", "i-a", 1) + _p("M33 49l4 4 9-10", "i-b kf-tick", 2))


def _ic_diszkrecio():
    # a padlock; on hover the shackle closes
    return (_p("M14 30h36v26H14z", "i-a", 0) + f'<g class="ds-sh">{_p("M22 30v-8a10 10 0 0 1 20 0v8", "i-b", 1)}</g>'
            + _c(32, 41, 3, "i-a", 2) + _p("M32 44v5", "i-a", 2))


def _ic_lepes():
    # a path of small steps towards a marker; on hover the steps light up one after another
    return (_p("M6 52c10 0 14-8 20-14s12-12 22-12", "i-a", 0)
            + "".join(f'<g class="lp lp{i}">{_c(x, y, 2.6, "i-b", 1)}</g>'
                      for i, (x, y) in enumerate([(12, 51), (22, 44), (31, 34), (41, 27)]))
            + _p("M50 26V10M50 11h9l-2.5 3.5L59 18h-9", "i-a", 2))


ICONS = {"uj-vezeto": _ic_uj_vezeto, "karrier": _ic_karrier, "vezetoi": _ic_vezetoi, "csapat": _ic_csapat,
         "egy-alkalom": _ic_egy_alkalom, "tapasztalat": _ic_tapasztalat, "keret": _ic_keret,
         "diszkrecio": _ic_diszkrecio, "lepes": _ic_lepes}
PILLAR_ICONS = ["tapasztalat", "keret", "diszkrecio", "lepes"]


def svg_icon(key):
    return (f'<svg class="ic ic--{key}" viewBox="0 0 64 64" width="64" height="64" aria-hidden="true" focusable="false">'
            f'{ICONS[key]()}</svg>')


def icon(key):
    return f'<span class="ic-tile">{svg_icon(key)}</span>'


# ---------- photos ----------
PHOTOS = {   # src/img/*.webp
    "hero": ("hero.webp", f"{C.COACH} coach portréja egy világos műteremben", 1200, 1500),
    "listening": ("listening.webp", f"{C.COACH} egy asztalnál ülve figyel a beszélgetőtársára", 1200, 1500),
    "session": ("session.webp", f"{C.COACH} egy asztalnál, kávé mellett figyelmesen hallgatja a vele szemben ülő beszélgetőtársát", 1500, 1000),
    "notes": ("notes.webp", f"{C.COACH} egy ablak melletti asztalnál jegyzetel", 1500, 1000),
    "walk": ("walk.webp", "Két ember beszélgetve sétál egy folyóparti fasorban", 1500, 1000),
}


def photo(key, cls="", lazy=True, prio=False):
    fn, alt, w, h = PHOTOS[key]
    attr = ' fetchpriority="high"' if prio else (' loading="lazy"' if lazy else "")
    if not os.path.exists(os.path.join(SRC, "img", fn)):
        return f'<figure class="photo photo--{key} is-empty {cls}"><figcaption>Fotó helye</figcaption></figure>'
    return (f'<figure class="photo photo--{key} {cls}">\n<img src="@@assets/img/{fn}" alt="{alt}" '
            f'width="{w}" height="{h}" decoding="async"{attr}>\n</figure>')


# ---------- shared blocks ----------
def actions(primary="Kérj ismerkedő beszélgetést", ghost=("folyamat.html", "Hogyan dolgozunk?")):
    s = f'<div class="actions"><a class="btn btn--primary" href="@@kapcsolat.html">{primary}</a>'
    if ghost:
        s += f'<a class="btn btn--ghost" href="@@{ghost[0]}">{ghost[1]}</a>'
    return s + "</div>"


def lines(items):
    return " ".join(f'<span class="ln ln-{i}"><span>{w}</span></span>' for i, w in items)


def programs_grid():
    items = []
    for key, name, tag, *_ in C.PROGRAMS:
        items.append(f'<li><a class="prg" href="@@programok.html#{key}">{icon(key)}'
                     f'<h3 class="prg-name">{name}</h3><p class="prg-tag">{tag}</p></a></li>')
    return '<ul class="prg-list">\n' + "\n".join(items) + "\n</ul>"


def steps(items):
    return '<ol class="steps">\n' + "\n".join(
        f'<li class="step"><h3 class="step-title">{t}</h3><p>{d}</p></li>' for t, d in items) + "\n</ol>"


def faq_items(idx=None, h="h3"):
    out = []
    for i, (q, a) in enumerate(C.FAQ):
        if idx is not None and i not in idx:
            continue
        out.append(f'<details class="qa"><summary><{h} class="qa-q">{q}</{h}><span class="qa-icon" aria-hidden="true"></span>'
                   f'</summary><div class="qa-body"><p>{a}</p></div></details>')
    return '<div class="qa-list">\n' + "\n".join(out) + "\n</div>"


def cta(title="Kezdjük egy beszélgetéssel.",
        text="Az ismerkedő beszélgetés 30 perces, díjmentes, és semmire nem kötelez. Hozd el, ami most foglalkoztat, és együtt megnézzük, tudok-e segíteni."):
    return f"""<section class="section s-cta">
<div class="wrap">
<div class="cta-box">
<p class="eyebrow">Következő lépés</p>
<h2>{title}</h2>
<p>{text}</p>
{actions(ghost=None)}
</div>
</div>
</section>"""


def page_head(title, lede="", eyebrow=""):
    ey = f'<p class="eyebrow">{eyebrow}</p>\n' if eyebrow else ""
    l = f'\n<p class="lede">{lede}</p>' if lede else ""
    return (f'<header class="page-head">\n<div class="wrap">\n{ey}<h1>{title}</h1>{l}\n'
            '</div>\n</header>')


# ---------- pages ----------
def p_home():
    names = {k: n for k, n, *_ in C.PROGRAMS}
    sit = "\n".join(f'<li><a class="sit" href="@@programok.html#{k}"><span class="sit-n" aria-hidden="true">{i:02d}</span>'
                    f'<span class="sit-text">{s}</span><span class="sit-go">{names[k]}</span></a></li>'
                    for i, (s, k) in enumerate(C.SITUATIONS, 1))
    pillars = "\n".join(f'<li class="pillar">{svg_icon(PILLAR_ICONS[i])}<h3>{t}</h3><p>{d}</p></li>'
                        for i, (t, d) in enumerate(C.PILLARS))
    return f"""<section class="hero">
<div class="wrap hero-grid">
<div class="hero-text">
<p class="eyebrow">{C.HERO_EYEBROW}</p>
<h1>{lines(C.HERO_LINES)}</h1>
<p class="hero-sub">{C.HERO_SUB}</p>
{actions()}
</div>
<div class="hero-photo">
{photo("hero", lazy=False, prio=True)}
</div>
</div>
</section>

<section class="section s-situations">
<div class="wrap">
<div class="sit-head">
<p class="eyebrow">{C.SITUATIONS_LEAD}</p>
<h2>{C.SITUATIONS_TITLE}</h2>
{f'<p class="sit-close">{C.SITUATIONS_CLOSE}</p>' if C.SITUATIONS_CLOSE else ""}
</div>
<ul class="sit-list">
{sit}
</ul>
</div>
</section>

<section class="section s-programs">
<div class="wrap">
<div class="sec-head">
<p class="eyebrow">Programok</p>
<h2>Miben tudok segíteni?</h2>
</div>
{programs_grid()}
</div>
</section>

<section class="section s-intro">
<div class="wrap intro-grid">
{photo("listening", "intro-photo")}
<div class="intro-body">
<p class="eyebrow">Rólam röviden</p>
<p class="statement" data-words>{C.INTRO_LEAD}</p>
<div class="prose">
{paras(C.INTRO)}
<p><a class="link" href="@@rolam.html">Bővebben rólam</a></p>
</div>
</div>
</div>
</section>

<section class="section s-steps">
<div class="wrap">
<div class="steps-head">
<p class="eyebrow">Folyamat</p>
<h2>Hogyan dolgozunk?</h2>
</div>
{steps(C.STEPS_SHORT)}
<p class="more"><a class="link" href="@@folyamat.html">A folyamat részletesen</a></p>
</div>
</section>

<section class="section s-pillars">
<div class="wrap">
<div class="pillars-head">
<p class="eyebrow">{C.PILLARS_LEAD}</p>
<h2>{C.PILLARS_TITLE}</h2>
</div>
<ul class="pillars">
{pillars}
</ul>
</div>
</section>

<section class="section s-quote">
<div class="wrap quote-grid">
{photo("session", "quote-photo")}
<figure class="quote">
<blockquote><p data-words>{C.QUOTE}</p></blockquote>
<figcaption>{C.COACH}</figcaption>
</figure>
</div>
</section>

<section class="section s-faq">
<div class="wrap">
<div class="sec-head">
<p class="eyebrow">Kérdések</p>
<h2>Amit gyakran kérdeznek</h2>
</div>
<div class="faq-col">
{faq_items(C.FAQ_HOME)}
<p class="more"><a class="link" href="@@kerdesek.html">Minden kérdés és válasz</a></p>
</div>
</div>
</section>

{cta()}"""


def p_rolam():
    values = [
        ("Te gondolkodsz, én kérdezek", "A beszélgetésben te gondolkodsz hangosan, én figyelek. Ha egy témában van "
         "tapasztalatom, és kéred, szívesen megosztom veled."),
        ("Egyenesen beszélek", "Ha észreveszek valamit, ami fontos lehet, megmondom. Tapintatosan, de kertelés nélkül."),
        ("Ismerem a határaimat", "A coaching nem terápia. Ha úgy látom, hogy más jobban tudna segíteni, nyíltan "
         "jelzem, és segítek megtalálni."),
    ]
    vals = "\n".join(f'<li class="value"><h3>{t}</h3><p>{d}</p></li>' for t, d in values)
    return f"""{page_head("Vámos Gergely vagyok.", "Vezetői és karriercoach. Tizenöt év vezetői munka után ma azokkal dolgozom, akik most állnak ott, ahol egykor én is álltam.", "Rólam")}

<section class="section s-person">
<div class="wrap person">
{photo("hero", "person-photo", lazy=False)}
<div class="person-text">
<h2>Honnan jövök</h2>
<div class="prose">
<p>Mérnökként kezdtem, és huszonnyolc évesen lettem először csapatvezető. Azt hittem, a jó vezető mindig tudja a választ. Hamar rájöttem, hogy fontosabb jól kérdezni – magamtól is.</p>
<p>A következő években szoftverfejlesztő csapatokat, majd egy teljes üzletágat vezettem. Volt, hogy egy év alatt megkétszereztük a létszámot, és volt, hogy embereket kellett elbocsátanom. Mindkettőből többet tanultam, mint bármelyik tréningből.</p>
<p>Negyvenévesen, egy átszervezés után hónapokig nem tudtam, akarom-e még ugyanezt csinálni. Akkor kértem először coach segítségét. Meglepett, hogy tanács helyett kérdéseket kaptam, és időt, hogy végiggondoljam a saját válaszaimat. Pár évvel később döntöttem úgy, hogy coachként folytatom. Azóta azokkal dolgozom, akik új szerepbe lépnek, irányt váltanak, vagy a mostani munkájukat szeretnék még jobban végezni.</p>
</div>
<h3 class="name-note-title">Miért Northlight?</h3>
<p class="name-note">A festők az északra néző műtermet szeretik. Oda egész nap egyenletes, vakítás nélküli fény jut be, amely mindent a valódi színében mutat. Egy jó coachingbeszélgetés is ilyen nyugodt fényt ad, és segít tisztábban látni azt, ami már ott van.</p>
</div>
</div>
</section>

<section class="section s-values">
<div class="wrap">
<div class="sec-head">
<p class="eyebrow">Ahogy dolgozom</p>
<h2>Három dolog, amiben biztos lehetsz</h2>
</div>
<ul class="values">
{vals}
</ul>
</div>
</section>

<section class="section s-walk">
<div class="wrap walk-grid">
<div class="walk-text">
<h2>Néha sétálva könnyebb.</h2>
<p>Ha szeretnéd, egy-egy alkalmat a szabadban is tarthatunk, például a Duna-parton vagy a Margitszigeten. Séta közben sokan a nehéz kérdésekről is szívesebben beszélnek.</p>
</div>
{photo("walk", "walk-photo")}
</div>
</section>

{cta("Kezdjük egy beszélgetéssel.")}"""


def p_programok():
    arts = []
    for key, name, tag, body, facts in C.PROGRAMS:
        fx = "\n".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
        arts.append(f"""<article class="program" id="{key}">
<div class="program-head">{icon(key)}
<h2>{name}</h2>
<p class="program-tag">{tag}</p>
</div>
<div class="program-body">
<div class="prose">
{paras(body)}
</div>
<dl class="facts">
{fx}
</dl>
</div>
</article>""")
    jump = "\n".join(f'<li><a href="#{k}">{n}</a></li>' for k, n, *_ in C.PROGRAMS)
    return f"""{page_head("Programok", "Egyéni folyamatok vezetőknek és szakembereknek, csapatcoaching cégeknek és egy önálló beszélgetés, ha egyetlen kérdés foglalkoztat.", "Miben tudok segíteni?")}

<section class="section s-programlist">
<div class="wrap">
<nav class="jump" aria-label="Programok">
<ul>
{jump}
</ul>
</nav>
{chr(10).join(arts)}
</div>
</section>

{cta("Nem tudod, melyik illik hozzád?", "Az ismerkedő beszélgetésen együtt megnézzük. Ha egyik sem jó neked, azt is őszintén megmondom.")}"""


def p_folyamat():
    rules = [
        ("Titoktartás", "Amit elmondasz, köztünk marad. Kivétel csak az, amiben előre, írásban megállapodunk."),
        ("Önkéntesség", "Bármikor megállhatsz. A folyamat irányát te határozod meg."),
        ("Saját döntés", "A döntés mindig a tiéd. Én abban segítek, hogy jól átgondold."),
        ("Átláthatóság", "A díjat, a ritmust és a szabályokat az elején rögzítjük."),
    ]
    rl = "\n".join(f'<div class="rule"><dt>{t}</dt><dd>{d}</dd></div>' for t, d in rules)
    return f"""{page_head("Hogyan dolgozunk?", "Az első beszélgetéstől a visszatekintésig így halad egy coachingfolyamat, és ezek a szabályai.", "Folyamat")}

<section class="section s-steps s-steps--full">
<div class="wrap">
<div class="steps-head">
<p class="eyebrow">Lépésről lépésre</p>
<h2>A folyamat öt szakasza</h2>
</div>
{steps(C.STEPS_FULL)}
</div>
</section>

<section class="section s-rules">
<div class="wrap">
<div class="sec-head">
<p class="eyebrow">Játékszabályok</p>
<h2>Amiben az elején megállapodunk</h2>
</div>
<dl class="rules">
{rl}
</dl>
</div>
</section>

<section class="section s-notes">
<div class="wrap notes">
<div class="note note--dark">
<h2>Céges megrendelésnél</h2>
<p>Ha a munkáltatód fizeti a coachingot, az elején hármasban egyeztetünk a célokról. A beszélgetések tartalma akkor is köztünk marad. A cég csak azt tudja meg, amiben előre, írásban megállapodtunk.</p>
</div>
<div class="note">
<h2>Online vagy személyesen</h2>
<p>Az alkalmak lehetnek személyesen Budapesten vagy online. A kettő keverhető is, ahogy neked kényelmesebb.</p>
</div>
</div>
</section>

{cta()}"""


def p_arak():
    groups = []
    for title, rows in C.FEES:
        r = "\n".join(f'<div class="fee"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows)
        groups.append(f'<div class="fee-group"><h2>{title}</h2>\n<dl class="fees">\n{r}\n</dl></div>')
    return f"""{page_head("Árak", "Előre ismert díjak, rejtett tételek nélkül. A programok két részletben is fizethetők.", "Díjak")}

<section class="section s-fees">
<div class="wrap">
{chr(10).join(groups)}
<p class="fee-note">{C.FEES_NOTE}</p>
</div>
</section>

{cta("Kérdésed van az árakról?", "Az ismerkedő beszélgetésen erről is beszélhetünk. Céges megrendelésnél egyedi ajánlatot küldök.")}"""


def p_kapcsolat():
    d = C.DEMO
    opts = "\n".join(f"<option>{t}</option>" for t in C.FORM_TOPICS)
    return f"""{page_head("Írj nekem.", "Pár mondat elég arról, mi foglalkoztat. Két munkanapon belül válaszolok, és egyeztetünk egy időpontot az ismerkedő beszélgetésre.", "Kapcsolat")}

<section class="section s-contact">
<div class="wrap contact">
<div class="contact-info">
<h2>Elérhetőség</h2>
<dl class="contact-list">
<div><dt>Telefon</dt><dd><span data-minta>{d["tel"]}</span></dd></div>
<div><dt>E-mail</dt><dd><span data-minta>{d["mail"]}</span></dd></div>
<div><dt>Helyszín</dt><dd><span data-minta>{d["place"]}</span></dd></div>
</dl>
<p class="contact-privacy">Az üzenetbe nem kell részleteket írnod. Azokat az első beszélgetésen, négyszemközt beszéljük meg.</p>
</div>
<div class="contact-form">
<h2>Üzenet</h2>
<form id="kapcsolat-urlap" novalidate>
<p class="form-hint">A csillaggal (*) jelölt mezők kitöltése kötelező.</p>
<div class="field"><label for="f-nev">Név *</label><input id="f-nev" name="nev" type="text" autocomplete="name" required aria-describedby="e-nev"><p class="field-error" id="e-nev" hidden>Add meg a nevedet.</p></div>
<div class="field"><label for="f-email">E-mail-cím *</label><input id="f-email" name="email" type="email" autocomplete="email" required aria-describedby="e-email"><p class="field-error" id="e-email" hidden>Adj meg egy érvényes e-mail-címet.</p></div>
<div class="field"><label for="f-tel">Telefonszám</label><input id="f-tel" name="telefon" type="tel" autocomplete="tel"></div>
<div class="field"><label for="f-tema">Mi érdekel?</label><select id="f-tema" name="tema"><option value="">Válassz…</option>
{opts}
</select></div>
<div class="field"><label for="f-uzenet">Üzenet</label><textarea id="f-uzenet" name="uzenet" rows="5"></textarea></div>
<div class="field field--check"><input id="f-adat" name="adatkezeles" type="checkbox" required aria-describedby="e-adat"><label for="f-adat">Elolvastam és elfogadom az <a href="@@adatvedelem.html">adatkezelési tájékoztatót</a>. *</label><p class="field-error" id="e-adat" hidden>A küldéshez fogadd el az adatkezelési tájékoztatót.</p></div>
<button class="btn btn--primary" type="submit">Üzenet küldése</button>
</form>
<div class="form-done" id="urlap-kesz" hidden tabindex="-1" role="status">
<h3>Ez egy bemutatóoldal</h3>
<p>Az űrlap nincs bekötve, ezért az üzenet nem ment el.</p>
</div>
</div>
</div>
</section>"""


def p_kerdesek():
    return f"""{page_head("Kérdések", "Rövid válaszok arra, amit az első beszélgetés előtt a legtöbben kérdeznek.", "GYIK")}

<section class="section s-faq s-faq--full">
<div class="wrap">
<div class="faq-col">
{faq_items(h="h2")}
</div>
<nav class="faq-aside" aria-label="Kapcsolódó oldalak">
<p class="faq-aside-title">Részletesen</p>
<ul>
<li><a href="@@folyamat.html">Hogyan dolgozunk?</a></li>
<li><a href="@@programok.html">Programok</a></li>
<li><a href="@@arak.html">Árak</a></li>
<li><a href="@@jegyzetek.html">Jegyzetek</a></li>
</ul>
</nav>
</div>
</section>

{cta("Nem találtad meg a választ?", "Kérdezz bátran az ismerkedő beszélgetésen. Harminc perc, díjmentes, és semmire nem kötelez.")}"""


def p_jegyzetek():
    cards = []
    for href, title, teaser, ready in C.ARTICLES:
        if ready:
            cards.append(f'<li class="card-feature"><a class="card" href="@@{href}">{photo("notes", "card-photo")}'
                         f'<div class="card-text"><h2 class="card-title">{title}</h2><p>{teaser}</p>'
                         f'<span class="card-more">Elolvasom</span></div></a></li>')
        else:
            cards.append(f'<li><div class="card card--soon"><h2 class="card-title">{title}</h2><p>{teaser}</p>'
                         f'<span class="card-more">Hamarosan</span></div></li>')
    return f"""{page_head("Jegyzetek", "Rövid, gyakorlati írások vezetésről, döntésekről és pályaváltásról.", "Blog")}

<section class="section s-cards">
<div class="wrap">
<ul class="cards">
{chr(10).join(cards)}
</ul>
</div>
</section>

{cta()}"""


def p_cikk():
    href, title, *_ = C.ARTICLES[0]
    return f"""<article class="article">
<header class="page-head page-head--article"><div class="wrap">
<p class="crumb"><a href="@@jegyzetek.html">Jegyzetek</a></p>
<h1>{title}</h1>
<p class="lede">{C.ARTICLE_LEDE}</p>
<p class="byline">{C.COACH} · olvasási idő: 2 perc</p>
</div></header>
<div class="wrap">
<div class="article-body prose">
{C.ARTICLE_BODY.strip()}
</div>
</div>
</article>

{cta()}"""


def _legal_list(rows):
    return '<dl class="legal-list">\n' + "\n".join(f"<div><dt>{k}</dt><dd><span data-minta>{v}</span></dd></div>"
                                                     for k, v in rows) + "\n</dl>"


def p_impresszum():
    d = C.DEMO
    return f"""{page_head("Impresszum", "Bemutatóoldal. Az alábbi adatok kitaláltak.", "Jogi adatok")}

<section class="section s-legal">
<div class="wrap legal prose">
<h2>A szolgáltató adatai</h2>
{_legal_list([("Név", d["company"]), ("Székhely", d["seat"]), ("E-mail-cím", d["mail"]), ("Telefonszám", d["tel"]),
              ("Cégjegyzékszám", d["reg"]), ("Adószám", d["tax"])])}
<h2>Tárhelyszolgáltató</h2>
{_legal_list([("Név és székhely", d["host"])])}
</div>
</section>"""


def p_adat():
    d = C.DEMO
    return f"""{page_head("Adatkezelési tájékoztató", "Bemutatóoldal. A tájékoztató szerkezetét mutatja, az adatok kitaláltak.", "Jogi adatok")}

<section class="section s-legal">
<div class="wrap legal prose">
<h2>Az adatkezelő</h2>
<p><span data-minta>{d["company"]}, {d["seat"]}, {d["mail"]}</span></p>
<h2>Milyen adatokat kezelek?</h2>
<p>A kapcsolatfelvételi űrlapon megadott adatokat: a nevedet, az e-mail-címedet, a telefonszámodat (ha megadod), a kiválasztott témát és az üzenet szövegét.</p>
<h2>Mi az adatkezelés célja?</h2>
<p>A kapcsolatfelvétel és a megkeresés megválaszolása.</p>
<h2>Mi az adatkezelés jogalapja?</h2>
<p>A hozzájárulásod (GDPR 6. cikk (1) bekezdés a) pont).</p>
<h2>Meddig őrzöm meg az adatokat?</h2>
<p>A megkeresés lezárása után legfeljebb egy évig.</p>
<h2>Kik férhetnek hozzá?</h2>
<p>Az adatkezelő és az igénybe vett adatfeldolgozó (tárhelyszolgáltató): <span data-minta>{d["host"]}</span></p>
<h2>A jogaid</h2>
<p>Kérheted az adataidhoz való hozzáférést, azok helyesbítését, törlését vagy kezelésének korlátozását, és tiltakozhatsz az adatkezelés ellen. Panasszal a Nemzeti Adatvédelmi és Információszabadság Hatósághoz (naih.hu) fordulhatsz.</p>
<h2>Sütik</h2>
<p>Az oldal nem használ sem követő sütiket, sem látogatáselemző eszközt.</p>
</div>
</section>"""


def p_404():
    return """<section class="section s-404">
<div class="wrap">
<p class="eyebrow">404</p>
<h1>Ezt az oldalt nem találom.</h1>
<p>Lehet, hogy elköltözött, vagy elírás került a címbe. A főoldalról mindenhová eljutsz.</p>
<div class="actions"><a class="btn btn--primary" href="@@index.html">Vissza a főoldalra</a><a class="btn btn--ghost" href="@@kapcsolat.html">Kapcsolat</a></div>
</div>
</section>"""


T = f" – {C.BRAND}"
PAGES = [
    ("index.html", "home", f"{C.BRAND} – vezetői és karriercoaching", C.META_DEFAULT, p_home),
    ("rolam.html", "rolam", "Rólam" + T, f"{C.COACH} vezetői és karriercoach bemutatkozása.", p_rolam),
    ("programok.html", "programok", "Programok" + T,
     "Az első 90 nap vezetőként, karrier- és irányváltás, vezetői coaching, csapatcoaching és gondolkodótárs egy alkalomra.", p_programok),
    ("folyamat.html", "folyamat", "Hogyan dolgozunk?" + T,
     "A coachingfolyamat lépései az ismerkedő beszélgetéstől a visszatekintésig, és a közös szabályok.", p_folyamat),
    ("arak.html", "arak", "Árak" + T, "A coachingprogramok és az egyéni alkalmak díjai.", p_arak),
    ("kerdesek.html", "kerdesek", "Kérdések" + T,
     "Válaszok a coachingról: miben különbözik a tanácsadástól és a terápiától, meddig tart, lehet-e online.", p_kerdesek),
    ("jegyzetek.html", "jegyzetek", "Jegyzetek" + T, "Rövid írások vezetésről, döntésekről és pályaváltásról.", p_jegyzetek),
    (C.ARTICLES[0][0], "cikk", C.ARTICLES[0][1] + T, C.ARTICLE_LEDE, p_cikk),
    ("kapcsolat.html", "kapcsolat", "Kapcsolat" + T, "Írj, és egyeztetünk egy díjmentes ismerkedő beszélgetést.", p_kapcsolat),
    ("impresszum.html", "impresszum", "Impresszum" + T, "A szolgáltató adatai.", p_impresszum),
    ("adatvedelem.html", "adatvedelem", "Adatkezelési tájékoztató" + T,
     "Tájékoztató a kapcsolatfelvétel során megadott személyes adatok kezeléséről.", p_adat),
    ("404.html", "p404", "Az oldal nem található" + T, "A keresett oldal nem található.", p_404),
]
NAV_ACTIVE = {"cikk": "jegyzetek.html"}


def header(path, key):
    cur = NAV_ACTIVE.get(key, path)
    links = "\n".join(f'<li><a href="@@{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == cur else ""}>{l}</a></li>'
                      for h, l in C.NAV)
    ac = ' aria-current="page"' if cur == "kapcsolat.html" else ""
    return f"""<header class="site-header" id="fejlec">
<div class="wrap header-in">
{brand()}
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="fomenu"><span class="nav-toggle-label">Menü</span><span class="nav-toggle-bars" aria-hidden="true"></span></button>
<nav class="nav" id="fomenu" aria-label="Főmenü">
<ul>
{links}
</ul>
<a class="btn btn--primary nav-cta" href="@@kapcsolat.html"{ac}>Kapcsolat</a>
</nav>
</div>
</header>"""


def footer():
    d = C.DEMO
    links = "\n".join(f'<li><a href="@@{h}">{l}</a></li>' for h, l in C.NAV + [("kapcsolat.html", "Kapcsolat")])
    note = f'\n<p class="demo-note">{C.DEMO_NOTE}</p>' if SHOW_DEMO_NOTE else ""
    return f"""<footer class="site-footer">
<div class="wrap footer-grid">
<div class="footer-brand">
{brand("brand brand--footer")}
<p>Egyéni coaching vezetőknek és szakembereknek, akik változás előtt állnak.</p>
</div>
<nav class="footer-nav" aria-label="Láblécmenü">
<ul>
{links}
</ul>
</nav>
<div class="footer-contact">
<p class="footer-label">Elérhetőség</p>
<p><span data-minta>{d["tel"]}</span><br><span data-minta>{d["mail"]}</span></p>
<p>Budapest és online</p>
</div>
</div>
<div class="wrap footer-legal">
<p>© 2026 {C.BRAND}</p>
<ul><li><a href="@@impresszum.html">Impresszum</a></li><li><a href="@@adatvedelem.html">Adatkezelés</a></li><li><a class="to-top" href="#tartalom">Lap tetejére</a></li></ul>{note}
</div>
</footer>"""


def nbsp_fix(markup):
    """No line break after one-letter words (a, s) – text nodes only."""
    parts = re.split(r"(<[^>]+>)", markup)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"(^|[\s(„–])([aAsS]) (?=\S)", lambda m: f"{m.group(1)}{m.group(2)} ", parts[i])
    return "".join(parts)


def render(path, key, title, desc, fn):
    pre = "../" * path.count("/")
    main = nbsp_fix(fn())
    jsonld = ""
    if key == "home":
        data = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": C.BRAND,
                "description": C.META_DEFAULT, "areaServed": "Budapest", "inLanguage": "hu"}
        jsonld = '\n<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"
    og = ""
    if os.path.exists(os.path.join(SRC, "img", "og-image.png")):
        og = ('\n<meta property="og:image" content="og-image.png">\n<meta property="og:image:width" content="1200">'
              '\n<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">')
    doc = f"""<!DOCTYPE html>
<html lang="hu">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="website">
<meta property="og:locale" content="hu_HU">
<meta property="og:site_name" content="{C.BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">{og}
<meta name="theme-color" content="{THEME}">
<link rel="icon" href="@@favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="@@assets/css/site.css">
<script>document.documentElement.className='js'</script>{jsonld}
</head>
<body class="p-{key}">
<a class="skip" href="#tartalom">Ugrás a tartalomra</a>
{header(path, key)}
<main id="tartalom">
{main}
</main>
{footer()}
<script src="@@assets/js/site.js" defer></script>
</body>
</html>
"""
    return doc.replace("@@", pre)


def font_css():
    out = []
    ranges = {"latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
              "latin-ext": "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"}
    for fam, slug, faces in FONTS:
        for w, st in faces:
            for sub, rng in ranges.items():
                out.append(f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};font-display:swap;"
                           f"src:url('../fonts/{slug}-{sub}-{w}-{st}.woff2') format('woff2');unicode-range:{rng}}}")
    return "\n".join(out)


def build():
    shutil.rmtree(DST, ignore_errors=True)
    for d in ("assets/css", "assets/js", "assets/fonts", "assets/img", "jegyzetek"):
        os.makedirs(os.path.join(DST, d))
    open(os.path.join(DST, "favicon.svg"), "w").write(FAVICON)
    for fam, slug, faces in FONTS:
        for w, st in faces:
            for sub in ("latin", "latin-ext"):
                fn = f"{slug}-{sub}-{w}-{st}.woff2"
                shutil.copy(os.path.join(SRC, "fonts", fn), os.path.join(DST, "assets/fonts", fn))
        shutil.copy(os.path.join(SRC, "fonts", f"LICENSE-{slug}.txt"), os.path.join(DST, "assets/fonts"))
    css = "/* Northlight */\n" + font_css() + "\n" + "\n".join(
        open(os.path.join(SRC, f), encoding="utf-8").read() for f in ("tokens.css", "base.css", "theme.css"))
    open(os.path.join(DST, "assets/css/site.css"), "w", encoding="utf-8").write(css)
    js = "\n".join(open(os.path.join(SRC, f), encoding="utf-8").read() for f in ("site.js", "motion.js"))
    open(os.path.join(DST, "assets/js/site.js"), "w", encoding="utf-8").write(js)
    img = os.path.join(SRC, "img")
    for f in sorted(os.listdir(img)):
        if f.endswith(".webp"):
            shutil.copy(os.path.join(img, f), os.path.join(DST, "assets/img", f))
    if os.path.exists(os.path.join(img, "og-image.png")):
        shutil.copy(os.path.join(img, "og-image.png"), os.path.join(DST, "og-image.png"))
    for path, key, title, desc, fn in PAGES:
        open(os.path.join(DST, path), "w", encoding="utf-8").write(render(path, key, title, desc, fn))
    open(os.path.join(DST, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")
    print("kész:", os.path.relpath(DST, ROOT))


if __name__ == "__main__":
    build()
