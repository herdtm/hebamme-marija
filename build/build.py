"""Baut die statischen Seiten aus pages/*.html + gemeinsamem Kopf/Fuß."""
import pathlib, html

ROOT = pathlib.Path(__file__).parent
OUT = ROOT.parent if (ROOT.parent / "assets").exists() else ROOT.parent / "site"

# Zentrale Kontaktdaten – hier einmal ändern, gilt überall.
C = {
    "PHONE": "0157 5285 4429",
    "PHONE_TEL": "+4915752854429",
    "EMAIL": "info@hebamme-marijaspasojev.de",
    "STREET": "Tannenweg 23",
    "CITY": "97947 Grünsfeldhausen",
    "MAPS": "https://www.google.com/maps/search/?api=1&query=Tannenweg+23%2C+97947+Gr%C3%BCnsfeld",
}

ICON = {
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2h-4v-7H9v7H5a2 2 0 0 1-2-2z"/></svg>',
    "card": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "alert": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/></svg>',
    "info": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 16v-4M12 8h.01"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "route": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>',
}

HEAD = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<!-- ENTWURF: solange die Seite nur eine Vorschau ist, nicht von Suchmaschinen indexieren lassen. Vor dem Livegang entfernen. -->
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#fbf6f0">
<meta name="format-detection" content="telephone=no, date=no, address=no, email=no">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/icon-32.png">
<link rel="apple-touch-icon" href="assets/img/icon-180.png">
<link rel="preload" href="assets/fonts/fraunces-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/dm-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<a class="skip" href="#main">Zum Inhalt springen</a>
<header class="site-header">
  <nav class="container nav" aria-label="Hauptnavigation">
    <a class="brand" href="index.html" aria-label="Marija Spasojev, Hebamme – Startseite">
      <img src="assets/img/logo.webp" alt="" width="54" height="54">
      <span class="brand-text"><span class="brand-name">Marija Spasojev</span><span class="brand-sub">Hebamme</span></span>
    </a>
    <button class="menu-toggle" aria-label="Menü öffnen" aria-expanded="false" aria-controls="nav-links"><span></span><span></span><span></span></button>
    <ul class="nav-links" id="nav-links">
      <li><a href="{p}#ueber-mich">Über mich</a></li>
      <li><a href="{p}#leistungen">Leistungen</a></li>
      <li><a href="{p}#galerie">Galerie</a></li>
      <li><a href="{p}#erreichbarkeit">Erreichbarkeit</a></li>
      <li><a href="{p}#kontakt">Kontakt</a></li>
      <li><a class="btn btn-primary" href="tel:{{PHONE_TEL}}">{{ICON_phone}} Termin vereinbaren</a></li>
    </ul>
  </nav>
</header>
"""

FOOT = """
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-brand"><img src="assets/img/logo.webp" alt="" width="64" height="64"><div><h4 style="margin:0">Marija Spasojev</h4><span>Hebamme in Grünsfeldhausen</span></div></div>
        <p>Begleitung in Schwangerschaft, Wochenbett und Stillzeit – für Familien in Grünsfeld, Lauda-Königshofen, Tauberbischofsheim und Umgebung.</p>
      </div>
      <div>
        <h4>Kontakt</h4>
        <ul>
          <li>{{STREET}}<br>{{CITY}}</li>
          <li><a href="tel:{{PHONE_TEL}}">{{PHONE}}</a></li>
          <li><a href="mailto:{{EMAIL}}">{{EMAIL}}</a></li>
        </ul>
      </div>
      <div>
        <h4>Rechtliches</h4>
        <ul>
          <li><a href="impressum.html">Impressum</a></li>
          <li><a href="datenschutz.html">Datenschutzerklärung</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Marija Spasojev · Hebamme</span>
      <span>Ohne Cookies, ohne Tracking.</span>
    </div>
  </div>
</footer>
<a class="call-fab" href="tel:{{PHONE_TEL}}" aria-label="Marija anrufen">{{ICON_phone}} Anrufen</a>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""

# Galerie: (Datei, Alternativtext) – die ersten 12 sind sofort sichtbar
GALLERY = [
    ("DSC04143", "Schwangere formt mit ihren Händen ein Herz auf dem Babybauch"),
    ("DSC02999", "Marija lächelt mit einem Neugeborenen im Arm"),
    ("DSC02972", "Marija stützt behutsam den Kopf eines Neugeborenen"),
    ("DSC04101", "Marija tastet den Bauch einer Schwangeren ab"),
    ("DSC02869", "Entspannende Schwangerenmassage an Schultern und Rücken"),
    ("DSC03022", "Marija im Gespräch mit einer Mutter auf dem Sofa"),
    ("DSC02958", "Marija hält ein Neugeborenes beim Wochenbettbesuch"),
    ("DSC04159", "Setzen einer feinen Akupunkturnadel am Bein"),
    ("DSC04189", "Marija im Beratungsgespräch mit einer Schwangeren"),
    ("DSC02964", "Neugeborenes in Bauchlage, Nahaufnahme"),
    ("DSC04129", "Kontrolle der kindlichen Herztöne bei einer Schwangeren"),
    ("DSC02812", "Salzkristalllampe und Kerze im Praxisraum"),
    ("DSC03007", "Marija im Gespräch mit einer Mutter"),
    ("DSC02955", "Marija beugt sich über ein Neugeborenes im Babynest"),
    ("DSC02959", "Neugeborenes in Bauchlage, von Marija begleitet"),
    ("DSC02965", "Neugeborenes im Babynest wird untersucht"),
    ("DSC02971", "Neugeborenes im Babynest beim Wochenbettbesuch"),
    ("DSC02987", "Neugeborenes wird im Babynest gehalten"),
    ("DSC02995", "Marija kümmert sich um ein Neugeborenes"),
    ("DSC04099", "Hände auf einem Babybauch"),
    ("DSC04104", "Untersuchung einer Schwangeren auf der Liege"),
    ("DSC04098", "Bauchuntersuchung bei einer Schwangeren"),
    ("DSC04155", "Akupunktur am Unterschenkel"),
    ("DSC04156", "Akupunkturpunkt am Bein wird aufgesucht"),
    ("DSC04163", "Akupunkturpunkt wird ertastet"),
    ("DSC04177", "Akupunkturnadel an der Hand"),
    ("DSC02841", "Schwangerenmassage am Rücken"),
    ("DSC02844", "Sanfte Rückenmassage"),
    ("DSC02875", "Massage in entspannter Seitenlage"),
    ("DSC02883", "Nacken- und Schultermassage in Seitenlage"),
    ("DSC02911", "Marija im Behandlungsraum"),
    ("DSC02784", "Palmlaser für die Rotlicht- und Lasertherapie"),
    ("DSC02791", "Palmlaser auf einer Holzkiste"),
]

def gallery_html():
    from PIL import Image
    out = []
    for name, alt in GALLERY:
        w, h = Image.open(OUT / "assets/img/thumb" / f"{name}.webp").size
        out.append(
            f'<button type="button" data-full="assets/img/{name}.webp" aria-label="Bild vergrößern: {html.escape(alt)}">'
            f'<img src="assets/img/thumb/{name}.webp" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></button>'
        )
    return "\n      ".join(out)

def render(text):
    for k, v in C.items():
        text = text.replace("{{" + k + "}}", v)
    for k, v in ICON.items():
        text = text.replace("{{ICON_" + k + "}}", v)
    return text

PAGES = {
    "index.html": ("Marija Spasojev · Hebamme in Grünsfeldhausen", "Hebamme Marija Spasojev: Begleitung in Schwangerschaft, Wochenbett und Stillzeit in Grünsfeld, Lauda und Tauberbischofsheim.", ""),
    "impressum.html": ("Impressum · Marija Spasojev, Hebamme", "Impressum der Hebammenpraxis Marija Spasojev.", "index.html"),
    "datenschutz.html": ("Datenschutzerklärung · Marija Spasojev, Hebamme", "Datenschutzerklärung der Website von Hebamme Marija Spasojev.", "index.html"),
}

for fname, (title, desc, prefix) in PAGES.items():
    body = (ROOT / "pages" / fname).read_text(encoding="utf-8")
    body = body.replace("{{GALLERY}}", gallery_html())
    head = HEAD.replace("{title}", title).replace("{desc}", desc).replace("{p}", prefix)
    page = head + body + FOOT
    (OUT / fname).write_text(render(page), encoding="utf-8")
    print("built", fname)
