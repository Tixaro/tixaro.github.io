#!/usr/bin/env python3
"""Generate the Bimmer Dashboard app pages (home + FAQ in 12 languages), llms.txt, sitemap.xml and robots.txt.
Static HTML in the existing site style (docs/styles.css). Existing pages are not touched."""
import json
from html import escape
from pathlib import Path

DIST = Path(__file__).resolve().parent / 'docs'
ORIGIN = 'https://tixaro.github.io'
PLAY = 'https://play.google.com/store/apps/details?id=bimmer.dashboard'
LOGO = '<svg class="logo" viewBox="0 0 48 48" aria-hidden="true"><rect x="1" y="1" width="46" height="46" rx="13" fill="#101a24" stroke="#243441"/><path d="M12 31a15 15 0 1 1 24 0" fill="none" stroke="#4cdef3" stroke-width="3" stroke-linecap="round"/><path d="m24 25 8-9" stroke="#e9f1f8" stroke-width="2.5" stroke-linecap="round"/><circle cx="24" cy="25" r="3" fill="#e9f1f8"/></svg>'
PLAY_ICON = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 2.5v19l16.5-9.5z" fill="currentColor"/></svg>'

LANGS = ['pl', 'en', 'de', 'cs', 'es', 'fr', 'hr', 'it', 'lt', 'ro', 'ru', 'sl']
OTHER_LANGS = LANGS[2:]
LANG_NAMES = {'pl': 'Polski', 'en': 'English', 'de': 'Deutsch', 'cs': 'Čeština', 'es': 'Español',
              'fr': 'Français', 'hr': 'Hrvatski', 'it': 'Italiano', 'lt': 'Lietuvių', 'ro': 'Română',
              'ru': 'Русский', 'sl': 'Slovenščina'}
OG_LOCALES = {'pl': 'pl_PL', 'en': 'en_US', 'de': 'de_DE', 'cs': 'cs_CZ', 'es': 'es_ES', 'fr': 'fr_FR',
              'hr': 'hr_HR', 'it': 'it_IT', 'lt': 'lt_LT', 'ro': 'ro_RO', 'ru': 'ru_RU', 'sl': 'sl_SI'}

def lang_path(kind, lang):
    prefix = '' if lang == 'pl' else '/' + lang
    return prefix + '/bimmer-dashboard/' + ('faq/' if kind == 'faq' else '')

PATHS = {kind: {lang: lang_path(kind, lang) for lang in LANGS} for kind in ('home', 'faq')}

T = {
 'pl': dict(
  skip='Przejdź do treści', privacy='Polityka prywatności', app='Bimmer Dashboard', faq='Pytania i odpowiedzi',
  home_nav='Aplikacja', lang_label='Język', play='Pobierz w Google Play', to_faq='Pytania i odpowiedzi →',
  home_title='Bimmer Dashboard – darmowa diagnostyka BMW OBD2 na Android',
  home_desc='Darmowa aplikacja OBD2 do BMW i MINI (E, F, G, U) na Androida: odczyt i kasowanie błędów, DPF, akumulator, TPMS, funkcje serwisowe i parametry na żywo.',
  h1='Bimmer Dashboard', tagline='Diagnostyka BMW i MINI na telefonie z Androidem',
  intro='Bimmer Dashboard zmienia telefon w komputer diagnostyczny do BMW i MINI. Po podłączeniu adaptera OBD pokazuje parametry na żywo, kody błędów, stan DPF, akumulatora i skrzyni biegów, a także odczytuje licznik launch control. Aplikacja wymaga Androida 8.0 lub nowszego.',
  meta=['Android 8.0+', 'BMW: serie E, F, G, I, U', 'MINI: serie R, F, J, U', 'Deweloper: Kodzix'],
  toc='Na tej stronie',
  s_features='Funkcje', s_launch='Licznik launch control', s_cars='Obsługiwane auta i sterowniki',
  s_adapters='Adaptery', s_pro='Menu PRO – bezpłatnie', s_faq='Pytania i odpowiedzi',
  features_intro='Dostępne funkcje zależą od modelu auta, jego sterowników i użytego adaptera.',
  features=[
   ('Parametry na żywo', 'Konfigurowalne wskaźniki, kafelki i wykresy, zapis i odtwarzanie jazdy.'),
   ('Przyspieszenie', 'Pomiar przyspieszenia, np. 0–100 km/h, liczony jednocześnie z danych OBD i z GPS, więc oba wyniki można od razu porównać.'),
   ('Licznik launch control', 'Liczba startów z launch control odczytana ze sterownika skrzyni, silnika albo DSC, z historią odczytów i informacją o kasowaniu licznika zużycia.'),
   ('Kody błędów', 'Odczyt i kasowanie błędów ze wszystkich modułów, z opisami.'),
   ('Silnik i wtryskiwacze', 'Korekty wtryskiwaczy w dieslu i benzynie, korekty mieszanki, wykrywanie wypadania zapłonów z powiadomieniem.'),
   ('Skrzynia biegów', 'Odczyt adaptacji sprzęgieł, reset uczenia i adaptacji skrzyni.'),
   ('DPF', 'Stan filtra, regeneracja i powiadomienie, gdy auto zaczyna wypalanie.'),
   ('Akumulator', 'Naładowanie, stan zdrowia, parametry ładowania i rejestracja wymiany akumulatora.'),
   ('Hamownia drogowa', 'Pomiar mocy i momentu na drodze, z wykresami do porównania i udostępnienia.'),
   ('Dekoder VIN', 'Model, silnik, skrzynia i wyposażenie auta odczytane z VIN.'),
   ('Funkcje serwisowe', 'Kasowanie inspekcji, reset CBS (olej, klocki, płyn hamulcowy, przegląd) i testy podzespołów.'),
   ('TPMS', 'Ciśnienie i temperatura każdej opony z fabrycznych czujników BMW (RDC) albo z czujników TPMS Bluetooth i odbiornika USB, z alarmem za niskiego lub za wysokiego ciśnienia.'),
   ('Modyfikacje samochodu', 'Dla zmodyfikowanych silników: czujnik ciśnienia Rail, czujnik doładowania MAP i przepływomierz MAF, niestandardowe czujniki i własne charakterystyki, osobne odczyty dla dwóch banków silnika i cyfrowe czujniki SENT.'),
  ],
  launch=[
   'Licznik launch control pokazuje, ile razy auto startowało z launch control. Aplikacja odczytuje tę wartość prosto ze sterownika skrzyni, silnika albo DSC (układu stabilizacji toru jazdy).',
   'Oprócz bieżącej liczby startów ekran pokazuje źródło odczytu, zmianę od poprzedniego odczytu oraz historię do 10 wcześniejszych odczytów. W sterownikach, które to zapisują, aplikacja pokazuje też liczbę resetów licznika, liczbę kasowań statystyk zużycia skrzyni i przebieg przy ostatnim takim kasowaniu.',
   'Licznik znajduje się w menu PRO → Skrzynia biegów. Dostęp do niego zależy od modelu sterownika i wersji jego oprogramowania, dlatego nie każde auto z launch control go udostępnia. Przy zakupie używanego auta warto porównać odczyt z historią serwisową. Licznik launch control jest bezpłatny.',
  ],
  cars=[
   'Aplikacja obsługuje BMW serii E, F, G, I i U oraz MINI serii R, F, J i U. Odczyt błędów ze wszystkich modułów obejmuje m.in. BMW E46, E60, E90 i inne modele serii E, a także serie F i G. Zakres dostępnych funkcji zależy od modelu i sterowników.',
   'Aplikacja rozpoznaje sterowniki po ich identyfikacji i dobiera do nich parametry oraz opisy błędów. Łączy się m.in. ze sterownikiem silnika (DME/DDE) i sterownikiem skrzyni biegów (EGS). Starsze BMW serii E korzystają z linii K lub D-CAN, a serie F, G i I z D-CAN lub ENET.',
  ],
  adapters_intro='Do połączenia z autem potrzebny jest adapter OBD. Aplikacja obsługuje:',
  adapters=[
   ('Bluetooth i Wi-Fi zgodne z ELM327', 'Adaptery ELM327 v1.5 i v2.x (także dobre klony) przez Bluetooth klasyczny (SPP), Bluetooth Low Energy (BLE) lub Wi-Fi. Pełne dane BMW daje adapter z protokołami BMW, np. UniCarScan UCSI-2100. Tani ELM327 może pokazywać tylko część parametrów.'),
   ('Kabel USB K+DCAN', 'Natywny kabel K+DCAN podłączony przez USB OTG, dla linii K i D-CAN.'),
   ('ENET (BMW serii F, G i I)', 'Kabel ENET z przejściówką USB-Ethernet albo adapter Wi-Fi ENET. Starsze auta serii E nie mają bramki Ethernet.'),
  ],
  adapters_note='BMW serii G i U połączone przez zwykły ELM327 dają zwykle ograniczone dane, bo za bramką Ethernet dostępne są głównie standardowe parametry OBD.',
  pro=[
   'TPMS pokazuje ciśnienie i temperaturę opon osobno dla każdego z czterech kół. Dane pochodzą z fabrycznych czujników BMW (RDC) w autach, które je mają, albo z czujników TPMS Bluetooth i odbiornika USB w autach bez nich. Czujniki przypisuje się do kół, można ustawić progi ciśnienia dla przedniej i tylnej osi, a aplikacja powiadamia o niskim lub wysokim ciśnieniu. Ciśnienie i temperaturę opon można też wyświetlić na pulpicie.',
   'Modyfikacje samochodu to ekran w menu PRO dla zmodyfikowanych silników. Dla czujnika ciśnienia Rail, czujnika ciśnienia doładowania MAP i przepływomierza MAF możesz wpisać własną charakterystykę niestandardowego czujnika: od 2 do 64 punktów, sygnał wejściowy i odpowiadającą mu wartość. Ekran pokazuje na żywo sygnał czujnika (napięcie, częstotliwość w Hz albo wartość SENT) i wartość przeliczoną według tej charakterystyki, czyli ciśnienie w barach albo masę powietrza w kg/h. W silnikach z dwoma bankami są osobne odczyty dla drugiego banku, a w nowszych sterownikach obsługiwane są cyfrowe czujniki SENT. Charakterystyka zapisuje się dla danego auta, jeśli aplikacja odczyta jego VIN. Funkcja tylko wyświetla wskazania i niczego nie zapisuje w sterowniku, a dostępne sygnały zależą od sterownika silnika.',
   'Bimmer Dashboard jest bezpłatny. Można go pobrać z Google Play, a wszystkie funkcje, w tym menu PRO z odczytem błędów, korektami wtryskiwaczy, DPF, akumulatorem, TPMS, hamownią drogową, dekoderem VIN, funkcjami serwisowymi i licznikiem launch control, są dostępne bezpłatnie, bez subskrypcji i bez zakupu.',
  ],
  faq_teaser='Odpowiedzi na najczęstsze pytania o aplikację, adaptery, obsługiwane auta i funkcje.',
  faq_title='FAQ Bimmer Dashboard – adaptery OBD2, błędy, DPF i serwis',
  faq_desc='86 odpowiedzi o diagnostyce BMW i MINI na Androidzie: jaki adapter OBD2 lub ENET wybrać, kasowanie błędów, DPF, rejestracja akumulatora, TPMS i adaptacje.',
  faq_h1='Pytania i odpowiedzi',
  faq_intro='Najczęstsze pytania o aplikację Bimmer Dashboard do diagnostyki BMW i MINI na Androida. Szczegóły funkcji są na <a href="/bimmer-dashboard/">stronie aplikacji</a>.',
  back='← Strona aplikacji',
  safety='Nie obsługuj aplikacji podczas jazdy. Bimmer Dashboard jest niezależną aplikacją, niepowiązaną z BMW AG.',
 ),
 'en': dict(
  skip='Skip to content', privacy='Privacy policy', app='Bimmer Dashboard', faq='FAQ',
  home_nav='App', lang_label='Language', play='Get it on Google Play', to_faq='Questions and answers →',
  home_title='Bimmer Dashboard – BMW and MINI diagnostics for Android',
  home_desc='Bimmer Dashboard is an Android app for BMW and MINI diagnostics via an OBD adapter: live parameters, fault codes, DPF, battery, gearbox and the launch control counter.',
  h1='Bimmer Dashboard', tagline='BMW and MINI diagnostics on your Android phone',
  intro='Bimmer Dashboard turns your phone into a diagnostic computer for BMW and MINI. Once an OBD adapter is connected, it shows live parameters, fault codes, DPF, battery and gearbox status, and reads the launch control counter. The app requires Android 8.0 or newer.',
  meta=['Android 8.0+', 'BMW: E, F, G, I, U series', 'MINI: R, F, J, U series', 'Developer: Kodzix'],
  toc='On this page',
  s_features='Features', s_launch='Launch control counter', s_cars='Supported cars and control units',
  s_adapters='Adapters', s_pro='PRO menu – free', s_faq='Questions and answers',
  features_intro='Available features depend on the car model, its control units and the adapter used.',
  features=[
   ('Live parameters', 'Configurable gauges, tiles and charts, recording and playback of your drive.'),
   ('Acceleration', 'Acceleration measurement, e.g. 0–100 km/h (0–62 mph), calculated simultaneously from OBD data and from GPS, so you can compare both results right away.'),
   ('Launch control counter', 'The number of launch control starts read from the gearbox, engine or DSC control unit, with the reading history and information about any clearing of the wear counter.'),
   ('Fault codes', 'Read and clear faults from all modules, with descriptions.'),
   ('Engine and injectors', 'Injector corrections on diesel and petrol, fuel trims, and misfire detection with notification.'),
   ('Gearbox', 'Read clutch adaptations, reset of gearbox learning and adaptations.'),
   ('DPF', 'Filter status, regeneration and a notification when the car starts burning off the filter.'),
   ('Battery', 'Charge level, state of health, charging parameters and battery replacement registration.'),
   ('Road dyno', 'Power and torque measurement on the road, with charts to compare and share.'),
   ('VIN decoder', "Your car's model, engine, gearbox and equipment, read from the VIN."),
   ('Service functions', 'Inspection reset, CBS reset (oil, brake pads, brake fluid, vehicle check) and component tests.'),
   ('TPMS', 'Tyre pressure and temperature of each tyre from the factory BMW sensors (RDC) or from Bluetooth TPMS sensors and a USB receiver, with low or high pressure alerts.'),
   ('Vehicle modifications', 'For modified engines: fuel rail pressure (Rail), boost pressure (MAP) and mass airflow (MAF) sensors, non-standard sensors and custom calibration curves, separate readings for two engine banks, and digital SENT sensors.'),
  ],
  launch=[
   'The launch control counter shows how many times the car has started with launch control. The app reads this value straight from the gearbox, engine or DSC (stability control) control unit.',
   'Besides the current number of starts, the screen shows the source of the reading, the change since the previous reading and a history of up to 10 earlier readings. For control units that store it, the app also shows the number of counter resets, the number of times the gearbox wear statistics were cleared and the odometer reading at the last clearing.',
   'The counter is in the PRO → Gearbox menu. Access depends on the control unit model and its software version, so not every car with launch control provides it. When buying a used car, it is worth comparing the reading with the service history. The launch control counter is free.',
  ],
  cars=[
   'The app supports BMW E, F, G, I and U series and MINI R, F, J and U series. Reading faults from all modules covers, among others, BMW E46, E60, E90 and other E series models, as well as the F and G series. The range of available features depends on the model and control units.',
   'The app identifies control units by their identification data and selects the matching parameters and fault descriptions. It communicates with, among others, the engine control unit (DME/DDE) and the gearbox control unit (EGS). Older BMW E series cars use K-line or D-CAN, while the F, G and I series use D-CAN or ENET.',
  ],
  adapters_intro='An OBD adapter is needed to connect to the car. The app supports:',
  adapters=[
   ('ELM327-compatible Bluetooth and Wi-Fi', 'ELM327 v1.5 and v2.x adapters (including good clones) over classic Bluetooth (SPP), Bluetooth Low Energy (BLE) or Wi-Fi. Full BMW data comes from an adapter with BMW protocols, e.g. UniCarScan UCSI-2100. A cheap ELM327 may show only some parameters.'),
   ('USB K+DCAN cable', 'A native K+DCAN cable connected via USB OTG, for K-line and D-CAN.'),
   ('ENET (BMW F, G and I series)', 'An ENET cable with a USB-Ethernet adapter, or an ENET Wi-Fi adapter. Older E series cars do not have an Ethernet gateway.'),
  ],
  adapters_note='BMW G and U series cars connected through a plain ELM327 usually provide limited data, because behind the Ethernet gateway mostly standard OBD parameters are available.',
  pro=[
   'TPMS shows tyre pressure and temperature separately for each of the four wheels. The data comes from the factory BMW sensors (RDC) in cars that have them, or from Bluetooth TPMS sensors and a USB receiver in cars without them. Sensors are assigned to wheels, pressure limits can be set for the front and rear axle, and the app alerts you to low or high pressure. Tyre pressure and temperature can also be shown on the dashboard.',
   'Vehicle modifications is a screen in the PRO menu for modified engines. For the fuel rail pressure sensor (Rail), the boost pressure sensor (MAP) and the mass airflow sensor (MAF) you can enter your own calibration curve for a non-standard sensor: 2 to 64 points, each an input signal and the matching value. The screen shows the live sensor signal (voltage, frequency in Hz or SENT value) and the value recalculated with that curve, that is pressure in bar or air mass in kg/h. On engines with two banks there are separate readings for the second bank, and newer engine control units support digital SENT sensors. The curve is saved for the car if the app can read its VIN. The feature only displays readings and writes nothing to the control unit, and the available signals depend on the engine control unit.',
   'Bimmer Dashboard is free. It can be downloaded from Google Play, and all features, including the PRO menu with fault reading, injector corrections, DPF, battery, TPMS, road dyno, VIN decoder, service functions and the launch control counter, are available free of charge, with no subscription or purchase.',
  ],
  faq_teaser='Answers to common questions about the app, adapters, supported cars and features.',
  faq_title='BMW and MINI diagnostics on Android | Bimmer Dashboard FAQ',
  faq_desc='How to connect to a BMW or MINI, scan for fault codes and track DPF regeneration. Find adapter tips, E46 GM 5L40 readings and Launch Control counter help.',
  faq_h1='Questions and answers',
  faq_intro='Common questions about the Bimmer Dashboard app for BMW and MINI diagnostics on Android. Feature details are on the <a href="/en/bimmer-dashboard/">app page</a>.',
  back='← App page',
  safety='Do not operate the app while driving. Bimmer Dashboard is an independent app, not affiliated with BMW AG.',
 ),
}

import importlib.util
for _lang in OTHER_LANGS:
    _spec = importlib.util.spec_from_file_location('i18n_' + _lang, Path(__file__).resolve().parent / 'i18n' / (_lang + '.py'))
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    T[_lang] = _mod.T
FAQ_SECTIONS = {}
for _lang in LANGS:
    _spec = importlib.util.spec_from_file_location('faq_' + _lang, Path(__file__).resolve().parent / 'faq' / (_lang + '.py'))
    _mod = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    FAQ_SECTIONS[_lang] = _mod.SECTIONS
_spec = importlib.util.spec_from_file_location('adapters_data', Path(__file__).resolve().parent / 'adapters' / 'adapters_data.py')
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
ADAPTERS = _mod.L
ADAPTER_GROUPS = _mod.GROUPS
FAQ = {_lang: [qa for _, qs in _s for qa in qs] for _lang, _s in FAQ_SECTIONS.items()}
T['pl']['icon_alt'] = 'Ikona aplikacji Bimmer Dashboard'
T['en']['icon_alt'] = 'Bimmer Dashboard app icon'

def url(kind, lang):
    return ORIGIN + PATHS[kind][lang]

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c') + '</' + 'script>'

APP_ID = ORIGIN + '/bimmer-dashboard/#app'

def app_schema(lang):
    t = T[lang]
    return {
        '@context': 'https://schema.org', '@type': 'SoftwareApplication', '@id': APP_ID,
        'name': 'Bimmer Dashboard', 'alternateName': 'Bimmer Dashboard do BMW OBD' if lang == 'pl' else 'Bimmer Dashboard for BMW OBD',
        'description': t['home_desc'], 'url': url('home', lang), 'downloadUrl': PLAY, 'installUrl': PLAY,
        'isAccessibleForFree': True,
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
        'operatingSystem': 'Android 8.0+', 'applicationCategory': 'AutoAndVehicles',
        'inLanguage': lang, 'image': ORIGIN + '/bimmer-dashboard/icon-512.png',
        'featureList': [ADAPTERS[lang]['title'] + ': ' + ', '.join(dict.fromkeys(
            name for g in ('bt', 'wifi', 'usb', 'enet') for name, _, _, _ in ADAPTER_GROUPS[g]))],
        'author': {'@type': 'Organization', 'name': 'Kodzix', 'url': ORIGIN + '/'},
        'publisher': {'@type': 'Organization', 'name': 'Kodzix', 'url': ORIGIN + '/'},
    }

def faq_schema(lang):
    return {
        '@context': 'https://schema.org', '@type': 'FAQPage', '@id': url('faq', lang) + '#faq',
        'url': url('faq', lang), 'inLanguage': lang, 'name': T[lang]['faq_title'],
        'about': {'@id': APP_ID},
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a + (' ' + ADAPTERS[lang]['faq_link'] if i in ADAPTER_FAQ else '')}} for i, (q, a) in enumerate(FAQ[lang], 1)],
    }

def shell(lang, kind, title, description, schemas, content):
    t = T[lang]
    privacy_path = '/privacy/' if lang == 'pl' else '/en/privacy/'
    cur = lambda l: ' aria-current="page"' if l == lang else ''
    nav_home = ' aria-current="page"' if kind == 'home' else ''
    nav_faq = ' aria-current="page"' if kind == 'faq' else ''
    og_locale = OG_LOCALES[lang]
    hreflang = ''.join(f'<link rel="alternate" hreflang="{l}" href="{url(kind, l)}">' for l in LANGS)
    hreflang += f'<link rel="alternate" hreflang="x-default" href="{url(kind, 'en')}">'
    switcher = ''.join(f'<a href="{PATHS[kind][l]}" lang="{l}" hreflang="{l}"{cur(l)}>{LANG_NAMES[l]}</a>' for l in LANGS)
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description, quote=True)}">
<meta name="theme-color" content="#070d13"><link rel="stylesheet" href="/styles.css"><link rel="stylesheet" href="/bimmer-dashboard/app.css">
<link rel="canonical" href="{url(kind, lang)}">
{hreflang}
<link rel="icon" type="image/png" href="/bimmer-dashboard/icon-512.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="Bimmer Dashboard"><meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}"><meta property="og:url" content="{url(kind, lang)}"><meta property="og:image" content="{ORIGIN}/bimmer-dashboard/icon-512.png"><meta property="og:locale" content="{og_locale}">
<meta name="twitter:card" content="summary">
{''.join(ld(s) for s in schemas)}
</head><body><a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap"><a class="brand" href="{PATHS['home'][lang]}">{LOGO}<span>Bimmer Dashboard<small>ANDROID</small></span></a>
<nav class="site-nav" aria-label="{t['app']}"><a href="{PATHS['home'][lang]}"{nav_home}>{t['home_nav']}</a><a href="{PATHS['faq'][lang]}"{nav_faq}>{t['faq']}</a></nav>
<nav class="language" aria-label="{t['lang_label']}">{switcher}</nav></div></header>
{content}
<footer><div class="wrap"><div><p>Bimmer Dashboard · Kodzix</p><p>Konrad Koszela</p><p>Android · bimmer.dashboard</p></div><div><a href="{PATHS['home']['pl']}">Bimmer Dashboard</a> · <a href="{PATHS['faq']['pl']}">Pytania i odpowiedzi</a><br><a href="{PATHS['home']['en']}" lang="en">Bimmer Dashboard (English)</a> · <a href="{PATHS['faq']['en']}" lang="en">FAQ</a><br><a href="/privacy/">Polityka prywatności</a> · <a href="/en/privacy/" lang="en">Privacy policy</a><br><a href="/delete-data/">Usuwanie danych</a> · <a href="/en/delete-data/" lang="en">Data deletion</a><br><a class="contact" href="mailto:kodzixdev@gmail.com">kodzixdev@gmail.com</a></div></div></footer>
</body></html>
'''

def play_button(lang):
    return f'<a class="play" href="{PLAY}">{PLAY_ICON}<span>{T[lang]["play"]}</span></a>'

def home(lang):
    t = T[lang]
    privacy_path = '/privacy/' if lang == 'pl' else '/en/privacy/'
    toc_items = [('features', t['s_features']), ('launch-control', t['s_launch']), ('cars', t['s_cars']),
                 ('adapters', t['s_adapters']), ('pro', t['s_pro']), ('faq', t['s_faq'])]
    toc = ''.join(f'<a href="#{i}">{escape(n)}</a>' for i, n in toc_items)
    feats = ''.join(f'<li><strong>{escape(a)}</strong><span>{escape(b)}</span></li>' for a, b in t['features'])
    launch = ''.join(f'<p>{escape(p)}</p>' for p in t['launch'])
    cars = ''.join(f'<p>{escape(p)}</p>' for p in t['cars'])
    a = ADAPTERS[lang]
    def adapter_list(group):
        rows = ''
        for name, dk, confirmed, sfx in ADAPTER_GROUPS[group]:
            label = name + (' ' + a['sfx_' + sfx] if sfx else '')
            badge = f' <span class="badge">{escape(a["badge"])}</span>' if confirmed else ''
            rows += f'<li><strong>{escape(label)}</strong>{badge}<span>{escape(a[dk])}</span></li>'
        return f'<ul class="adapters">{rows}</ul>'
    adapters = ''.join(f'<li><strong>{escape(x)}</strong> – {escape(y)}</li>' for x, y in t['adapters'])
    groups = ''.join(f'<h3 id="adapters-{gid}">{escape(a[gk])}</h3>{adapter_list(g)}' + (f'<p>{escape(a["enet_note"])}</p>' if g == 'enet' else '')
                     for gid, gk, g in (('bluetooth', 'g_bt', 'bt'), ('wifi', 'g_wifi', 'wifi'), ('usb', 'g_usb', 'usb'), ('enet', 'g_enet', 'enet'), ('basic', 'g_basic', 'basic')))
    pro = ''.join(f'<p>{escape(p)}</p>' for p in t['pro'])
    meta = ''.join(f'<span>{escape(m)}</span>' for m in t['meta'])
    content = f'''<div class="hero app-hero"><div class="wrap hero-grid"><div><div class="eyebrow">Android</div><h1>{escape(t['h1'])}</h1>
<p class="tagline">{escape(t['tagline'])}</p><p class="intro">{escape(t['intro'])}</p>
<div class="cta">{play_button(lang)}<a class="secondary" href="{PATHS['faq'][lang]}">{escape(t['to_faq'])}</a><a class="secondary" href="{privacy_path}">{escape(t['privacy'])}</a></div>
<div class="meta">{meta}</div></div><img class="app-icon" src="/bimmer-dashboard/icon-512.png" width="180" height="180" alt="{escape(t['icon_alt'], quote=True)}"></div></div>
<main id="main" class="wrap layout"><nav class="toc" aria-label="{t['toc']}"><strong>{t['toc']}</strong>{toc}</nav><article>
<section id="features"><h2>{escape(t['s_features'])}</h2><p>{escape(t['features_intro'])}</p><ul class="features">{feats}</ul></section>
<section id="launch-control"><h2>{escape(t['s_launch'])}</h2>{launch}</section>
<section id="cars"><h2>{escape(t['s_cars'])}</h2>{cars}</section>
<section id="adapters"><h2>{escape(t['s_adapters'])}</h2><p>{escape(t['adapters_intro'])}</p><ul>{adapters}</ul><p>{escape(t['adapters_note'])}</p>
<div id="supported-adapters"><h3 class="adapters-title">{escape(a['title'])}</h3><p>{escape(a['intro'])}</p>{groups}</div></section>
<section id="pro"><h2>{escape(t['s_pro'])}</h2>{pro}</section>
<section id="faq"><h2>{escape(t['s_faq'])}</h2><p>{escape(t['faq_teaser'])}</p><p><a href="{PATHS['faq'][lang]}">{escape(t['to_faq'])}</a></p>
<div class="cta">{play_button(lang)}<a class="secondary" href="{privacy_path}">{escape(t['privacy'])}</a></div><p class="note">{escape(t['safety'])}</p></section>
</article></main>'''
    return shell(lang, 'home', t['home_title'], t['home_desc'], [app_schema(lang)], content)

ADAPTER_FAQ = {3, 4, 5, 6, 35, 36, 37, 38, 40}

# Keep the existing question numbers stable across language versions and deep links.
RELATED_FAQ = {
    1: 51, 4: 35, 5: 37, 6: 38, 9: 56, 10: 41, 11: 43, 13: 63,
    17: 59, 19: 50, 21: 57, 22: 71, 24: 70, 25: 75, 30: 65,
    40: 53, 41: 46, 51: 1, 54: 35, 59: 17, 72: 73, 79: 80,
}

def faq(lang):
    t = T[lang]
    items, toc, n = '', '', 0
    for si, (title, qs) in enumerate(FAQ_SECTIONS[lang], 1):
        body = ''
        for q, a in qs:
            n += 1
            link = f' <a href="{PATHS['home'][lang]}#supported-adapters">{escape(ADAPTERS[lang]["faq_link"])}</a>' if n in ADAPTER_FAQ else ''
            body += f'<h3 id="q{n}"><a href="#q{n}">{escape(q)}</a></h3><p>{escape(a)}{link}</p>'
            if n in RELATED_FAQ:
                target = RELATED_FAQ[n]
                label = escape(FAQ[lang][target - 1][0])
                body += f'<a class="related" href="#q{target}">→ {label}</a>'
        back = f'<a class="back-toc" href="#topics">↑ {escape(t["toc"])}</a>'
        items += f'<section id="s{si}"><h2>{escape(title)}</h2>{body}{back}</section>'
        toc += f'<a href="#s{si}">{escape(title)}</a>'
    content = f'''<div class="hero"><div class="wrap"><div class="eyebrow">Bimmer Dashboard · Kodzix</div><h1>{escape(t['faq_h1'])}</h1>
<p class="intro">{t['faq_intro']}</p><div class="cta">{play_button(lang)}<a class="secondary" href="{PATHS['home'][lang]}">{escape(t['back'])}</a></div></div></div>
<main id="main" class="wrap layout"><nav class="toc" id="topics" aria-label="{t['toc']}"><strong>{t['toc']}</strong>{toc}</nav><article class="faq">{items}</article></main>'''
    return shell(lang, 'faq', t['faq_title'], t['faq_desc'], [faq_schema(lang)], content)

CSS = '''/* Bimmer Dashboard app pages - additions to styles.css */
.faq h3 a{color:inherit;text-decoration:none}.faq h3 a:hover,.faq h3 a:focus-visible{text-decoration:underline}
.faq h3:target,.faq section:target h2{color:var(--accent)}
.faq .related,.faq .back-toc{display:block;width:fit-content;font-size:14px;line-height:1.55;padding:4px 0}
.faq .back-toc{margin-top:16px;color:var(--muted)}
#topics a,.faq h3{overflow-wrap:anywhere}
@media screen and (min-width:761px){#topics{max-height:calc(100vh - 56px);overflow-y:auto}}
@media screen and (max-width:480px){#topics{columns:1}#topics a{font-size:14px;padding:7px 0}}
@media print{.faq .related,.faq .back-toc{display:none}}
.site-nav{display:flex;gap:18px;font-size:14px;margin-left:auto}.site-nav a{color:var(--muted);text-decoration:none}.site-nav a[aria-current],.site-nav a:hover{color:var(--accent)}
.app-hero{padding:64px 0 52px}.hero-grid{display:grid;grid-template-columns:minmax(0,1fr) 200px;gap:40px;align-items:center}.app-hero h1{font-size:clamp(38px,6vw,62px);line-height:1.1;letter-spacing:-2px;margin:16px 0 10px}.tagline{font-size:22px;margin:0 0 16px;color:var(--text)}.app-icon{width:180px;height:180px;border-radius:40px;border:1px solid var(--line)}
.cta{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center;margin-top:26px}.play{display:inline-flex;align-items:center;gap:10px;background:var(--accent);color:#04141a;font-weight:700;padding:12px 20px;border-radius:12px;text-decoration:none}.play:hover{filter:brightness(1.08)}.secondary{font-size:15px}
.features{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0 0}.features li{border:1px solid var(--line);background:var(--panel);border-radius:14px;padding:16px 18px;margin:0}.features strong{display:block;margin-bottom:4px}.features span{color:#c7d5df;font-size:14px}
.language{flex-wrap:wrap;justify-content:flex-end;gap:6px 14px;max-width:640px}.note{font-size:13px;color:var(--muted);margin-top:22px}.adapters-title{font-size:20px;margin:32px 0 12px}#supported-adapters h3{font-size:17px;margin:24px 0 8px}ul.adapters{list-style:none;padding:0;display:grid;gap:8px;margin:8px 0 0}ul.adapters li{border:1px solid var(--line);background:var(--panel);border-radius:10px;padding:10px 14px;margin:0;overflow-wrap:anywhere}ul.adapters strong{display:inline}ul.adapters li>span:not(.badge){display:block}.badge{display:inline-block;margin-left:8px;padding:1px 8px;border:1px solid var(--accent);border-radius:999px;font-size:11px;color:var(--accent);white-space:nowrap;vertical-align:middle}.faq h2{font-size:24px;margin-top:40px}.faq h3{font-size:18px;margin:28px 0 8px;scroll-margin-top:80px}
@media(max-width:760px){.top .wrap{flex-wrap:wrap;padding-top:14px;padding-bottom:12px;gap:10px 16px}.site-nav{order:3;width:100%;margin-left:0}.hero-grid{grid-template-columns:1fr}.app-icon{width:110px;height:110px;border-radius:26px;order:-1}.app-hero{padding:36px 0 30px}.app-hero h1{letter-spacing:-1px}.tagline{font-size:18px}.features{grid-template-columns:1fr}.language{width:100%;justify-content:flex-start;gap:6px 14px}}
'''

LLMS = f'''# Bimmer Dashboard

> Bimmer Dashboard is an Android app (package bimmer.dashboard) by Kodzix for BMW and MINI diagnostics over an OBD adapter. It shows live engine and gearbox parameters and offers fault reading and clearing, injector corrections, DPF status, battery data, gearbox adaptations, a road dyno, a VIN decoder, service resets and a launch control counter.

Key facts:

- Platform: Android 8.0 or newer. The app is free to download on Google Play, and all features, including the PRO menu (fault reading, injector corrections, DPF, battery, TPMS, road dyno, VIN decoder, service functions and the launch control counter), are available free of charge, with no subscription or purchase.
- Supported cars: BMW E, F, G, I and U series and MINI R, F, J and U series. Available features depend on the model and control units.
- Adapters: ELM327-compatible Bluetooth (SPP/BLE) or Wi-Fi adapters, USB K+DCAN cable (OTG), ENET cable with USB-Ethernet or ENET Wi-Fi adapter (BMW F, G and I series). Full BMW data comes from an adapter with BMW protocols, e.g. UniCarScan UCSI-2100.
- Supported adapters, Bluetooth (Classic SPP and BLE): UniCarScan UCSI-2000 / UCSI-2100; OBDLink CX, MX+, LX; vLinker BM, BM+, MC, MC+; Vgate iCar Pro, Vgate IOS-Vlink, V-LINK, Vgate; Veepeak OBDCheck BLE, BLE+; NEXAS NexLink; ELM327 v1.5 / v2.x; Bluetooth K+DCAN adapters that send BMW telegrams directly.
- Supported adapters, Wi-Fi: ELM327 Wi-Fi; vLinker BM Wi-Fi, MC Wi-Fi; Wi-Fi K+DCAN adapters that send BMW telegrams directly.
- Supported adapters, USB (OTG): K+DCAN / DCAN USB cable (FTDI FT232R and other FTDI, Prolific PL2303, Silicon Labs CP210x, WCH CH340/CH341, USB CDC).
- Supported adapters, ENET (BMW F, G and I series): ENET cable with USB-Ethernet adapter; ENET Wi-Fi adapters, e.g. MHD ENET Wi-Fi, bootmod3 (bm3) ENET Wi-Fi, UniCarScan UCSI-3000 ENET Wi-Fi, xA Ultra Wi-Fi, DITUPA OBD Wi-Fi, Exctool ENET Wi-Fi, BMDiag ENET Wi-Fi, KIES ENET Wi-Fi.
- Basic ELM327 clones over Bluetooth or Wi-Fi work with the app, but may show only some parameters.
- Full list: {ORIGIN}/bimmer-dashboard/#supported-adapters and the same section on each language version of the app page.
- Launch control counter (PRO → Gearbox): reads how many times the car started with launch control from the gearbox, engine or DSC control unit; shows the reading history (up to 10 earlier readings) and, where the control unit stores it, counter resets and gearbox wear statistics clearings with the odometer at the last clearing. The launch control counter is free.
- TPMS: tyre pressure and temperature for each of the four wheels, read from the factory BMW sensors (RDC) in cars that have them, or from Bluetooth TPMS sensors or a USB receiver in cars without them; sensors assigned to wheels, pressure limits per axle, low/high pressure alerts, readings can be shown on the dashboard.
- Vehicle modifications (PRO → Vehicle modifications): for modified engines; fuel rail pressure (Rail), boost pressure (MAP) and mass airflow (MAF) sensors, including non-standard sensors with custom calibration curves of 2 to 64 points; live preview of the sensor signal (voltage, Hz or SENT) and the recalculated value (pressure in bar or air mass in kg/h); separate readings for two engine banks; digital SENT sensors in newer engine control units. Display only, nothing is written to the control unit. Available signals depend on the engine control unit.
- Other features: live gauges and charts with recording, acceleration measurement from OBD and GPS, fault codes with descriptions, injector corrections and fuel trims, misfire notification, DPF regeneration status, battery state of health and replacement registration, CBS/SIA service resets, component tests.

## Pages

- [Bimmer Dashboard – app page (Polish)]({ORIGIN}/bimmer-dashboard/)
- [Bimmer Dashboard – app page (English)]({ORIGIN}/en/bimmer-dashboard/)
- [FAQ (Polish)]({ORIGIN}/bimmer-dashboard/faq/)
- [FAQ (English)]({ORIGIN}/en/bimmer-dashboard/faq/)
- [Google Play]({PLAY})

## Privacy

- [Privacy policy (Polish)]({ORIGIN}/privacy/)
- [Privacy policy (English)]({ORIGIN}/en/privacy/)
- [Data deletion (Polish)]({ORIGIN}/delete-data/)
- [Data deletion (English)]({ORIGIN}/en/delete-data/)

Bimmer Dashboard is an independent app, not affiliated with BMW AG.
'''

LLMS_OTHER = '## Other languages\n\n' + '\n'.join(
    f"- [Bimmer Dashboard – {LANG_NAMES[l]}]({ORIGIN}{PATHS['home'][l]})" for l in OTHER_LANGS) + '\n\n'

SITEMAP_URLS = ['/', '/privacy/', '/en/privacy/', '/delete-data/', '/en/delete-data/',
                '/bimmer-dashboard/', '/en/bimmer-dashboard/', '/bimmer-dashboard/faq/', '/en/bimmer-dashboard/faq/'] + \
    [PATHS[kind][lang] for lang in OTHER_LANGS for kind in ('home', 'faq')]

def sitemap():
    items = ''.join(f'  <url><loc>{ORIGIN}{u}</loc></url>\n' for u in SITEMAP_URLS)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + '</urlset>\n'

def write(path, text):
    dest = DIST / path.strip('/')
    if path.endswith('/'):
        dest = dest / 'index.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding='utf-8')

def main():
    for lang in LANGS:
        write(PATHS['home'][lang], home(lang))
        write(PATHS['faq'][lang], faq(lang))
    write('/bimmer-dashboard/app.css', CSS)
    write('/llms.txt', LLMS.replace('## Privacy', LLMS_OTHER + '## Privacy'))
    write('/sitemap.xml', sitemap())
    write('/robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: ' + ORIGIN + '/sitemap.xml\n')
    print('Draft pages written.')

if __name__ == '__main__':
    main()
