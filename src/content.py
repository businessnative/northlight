# -*- coding: utf-8 -*-
"""Northlight – site copy (Hungarian). A fictional executive-coaching practice.
Everything here is invented for the demo: the practice, the coach, prices and contact details. No testimonials,
no results, no credentials are claimed. Voice: informal (tegező), first person singular, calm, plain words."""

BRAND = "Northlight"
COACH = "Vámos Gergely"
TAGLINE = "Vezetői és karriercoaching"
META_DEFAULT = ("Egyéni coaching vezetőknek és szakembereknek, akik változás előtt állnak: új vezetői szerep, "
                "karrierváltás, nehéz döntések. Az ismerkedő beszélgetés díjmentes.")

NAV = [
    ("rolam.html", "Rólam"),
    ("programok.html", "Programok"),
    ("folyamat.html", "Hogyan dolgozunk?"),
    ("arak.html", "Árak"),
    ("kerdesek.html", "Kérdések"),
    ("jegyzetek.html", "Jegyzetek"),
]

# ---------- főoldal ----------
HERO_EYEBROW = "Vezetői és karriercoaching"
HERO_LINES = [(0, "Tisztán látni,"), (1, "mielőtt <em>döntesz.</em>")]
HERO_SUB = ("Egyéni coaching vezetőknek és szakembereknek, akik új szerep, karrierváltás vagy nehéz döntés előtt "
            "állnak.")

# „Ismerős?”: each situation links to the matching programme
SITUATIONS = [
    ("Előléptettek, és most azokat vezeted, akikkel tegnap még egy csapatban dolgoztál.", "uj-vezeto"),
    ("Jól megy a munkád, de a főnököd székére nem vágysz. Azt viszont még nem tudod, mire igen.", "karrier"),
    ("Vezetőket vezetsz, és minden fontos döntés nálad fut össze. Jó volna mindegyiket előbb valakivel végiggondolni.", "vezetoi"),
    ("A csapatod tehetséges, de a valódi vita csak a megbeszélés után kezdődik, a folyosón.", "csapat"),
]
SITUATIONS_LEAD = "Ismerős?"
SITUATIONS_TITLE = "Amit jó valakivel átbeszélni"
SITUATIONS_CLOSE = ""

# key, name, short line, body paragraphs, practical facts
PROGRAMS = [
    ("uj-vezeto", "Az első 90 nap vezetőként",
     "Az első hónapok az új szerepben: elvárások, határok és a saját vezetői stílusod.",
     ["Az új vezetői szerep első hónapjaiban alakulnak ki a közös munka keretei a csapatoddal. Ilyenkor egyszerre "
      "figyelsz a felettesed elvárásaira és a kollégák bizalmára, közben pedig azt is keresed, milyen vezető "
      "szeretnél lenni.",
      "Együtt végiggondoljuk a legfontosabb kapcsolataidat, az első hetek döntéseit és azt, hogy mit szeretnél "
      "elérni az első negyedév végére. Két alkalom között kis lépéseket próbálsz ki a gyakorlatban."],
     [("Kinek szól", "Frissen kinevezett vagy szerepet váltó vezetőknek"), ("Forma", "6 alkalom, kéthetente"),
      ("Helyszín", "Személyesen Budapesten vagy online"),
      ("Amit viszel", "Saját terv az első negyedévre, benne a legfontosabb kapcsolataiddal")]),
    ("karrier", "Karrier- és irányváltás",
     "Amikor a mostani pályád már szűk, a következő pedig még nem látszik.",
     ["A karrierváltás ritkán egyetlen nagy döntés. Inkább sok kisebb, összefüggő kérdés: mi működik most is, "
      "mit hagynál el szívesen, és mit vállalnál a változásért.",
      "Megnézzük, miben vagy igazán jó, és mi fontos neked. Aztán beszélgetésekkel és kisebb projektekkel "
      "kipróbáljuk az irányokat, mielőtt bármiről végleg döntenél."],
     [("Kinek szól", "Szakembereknek és vezetőknek pályaváltás előtt"), ("Forma", "8 alkalom, két-háromhetente"),
      ("Helyszín", "Személyesen Budapesten vagy online"),
      ("Amit viszel", "Két-három kipróbált irány és szilárdabb alap a döntéshez")]),
    ("vezetoi", "Vezetői coaching",
     "Gondolkodótárs a nagy döntésekhez és a nehéz beszélgetésekhez.",
     ["Vezetőként sok olyan kérdés kerül eléd, amelyet nem beszélhetsz meg a csapatoddal, és a feletteseddel sem "
      "mindig. A coachingban kimondhatod, ami foglalkoztat, és nyugodtan végiggondolhatod, mielőtt lépsz.",
      "A témát mindig te hozod. Lehet ez egy döntés, egy elakadt munkakapcsolat, az időbeosztásod vagy az, "
      "hogyan adj visszajelzést úgy, hogy célba érjen."],
     [("Kinek szól", "Közép- és felső vezetőknek, cégvezetőknek"), ("Forma", "Havi 1–2 alkalom, rugalmasan"),
      ("Helyszín", "Személyesen Budapesten vagy online"),
      ("Amit viszel", "Rövid jegyzet minden alkalom után a megbeszélt lépésekről")]),
    ("csapat", "Csapatcoaching",
     "Közös nyelv és világos megállapodások egy vezetői vagy projektcsapatnak.",
     ["Ismerős jelek: a megbeszélésen mindenki bólint, a vita csak utána kezdődik. Egy régi feszültséget mindenki "
      "kerülget. Egy nehéz időszak óta kevesebben mondják ki, amit gondolnak.",
      "A csapat akkor dolgozik jól együtt, "
      "ha a tagjai ugyanazt értik a célokon, a szerepeken és a játékszabályokon. A csapatcoachingban ezekről "
      "nyíltan beszélünk, olyan keretben, amelyben mindenki nyugodtan elmondhatja a véleményét.",
      "A közös alkalmak előtt a vezetővel és a csapattagokkal egyenként is beszélek, így együtt már a valódi "
      "kérdésekkel foglalkozunk. A végén írásos összefoglalót kaptok a megállapodásaitokról."],
     [("Kinek szól", "4–10 fős vezetői vagy projektcsapatoknak"), ("Forma", "Előkészítés és 3–4 félnapos alkalom"),
      ("Helyszín", "Nálatok vagy külső helyszínen"),
      ("Amit visztek", "Írásos összefoglaló a közös megállapodásaitokról")]),
    ("egy-alkalom", "Gondolkodótárs egy alkalomra",
     "Egy konkrét kérdés, egy alapos beszélgetés.",
     ["Nem minden kérdéshez kell hosszú folyamat. Ha egy döntés előtt állsz, vagy egy helyzetre kívülről is rá "
      "szeretnél nézni, egy 90 perces beszélgetés is elég lehet ahhoz, hogy tisztábban lásd a lehetőségeidet.",
      "A coachingfolyamat hónapokon át kísér egy változást. Ez a beszélgetés egyetlen kérdésre figyel. Előtte "
      "röviden leírod, miről szeretnél beszélni, utána pedig megkapod a beszélgetés összefoglalóját."],
     [("Kinek szól", "Annak, aki egy konkrét kérdéssel jönne"), ("Forma", "1 alkalom, 90 perc"),
      ("Helyszín", "Személyesen Budapesten vagy online"),
      ("Amit viszel", "A beszélgetés összefoglalója és a következő lépésed")]),
]

INTRO_LEAD = "A legjobb döntéseimet egy jó beszélgetés után hoztam meg."
INTRO = [
    "Vámos Gergely vagyok. Tizenöt évig dolgoztam vezetőként, előbb szoftverfejlesztő csapatok, később egy teljes "
    "üzletág élén. Közben megtanultam, milyen az, amikor mindenki tőled várja a választ, te pedig magad sem "
    "vagy biztos benne.",
    "Ma coachként azokkal dolgozom, akik ilyen helyzetben vannak. Nem mondom meg, mit csinálj. Kérdezek, "
    "figyelek, és segítek megtalálni a saját válaszodat.",
]

STEPS_SHORT = [
    ("Ismerkedő beszélgetés", "30 perc, díjmentes. Elmondod, mi foglalkoztat, én pedig azt, hogyan tudok segíteni."),
    ("Közös cél", "Megfogalmazzuk, mit szeretnél elérni, és miből veszed majd észre, hogy jó irányba haladsz."),
    ("Alkalmak", "Általában két-háromhetente találkozunk. Minden beszélgetés végén megbeszélünk egy következő lépést."),
    ("Visszatekintés", "A folyamat végén együtt megnézzük, hol tartasz, és mit viszel tovább."),
]
STEPS_FULL = [
    ("Ismerkedő beszélgetés", "30 perc, díjmentes, online vagy telefonon. Elmondod, mi foglalkoztat, "
     "kérdezhetsz tőlem, és közösen eldöntjük, szeretnénk-e együtt dolgozni. Ha úgy látom, hogy más jobban tudna "
     "segíteni, megmondom, és ha tudok, ajánlok valakit."),
    ("Megállapodás", "Írásban rögzítjük a célt, az alkalmak számát és ritmusát, a díjat, valamint a titoktartás "
     "szabályait. Ha a munkáltatód fizeti a coachingot, hármasban tisztázzuk, mit tudhat meg ő, és mit nem."),
    ("Célkitűzés", "Az első alkalommal megfogalmazzuk, mit szeretnél elérni, és miből látszik majd, hogy jó irányba "
     "haladsz. A célt később módosíthatod, ha közben tisztább lesz a kép."),
    ("Rendszeres alkalmak", "Általában két-háromhetente találkozunk, alkalmanként 75–90 percre. A témát mindig te "
     "hozod. A beszélgetés végén megállapodunk egy kis lépésben, amelyet a következő alkalomig kipróbálsz."),
    ("Visszatekintés", "Az utolsó alkalommal áttekintjük, mi változott, mi működött, és mit viszel tovább. "
     "Ha szeretnéd, három hónap múlva egy rövid beszélgetésen megnézzük, hogyan alakultak a dolgok."),
]

PILLARS = [
    ("Vezetői tapasztalat", "Vezettem négyfős csapatot és hatvanfős üzletágat is. Sok olyan helyzetet belülről ismerek, amelyről mesélhetsz."),
    ("Világos keretek", "Írásos megállapodás, előre ismert díj és ritmus. Mindig tudod, hol tartunk."),
    ("Diszkréció", "Amit elmondasz, köztünk marad. A munkáltatód csak azt tudja meg, amiben előre megállapodunk."),
    ("Kis lépések", "Olyan lépésekben gondolkodunk, amelyeket már a következő héten kipróbálhatsz."),
]
PILLARS_LEAD = "Amire számíthatsz"
PILLARS_TITLE = "Gondolkodótárs a változás idejére"

QUOTE = ("Az a dolgom, hogy figyeljek, és segítsek meghallani, mit gondolsz valójában.")

FAQ = [
    ("Miben különbözik a coaching a tanácsadástól?",
     "A tanácsadó megmondja, mit érdemes tenni. A coach kérdez, és abban segít, hogy a saját válaszodat megtaláld "
     "és végiggondold. Ha egy szakmai kérdésben van tapasztalatom, és kéred, szívesen elmondom. A döntés mindig a tiéd."),
    ("Miben különbözik a coaching a terápiától?",
     "A coaching a jelenre és a jövőre figyel: a céljaidra, a döntéseidre, a munkádra. Lelki betegségek kezelésére "
     "és régi sérelmek feldolgozására nem való. Ha menet közben úgy látom, hogy pszichológus vagy terapeuta tudna "
     "jobban segíteni, ezt nyíltan jelzem."),
    ("Mennyi ideig tart egy folyamat?",
     "A programok 6–8 alkalomból állnak. Két-háromhetente találkozunk, így egy folyamat nagyjából három-öt "
     "hónapig tart. A vezetői coaching folyamatos is lehet, havi egy-két alkalommal."),
    ("Lehet online is?",
     "Igen. Az alkalmak lehetnek személyesen Budapesten vagy online, és a kettő keverhető is. Az ismerkedő "
     "beszélgetés mindig online vagy telefonon zajlik."),
    ("Fizetheti a coachingot a munkáltatóm?",
     "Igen, és ez gyakori. Ilyenkor az elején hármasban egyeztetünk a célokról. A beszélgetések tartalma akkor is "
     "köztünk marad. A munkáltató csak azt tudja meg, amiben előre megállapodtunk."),
    ("Mi van, ha közben rájövök, hogy mégsem erre van szükségem?",
     "Szólj, és ott megállunk. A le nem tartott alkalmakért nem fizetsz, ha legalább 48&nbsp;órával korábban lemondod őket."),
    ("Mikor érdemes elkezdeni?",
     "Amikor úgy érzed, jól jönne egy gondolkodótárs. Ha teheted, kezdjük korán, új vezetői szerepnél akár már a "
     "kinevezés és az első munkanap között, karrierváltásnál pedig még a végső döntés előtt."),
    ("Mi történik az ismerkedő beszélgetésen?",
     "Röviden elmeséled, mi foglalkoztat, én kérdezek, és elmondom, hogyan dolgoznék veled. Te is kérdezhetsz a "
     "tapasztalatomról és a módszeremről. A végén közösen eldöntjük, szeretnénk-e együtt dolgozni. Ha úgy "
     "látom, hogy más jobban tudna segíteni, azt is őszintén megmondom."),
]
FAQ_HOME = [0, 1, 4]

ARTICLES = [
    ("jegyzetek/elso-90-nap.html", "Az első 90 nap új vezetőként: mire figyelj a legelején?",
     "Az új szerep első heteiben az számít a legtöbbet, kiket hallgatsz meg először.", True),
    ("", "Hogyan mondj nemet a felettesednek úgy, hogy a kapcsolatotok ne sérüljön?",
     "Rövid útmutató a vezetői határokhoz.", False),
    ("", "Három kis kísérlet, mielőtt irányt váltasz",
     "Így próbálhatod ki az új irányt kis kockázattal.", False),
    ("", "Amitől a négyszemközti beszélgetés tényleg hasznos lesz",
     "Mitől lesz hasznos a heti egyéni megbeszélés?", False),
]

ARTICLE_LEDE = ("Az új vezetői szerep első heteiben az számít a legtöbbet, kiket hallgatsz meg először, "
                "és mit kérdezel tőlük.")
ARTICLE_BODY = """
<p>Az első hetekben szinte mindenki bizonyítani szeretne. Ez érthető. A gyors döntések és a sok változtatás közben viszont könnyen elmarad egy egyszerű kérdés: mi működik már most is jól? Az első kilencven napban a megértés a legfontosabb, a nagy lépések ráérnek.</p>
<h2>1. Először kérdezz és figyelj</h2>
<p>Ülj le minden csapattaggal négyszemközt, és tedd fel nekik ugyanazt a három kérdést:</p>
<ul>
<li>Mi az, ami most jól működik, és amin semmiképp ne változtassak?</li>
<li>Mi visz el feleslegesen sok energiát?</li>
<li>Mit vársz tőlem, és mi az, amit inkább ne csináljak?</li>
</ul>
<p>A válaszokat írd le, és a negyedik-ötödik hét táján nézd át őket egyben. Meglepően sok minden ismétlődik majd.</p>
<h2>2. Beszéld meg a feletteseddel is, mit vár</h2>
<p>Szánjatok rá egyszer hosszabb időt, és nézzétek át, miből látja majd, hogy jó irányba haladsz. Ezt az első hónapban a legkönnyebb tisztázni.</p>
<h2>3. Válassz egy-két gyors, látható lépést</h2>
<p>Nem kell mindent egyszerre megoldanod. Elég egy-két apró, kis kockázatú változtatás, amelyet a csapat régóta kér. Ebből látják, hogy figyelsz rájuk.</p>
<h2>4. Legyen egy gondolkodótársad</h2>
<p>Új vezetőként sok kérdést nem beszélhetsz meg a csapatoddal. Jó, ha van valaki – egy mentor, egy korábbi főnököd vagy egy coach –, akivel kéthetente nyugodtan végiggondolhatod, ami foglalkoztat.</p>
"""

FEES = [
    ("Egyéni coaching", [
        ("Ismerkedő beszélgetés (30 perc)", "díjmentes"),
        ("Gondolkodótárs egy alkalomra (90 perc)", "48&nbsp;000&nbsp;Ft"),
        ("Egyéni alkalom (75–90 perc)", "38&nbsp;000&nbsp;Ft/alkalom"),
        ("Az első 90 nap vezetőként (6 alkalom)", "210&nbsp;000&nbsp;Ft"),
        ("Karrier- és irányváltás (8 alkalom)", "275&nbsp;000&nbsp;Ft"),
    ]),
    ("Céges megrendelés", [
        ("Vezetői coaching céges számlára", "egyedi ajánlat"),
        ("Csapatcoaching (előkészítés és 3–4 félnapos alkalom)", "egyedi ajánlat"),
    ]),
]
FEES_NOTE = ("Minden ár bruttó. A le nem tartott alkalmat "
             "nem számolom fel, ha legalább 48&nbsp;órával korábban lemondod.")

FORM_TOPICS = [p[1] for p in PROGRAMS] + ["Még nem tudom, ezt szeretném megbeszélni"]

# ---------- bemutató adatok (kitaláltak) ----------
DEMO = dict(
    tel="+36 30 000 0000", mail="hello@northlight.example", place="Budapest, XIII. kerület (pontos cím a foglaláskor)",
    company="Northlight Coaching Kft. (kitalált)", seat="1137 Budapest, Minta utca 1.", reg="01-09-000000", tax="00000000-2-41",
    host="Példa Tárhely Kft., 1111 Budapest, Példa tér 1.",
)
DEMO_NOTE = ("Ez egy bemutatóoldal. A Northlight, Vámos Gergely, az árak és az elérhetőségek kitaláltak, "
             "a fotók mesterséges intelligenciával készültek.")
