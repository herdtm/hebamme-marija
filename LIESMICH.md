# Website-Entwurf: Marija Spasojev, Hebamme

Statische Website (HTML/CSS/JS, keine Frameworks). Zum Ansehen `index.html` im Browser öffnen.
Inhalte, Fotos und Video stammen von der bisherigen Seite hebamme-marijaspasojev.de und gehören Marija.

## Was rechtlich anders ist als bisher

- **Keine Cookies, kein Tracking, kein Cookie-Banner nötig.** Der bisherige Consent-Manager entfällt.
- **Schriften lokal** (Fraunces, DM Sans, SIL Open Font License), keine Verbindung zu Google Fonts.
- **Keine eingebettete Google-Karte** mehr, stattdessen ein Link „Route planen“. Daten gehen erst beim Klick an Google.
- **Video selbst gehostet**, kein YouTube/Vimeo.
- **Kein Kontaktformular** (kein Formular-Dienstleister, keine Gesundheitsdaten über ein Formular). Kontakt per Telefon und E-Mail.
- Impressum nach § 5 DDG mit den Pflichtangaben für reglementierte Berufe, Datenschutzerklärung passend zu genau dieser Seite.
- `noindex` ist gesetzt, solange es ein Entwurf ist. **Vor dem Livegang entfernen** (Kopf jeder Seite, in `build/build.py`).

## Offene Punkte für Marija (im Impressum/Datenschutz gelb markiert)

1. **Telefonnummer:** Auf der alten Seite stehen zwei Versionen: „0157 5285 442“ (Kopf/Fuß) und „0157 5285 4429“ (Impressum). Im Entwurf steht 0157 5285 4429. Bitte bestätigen.
2. **„Genossenschaftsregister: 318693514718001“** wurde weggelassen. Ein Genossenschaftsregister passt nicht zu einer freiberuflichen Hebamme. Falls die Nummer etwas anderes ist (z. B. ein Institutionskennzeichen), muss sie nicht ins Impressum.
3. **Umsatzsteuer-ID:** Die bisherige Angabe „8040625915“ hat nicht das Format einer USt-IdNr. (DE + 9 Ziffern) und könnte die Steuernummer sein, die nicht veröffentlicht werden sollte. Nur eintragen, falls eine echte USt-IdNr. existiert.
4. **Aufsichtsbehörde:** Bisher stand dort das Regierungspräsidium Stuttgart/Landesgesundheitsamt (erteilt die Berufserlaubnis). Die laufende Berufsaufsicht liegt meist beim Gesundheitsamt des Landkreises (Main-Tauber-Kreis). Bitte bestätigen.
5. **Landesrechtliche Berufsordnung** für Hebammen in Baden-Württemberg: Bezeichnung und Fundstelle ergänzen.
6. **Berufshaftpflicht:** genaue Gesellschaft und Anschrift des HDI-Vertrags prüfen.
7. **Fotograf:in** für den Bildnachweis ergänzen (und Nutzungsrechte für die neue Seite sicherstellen).
8. **Datenschutz:** Hosting-Anbieter, E-Mail-Anbieter, Abrechnungszentrale und Speicherdauer der Logfiles eintragen, sobald das Hosting feststeht.
9. **Zweite E-Mail-Adresse** (Gmail) wurde weggelassen, es gibt nur noch info@…
10. **Werbeaussagen:** Aussagen zur Wirkung von Homöopathie, Laser und Akupunktur unterliegen dem Heilmittelwerbegesetz. Ich habe Marijas Formulierungen übernommen und nur leicht geglättet. Eine kurze rechtliche Prüfung wäre sinnvoll.

## Inhaltliche Änderungen

- „Laser-Behandlung“ und „Rotlicht-Therapie“ waren dasselbe Gerät und sind jetzt eine Leistung (25 €/Tag).
- Leistungen sind nach Kassenleistung, Selbstzahler und „Weitere Angebote“ gruppiert.
- Durchgehend „Du“-Ansprache (die alte Seite mischte Du/Sie/euch).
- Tippfehler korrigiert (z. B. „Förderung“, „Erlernen der deutschen Sprache“, „Kreißsaal“, „Staatsexamen“).
- Notfallhinweis um 116 117 (ärztlicher Bereitschaftsdienst) und 112 ergänzt.

## Technik

- `index.html`, `impressum.html`, `datenschutz.html`: fertige Seiten.
- `assets/`: CSS, JS, Schriften, Bilder (WebP), Video (MP4).
- `build/`: Vorlagen. Kontaktdaten zentral in `build/build.py` ändern, dann `python3 build/build.py` ausführen (braucht Pillow).
- Läuft auf jedem einfachen Webspace oder statischen Hosting.
