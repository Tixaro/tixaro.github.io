#!/usr/bin/env python3
"""Generate the draft Bimmer Dashboard app pages (PL/EN home + FAQ), llms.txt, sitemap.xml and robots.txt.
Static HTML in the existing site style (docs/styles.css). Existing pages are not touched."""
import json
from html import escape
from pathlib import Path

DIST = Path(__file__).resolve().parent / 'docs'
ORIGIN = 'https://tixaro.github.io'
PLAY = 'https://play.google.com/store/apps/details?id=bimmer.dashboard'
LOGO = '<svg class="logo" viewBox="0 0 48 48" aria-hidden="true"><rect x="1" y="1" width="46" height="46" rx="13" fill="#101a24" stroke="#243441"/><path d="M12 31a15 15 0 1 1 24 0" fill="none" stroke="#4cdef3" stroke-width="3" stroke-linecap="round"/><path d="m24 25 8-9" stroke="#e9f1f8" stroke-width="2.5" stroke-linecap="round"/><circle cx="24" cy="25" r="3" fill="#e9f1f8"/></svg>'
PLAY_ICON = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 2.5v19l16.5-9.5z" fill="currentColor"/></svg>'

PATHS = {
    'home': {'pl': '/bimmer-dashboard/', 'en': '/en/bimmer-dashboard/'},
    'faq': {'pl': '/bimmer-dashboard/faq/', 'en': '/en/bimmer-dashboard/faq/'},
}

T = {
 'pl': dict(
  skip='Przejdź do treści', privacy='Polityka prywatności', app='Bimmer Dashboard', faq='Pytania i odpowiedzi',
  home_nav='Aplikacja', lang_label='Język', play='Pobierz w Google Play', to_faq='Pytania i odpowiedzi →',
  home_title='Bimmer Dashboard – diagnostyka BMW i MINI na Androida',
  home_desc='Bimmer Dashboard to aplikacja na Androida do diagnostyki BMW i MINI przez adapter OBD: parametry na żywo, kody błędów, DPF, akumulator, skrzynia biegów i licznik launch control.',
  h1='Bimmer Dashboard', tagline='Diagnostyka BMW i MINI na telefonie z Androidem',
  intro='Bimmer Dashboard zmienia telefon w komputer diagnostyczny do BMW i MINI. Po podłączeniu adaptera OBD pokazuje parametry na żywo, kody błędów, stan DPF, akumulatora i skrzyni biegów, a także odczytuje licznik launch control. Aplikacja wymaga Androida 8.0 lub nowszego.',
  meta=['Android 8.0+', 'BMW: serie E, F, G, I, U', 'MINI: serie R, F, J, U', 'Deweloper: Kodzix'],
  toc='Na tej stronie',
  s_features='Funkcje', s_launch='Licznik launch control', s_cars='Obsługiwane auta i sterowniki',
  s_adapters='Adaptery', s_pro='Wersja bezpłatna i PRO', s_faq='Pytania i odpowiedzi',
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
   ('TPMS', 'Odczyt ciśnienia w oponach z czujników TPMS przez USB lub Bluetooth.'),
  ],
  launch=[
   'Licznik launch control pokazuje, ile razy auto startowało z launch control. Aplikacja odczytuje tę wartość prosto ze sterownika skrzyni, silnika albo DSC (układu stabilizacji toru jazdy), a w części aut także ze sterownika napędu elektrycznego.',
   'Oprócz bieżącej liczby startów ekran pokazuje źródło odczytu, zmianę od poprzedniego odczytu oraz historię do 10 wcześniejszych odczytów. W sterownikach, które to zapisują, aplikacja pokazuje też liczbę resetów licznika, liczbę kasowań statystyk zużycia skrzyni i przebieg przy ostatnim takim kasowaniu.',
   'Licznik znajduje się w menu PRO → Skrzynia biegów. Dostęp do niego zależy od modelu sterownika i wersji jego oprogramowania, dlatego nie każde auto z launch control go udostępnia. Przy zakupie używanego auta warto porównać odczyt z historią serwisową.',
  ],
  launch_sources_title='Sterowniki, z których aplikacja odczytuje licznik:',
  launch_sources=[
   ('Sterownik skrzyni', 'SMG2, SMG_60, GS30, SSG_60, DKG_90, DKG_10, GSZF04GA, GSZF04GD, GSZF04GF, GSZF04GN, GSAW01, GSAW02FH, GSAW02FP'),
   ('Sterownik silnika', 'D83BX7C0, D94BX7A0, DME98_R, DME98_L, DME9FF_R, DME9X2'),
   ('Sterownik napędu elektrycznego', 'CCU_01, CCU_22, TEE1_01, TEE1_50, TEE2_50'),
   ('Sterownik stabilizacji toru jazdy', 'DSC_87'),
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
   'Bimmer Dashboard można pobrać bezpłatnie z Google Play; wersja w sklepie zawiera reklamy. Funkcje diagnostyczne, takie jak odczyt błędów, korekty wtryskiwaczy, DPF, akumulator, TPMS, hamownia drogowa, dekoder VIN, funkcje serwisowe i licznik launch control, znajdują się w menu PRO.',
   'Gdy w danej wersji reklamy są włączone, PRO odblokowuje się na czas sesji po obejrzeniu trzech dobrowolnych reklam. Odblokowanie trwa do całkowitego zamknięcia aplikacji.',
  ],
  faq_teaser='Odpowiedzi na najczęstsze pytania o aplikację, adaptery, obsługiwane auta i funkcje.',
  faq_title='Bimmer Dashboard – pytania i odpowiedzi',
  faq_desc='Odpowiedzi na pytania o Bimmer Dashboard: aplikacja OBD do BMW E46, licznik launch control, adaptery ELM327, kasowanie błędów, DPF, olej i PRO.',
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
  s_adapters='Adapters', s_pro='Free version and PRO', s_faq='Questions and answers',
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
   ('TPMS', 'Tyre pressure readings from TPMS sensors over USB or Bluetooth.'),
  ],
  launch=[
   'The launch control counter shows how many times the car has started with launch control. The app reads this value straight from the gearbox, engine or DSC (stability control) control unit, and in some cars from the electric drive control unit.',
   'Besides the current number of starts, the screen shows the source of the reading, the change since the previous reading and a history of up to 10 earlier readings. For control units that store it, the app also shows the number of counter resets, the number of times the gearbox wear statistics were cleared and the odometer reading at the last clearing.',
   'The counter is in the PRO → Gearbox menu. Access depends on the control unit model and its software version, so not every car with launch control provides it. When buying a used car, it is worth comparing the reading with the service history.',
  ],
  launch_sources_title='Control units the app reads the counter from:',
  launch_sources=[
   ('Gearbox control unit', 'SMG2, SMG_60, GS30, SSG_60, DKG_90, DKG_10, GSZF04GA, GSZF04GD, GSZF04GF, GSZF04GN, GSAW01, GSAW02FH, GSAW02FP'),
   ('Engine control unit', 'D83BX7C0, D94BX7A0, DME98_R, DME98_L, DME9FF_R, DME9X2'),
   ('Electric drive control unit', 'CCU_01, CCU_22, TEE1_01, TEE1_50, TEE2_50'),
   ('Stability control unit', 'DSC_87'),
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
   'Bimmer Dashboard is a free download on Google Play; the store version contains ads. Diagnostic tools such as fault reading, injector corrections, DPF, battery, TPMS, road dyno, VIN decoder, service functions and the launch control counter are in the PRO menu.',
   'When ads are enabled in a given version, PRO is unlocked for the current session after watching three optional ads. The unlock lasts until the app is fully closed.',
  ],
  faq_teaser='Answers to common questions about the app, adapters, supported cars and features.',
  faq_title='Bimmer Dashboard – questions and answers',
  faq_desc='Answers about Bimmer Dashboard: an OBD app for BMW E46, the launch control counter, ELM327 adapters, clearing fault codes, DPF, oil and PRO.',
  faq_h1='Questions and answers',
  faq_intro='Common questions about the Bimmer Dashboard app for BMW and MINI diagnostics on Android. Feature details are on the <a href="/en/bimmer-dashboard/">app page</a>.',
  back='← App page',
  safety='Do not operate the app while driving. Bimmer Dashboard is an independent app, not affiliated with BMW AG.',
 ),
}

FAQ = {
 'pl': [
  ('Jaka aplikacja OBD do BMW E46?',
   'Bimmer Dashboard to aplikacja na Androida do diagnostyki BMW, także E46. Pokazuje parametry silnika i skrzyni na żywo, odczytuje i kasuje błędy ze wszystkich modułów E46, a w dieslu mierzy korekty wtryskiwaczy. Łączy się przez adapter ELM327 Bluetooth lub Wi-Fi albo kabel USB K+DCAN.'),
  ('Jak sprawdzić licznik launch control w BMW M?',
   'W Bimmer Dashboard otwórz PRO → Skrzynia biegów → Licznik Launch Control i naciśnij odczyt. Aplikacja pokaże liczbę startów z launch control zapisaną w sterowniku skrzyni, silnika albo DSC, razem z historią wcześniejszych odczytów. W sterownikach, które to zapisują, zobaczysz też liczbę resetów licznika lub kasowań statystyk zużycia.'),
  ('W których autach działa licznik launch control?',
   'Licznik odczytywany jest ze sterowników skrzyni SMG, SSG, DKG i wybranych sterowników ZF, a także z wybranych sterowników silnika, napędu elektrycznego i DSC. Dostęp zależy od modelu sterownika i wersji jego oprogramowania, więc nie każde auto z launch control udostępnia licznik.'),
  ('Jaki adapter OBD do BMW?',
   'Bimmer Dashboard działa z adapterami Bluetooth lub Wi-Fi zgodnymi z ELM327, kablem USB K+DCAN oraz ENET (kabel z przejściówką USB-Ethernet albo adapter Wi-Fi ENET) w BMW serii F, G i I. Pełne dane BMW daje adapter z protokołami BMW, np. UniCarScan UCSI-2100.'),
  ('Czy Bimmer Dashboard działa z ELM327?',
   'Tak. Aplikacja obsługuje adaptery ELM327 v1.5 i v2.x, także dobre klony, przez Bluetooth klasyczny, BLE lub Wi-Fi. Tani ELM327 może pokazywać tylko część parametrów, a w BMW serii G i U zwykle daje ograniczone dane, bo te auta mają bramkę Ethernet.'),
  ('Jak skasować błędy w BMW telefonem?',
   'W Bimmer Dashboard połącz się z autem i otwórz PRO → Odczyt błędów. Aplikacja odczyta kody ze wszystkich modułów razem z opisami. Kasowanie odbywa się po potwierdzeniu, osobno dla wybranego modułu, zaznaczonych modułów albo wszystkich, a potem aplikacja ponownie odczytuje błędy.'),
  ('Jak sprawdzić stan filtra DPF w BMW?',
   'W menu PRO → DPF aplikacja pokazuje stan regeneracji, masę sadzy i popiołu, różnicę ciśnień, temperaturę przed filtrem i dystans od ostatniej regeneracji. Powiadamia też, gdy auto zaczyna wypalanie filtra. Zakres danych zależy od sterownika silnika.'),
  ('Jak sprawdzić poziom i temperaturę oleju w BMW?',
   'Poziom oleju, temperaturę oleju silnikowego i temperaturę oleju skrzyni można wyświetlić jako wskaźnik lub kafelek na pulpicie, jeśli sterownik auta udostępnia te dane. W funkcjach serwisowych jest też reset serwisu olejowego (SIA) i reset CBS oleju silnikowego.'),
  ('Czy Bimmer Dashboard działa z MINI?',
   'Tak. Aplikacja obsługuje MINI serii R, F, J i U oraz BMW serii E, F, G, I i U. Dostępne funkcje zależą od modelu i sterowników.'),
  ('Czy aplikacja działa przez ENET?',
   'Tak, w BMW serii F, G i I. Można użyć kabla ENET z przejściówką USB-Ethernet albo adaptera Wi-Fi ENET; aplikacja sama wyszukuje auto w sieci adaptera albo łączy się z wpisanym ręcznie adresem IP. Starsze BMW serii E nie mają bramki Ethernet.'),
  ('Czy Bimmer Dashboard jest darmowy?',
   'Aplikację można pobrać bezpłatnie z Google Play, a wersja w sklepie zawiera reklamy. Gdy reklamy są włączone, funkcje PRO odblokowuje się na czas sesji po obejrzeniu trzech dobrowolnych reklam.'),
  ('Jak zmierzyć przyspieszenie 0–100 km/h w BMW?',
   'Ekran przyspieszenia w menu PRO mierzy czas w zakresach od 0 do 200 km/h, do trzech zakresów naraz. Wynik liczony jest jednocześnie z danych OBD i z GPS, więc można porównać oba pomiary.'),
  ('Na jakim telefonie działa Bimmer Dashboard?',
   'Aplikacja działa na telefonach i tabletach z Androidem 8.0 lub nowszym. Bez auta i adaptera można ją wypróbować w trybie demo.'),
  ('Czy Bimmer Dashboard koduje sterowniki?',
   'Nie. Aplikacja służy do odczytu danych, błędów i funkcji serwisowych. Zapisuje w aucie tylko to, co wynika z wybranej funkcji, np. kasowanie błędów, reset serwisowy albo rejestrację wymiany akumulatora, zawsze po potwierdzeniu.'),
 ],
 'en': [
  ('Which OBD app works with a BMW E46?',
   'Bimmer Dashboard is an Android app for BMW diagnostics, including the E46. It shows live engine and gearbox parameters, reads and clears faults from all E46 modules, and measures injector corrections on diesel engines. It connects through an ELM327 Bluetooth or Wi-Fi adapter or a USB K+DCAN cable.'),
  ('How can I check the launch control counter in a BMW M?',
   'In Bimmer Dashboard open PRO → Gearbox → Launch Control counter and start the reading. The app shows the number of launch control starts stored in the gearbox, engine or DSC control unit, together with the history of earlier readings. For control units that store it, you also see the number of counter resets or wear statistics clearings.'),
  ('Which cars provide the launch control counter?',
   'The counter is read from SMG, SSG, DKG and selected ZF gearbox control units, as well as from selected engine, electric drive and DSC control units. Access depends on the control unit model and its software version, so not every car with launch control provides the counter.'),
  ('Which OBD adapter do I need for a BMW?',
   'Bimmer Dashboard works with ELM327-compatible Bluetooth or Wi-Fi adapters, a USB K+DCAN cable, and ENET (an ENET cable with a USB-Ethernet adapter or an ENET Wi-Fi adapter) on BMW F, G and I series. Full BMW data comes from an adapter with BMW protocols, e.g. UniCarScan UCSI-2100.'),
  ('Does Bimmer Dashboard work with ELM327?',
   'Yes. The app supports ELM327 v1.5 and v2.x adapters, including good clones, over classic Bluetooth, BLE or Wi-Fi. A cheap ELM327 may show only some parameters, and on BMW G and U series it usually provides limited data because these cars have an Ethernet gateway.'),
  ('How can I clear BMW fault codes with my phone?',
   'In Bimmer Dashboard connect to the car and open PRO → Fault reading. The app reads the codes from all modules together with their descriptions. Clearing happens after confirmation, for a selected module, the selected modules or all modules, and the app then reads the faults again.'),
  ('How can I check the DPF status in a BMW?',
   'In the PRO → DPF menu the app shows the regeneration status, soot and ash mass, differential pressure, temperature before the filter and the distance since the last regeneration. It also notifies you when the car starts burning off the filter. The available data depends on the engine control unit.'),
  ('How can I check the oil level and oil temperature in a BMW?',
   'Oil level, engine oil temperature and gearbox oil temperature can be shown as a gauge or tile on the dashboard if the car control unit provides this data. The service functions also include an oil service reset (SIA) and a CBS engine oil reset.'),
  ('Does Bimmer Dashboard work with MINI?',
   'Yes. The app supports MINI R, F, J and U series and BMW E, F, G, I and U series. Available features depend on the model and control units.'),
  ('Does the app work over ENET?',
   'Yes, on BMW F, G and I series. You can use an ENET cable with a USB-Ethernet adapter or an ENET Wi-Fi adapter; the app searches for the car on the adapter network or connects to a manually entered IP address. Older BMW E series cars do not have an Ethernet gateway.'),
  ('Is Bimmer Dashboard free?',
   'The app is a free download on Google Play, and the store version contains ads. When ads are enabled, PRO features are unlocked for the current session after watching three optional ads.'),
  ('How can I measure 0–100 km/h acceleration in a BMW?',
   'The acceleration screen in the PRO menu measures times for ranges from 0 to 200 km/h, up to three ranges at once. The result is calculated simultaneously from OBD data and from GPS, so you can compare both measurements.'),
  ('Which phones run Bimmer Dashboard?',
   'The app runs on phones and tablets with Android 8.0 or newer. You can try it in demo mode without a car or an adapter.'),
  ('Does Bimmer Dashboard code control units?',
   'No. The app is for reading data, faults and service functions. It only writes to the car what the chosen function requires, such as clearing faults, a service reset or battery replacement registration, always after confirmation.'),
 ],
}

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
        'operatingSystem': 'Android 8.0+', 'applicationCategory': 'AutoAndVehicles',
        'inLanguage': lang, 'image': ORIGIN + '/bimmer-dashboard/icon-512.png',
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
        'author': {'@type': 'Organization', 'name': 'Kodzix', 'url': ORIGIN + '/'},
        'publisher': {'@type': 'Organization', 'name': 'Kodzix', 'url': ORIGIN + '/'},
    }

def faq_schema(lang):
    return {
        '@context': 'https://schema.org', '@type': 'FAQPage', '@id': url('faq', lang) + '#faq',
        'url': url('faq', lang), 'inLanguage': lang, 'name': T[lang]['faq_title'],
        'about': {'@id': APP_ID},
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ[lang]],
    }

def shell(lang, kind, title, description, schemas, content):
    t = T[lang]
    pl_href = PATHS[kind]['pl']
    en_href = PATHS[kind]['en']
    privacy_path = '/privacy/' if lang == 'pl' else '/en/privacy/'
    cur = lambda l: ' aria-current="page"' if l == lang else ''
    nav_home = ' aria-current="page"' if kind == 'home' else ''
    nav_faq = ' aria-current="page"' if kind == 'faq' else ''
    og_locale = 'pl_PL' if lang == 'pl' else 'en_US'
    og_alt = 'en_US' if lang == 'pl' else 'pl_PL'
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description, quote=True)}">
<meta name="theme-color" content="#070d13"><link rel="stylesheet" href="/styles.css"><link rel="stylesheet" href="/bimmer-dashboard/app.css">
<link rel="canonical" href="{url(kind, lang)}">
<link rel="alternate" hreflang="pl" href="{url(kind, 'pl')}"><link rel="alternate" hreflang="en" href="{url(kind, 'en')}"><link rel="alternate" hreflang="x-default" href="{url(kind, 'en')}">
<link rel="icon" type="image/png" href="/bimmer-dashboard/icon-512.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="Bimmer Dashboard"><meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}"><meta property="og:url" content="{url(kind, lang)}"><meta property="og:image" content="{ORIGIN}/bimmer-dashboard/icon-512.png"><meta property="og:locale" content="{og_locale}"><meta property="og:locale:alternate" content="{og_alt}">
<meta name="twitter:card" content="summary">
{''.join(ld(s) for s in schemas)}
</head><body><a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap"><a class="brand" href="{PATHS['home'][lang]}">{LOGO}<span>Bimmer Dashboard<small>KODZIX · ANDROID</small></span></a>
<nav class="site-nav" aria-label="{t['app']}"><a href="{PATHS['home'][lang]}"{nav_home}>{t['home_nav']}</a><a href="{PATHS['faq'][lang]}"{nav_faq}>{t['faq']}</a></nav>
<nav class="language" aria-label="{t['lang_label']}"><a href="{pl_href}" lang="pl"{cur('pl')}>Polski</a><a href="{en_href}" lang="en"{cur('en')}>English</a></nav></div></header>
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
    sources = ''.join(f'<li><strong>{escape(a)}:</strong> {escape(b)}</li>' for a, b in t['launch_sources'])
    cars = ''.join(f'<p>{escape(p)}</p>' for p in t['cars'])
    adapters = ''.join(f'<li><strong>{escape(a)}</strong> – {escape(b)}</li>' for a, b in t['adapters'])
    pro = ''.join(f'<p>{escape(p)}</p>' for p in t['pro'])
    meta = ''.join(f'<span>{escape(m)}</span>' for m in t['meta'])
    content = f'''<div class="hero app-hero"><div class="wrap hero-grid"><div><div class="eyebrow">Kodzix · Android</div><h1>{escape(t['h1'])}</h1>
<p class="tagline">{escape(t['tagline'])}</p><p class="intro">{escape(t['intro'])}</p>
<div class="cta">{play_button(lang)}<a class="secondary" href="{PATHS['faq'][lang]}">{escape(t['to_faq'])}</a><a class="secondary" href="{privacy_path}">{escape(t['privacy'])}</a></div>
<div class="meta">{meta}</div></div><img class="app-icon" src="/bimmer-dashboard/icon-512.png" width="180" height="180" alt="{'Ikona aplikacji Bimmer Dashboard' if lang == 'pl' else 'Bimmer Dashboard app icon'}"></div></div>
<main id="main" class="wrap layout"><nav class="toc" aria-label="{t['toc']}"><strong>{t['toc']}</strong>{toc}</nav><article>
<section id="features"><h2>{escape(t['s_features'])}</h2><p>{escape(t['features_intro'])}</p><ul class="features">{feats}</ul></section>
<section id="launch-control"><h2>{escape(t['s_launch'])}</h2>{launch}<p><strong>{escape(t['launch_sources_title'])}</strong></p><ul>{sources}</ul></section>
<section id="cars"><h2>{escape(t['s_cars'])}</h2>{cars}</section>
<section id="adapters"><h2>{escape(t['s_adapters'])}</h2><p>{escape(t['adapters_intro'])}</p><ul>{adapters}</ul><p>{escape(t['adapters_note'])}</p></section>
<section id="pro"><h2>{escape(t['s_pro'])}</h2>{pro}</section>
<section id="faq"><h2>{escape(t['s_faq'])}</h2><p>{escape(t['faq_teaser'])}</p><p><a href="{PATHS['faq'][lang]}">{escape(t['to_faq'])}</a></p>
<div class="cta">{play_button(lang)}<a class="secondary" href="{privacy_path}">{escape(t['privacy'])}</a></div><p class="note">{escape(t['safety'])}</p></section>
</article></main>'''
    return shell(lang, 'home', t['home_title'], t['home_desc'], [app_schema(lang)], content)

def faq(lang):
    t = T[lang]
    items = ''.join(f'<section id="q{i}"><h2>{escape(q)}</h2><p>{escape(a)}</p></section>' for i, (q, a) in enumerate(FAQ[lang], 1))
    toc = ''.join(f'<a href="#q{i}">{escape(q)}</a>' for i, (q, _) in enumerate(FAQ[lang], 1))
    content = f'''<div class="hero"><div class="wrap"><div class="eyebrow">Bimmer Dashboard · Kodzix</div><h1>{escape(t['faq_h1'])}</h1>
<p class="intro">{t['faq_intro']}</p><div class="cta">{play_button(lang)}<a class="secondary" href="{PATHS['home'][lang]}">{escape(t['back'])}</a></div></div></div>
<main id="main" class="wrap layout"><nav class="toc" aria-label="{t['toc']}"><strong>{t['toc']}</strong>{toc}</nav><article class="faq">{items}</article></main>'''
    return shell(lang, 'faq', t['faq_title'], t['faq_desc'], [faq_schema(lang)], content)

CSS = '''/* Bimmer Dashboard app pages (draft) - additions to styles.css */
.site-nav{display:flex;gap:18px;font-size:14px;margin-left:auto}.site-nav a{color:var(--muted);text-decoration:none}.site-nav a[aria-current],.site-nav a:hover{color:var(--accent)}
.app-hero{padding:64px 0 52px}.hero-grid{display:grid;grid-template-columns:minmax(0,1fr) 200px;gap:40px;align-items:center}.app-hero h1{font-size:clamp(38px,6vw,62px);line-height:1.1;letter-spacing:-2px;margin:16px 0 10px}.tagline{font-size:22px;margin:0 0 16px;color:var(--text)}.app-icon{width:180px;height:180px;border-radius:40px;border:1px solid var(--line)}
.cta{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center;margin-top:26px}.play{display:inline-flex;align-items:center;gap:10px;background:var(--accent);color:#04141a;font-weight:700;padding:12px 20px;border-radius:12px;text-decoration:none}.play:hover{filter:brightness(1.08)}.secondary{font-size:15px}
.features{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0 0}.features li{border:1px solid var(--line);background:var(--panel);border-radius:14px;padding:16px 18px;margin:0}.features strong{display:block;margin-bottom:4px}.features span{color:#c7d5df;font-size:14px}
.note{font-size:13px;color:var(--muted);margin-top:22px}.faq h2{font-size:20px}
@media(max-width:760px){.top .wrap{flex-wrap:wrap;padding-top:14px;padding-bottom:12px;gap:10px 16px}.site-nav{order:3;width:100%;margin-left:0}.hero-grid{grid-template-columns:1fr}.app-icon{width:110px;height:110px;border-radius:26px;order:-1}.app-hero{padding:36px 0 30px}.app-hero h1{letter-spacing:-1px}.tagline{font-size:18px}.features{grid-template-columns:1fr}}
'''

LLMS = f'''# Bimmer Dashboard

> Bimmer Dashboard is an Android app (package bimmer.dashboard) by Kodzix for BMW and MINI diagnostics over an OBD adapter. It shows live engine and gearbox parameters and offers fault reading and clearing, injector corrections, DPF status, battery data, gearbox adaptations, a road dyno, a VIN decoder, service resets and a launch control counter.

Key facts:

- Platform: Android 8.0 or newer. Free download on Google Play; the store version contains ads. PRO tools are unlocked for the session by watching three optional ads when ads are enabled.
- Supported cars: BMW E, F, G, I and U series and MINI R, F, J and U series. Available features depend on the model and control units.
- Adapters: ELM327-compatible Bluetooth (SPP/BLE) or Wi-Fi adapters, USB K+DCAN cable (OTG), ENET cable with USB-Ethernet or ENET Wi-Fi adapter (BMW F, G and I series). Full BMW data comes from an adapter with BMW protocols, e.g. UniCarScan UCSI-2100.
- Launch control counter (PRO → Gearbox): reads how many times the car started with launch control from the gearbox, engine, DSC or, in some cars, electric drive control unit; shows the reading history (up to 10 earlier readings) and, where the control unit stores it, counter resets and gearbox wear statistics clearings with the odometer at the last clearing.
- Other features: live gauges and charts with recording, acceleration measurement from OBD and GPS, fault codes with descriptions, injector corrections and fuel trims, misfire notification, DPF regeneration status, battery state of health and replacement registration, TPMS, CBS/SIA service resets, component tests.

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

SITEMAP_URLS = ['/', '/privacy/', '/en/privacy/', '/delete-data/', '/en/delete-data/',
                '/bimmer-dashboard/', '/en/bimmer-dashboard/', '/bimmer-dashboard/faq/', '/en/bimmer-dashboard/faq/']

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
    for lang in ('pl', 'en'):
        write(PATHS['home'][lang], home(lang))
        write(PATHS['faq'][lang], faq(lang))
    write('/bimmer-dashboard/app.css', CSS)
    write('/llms.txt', LLMS)
    write('/sitemap.xml', sitemap())
    write('/robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: ' + ORIGIN + '/sitemap.xml\n')
    print('Draft pages written.')

if __name__ == '__main__':
    main()
