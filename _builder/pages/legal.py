"""Impressum (legal notice; § 5 DDG, § 18 MStV) and Datenschutzerklärung (privacy policy; Art. 13 GDPR). Linked from the footer of every page.

The privacy policy describes what the site really does. Whenever the site starts to load, store or send something new (a video player,
a font, statistics, a contact form, a newsletter), PRIVACY below has to change with it, and CHECKED too.

The pages and their footer links exist only when name, street, city and email below are filled in; until then the site is built without them.
Everything here is published. Leave a line empty ("") and it does not appear.
"""
from html import escape

from components import section

DATA = dict(
    name="Michael Stefan Alexander Stevanovic",                    # first name and surname in full
    business="",                # name of the business, only if there is one
    street="Georg-Alois-Rink-Str. 1B",                  # street and number, no P.O. box
    city="63322 Rödermark",                    # postcode and town
    country=("Germany", "Deutschland"),
    email="mike@valendhar.com",
    phone="",                   # optional
    vat_id="",                  # USt-IdNr., only if there is one (never the normal tax number)
    business_id="",             # Wirtschafts-IdNr., only if there is one
    responsible=True,          # True: also name the person responsible for editorial content, § 18 Abs. 2 MStV (the DevLog could count as such)
)
READY = all(DATA[k].strip() for k in ("name", "street", "city", "email"))


def impressum(ctx):
    t, d = ctx.t, DATA
    lines = lambda *v: "<br>".join(escape(x) for x in v if x)
    address = lines(d["name"], d["business"], d["street"], d["city"], t(*d["country"]))
    mail = escape(d["email"])
    contact = [f'{t("Email", "E-Mail")}: <a href="mailto:{mail}">{mail}</a>'] + ([f'{t("Phone", "Telefon")}: {escape(d["phone"])}'] if d["phone"] else [])
    out = [(t("Information under § 5 DDG", "Angaben gemäß § 5 DDG"), address), (t("Contact", "Kontakt"), "<br>".join(contact))]
    if d["vat_id"]:
        out.append((t("VAT identification number", "Umsatzsteuer-Identifikationsnummer"), escape(d["vat_id"])))
    if d["business_id"]:
        out.append((t("Business identification number", "Wirtschafts-Identifikationsnummer"), escape(d["business_id"])))
    if d["responsible"]:
        out.append((t("Responsible for editorial content under § 18 (2) MStV", "Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV"), lines(d["name"], d["street"], d["city"])))
    return section('<div class="legal">' + "".join(f"<h2>{h}</h2><p>{p}</p>" for h, p in out) + "</div>")


CHECKED = ("28 December 2026", "28. Dezember 2026")

# (heading, paragraphs), each text as (English, German)
PRIVACY = [
    (("Who is responsible", "Verantwortlicher"), [
        ("{address}<br>Email: {mail}", "{address}<br>E-Mail: {mail}"),
    ]),
    (("In short", "Kurz gesagt"), [
        ("This website has no accounts, no contact form, no advertising and no visitor statistics. I set no cookies. Data about you arises only when your browser loads the pages, when you play a DevLog video, or when you write to me.",
         "Diese Website hat keine Benutzerkonten, kein Kontaktformular, keine Werbung und keine Besucherstatistik. Ich setze keine Cookies. Daten über dich fallen nur an, wenn dein Browser die Seiten lädt, wenn du ein DevLog-Video abspielst oder wenn du mir schreibst."),
    ]),
    (("Hosting by GitHub", "Hosting bei GitHub"), [
        ("The website is hosted on GitHub Pages, a service of GitHub, Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA, and GitHub B.V., Prins Bernhardplein 200, 1097 JB Amsterdam, Netherlands. When you open a page, your browser necessarily sends technical data such as your IP address, the page requested, the time and details of your browser. According to GitHub, the IP addresses of visitors are logged and stored for security purposes. I have no access to these logs.",
         "Die Website liegt bei GitHub Pages, einem Dienst der GitHub, Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA, und der GitHub B.V., Prins Bernhardplein 200, 1097 JB Amsterdam, Niederlande. Wenn du eine Seite öffnest, überträgt dein Browser technisch notwendige Daten wie deine IP-Adresse, die aufgerufene Seite, den Zeitpunkt und Angaben zu deinem Browser. Nach Angaben von GitHub werden die IP-Adressen der Besucher aus Sicherheitsgründen protokolliert und gespeichert. Ich habe keinen Zugriff auf diese Protokolle."),
        ("The legal basis is Art. 6 (1) (f) GDPR; my legitimate interest is a website that is delivered safely and reliably. Data can reach the USA in the process. GitHub states that it complies with the EU-U.S. Data Privacy Framework and uses the EU standard contractual clauses. GitHub names no fixed storage period for these logs. More in the <a href=\"https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement\" target=\"_blank\" rel=\"noopener\">GitHub privacy statement</a>.",
         "Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; mein berechtigtes Interesse ist eine sichere und zuverlässige Auslieferung der Website. Dabei können Daten in die USA gelangen. GitHub erklärt, das EU-U.S. Data Privacy Framework einzuhalten und die EU-Standardvertragsklauseln zu verwenden. Eine feste Speicherdauer für diese Protokolle nennt GitHub nicht. Mehr dazu in der <a href=\"https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement\" target=\"_blank\" rel=\"noopener\">Datenschutzerklärung von GitHub</a>."),
    ]),
    (("Domains and email at IONOS", "Domains und E-Mail bei IONOS"), [
        ("The domains of this website and my mailbox are with IONOS SE, Elgendorfer Str. 57, 56410 Montabaur, Germany. If you enter valendhar.com, a server of IONOS sends you on to destinyofvalendhar.com and receives your IP address for this. The legal basis is Art. 6 (1) (f) GDPR; my legitimate interest is that the website can be found under both names.",
         "Die Domains dieser Website und mein Postfach liegen bei der IONOS SE, Elgendorfer Str. 57, 56410 Montabaur. Wenn du valendhar.com eingibst, leitet dich ein Server von IONOS zu destinyofvalendhar.com weiter und erhält dafür deine IP-Adresse. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; mein berechtigtes Interesse ist, dass die Website unter beiden Namen erreichbar ist."),
        ("If you write me an email, I use your address and your message only to answer you. The legal basis is Art. 6 (1) (f) GDPR, or Art. 6 (1) (b) GDPR if it is about a contract. I delete the messages when the matter is settled and no law requires me to keep them.",
         "Wenn du mir eine E-Mail schreibst, verwende ich deine Adresse und deine Nachricht nur, um dir zu antworten. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO oder, wenn es um einen Vertrag geht, Art. 6 Abs. 1 lit. b DSGVO. Ich lösche die Nachrichten, wenn das Anliegen erledigt ist und keine gesetzliche Aufbewahrungspflicht besteht."),
    ]),
    (("DevLog videos from Loom", "DevLog-Videos von Loom"), [
        ("The videos in the DevLog are stored with Loom, a service of the Atlassian group (Atlassian US, Inc., 350 Bush Street, Floor 13, San Francisco, CA 94104, USA). The player loads only after you have clicked \"Agree and play\". Your browser then connects to Loom and sends data such as your IP address, details of your browser and the video you watch. Loom may set cookies.",
         "Die Videos im DevLog liegen bei Loom, einem Dienst der Atlassian-Gruppe (Atlassian US, Inc., 350 Bush Street, Floor 13, San Francisco, CA 94104, USA). Der Player lädt erst, nachdem du auf „Zustimmen und abspielen“ geklickt hast. Dann verbindet sich dein Browser mit Loom und überträgt Daten wie deine IP-Adresse, Angaben zu deinem Browser und das angesehene Video. Loom kann dabei Cookies setzen."),
        ("The legal basis is your consent, Art. 6 (1) (a) GDPR and § 25 (1) TDDDG. It is remembered until you close the browser tab; closing the tab withdraws it for the future. What Loom has received by then is not undone by this. Data reaches the USA. Atlassian states that it takes part in the EU-U.S. Data Privacy Framework and uses the EU standard contractual clauses. More, also on storage periods, in the <a href=\"https://www.atlassian.com/legal/privacy-policy\" target=\"_blank\" rel=\"noopener\">Atlassian privacy policy</a>.",
         "Rechtsgrundlage ist deine Einwilligung, Art. 6 Abs. 1 lit. a DSGVO und § 25 Abs. 1 TDDDG. Sie wird gemerkt, bis du den Browser-Tab schließt; mit dem Schließen widerrufst du sie für die Zukunft. Was Loom bis dahin erhalten hat, wird dadurch nicht rückgängig gemacht. Dabei gelangen Daten in die USA. Atlassian erklärt, am EU-U.S. Data Privacy Framework teilzunehmen und die EU-Standardvertragsklauseln zu verwenden. Mehr dazu, auch zur Speicherdauer, in der <a href=\"https://www.atlassian.com/legal/privacy-policy\" target=\"_blank\" rel=\"noopener\">Datenschutzerklärung von Atlassian</a>."),
        ("The teaser on the Media page, the music and all pictures and fonts lie on this website itself.",
         "Der Teaser auf der Medienseite, die Musik und alle Bilder und Schriften liegen auf dieser Website selbst."),
    ]),
    (("What is stored in your browser", "Was in deinem Browser gespeichert wird"), [
        ("If you use these functions, the website remembers in your browser's local storage whether the music is on and which text size and colours you chose for reading. The place the music has reached and your consent to the videos are kept until you close the tab. Only if you click \"Count my places\" at the bottom of a page does it also remember which of its pages you have opened. \"Stop counting and delete the list\" in the same place ends this and deletes the list. All of this stays on your device and is never sent to me or anyone else. You can delete it at any time in your browser settings (website data).",
         "Wenn du diese Funktionen benutzt, merkt sich die Website im lokalen Speicher deines Browsers, ob die Musik eingeschaltet ist und welche Schriftgröße und Farben du zum Lesen gewählt hast. Die Stelle, an der die Musik gerade ist, und deine Zustimmung zu den Videos bleiben gespeichert, bis du den Tab schließt. Nur wenn du unten auf einer Seite auf „Meine Orte zählen“ klickst, merkt sie sich auch, welche ihrer Seiten du geöffnet hast. „Nicht mehr zählen und Liste löschen“ an derselben Stelle beendet das und löscht die Liste. All das bleibt auf deinem Gerät und wird weder an mich noch an andere gesendet. Du kannst es jederzeit in den Einstellungen deines Browsers löschen (Websitedaten)."),
        ("The legal basis for the list of places is your consent, § 25 (1) TDDDG. For the other settings it is § 25 (2) no. 2 TDDDG, because the functions you have chosen cannot work without them.",
         "Rechtsgrundlage für die Liste der Orte ist deine Einwilligung, § 25 Abs. 1 TDDDG. Für die übrigen Einstellungen ist es § 25 Abs. 2 Nr. 2 TDDDG, weil die von dir gewählten Funktionen ohne sie nicht arbeiten können."),
    ]),
    (("Your rights", "Deine Rechte"), [
        ("You have the right to information about your data (Art. 15 GDPR), to correction (Art. 16), deletion (Art. 17), restriction of processing (Art. 18) and data portability (Art. 20). You can withdraw consent at any time with effect for the future (Art. 7 (3)). An email to me is enough.",
         "Du hast das Recht auf Auskunft über deine Daten (Art. 15 DSGVO), auf Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18) und Datenübertragbarkeit (Art. 20). Eine Einwilligung kannst du jederzeit mit Wirkung für die Zukunft widerrufen (Art. 7 Abs. 3). Eine E-Mail an mich genügt."),
        ("<strong>Right to object (Art. 21 GDPR): where data is processed on the basis of Art. 6 (1) (f) GDPR, you can object at any time for reasons arising from your particular situation.</strong>",
         "<strong>Widerspruchsrecht (Art. 21 DSGVO): Soweit Daten auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO verarbeitet werden, kannst du aus Gründen, die sich aus deiner besonderen Situation ergeben, jederzeit widersprechen.</strong>"),
        ("You can also complain to a data protection authority (Art. 77 GDPR). The one responsible for me is: Der Hessische Beauftragte für Datenschutz und Informationsfreiheit, Postfach 3163, 65021 Wiesbaden, Germany, <a href=\"https://datenschutz.hessen.de/\" target=\"_blank\" rel=\"noopener\">datenschutz.hessen.de</a>.",
         "Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO). Für mich zuständig ist: Der Hessische Beauftragte für Datenschutz und Informationsfreiheit, Postfach 3163, 65021 Wiesbaden, <a href=\"https://datenschutz.hessen.de/\" target=\"_blank\" rel=\"noopener\">datenschutz.hessen.de</a>."),
        ("You are not obliged to give me any data; without the technical data, though, the pages cannot be shown. There is no automated decision-making and no profiling.",
         "Du bist nicht verpflichtet, mir Daten zu geben; ohne die technischen Daten können die Seiten aber nicht angezeigt werden. Eine automatisierte Entscheidungsfindung oder ein Profiling findet nicht statt."),
    ]),
]


def privacy(ctx):
    d = DATA
    fill = {"{address}": "<br>".join(escape(x) for x in (d["name"], d["business"], d["street"], d["city"], ctx.t(*d["country"])) if x),
            "{mail}": f'<a href="mailto:{escape(d["email"])}">{escape(d["email"])}</a>'}
    out = []
    for head, texts in PRIVACY:
        out.append(f"<h2>{ctx.t(*head)}</h2>")
        for pair in texts:
            text = ctx.t(*pair)
            for k, v in fill.items():
                text = text.replace(k, v)
            out.append(f"<p>{text}</p>")
    out.append(f'<p class="legal-date">{ctx.t("Last changed: " + CHECKED[0], "Stand: " + CHECKED[1])}</p>')
    return section('<div class="legal">' + "".join(out) + "</div>")


PAGES = {}
if READY:
    PAGES["impressum.html"] = dict(
        title=("Legal Notice (Impressum)", "Impressum"), outside_menu=True, og=["ACT-KA-03"],
        description=("Who is responsible for this website, and how to reach me.", "Wer für diese Website verantwortlich ist und wie du mich erreichst."),
        body=impressum)
    PAGES["datenschutz.html"] = dict(
        title=("Privacy Policy", "Datenschutzerklärung"), outside_menu=True, og=["ACT-KA-03"],
        description=("Which data arises when you visit this website, and what happens to it.", "Welche Daten beim Besuch dieser Website anfallen und was mit ihnen geschieht."),
        body=privacy)
