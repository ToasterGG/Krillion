#!/usr/bin/env python3
"""Generate data/extra_answers.json.

This adds:
  - 100 new questions (with tiered answers)
  - bulk top-up answers for existing questions so every question has >= 1000
    answers where the domain allows it

Run: python3 data/make_extra.py
Then: python3 tools/build_bank.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK_PATH = os.path.join(ROOT, "data", "base_bank.json")
OUT_PATH = os.path.join(ROOT, "data", "extra_answers.json")

TIERS = ["plankton", "tooclever", "schooler", "rare", "deepcut", "krillion"]
# default distribution for a 1000-answer list
DEFAULT_CUTS = (30, 80, 180, 420, 700)  # end of P,T,S,R,D; rest K -> 30,50,100,240,280,300

def split_tiers(items, cuts=DEFAULT_CUTS):
    """Return list of {"answer": x, "tier": t} for an ordered list (obvious->obscure)."""
    out = []
    c = list(cuts) + [len(items)]
    for tier, lo, hi in zip(TIERS, [0] + c[:-1], c):
        for ans in items[lo:hi]:
            if isinstance(ans, str):
                out.append({"answer": ans, "tier": tier})
            elif isinstance(ans, (list, tuple)):
                out.append({"answer": ans[0], "tier": tier, "aliases": list(ans[1:])})
            elif isinstance(ans, dict):
                a = dict(ans)
                a.setdefault("tier", tier)
                out.append(a)
    return out

def L(text):
    out = []
    for line in text.strip().split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        # support "Name|alias1|alias2"
        if "|" in line:
            parts = [p.strip() for p in line.split("|")]
            out.append([p for p in parts if p])
        else:
            out.append(line)
    return out

def dedupe(items):
    seen = set()
    out = []
    for it in items:
        name = it[0] if isinstance(it, list) else (it["answer"] if isinstance(it, dict) else it)
        key = "".join(ch for ch in name.lower() if ch.isalnum())
        if not key or key in seen:
            continue
        seen.add(key)
        out.append(it)
    return out

EXTRA = {}

def add_question(pid, text, items, cuts=DEFAULT_CUTS):
    items = dedupe(L(items) if isinstance(items, str) else items)
    EXTRA[pid] = {"text": text, "answers": split_tiers(items, cuts)}

def topup(pid, items, tier="deepcut"):
    """Add extra answers to an existing question (flat tier)."""
    items = L(items) if isinstance(items, str) else items
    bucket = EXTRA.setdefault(pid, {"answers": []})
    for it in items:
        if isinstance(it, list):
            bucket["answers"].append({"answer": it[0], "tier": tier, "aliases": it[1:]})
        elif isinstance(it, dict):
            a = dict(it)
            a.setdefault("tier", tier)
            bucket["answers"].append(a)
        else:
            bucket["answers"].append({"answer": it, "tier": tier})

def topup_tiered(pid, items, cuts=DEFAULT_CUTS):
    items = dedupe(L(items) if isinstance(items, str) else items)
    bucket = EXTRA.setdefault(pid, {"answers": []})
    bucket["answers"].extend(split_tiers(items, cuts))


# ============================================================
# 100 NEW QUESTIONS
# ============================================================

add_question("geo-us-state", "Name a US state", """
California
Texas
Florida
New York
Pennsylvania
Illinois
Ohio
Georgia
North Carolina
Michigan
New Jersey
Virginia
Washington
Arizona
Massachusetts
Tennessee
Indiana
Missouri
Maryland
Wisconsin
Colorado
Minnesota
South Carolina
Alabama
Louisiana
Kentucky
Oregon
Oklahoma
Connecticut
Utah
Iowa
Nevada
Arkansas
Mississippi
Kansas
New Mexico
Nebraska
Idaho
West Virginia
Hawaii
New Hampshire
Maine
Montana
Rhode Island
Delaware
South Dakota
North Dakota
Alaska
Vermont
Wyoming
District of Columbia
Puerto Rico
Guam
American Samoa
US Virgin Islands
Northern Mariana Islands
""", cuts=(10, 20, 35, 45, 50))

add_question("geo-us-city", "Name a US city", """
New York
Los Angeles
Chicago
Houston
Phoenix
Philadelphia
San Antonio
San Diego
Dallas
San Jose
Austin
Jacksonville
Fort Worth
Columbus
Charlotte
San Francisco
Indianapolis
Seattle
Denver
Washington
Boston
Nashville
Detroit
Oklahoma City
Portland
Las Vegas
Memphis
Louisville
Baltimore
Milwaukee
Albuquerque
Tucson
Fresno
Sacramento
Kansas City
Mesa
Atlanta
Omaha
Colorado Springs
Raleigh
Long Beach
Virginia Beach
Miami
Oakland
Minneapolis
Tulsa
Bakersfield
Wichita
Arlington
New Orleans
Honolulu
Anaheim
Tampa
Aurora
Santa Ana
St Louis
Pittsburgh
Corpus Christi
Riverside
Cincinnati
Lexington
Anchorage
Stockton
Toledo
Saint Paul
Newark
Greensboro
Buffalo
Plano
Lincoln
Henderson
Fort Wayne
Jersey City
St Petersburg
Chula Vista
Norfolk
Orlando
Chandler
Laredo
Madison
Durham
Lubbock
Winston-Salem
Garland
Glendale
Hialeah
Reno
Baton Rouge
Irvine
Chesapeake
Irving
Scottsdale
North Las Vegas
Fremont
Gilbert
San Bernardino
Boise
Birmingham
Rochester
Richmond
Spokane
Des Moines
Montgomery
Modesto
Fayetteville
Tacoma
Shreveport
Fontana
Oxnard
Moreno Valley
Akron
Yonkers
Columbus GA
Augusta
Little Rock
Amarillo
Mobile
Huntington Beach
Grand Rapids
Salt Lake City
Tallahassee
Huntsville
Grand Prairie
Knoxville
Worcester
Newport News
Brownsville
Overland Park
Santa Clarita
Providence
Garden Grove
Chattanooga
Oceanside
Jackson
Fort Lauderdale
Santa Rosa
Rancho Cucamonga
Port St Lucie
Tempe
Ontario
Vancouver WA
Cape Coral
Sioux Falls
Springfield MO
Peoria
Pembroke Pines
Elk Grove
Salem
Lancaster
Corona
Eugene
Palmdale
Salinas
Springfield MA
Pasadena
Fort Collins
Hayward
Pomona
Cary
Rockford
Alexandria
Escondido
McKinney
Kansas City KS
Joliet
Sunnyvale
Torrance
Bridgeport
Lakewood
Hollywood
Paterson
Naperville
Syracuse
Mesquite
Dayton
Savannah
Clarksville
Orange
Pasadena TX
Fullerton
Killeen
Frisco
Hampton
McAllen
Warren
Bellevue
West Valley City
Columbia SC
Olathe
Sterling Heights
New Haven
Miramar
Waco
Thousand Oaks
Cedar Rapids
Charleston
Visalia
Topeka
Elizabeth
Gainesville
Thornton
Roseville
Carrollton
Coral Springs
Stamford
Simi Valley
Concord
Hartford
Kent
Lafayette
Midland
Surprise
Denton
Victorville
Evansville
Santa Clara
Abilene
Athens
Vallejo
Allentown
Norman
Beaumont
Independence
Murfreesboro
Ann Arbor
Springfield IL
Berkeley
Provo
Peoria AZ
El Monte
Lansing
Fargo
Downey
Costa Mesa
Wilmington
Arvada
Inglewood
Miami Gardens
Carlsbad
Westminster
Rialto
Norman
Odessa
Cambridge
Elgin
Temecula
Everett
Pueblo
Waterbury
Gresham
High Point
Murrieta
Boulder
Billings
Green Bay
West Jordan
Tyler
Richardson
Broken Arrow
Burbank
South Bend
Pompano Beach
North Charleston
Daly City
Santa Maria
Davenport
Hillsboro
Sandy Springs
Rialto
Las Cruces
Albany
Erie
Roanoke
Boca Raton
New Bedford
Yuma
El Cajon
Bellingham
Renton
San Mateo
Dover
Mount Vernon
Kenosha
Rio Rancho
Tuscaloosa
Clovis
Lawton
Compton
Quincy
Fall River
Yakima
Livonia
Nampa
Fort Smith
Roswell
Lynn
Haverhill
Federal Way
Santa Monica
Waukegan
Carmel
Auburn
Racine
Muncie
San Angelo
Asheville
Bend
Longmont
Broomfield
Goodyear
Edinburg
Fishers
Avondale
Lake Charles
Baytown
Manteca
Redding
Pawtucket
Folsom
Scranton
Kalamazoo
Chico
Greenville
Medford
Dubuque
Youngstown
Largo
St George
Missoula
Bloomington
Wilmington NC
Hammond
Bryan
Gary
Trenton
Newport Beach
Kennewick
Lynchburg
Nashua
Bismarck
Sheboygan
St Cloud
Duluth
Appleton
Eau Claire
La Crosse
Wausau
Fond du Lac
Oshkosh
Janesville
Bay City
Saginaw
Flint
Muskegon
Port Huron
Traverse City
Marquette
Battle Creek
Jackson MI
Midland MI
Dearborn
Livonia MI
Royal Oak
Troy MI
Farmington Hills
Rochester Hills
Wyoming MI
Novi
Pontiac
St Clair Shores
Boulder CO
Fort Collins CO
Greeley
Pueblo CO
Loveland
Grand Junction
Longmont CO
Castle Rock
Parker
Broomfield CO
Littleton
Northglenn
Commerce City
Brighton CO
Englewood
Wheat Ridge
Golden
Durango
Aspen
Vail
Breckenridge
Steamboat Springs
Telluride
Salida
Montrose
Glenwood Springs
Canon City
Alamosa
Trinidad CO
Lamar
Sterling CO
Fort Morgan
Key West
Key Largo
Marathon FL
Naples FL
Sarasota
Bradenton
Fort Myers
Bonita Springs
Punta Gorda
Venice FL
Port Charlotte
Ocala
Gainesville FL
Panama City
Pensacola
Destin
Fort Walton Beach
Tallahassee FL
Lakeland
Winter Haven
Kissimmee
St Augustine
Daytona Beach
Palm Coast
Melbourne FL
Cocoa Beach
Vero Beach
Stuart
Jupiter
Palm Beach
West Palm Beach
Boca Raton FL
Delray Beach
Boynton Beach
Deerfield Beach
Coral Gables
Miami Beach
Homestead
Cutler Bay
Doral
Aventura
Hialeah FL
Hollywood FL
Davie
Plantation
Sunrise
Weston
Coral Springs FL
Margate
Coconut Creek
Pompano Beach FL
Lake Worth
Wellington
Royal Palm Beach
Greenacres
Riviera Beach
Jensen Beach
Hutchinson Island
Port St Lucie FL
New Smyrna Beach
Ormond Beach
Palm Bay
Sebastian
Port Orange
DeLand
Sanford
Apopka
Oviedo
Winter Park
Altamonte Springs
Clermont
Leesburg
The Villages
Mount Dora
Eustis
Tavares
Brooksville
Spring Hill
New Port Richey
Tarpon Springs
Dunedin
Clearwater
Largo FL
Pinellas Park
Seminole
Treasure Island
St Pete Beach
Bradenton Beach
Anna Maria
Longboat Key
Sarasota FL
Siesta Key
Osprey
North Port
Englewood FL
Arcadia
Sebring
Lake Placid
Okeechobee
Clewiston
Belle Glade
Immokalee
Marco Island
Everglades City
Key Biscayne
Coral Gables FL
South Miami
Pinecrest
Palmetto Bay
Kendall
Doral FL
Sweetwater
Miami Springs
Hialeah Gardens
Miami Lakes
North Miami
North Miami Beach
Aventura FL
Sunny Isles Beach
Bal Harbour
Surfside
Bay Harbor Islands
Golden Beach
Hallandale Beach
Dania Beach
Pembroke Park
Miramar FL
Cooper City
Southwest Ranches
Parkland
Lauderdale Lakes
Lauderhill
Tamarac
North Lauderdale
Oakland Park
Wilton Manors
Fort Lauderdale FL
Lazy Lake
Sea Ranch Lakes
Lauderdale-by-the-Sea
Hillsboro Beach
Lighthouse Point
Pompano Beach FL2|Pompano Beach
Deerfield Beach FL2|Deerfield Beach
Galveston
Corpus Christi TX
Brownsville TX
McAllen TX
Harlingen
Laredo TX
Eagle Pass
Del Rio
San Angelo TX
Midland TX
Odessa TX
Big Spring
Abilene TX
Wichita Falls
Texarkana
Tyler TX
Longview
Marshall TX
Nacogdoches
Lufkin
Beaumont TX
Port Arthur
Orange TX
Baytown TX
Pasadena TX
League City
Texas City
Pearland
Sugar Land
Missouri City
Conroe
The Woodlands
Huntsville TX
Bryan TX
College Station
Killeen TX
Temple
Waco TX
Georgetown TX
Round Rock
Pflugerville
Cedar Park
San Marcos
New Braunfels
Seguin
Kerrville
Fredericksburg TX
Boerne
Uvalde
Pecos
Fort Stockton
Alpine TX
Marfa
El Paso
Socorro
Las Cruces NM
Santa Fe
Albuquerque NM
Taos
Roswell NM
Carlsbad NM
Hobbs
Clovis NM
Farmington
Gallup
Grants
Los Alamos
Ruidoso
Silver City
Deming
Truth or Consequences
Tucumcari
Raton
Flagstaff
Sedona
Prescott
Kingman
Lake Havasu City
Bullhead City
Yuma AZ
Tucson AZ
Sierra Vista
Nogales
Bisbee
Tombstone
Casa Grande
Florence AZ
Globe
Payson
Show Low
Winslow
Page
Williams
Grand Canyon Village
Kayenta
Chinle
Window Rock
Tuba City
Colorado City
St George UT
Cedar City
Kanab
Moab
Monticello UT
Blanding
Bluff
Mexican Hat
Richfield
Beaver
Parowan
Panguitch
Bryce Canyon City
Escalante
Torrey
Hanksville
Green River
Price
Vernal
Roosevelt
Duchesne
Heber City
Park City
Midway
Provo UT
Orem
Lehi
American Fork
Pleasant Grove
Springville
Spanish Fork
Payson UT
Nephi
Delta
Fillmore
Manti
Ephraim
Mount Pleasant
Gunnison
Salina
Monroe
Richfield UT
Loa
Boulder UT
Springdale
Hurricane
Washington UT
Ivins
Santa Clara UT
La Verkin
Toquerville
Leeds
Rockville
Virgin
Apple Valley UT
Hildale
Orderville
Glendale UT
Kanarraville
New Harmony
Enterprise
Veyo
Dammeron Valley
Central
Pine Valley
Modesto CA
Stockton CA
Fresno CA
Bakersfield CA
Visalia CA
Merced
Turlock
Madera
Hanford
Porterville
Tulare
Delano
Wasco
Shafter
Arvin
Tehachapi
Ridgecrest
Barstow
Victorville CA
Hesperia
Apple Valley CA
Adelanto
Phelan
Wrightwood
Big Bear Lake
Lake Arrowhead
Crestline
Running Springs
Redlands
Yucaipa
Beaumont CA
Banning
Palm Springs
Cathedral City
Palm Desert
Rancho Mirage
Indian Wells
La Quinta
Indio
Coachella
Desert Hot Springs
Twentynine Palms
Yucca Valley
Joshua Tree
Blythe
Needles
""", cuts=(40, 100, 250, 500, 750))


add_question("geo-europe-city", "Name a European city", """
London
Paris
Rome
Barcelona
Berlin
Amsterdam
Prague
Vienna
Venice
Dublin
Lisbon
Madrid
Budapest
Athens
Copenhagen
Stockholm
Oslo
Zurich
Brussels
Munich
Milan
Florence
Edinburgh
Manchester
Krakow
Dubrovnik
Reykjavik
Helsinki
Warsaw
Nice
Istanbul
Porto
Seville
Valencia
Lyon
Marseille
Hamburg
Frankfurt
Cologne
Geneva
Salzburg
Innsbruck
Bern
Basel
Luxembourg City
Monaco
San Marino
Vatican City
Bratislava
Ljubljana
Zagreb
Belgrade
Sarajevo
Tirana
Skopje
Sofia
Bucharest
Chisinau
Kyiv
Odesa
Lviv
Minsk
Vilnius
Riga
Tallinn
St Petersburg
Moscow
Helsingborg
Gothenburg
Malmo
Uppsala
Bergen
Trondheim
Tromso
Aarhus
Odense
Aalborg
Rotterdam
The Hague
Utrecht
Eindhoven
Groningen
Maastricht
Antwerp
Ghent
Bruges
Leuven
Liege
Charleroi
Bordeaux
Toulouse
Nantes
Strasbourg
Lille
Montpellier
Rennes
Grenoble
Dijon
Avignon
Cannes
Saint-Tropez
Aix-en-Provence
Nimes
Toulon
Perpignan
Clermont-Ferrand
Limoges
Tours
Poitiers
Angers
Le Mans
Caen
Rouen
Reims
Metz
Nancy
Besancon
Mulhouse
Turin
Genoa
Bologna
Verona
Naples
Palermo
Catania
Bari
Pisa
Siena
Perugia
Parma
Modena
Ferrara
Ravenna
Trieste
Trento
Bolzano
Brescia
Bergamo
Como
Mantua
Vicenza
Padua
Lecce
Taranto
Reggio Calabria
Messina
Cagliari
Sassari
Olbia
Alicante
Malaga
Granada
Cordoba
Bilbao
San Sebastian
Santander
Oviedo
Vigo
A Coruna
Zaragoza
Salamanca
Toledo
Segovia
Burgos
Valladolid
Pamplona
Logrono
Murcia
Palma
Ibiza Town
Cadiz
Jerez
Marbella
Tarragona
Girona
Leiden
Delft
Haarlem
Amersfoort
Nijmegen
Tilburg
Breda
Leeuwarden
Zwolle
Deventer
Arnhem
Dortmund
Dusseldorf
Essen
Leipzig
Dresden
Nuremberg
Hannover
Bremen
Stuttgart
Bonn
Mannheim
Karlsruhe
Augsburg
Muenster
Aachen
Freiburg
Heidelberg
Mainz
Wiesbaden
Potsdam
Rostock
Kiel
Lubeck
Erfurt
Weimar
Regensburg
Wurzburg
Ulm
Konstanz
Gdansk
Gdynia
Sopot
Poznan
Wroclaw
Lodz
Szczecin
Katowice
Lublin
Bydgoszcz
Torun
Zakopane
Split
Rijeka
Zadar
Pula
Dubrovnik
Mostar
Banja Luka
Novi Sad
Niš
Podgorica
Kotor
Budva
Pristina
Tirana
Durres
Vlore
Shkoder
Thessaloniki
Patras
Heraklion
Chania
Rhodes Town
Corfu Town
Volos
Larissa
Ioannina
Kavala
Nicosia
Limassol
Larnaca
Paphos
Famagusta
Plovdiv
Varna
Burgas
Ruse
Constanta
Cluj-Napoca
Timisoara
Iasi
Brasov
Sibiu
Sighisoara
Oradea
Targu Mures
Craiova
Galati
Brno
Ostrava
Plzen
Olomouc
Cesky Krumlov
Karlovy Vary
Kosice
Presov
Banska Bystrica
Nitra
Debrecen
Szeged
Pecs
Gyor
Miskolc
Eger
Sopron
Ljubljana
Maribor
Koper
Piran
Bled
Graz
Linz
Klagenfurt
Villach
Innsbruck
Bregenz
St Polten
Leoben
Steyr
Bath
York
Chester
Durham
Canterbury
Oxford
Cambridge
Winchester
Salisbury
Exeter
Norwich
Lincoln
Lancaster
Carlisle
Worcester
Gloucester
Hereford
Ely
Wells
Truro
Chichester
Ripon
St Albans
Lichfield
Perth
Stirling
Inverness
Aberdeen
Dundee
St Andrews
Dunfermline
Falkirk
Ayr
Oban
Fort William
Dumfries
Wick
Thurso
Lerwick
Kirkwall
Stornoway
Swansea
Newport
Bangor
St Davids
Wrexham
Aberystwyth
Cardigan
Llandudno
Conwy
Caernarfon
Merthyr Tydfil
Cork
Galway
Limerick
Waterford
Kilkenny
Sligo
Drogheda
Dundalk
Killarney
Dingle
Westport
Wexford
Bray
Ennis
Tralee
Athlone
Shannon
Letterkenny
""", cuts=(40, 100, 250, 500, 800))

add_question("geo-asia-city", "Name a city in Asia", """
Tokyo
Beijing
Shanghai
Hong Kong
Singapore
Bangkok
Seoul
Dubai
Mumbai
Delhi
Istanbul
Jakarta
Manila
Taipei
Kuala Lumpur
Hanoi
Ho Chi Minh City
Bali Denpasar
Osaka
Kyoto
Karachi
Dhaka
Lahore
Bangalore
Chennai
Kolkata
Hyderabad
Riyadh
Abu Dhabi
Doha
Jerusalem
Tel Aviv
Amman
Beirut
Tehran
Baghdad
Kabul
Kathmandu
Colombo
Yangon
Phnom Penh
Vientiane
Vientiane
Busan
Incheon
Shenzhen
Guangzhou
Chengdu
Xi'an
Hangzhou
Nanjing
Wuhan
Tianjin
Chongqing
Suzhou
Macau
Ulaanbaatar
Almaty
Astana
Tashkent
Bishkek
Dushanbe
Ashgabat
Tbilisi
Yerevan
Baku
Muscat
Kuwait City
Manama
Sanaa
Aden
Jeddah
Mecca
Medina
Dammam
Tabuk
Isfahan
Shiraz
Mashhad
Tabriz
Karaj
Qom
Basra
Mosul
Erbil
Sulaymaniyah
Aleppo
Damascus
Homs
Latakia
Tripoli Lebanon
Sidon
Tyre
Haifa
Eilat
Nazareth
Bethlehem
Ramallah
Gaza City
Nablus
Hebron
Pokhara
Lalitpur
Biratnagar
Thimphu
Paro
Male
Karachi
Islamabad
Rawalpindi
Faisalabad
Multan
Peshawar
Quetta
Sialkot
Gujranwala
Hyderabad Pakistan
Lucknow
Kanpur
Jaipur
Ahmedabad
Surat
Pune
Nagpur
Indore
Bhopal
Patna
Vadodara
Coimbatore
Agra
Varanasi
Amritsar
Chandigarh
Kochi
Thiruvananthapuram
Kozhikode
Visakhapatnam
Bhubaneswar
Guwahati
Ranchi
Raipur
Dehradun
Shimla
Srinagar
Jammu
Leh
Jodhpur
Udaipur
Jaisalmer
Mysore
Madurai
Tiruchirappalli
Salem India
Puducherry
Goa Panaji
Margao
Shillong
Imphal
Aizawl
Kohima
Gangtok
Darjeeling
Siliguri
Dibrugarh
Jorhat
Chittagong
Sylhet
Khulna
Rajshahi
Cox's Bazar
Narayanganj
Gazipur
Mandalay
Naypyidaw
Bago
Mawlamyine
Taunggyi
Siem Reap
Battambang
Sihanoukville
Kampot
Luang Prabang
Pakse
Savannakhet
Vang Vieng
Da Nang
Hue
Hoi An
Nha Trang
Can Tho
Haiphong
Da Lat
Vung Tau
Phu Quoc
Sapa
Bien Hoa
Buon Ma Thuot
Quy Nhon
Cebu City
Davao City
Quezon City
Makati
Taguig
Pasig
Caloocan
Zamboanga City
Antipolo
Cagayan de Oro
Bacolod
Iloilo City
Baguio
Angeles City
Puerto Princesa
Dumaguete
Tacloban
General Santos
Surabaya
Bandung
Medan
Semarang
Makassar
Palembang
Tangerang
Depok
Bekasi
Yogyakarta
Malang
Solo
Balikpapan
Banjarmasin
Pontianak
Manado
Padang
Pekanbaru
Batam
Denpasar
Mataram
Kupang
Jayapura
Ambon
Banda Aceh
George Town
Johor Bahru
Ipoh
Kuching
Kota Kinabalu
Shah Alam
Petaling Jaya
Malacca City
Alor Setar
Kuantan
Kuala Terengganu
Seremban
Miri
Sandakan
Tawau
Putrajaya
Bandar Seri Begawan
Dili
Vientiane
Phuket
Chiang Mai
Pattaya
Krabi
Hat Yai
Udon Thani
Khon Kaen
Nakhon Ratchasima
Surat Thani
Chiang Rai
Ayutthaya
Hua Hin
Kanchanaburi
Ubon Ratchathani
Nagasaki
Hiroshima
Fukuoka
Sapporo
Sendai
Kobe
Yokohama
Nagoya
Naha
Kanazawa
Niigata
Kagoshima
Okayama
Kumamoto
Matsuyama
Nara
Kamakura
Hakodate
Takayama
Nikko
Matsue
Oita
Shizuoka
Hamamatsu
Kitakyushu
Gwangju
Daegu
Daejeon
Ulsan
Suwon
Jeju City
Changwon
Pohang
Jeonju
Gyeongju
Kaohsiung
Taichung
Tainan
Hsinchu
Keelung
Chiayi
Taoyuan
Yilan
Hualien
Taitung
""", cuts=(40, 100, 250, 500, 800))


add_question("geo-africa-city", "Name a city in Africa", """
Cairo
Lagos
Nairobi
Johannesburg
Cape Town
Marrakech
Casablanca
Accra
Addis Ababa
Dar es Salaam
Kinshasa
Algiers
Tunis
Alexandria
Kampala
Dakar
Abidjan
Luanda
Khartoum
Rabat
Durban
Pretoria
Port Elizabeth
Gqeberha
Bloemfontein
Soweto
Harare
Bulawayo
Lusaka
Maputo
Antananarivo
Port Louis
Victoria Seychelles
Mogadishu
Asmara
Djibouti City
Mombasa
Kisumu
Nakuru
Dodoma
Zanzibar City
Arusha
Mwanza
Kigali
Bujumbura
Goma
Lubumbashi
Kisangani
Brazzaville
Pointe-Noire
Libreville
Douala
Yaounde
Bamako
Ouagadougou
Niamey
N'Djamena
Bangui
Malabo
Sao Tome
Lome
Cotonou
Porto-Novo
Abuja
Kano
Ibadan
Port Harcourt
Benin City
Enugu
Kaduna
Abeokuta
Ilorin
Jos
Warri
Onitsha
Calabar
Maiduguri
Zaria
Owerri
Uyo
Ado Ekiti
Akure
Osogbo
Sokoto
Bauchi
Yola
Kumasi
Tamale
Takoradi
Sekondi
Tema
Cape Coast
Ho
Sunyani
Koforidua
Monrovia
Freetown
Conakry
Bissau
Banjul
Nouakchott
Praia
Dakar
Saint-Louis
Thies
Kaolack
Ziguinchor
Touba
Abidjan
Yamoussoukro
Bouake
Daloa
San Pedro
Korhogo
Man
Gagnoa
Bobo-Dioulasso
Koudougou
Ouahigouya
Maseru
Mbabane
Gaborone
Francistown
Maun
Windhoek
Walvis Bay
Swakopmund
Rundu
Oran
Constantine
Annaba
Blida
Setif
Batna
Tlemcen
Bejaia
Sfax
Sousse
Kairouan
Bizerte
Gabes
Monastir
Tripoli
Benghazi
Misrata
Sebha
Tangier
Fes
Meknes
Agadir
Oujda
Tetouan
Kenitra
Safi
El Jadida
Essaouira
Chefchaouen
Nador
Laayoune
Dakhla
Juba
Wau
Malakal
Berbera
Hargeisa
Dire Dawa
Mekele
Gondar
Bahir Dar
Hawassa
Adama
Jimma
Sharm El Sheikh
Hurghada
Luxor
Aswan
Giza
Port Said
Suez
Ismailia
Mansoura
Tanta
Asyut
Faiyum
Zagazig
Damietta
Minya
Sohag
Qena
Beni Suef
Marsa Matruh
Siwa
Beira
Nampula
Quelimane
Tete
Chimoio
Pemba
Xai-Xai
Inhambane
Lichinga
Matola
Saint-Denis
Saint-Paul
Mamoudzou
Moroni
Mutsamudu
Toamasina
Fianarantsoa
Mahajanga
Toliara
Antsiranana
""", cuts=(30, 80, 180, 350, 500))

add_question("geo-south-america-city", "Name a city in South America", """
Rio de Janeiro
Sao Paulo
Buenos Aires
Lima
Bogota
Santiago
Caracas
Quito
Montevideo
La Paz
Cartagena
Medellin
Cusco
Machu Picchu Pueblo
Salvador
Brasilia
Recife
Fortaleza
Belo Horizonte
Curitiba
Porto Alegre
Manaus
Belem
Florianopolis
Natal
Goiania
Campinas
Guarulhos
Santos
Niteroi
Joinville
Londrina
Maringa
Campo Grande
Cuiaba
Teresina
Sao Luis
Joao Pessoa
Maceio
Aracaju
Vitoria
Uberlandia
Ribeirao Preto
Sorocaba
Feira de Santana
Cordoba Argentina
Rosario
Mendoza
Mar del Plata
Salta
Tucuman
La Plata
Santa Fe Argentina
San Juan Argentina
Resistencia
Neuquen
Bariloche
Ushuaia
El Calafate
Puerto Madryn
Posadas
Corrientes
Parana
Bahia Blanca
Comodoro Rivadavia
Rio Gallegos
Valparaiso
Vina del Mar
Concepcion
La Serena
Antofagasta
Iquique
Temuco
Puerto Montt
Punta Arenas
Arica
Rancagua
Talca
Chillan
Osorno
Valdivia
Copiapo
Calama
Coyhaique
Puerto Natales
Guayaquil
Cuenca
Manta
Portoviejo
Machala
Loja
Ambato
Riobamba
Ibarra
Esmeraldas
Galapagos Puerto Ayora
Santa Cruz Galapagos
Cali
Barranquilla
Bucaramanga
Pereira
Santa Marta
Cucuta
Ibague
Manizales
Pasto
Neiva
Villavicencio
Monteria
Valledupar
Armenia Colombia
Popayan
Sincelejo
Tunja
Riohacha
Florencia
Quibdo
Yopal
Leticia
Arequipa
Trujillo
Chiclayo
Piura
Huancayo
Iquitos
Tacna
Puno
Juliaca
Ayacucho
Cajamarca
Chimbote
Tumbes
Huaraz
Tarapoto
Puerto Maldonado
Sullana
Pucallpa
Maracaibo
Valencia Venezuela
Barquisimeto
Ciudad Guayana
Maracay
Barcelona Venezuela
Maturin
Puerto La Cruz
Cumana
Merida Venezuela
San Cristobal
Ciudad Bolivar
Cabimas
Barinas
Porlamar
Los Teques
Punto Fijo
Acarigua
Guanare
Santa Cruz de la Sierra
Cochabamba
Sucre
Oruro
Potosi
Tarija
Trinidad Bolivia
Cobija
Riberalta
Montero
El Alto
Asuncion
Ciudad del Este
Encarnacion
San Lorenzo
Luque
Pedro Juan Caballero
Concepcion Paraguay
Villarrica
Coronel Oviedo
Georgetown Guyana
Linden
New Amsterdam
Paramaribo
Lelydorp
Nieuw Nickerie
Cayenne
Kourou
Saint-Laurent-du-Maroni
""", cuts=(25, 60, 140, 300, 450))

add_question("geo-north-america-city", "Name a city in North America outside the US", """
Toronto
Vancouver
Montreal
Mexico City
Havana
Cancun
Ottawa
Calgary
Quebec City
Guadalajara
Monterrey
Tijuana
Nassau
Kingston Jamaica
Panama City
San Jose Costa Rica
Guatemala City
Edmonton
Winnipeg
Halifax
Victoria BC
Mississauga
Brampton
Hamilton Ontario
Surrey BC
Burnaby
Richmond BC
Markham
Vaughan
Kitchener
London Ontario
Windsor
Saskatoon
Regina
St John's
Kelowna
Barrie
Sherbrooke
Guelph
Abbotsford
Trois-Rivieres
Kingston Ontario
Kanata
Milton
Moncton
Thunder Bay
Sudbury
Nanaimo
Chicoutimi
Red Deer
Lethbridge
Kamloops
Whitehorse
Yellowknife
Iqaluit
Charlottetown
Fredericton
Saint John
Sydney NS
Corner Brook
Banff
Jasper
Whistler
Niagara Falls
Puebla
Leon Mexico
Juarez
Zapopan
Merida Mexico
Aguascalientes
Hermosillo
Saltillo
Mexicali
Culiacan
Acapulco
Queretaro
Morelia
Chihuahua
Veracruz
Cancun
Playa del Carmen
Tulum
Cozumel
Puerto Vallarta
Cabo San Lucas
San Miguel de Allende
Oaxaca
Tuxtla Gutierrez
Villahermosa
Reynosa
Matamoros
Nuevo Laredo
Tampico
Durango
Torreon
Mazatlan
Los Mochis
La Paz Mexico
Ensenada
San Luis Potosi
Guanajuato
Pachuca
Toluca
Cuernavaca
Xalapa
Campeche
Chetumal
Belize City
Belmopan
San Pedro Belize
Placencia
Guatemala City
Antigua Guatemala
Quetzaltenango
Flores
Panajachel
San Salvador
Santa Ana El Salvador
San Miguel El Salvador
Tegucigalpa
San Pedro Sula
La Ceiba
Roatan
Copan Ruinas
Managua
Granada Nicaragua
Leon Nicaragua
San Juan del Sur
San Jose Costa Rica
Liberia Costa Rica
Tamarindo
Jaco
Quepos
Puerto Limon
Alajuela
Heredia
Cartago
Panama City
Colon Panama
David Panama
Bocas del Toro
Santiago de Veraguas
Havana
Santiago de Cuba
Camaguey
Holguin
Santa Clara Cuba
Cienfuegos
Trinidad Cuba
Varadero
Pinar del Rio
Bayamo
Guantanamo
Matanzas
Nassau
Freeport
George Town Cayman
Hamilton Bermuda
Kingston Jamaica
Montego Bay
Ocho Rios
Negril
Portmore
Spanish Town
Port of Spain
San Fernando Trinidad
Scarborough Tobago
Bridgetown
Speightstown
Castries
Gros Islet
Roseau
St John's Antigua
Basseterre
Kingstown
St George's Grenada
Port-au-Prince
Cap-Haitien
Santo Domingo
Santiago de los Caballeros
Punta Cana
Puerto Plata
La Romana
San Juan Puerto Rico
Ponce
Mayaguez
Bayamon
Charlotte Amalie
Road Town
Philipsburg
Marigot
Gustavia
Oranjestad
Willemstad
Kralendijk
""", cuts=(25, 60, 140, 280, 420))

add_question("geo-aus-nz-city", "Name a place in Australia or New Zealand", """
Sydney
Melbourne
Brisbane
Perth
Auckland
Wellington
Adelaide
Gold Coast
Canberra
Christchurch
Queenstown
Hobart
Cairns
Darwin
Dunedin
Hamilton NZ
Tauranga
Napier
Rotorua
Newcastle Australia
Wollongong
Geelong
Townsville
Toowoomba
Ballarat
Bendigo
Launceston
Alice Springs
Byron Bay
Noosa
Sunshine Coast
Coffs Harbour
Port Macquarie
Tamworth
Wagga Wagga
Albury
Dubbo
Orange NSW
Bathurst
Broken Hill
Broome
Kununurra
Kalgoorlie
Bunbury
Geraldton
Albany WA
Esperance
Margaret River
Fremantle
Mandurah
Rockingham
Busselton
Exmouth
Port Hedland
Karratha
Darwin
Katherine
Tennant Creek
Nhulunbuy
Mount Isa
Mackay
Rockhampton
Gladstone
Bundaberg
Hervey Bay
Maryborough QLD
Gympie
Nambour
Caloundra
Maroochydore
Surfers Paradise
Coolangatta
Ipswich QLD
Logan
Redland Bay
Beenleigh
Caboolture
Kingaroy
Roma
Charleville
Longreach
Emerald
Airlie Beach
Proserpine
Bowen
Ingham
Innisfail
Port Douglas
Cooktown
Weipa
Thursday Island
Mildura
Shepparton
Warrnambool
Horsham
Echuca
Sale
Traralgon
Morwell
Moe
Bairnsdale
Lakes Entrance
Wonthaggi
Phillip Island
Mornington
Frankston
Dandenong
Geelong
Torquay
Lorne
Apollo Bay
Portland VIC
Hamilton VIC
Ararat
Stawell
Castlemaine
Maryborough VIC
Seymour
Benalla
Wangaratta
Wodonga
Bright
Mount Beauty
Falls Creek
Mount Hotham
Mount Buller
Mansfield
Devonport
Burnie
Ulverstone
Wynyard
Strahan
Queenstown TAS
New Norfolk
Huonville
Sorell
Bicheno
St Helens
Scottsdale TAS
George Town TAS
Port Arthur
Richmond TAS
Invercargill
Gore
Bluff
Te Anau
Milford Sound
Wanaka
Cromwell
Alexandra
Oamaru
Timaru
Ashburton
Kaikoura
Greymouth
Hokitika
Westport
Nelson
Blenheim
Picton
Motueka
Takaka
Masterton
Palmerston North
Whanganui
New Plymouth
Hawera
Stratford NZ
Taupo
Gisborne
Hastings
Napier
Whakatane
Opotiki
Thames
Coromandel
Whitianga
Paihia
Kerikeri
Kaitaia
Dargaville
Whangarei
Pukekohe
Cambridge NZ
Te Awamutu
Matamata
Morrinsville
Tokoroa
Putaruru
Levin
Paraparaumu
Kapiti
Upper Hutt
Lower Hutt
Porirua
Feilding
Dannevirke
Martinborough
Greytown
Picton NZ
Franz Josef
Fox Glacier
Aoraki Mount Cook Village
Twizel
Lake Tekapo
Hanmer Springs
Akaroa
Lyttelton
Rangiora
Rolleston
Darfield
Methven
Fairlie
Geraldine
Waimate
Arrowtown
Glenorchy
""", cuts=(30, 70, 140, 240, 340))

add_question("geo-building", "Name a famous building", """
Empire State Building
Burj Khalifa
Eiffel Tower
Big Ben
Sydney Opera House
Colosseum
Taj Mahal
White House
Buckingham Palace
Pentagon
Leaning Tower of Pisa
Notre-Dame Cathedral
Sagrada Familia
Chrysler Building
Flatiron Building
St Paul's Cathedral
Westminster Abbey
Hagia Sophia
Pantheon
Petronas Towers
Shanghai Tower
One World Trade Center
Willis Tower
Sears Tower
CN Tower
Space Needle
Chrysler Building
The Shard
Gherkin
Walkie-Talkie London
Lloyd's Building
Battersea Power Station
Tate Modern
British Museum
Natural History Museum London
Royal Albert Hall
Wembley Stadium
Old Trafford
Madison Square Garden
Yankee Stadium
Maracanã
Camp Nou
Santiago Bernabeu
Allianz Arena
Bird's Nest Stadium
Forbidden City
Potala Palace
Angkor Wat Temple
Himeji Castle
Neuschwanstein Castle
Palace of Versailles
Schönbrunn Palace
Winter Palace
Hermitage
Kremlin
St Basil's Cathedral
Bolshoi Theatre
La Scala
Sydney Harbour Bridge
Golden Gate Bridge Tower
Gateway Arch
Hoover Dam
Lincoln Memorial
Jefferson Memorial
US Capitol
Mount Rushmore
Château de Chambord
Château de Chenonceau
Alhambra
Mezquita of Cordoba
Casa Mila
Casa Batllo
Park Guell Pavilion
Doge's Palace
St Mark's Basilica
Florence Cathedral
Duomo di Milano
Rialto Bridge
Bridge of Sighs
Vatican Museums
Sistine Chapel
Uffizi
Louvre
Palace of Westminster
Houses of Parliament
Tower of London
Windsor Castle
Edinburgh Castle
Balmoral Castle
Kensington Palace
Hampton Court Palace
Blenheim Palace
Chatsworth House
Highclere Castle
Castle Howard
Warwick Castle
Leeds Castle
Dover Castle
Canterbury Cathedral
York Minster
Durham Cathedral
Salisbury Cathedral
Winchester Cathedral
Lincoln Cathedral
Ely Cathedral
Cambridge King's College Chapel
Bodleian Library
Radcliffe Camera
Sheldonian Theatre
Royal Pavilion Brighton
Clifton Suspension Bridge
Forth Bridge
Titanic Belfast
Glasgow School of Art
Kelvingrove Art Gallery
Scott Monument
Wembley Arena
O2 Arena
Royal Opera House
Globe Theatre
National Theatre
Barbican Centre
Southbank Centre
The Gherkin
Cheesegrater
Tower 42
BT Tower
Strata SE1
One Canada Square
Crystal Palace
Alexandra Palace
Somerset House
Horse Guards
Admiralty Arch
Marble Arch
Lancaster House
Mansion House
Guildhall London
Banqueting House
St Pancras Station
King's Cross Station
Paddington Station
Waterloo Station
Grand Central Terminal
Chrysler Building
Flatiron Building New York
Rockefeller Center
Radio City Music Hall
Carnegie Hall
Metropolitan Museum of Art
Guggenheim Museum New York
Museum of Modern Art
Whitney Museum
Brooklyn Museum
American Museum of Natural History
New York Public Library
United Nations Headquarters
Trump Tower
Plaza Hotel
Waldorf Astoria
Dakota Building
Flatiron Building
Seagram Building
Hearst Tower
Woolworth Building
MetLife Building
Citigroup Center
Bank of America Tower
One Vanderbilt
Steinway Tower
432 Park Avenue
Hudson Yards Vessel
The High Line
Brooklyn Bridge
Manhattan Bridge
Williamsburg Bridge
Statue of Liberty
Chrysler Building NY
Smithsonian Castle
Library of Congress
National Archives
Kennedy Center
Arlington House
Fallingwater
Robie House
Johnson Wax Building
Guggenheim Bilbao
Walt Disney Concert Hall
Getty Center
Griffith Observatory
Hollywood Sign
Chinese Theatre
Capitol Records Building
Transamerica Pyramid
Painted Ladies
Alcatraz
Hearst Castle
Biltmore Estate
Monticello
Mount Vernon
Independence Hall
Faneuil Hall
Trinity Church Boston
Chrysler Museum
Willis Tower Chicago
Wrigley Building
Tribune Tower
Aqua Tower
John Hancock Center
Marina City
Cloud Gate
Art Institute of Chicago
Robie House Chicago
""", cuts=(30, 80, 180, 340, 500))

add_question("geo-castle", "Name a castle", """
Windsor Castle
Edinburgh Castle
Neuschwanstein Castle
Blarney Castle
Versailles
Bodiam Castle
Warwick Castle
Dover Castle
Leeds Castle
Alnwick Castle
Bamburgh Castle
Stirling Castle
Eilean Donan Castle
Caernarfon Castle
Conwy Castle
Cardiff Castle
Prague Castle
Bran Castle
Hohenzollern Castle
Pena Palace
Edinburgh Castle
Château de Chambord
Château de Chenonceau
Château de Versailles
Carcassonne
Mont Saint-Michel
Heidelberg Castle
Eltz Castle
Hohensalzburg Fortress
Schwerin Castle
Malbork Castle
Wawel Castle
Corvin Castle
Peles Castle
Dracula's Castle
Predjama Castle
Ljubljana Castle
Bled Castle
Trakai Island Castle
Krumlov Castle
Karlstejn Castle
Spiš Castle
Buda Castle
Vajdahunyad Castle
Eger Castle
Bratislava Castle
Devin Castle
Bojnice Castle
Orava Castle
Himeji Castle
Osaka Castle
Matsumoto Castle
Nijo Castle
Kumamoto Castle
Nagoya Castle
Edinburgh Castle
Arundel Castle
Hever Castle
Highclere Castle
Tower of London
Kenilworth Castle
Corfe Castle
Tintagel Castle
Pendennis Castle
St Michael's Mount
Walmer Castle
Deal Castle
Rochester Castle
Portchester Castle
Framlingham Castle
Orford Castle
Lindisfarne Castle
Dunstanburgh Castle
Warkworth Castle
Chillingham Castle
Raby Castle
Bolton Castle
Skipton Castle
Richmond Castle
Scarborough Castle
Helmsley Castle
Pickering Castle
Middleham Castle
Conisbrough Castle
Pontefract Castle
Lincoln Castle
Tattershall Castle
Belvoir Castle
Rockingham Castle
Ashby de la Zouch Castle
Tamworth Castle
Tutbury Castle
Stafford Castle
Ludlow Castle
Stokesay Castle
Powis Castle
Chirk Castle
Harlech Castle
Beaumaris Castle
Raglan Castle
Chepstow Castle
Goodrich Castle
Berkeley Castle
Sudeley Castle
Eastnor Castle
Thornbury Castle
Farleigh Hungerford Castle
Nunney Castle
Old Wardour Castle
Sherborne Castle
Corfe Castle
Lulworth Castle
Portland Castle
Berry Pomeroy Castle
Totnes Castle
Dartmouth Castle
Compton Castle
Okehampton Castle
Launceston Castle
Restormel Castle
Pendennis Castle
St Mawes Castle
Carn Brea Castle
Inveraray Castle
Glamis Castle
Cawdor Castle
Dunrobin Castle
Urquhart Castle
Kilchurn Castle
Dunnottar Castle
Craigievar Castle
Fyvie Castle
Balmoral Castle
Braemar Castle
Blair Castle
Castle Stalker
Doune Castle
Linlithgow Palace
Blackness Castle
Tantallon Castle
Dirleton Castle
Caerlaverock Castle
Culzean Castle
Drumlanrig Castle
Floors Castle
Threave Castle
Kellie Castle
St Andrews Castle
Dunvegan Castle
Armadale Castle
Dunstaffnage Castle
Duart Castle
Torosay Castle
Castle Menzies
Huntingtower Castle
Elcho Castle
Aberdour Castle
Ravenscraig Castle
Newark Castle
Bothwell Castle
Craignethan Castle
Hermitage Castle
Neidpath Castle
Smailholm Tower
Dublin Castle
Kilkenny Castle
Blarney Castle
Bunratty Castle
Cahir Castle
Rock of Cashel
Ashford Castle
Dunguaire Castle
Ross Castle
Malahide Castle
Trim Castle
Carrickfergus Castle
Dunluce Castle
Enniskillen Castle
Glenveagh Castle
Kylemore Abbey
Leap Castle
Birr Castle
Slane Castle
Lismore Castle
""", cuts=(25, 60, 130, 260, 400))


add_question("geo-church", "Name a famous church or cathedral", """
Notre-Dame de Paris
St Peter's Basilica
Westminster Abbey
St Paul's Cathedral
Sagrada Familia
Sistine Chapel
Hagia Sophia
Cologne Cathedral
Milan Cathedral
Duomo di Firenze
St Basil's Cathedral
Chartres Cathedral
Canterbury Cathedral
York Minster
Salisbury Cathedral
Westminster Cathedral
Sacré-Cœur
Mont-Saint-Michel Abbey
St Mark's Basilica
Seville Cathedral
Burgos Cathedral
Santiago de Compostela Cathedral
Toledo Cathedral
St Patrick's Cathedral New York
Washington National Cathedral
Christ Church Cathedral Dublin
St Giles' Cathedral
Glasgow Cathedral
Durham Cathedral
Lincoln Cathedral
Winchester Cathedral
Ely Cathedral
Wells Cathedral
Chester Cathedral
Norwich Cathedral
Exeter Cathedral
Gloucester Cathedral
Hereford Cathedral
Worcester Cathedral
Lichfield Cathedral
Peterborough Cathedral
Southwark Cathedral
Ripon Cathedral
Truro Cathedral
Coventry Cathedral
Liverpool Cathedral
Liverpool Metropolitan Cathedral
Guildford Cathedral
Portsmouth Cathedral
Bristol Cathedral
Leicester Cathedral
Derby Cathedral
Sheffield Cathedral
Bradford Cathedral
Wakefield Cathedral
Manchester Cathedral
Newcastle Cathedral
St Edmundsbury Cathedral
Rochester Cathedral
Chichester Cathedral
St Davids Cathedral
Bangor Cathedral
Llandaff Cathedral
Belfast Cathedral
Armagh Cathedral
St Columb's Cathedral
Down Cathedral
Saint Patrick's Cathedral Armagh
Christ Church Cathedral Oxford
King's College Chapel
St George's Chapel Windsor
Rosslyn Chapel
Iona Abbey
Westminster Abbey
Bath Abbey
Tewkesbury Abbey
Fountains Abbey
Rievaulx Abbey
Whitby Abbey
Tintern Abbey
Melrose Abbey
Jedburgh Abbey
Dryburgh Abbey
Kelso Abbey
Hexham Abbey
Selby Abbey
Sherborne Abbey
Romsey Abbey
Waltham Abbey
Crowland Abbey
Glastonbury Abbey
St Albans Cathedral
Notre-Dame de Reims
Notre-Dame d'Amiens
Rouen Cathedral
Beauvais Cathedral
Strasbourg Cathedral
Metz Cathedral
Bayeux Cathedral
Albi Cathedral
Bourges Cathedral
Orleans Cathedral
Notre-Dame de Chartres
Sainte-Chapelle
Basilica of Saint-Denis
La Madeleine Paris
Les Invalides
Notre-Dame de la Garde
Lyon Cathedral
Avignon Cathedral
Clermont-Ferrand Cathedral
St Stephen's Cathedral Vienna
St Vitus Cathedral
Matthias Church
Fisherman's Bastion
St Nicholas Church Prague
Church of Our Lady before Tyn
Wawel Cathedral
St Mary's Basilica Krakow
Gniezno Cathedral
Poznan Cathedral
Berlin Cathedral
Frauenkirche Dresden
St Michael's Church Hamburg
Ulm Minster
Aachen Cathedral
Speyer Cathedral
Worms Cathedral
Mainz Cathedral
Trier Cathedral
Regensburg Cathedral
Bamberg Cathedral
Naumburg Cathedral
St Stephen's Cathedral Passau
Grossmunster
Fraumunster
Bern Minster
Lausanne Cathedral
Geneva Cathedral
St Mark's Campanile
Santa Maria del Fiore
Santa Croce Florence
Santa Maria Novella
Siena Cathedral
Orvieto Cathedral
Pisa Cathedral
Baptistery of Pisa
Ravenna Baptistery
Basilica of San Vitale
St John Lateran
Santa Maria Maggiore
Santa Maria in Trastevere
Basilica of Saint Paul Outside the Walls
Pantheon Rome
Duomo di Monreale
Palermo Cathedral
Cefalu Cathedral
Naples Cathedral
Amalfi Cathedral
Pompei Sanctuary
Basilica of Saint Anthony of Padua
Basilica di Superga
Turin Cathedral
San Petronio Bologna
Verona Cathedral
Modena Cathedral
Parma Cathedral
Pisa Baptistery
Leaning Tower of Pisa
Sagrada Familia
Basilica of Our Lady of the Pillar
La Seu Palma
Leon Cathedral
Salamanca New Cathedral
Avila Cathedral
Cadiz Cathedral
Granada Cathedral
Malaga Cathedral
Valencia Cathedral
Barcelona Cathedral
Girona Cathedral
Tarragona Cathedral
Mosteiro dos Jeronimos
Batalha Monastery
Alcobaca Monastery
Braga Cathedral
Porto Cathedral
Fatima Basilica
Church of the Holy Sepulchre
Church of the Nativity
Basilica of the Annunciation
Dormition Abbey
St Catherine's Monastery
Mount Athos monasteries
Meteora monasteries
Church of Saint Sava
Alexander Nevsky Cathedral Sofia
Rila Monastery
Etchmiadzin Cathedral
Gergeti Trinity Church
Svetitskhoveli Cathedral
Saint Sophia Cathedral Kyiv
Pechersk Lavra
St Michael's Golden-Domed Monastery
Smolny Cathedral
Kazan Cathedral
Church of the Savior on Spilled Blood
Peter and Paul Cathedral
Novodevichy Convent
Trinity Lavra of St Sergius
Cathedral of Christ the Saviour
""", cuts=(30, 80, 180, 340, 500))

add_question("geo-airport", "Name an airport", """
Heathrow Airport
Gatwick Airport
JFK International Airport
Los Angeles International Airport
Dubai International Airport
Singapore Changi Airport
Charles de Gaulle Airport
Amsterdam Schiphol Airport
Frankfurt Airport
Hong Kong International Airport
Tokyo Haneda Airport
Narita International Airport
Sydney Airport
O'Hare International Airport
Hartsfield-Jackson Atlanta International Airport
Denver International Airport
Dallas Fort Worth International Airport
San Francisco International Airport
Miami International Airport
Seattle-Tacoma International Airport
Orlando International Airport
Las Vegas Harry Reid International Airport
Logan International Airport
Newark Liberty International Airport
LaGuardia Airport
John Wayne Airport
Minneapolis-Saint Paul International Airport
Detroit Metropolitan Airport
Phoenix Sky Harbor International Airport
Charlotte Douglas International Airport
Philadelphia International Airport
George Bush Intercontinental Airport
Houston Hobby Airport
Baltimore Washington International Airport
Washington Dulles International Airport
Reagan National Airport
Salt Lake City International Airport
San Diego International Airport
Tampa International Airport
Portland International Airport
Honolulu Daniel K Inouye International Airport
Anchorage Ted Stevens International Airport
Vancouver International Airport
Toronto Pearson International Airport
Montreal Trudeau International Airport
Calgary International Airport
Mexico City International Airport
Cancun International Airport
Sao Paulo Guarulhos International Airport
Rio de Janeiro Galeao International Airport
Buenos Aires Ezeiza International Airport
Lima Jorge Chavez International Airport
Bogota El Dorado International Airport
Santiago Arturo Merino Benitez International Airport
Panama Tocumen International Airport
Madrid Barajas Airport
Barcelona El Prat Airport
Rome Fiumicino Airport
Milan Malpensa Airport
Venice Marco Polo Airport
Munich Airport
Berlin Brandenburg Airport
Zurich Airport
Vienna International Airport
Dublin Airport
Manchester Airport
Stansted Airport
Luton Airport
Birmingham Airport
Edinburgh Airport
Glasgow Airport
Bristol Airport
London City Airport
Copenhagen Airport
Oslo Gardermoen Airport
Stockholm Arlanda Airport
Helsinki Vantaa Airport
Reykjavik Keflavik Airport
Brussels Airport
Lisbon Airport
Porto Airport
Athens International Airport
Istanbul Airport
Sabiha Gokcen Airport
Antalya Airport
Doha Hamad International Airport
Abu Dhabi International Airport
Bahrain International Airport
Kuwait International Airport
Muscat International Airport
Jeddah King Abdulaziz International Airport
Riyadh King Khalid International Airport
Tel Aviv Ben Gurion Airport
Cairo International Airport
Johannesburg OR Tambo International Airport
Cape Town International Airport
Nairobi Jomo Kenyatta International Airport
Addis Ababa Bole International Airport
Lagos Murtala Muhammed International Airport
Casablanca Mohammed V International Airport
Marrakech Menara Airport
Beijing Capital International Airport
Beijing Daxing International Airport
Shanghai Pudong International Airport
Shanghai Hongqiao International Airport
Guangzhou Baiyun International Airport
Shenzhen Bao'an International Airport
Chengdu Tianfu International Airport
Chongqing Jiangbei International Airport
Xi'an Xianyang International Airport
Hangzhou Xiaoshan International Airport
Kunming Changshui International Airport
Wuhan Tianhe International Airport
Seoul Incheon International Airport
Seoul Gimpo International Airport
Busan Gimhae International Airport
Taipei Taoyuan International Airport
Kaohsiung International Airport
Kuala Lumpur International Airport
Bangkok Suvarnabhumi Airport
Bangkok Don Mueang International Airport
Phuket International Airport
Chiang Mai International Airport
Ho Chi Minh City Tan Son Nhat International Airport
Hanoi Noi Bai International Airport
Da Nang International Airport
Jakarta Soekarno-Hatta International Airport
Bali Ngurah Rai International Airport
Singapore Changi
Manila Ninoy Aquino International Airport
Cebu Mactan-Cebu International Airport
Delhi Indira Gandhi International Airport
Mumbai Chhatrapati Shivaji Maharaj International Airport
Bangalore Kempegowda International Airport
Chennai International Airport
Hyderabad Rajiv Gandhi International Airport
Kolkata Netaji Subhas Chandra Bose International Airport
Colombo Bandaranaike International Airport
Karachi Jinnah International Airport
Lahore Allama Iqbal International Airport
Islamabad International Airport
Dhaka Hazrat Shahjalal International Airport
Kathmandu Tribhuvan International Airport
Male Velana International Airport
Perth Airport
Melbourne Airport
Brisbane Airport
Auckland Airport
Christchurch Airport
Wellington Airport
Queenstown Airport
Fiji Nadi International Airport
Honolulu International Airport
Guam Antonio B Won Pat International Airport
Papeete Faa'a International Airport
Oslo Torp Sandefjord Airport
Stockholm Skavsta Airport
London Southend Airport
Paris Orly Airport
Paris Beauvais Airport
Milan Linate Airport
Milan Bergamo Airport
Rome Ciampino Airport
Barcelona Girona Airport
Frankfurt Hahn Airport
Dusseldorf Airport
Hamburg Airport
Cologne Bonn Airport
Stuttgart Airport
Geneva Airport
Basel Mulhouse Airport
Nice Cote d'Azur Airport
Lyon Saint-Exupery Airport
Marseille Provence Airport
Toulouse Blagnac Airport
Bordeaux Merignac Airport
Nantes Atlantique Airport
Palma de Mallorca Airport
Malaga Airport
Alicante Airport
Ibiza Airport
Tenerife South Airport
Gran Canaria Airport
Lanzarote Airport
Faro Airport
Madeira Airport
Ponta Delgada Airport
Cork Airport
Shannon Airport
Belfast International Airport
Newcastle Airport
Liverpool John Lennon Airport
Leeds Bradford Airport
East Midlands Airport
Cardiff Airport
Aberdeen Airport
Inverness Airport
Southampton Airport
Exeter Airport
Bournemouth Airport
Newquay Airport
Glasgow Prestwick Airport
Luxembourg Airport
Billund Airport
Gothenburg Landvetter Airport
Bergen Airport
Trondheim Airport
Stavanger Airport
Riga International Airport
Vilnius Airport
Tallinn Airport
Warsaw Chopin Airport
Krakow Airport
Gdansk Airport
Budapest Ferenc Liszt International Airport
Prague Vaclav Havel Airport
Vienna Airport
Zagreb Airport
Split Airport
Dubrovnik Airport
Ljubljana Airport
Belgrade Nikola Tesla Airport
Sofia Airport
Bucharest Henri Coanda International Airport
Athens Eleftherios Venizelos Airport
Thessaloniki Airport
Heraklion Airport
Rhodes Airport
Corfu Airport
Larnaca International Airport
Paphos International Airport
Malta International Airport
Tirana International Airport
Pristina International Airport
Skopje International Airport
Podgorica Airport
Tbilisi International Airport
Yerevan Zvartnots International Airport
Baku Heydar Aliyev International Airport
Almaty International Airport
Astana Nursultan Nazarbayev International Airport
Tashkent International Airport
""", cuts=(35, 90, 200, 380, 560))

add_question("geo-university", "Name a university", """
Harvard University
Oxford University
Cambridge University
MIT
Stanford University
Yale University
Princeton University
Columbia University
University of Chicago
Caltech
Imperial College London
UCL
ETH Zurich
University of Edinburgh
University of Toronto
McGill University
University of Melbourne
National University of Singapore
Peking University
Tsinghua University
University of Tokyo
Sorbonne University
University of Copenhagen
Heidelberg University
LMU Munich
University of Amsterdam
Leiden University
KU Leuven
Trinity College Dublin
University of Sydney
Australian National University
University of Hong Kong
Seoul National University
University of Cape Town
University of São Paulo
UNAM
University of British Columbia
Cornell University
University of Pennsylvania
Johns Hopkins University
Duke University
Northwestern University
Brown University
Dartmouth College
UC Berkeley
UCLA
University of Michigan
New York University
Carnegie Mellon University
University of Washington
University of Texas at Austin
Georgia Tech
University of Illinois Urbana-Champaign
University of Wisconsin-Madison
University of California San Diego
Boston University
University of Southern California
Purdue University
Ohio State University
Penn State University
Michigan State University
University of Minnesota
University of Maryland
University of Pittsburgh
Rutgers University
University of Florida
University of North Carolina Chapel Hill
University of Virginia
Vanderbilt University
Emory University
Rice University
Georgetown University
Tufts University
University of Notre Dame
Washington University in St Louis
University of Rochester
Case Western Reserve University
Northeastern University
University of Miami
George Washington University
University of California Davis
University of California Irvine
University of California Santa Barbara
University of Colorado Boulder
Arizona State University
University of Arizona
University of Utah
University of Kansas
Indiana University
University of Iowa
University of Connecticut
University of Massachusetts Amherst
Virginia Tech
Texas A&M University
North Carolina State University
University of Georgia
University of Tennessee
University of Alabama
Auburn University
Clemson University
University of Kentucky
Louisiana State University
University of Oklahoma
University of Oregon
Oregon State University
Iowa State University
University of Nebraska
Kansas State University
Colorado State University
London School of Economics
King's College London
University of Manchester
University of Birmingham
University of Bristol
University of Leeds
University of Sheffield
University of Nottingham
University of Southampton
University of Warwick
Durham University
University of Glasgow
University of St Andrews
University of Aberdeen
University of Dundee
Cardiff University
Queen's University Belfast
University of Exeter
University of York
University of Liverpool
Newcastle University
Queen Mary University of London
Lancaster University
University of Bath
Loughborough University
University of Reading
University of Surrey
University of Sussex
University of Leicester
University of East Anglia
Royal Holloway University of London
SOAS University of London
Birkbeck University of London
Goldsmiths University of London
City University of London
Brunel University London
Heriot-Watt University
University of Strathclyde
Swansea University
Aberystwyth University
Bangor University
Ulster University
Trinity College Dublin
University College Dublin
University College Cork
University of Galway
Dublin City University
Maynooth University
University of Limerick
Sciences Po
École Polytechnique
HEC Paris
Sorbonne University
University of Paris-Saclay
PSL University
Grenoble Alpes University
University of Strasbourg
Aix-Marseille University
University of Montpellier
University of Bordeaux
University of Lyon
Technical University of Munich
Humboldt University of Berlin
Free University of Berlin
RWTH Aachen University
University of Freiburg
University of Tübingen
University of Göttingen
University of Hamburg
University of Bonn
University of Cologne
University of Münster
TU Dresden
Karlsruhe Institute of Technology
University of Stuttgart
University of Mannheim
University of Erlangen-Nuremberg
Utrecht University
University of Groningen
Delft University of Technology
Erasmus University Rotterdam
Wageningen University
Vrije Universiteit Amsterdam
Maastricht University
Radboud University
Tilburg University
Ghent University
KU Leuven
Université libre de Bruxelles
Vrije Universiteit Brussel
University of Antwerp
University of Zurich
University of Geneva
EPFL
University of Basel
University of Bern
University of Lausanne
University of Vienna
University of Innsbruck
Graz University of Technology
University of Oslo
University of Bergen
Norwegian University of Science and Technology
Uppsala University
Lund University
Stockholm University
KTH Royal Institute of Technology
Chalmers University of Technology
University of Gothenburg
University of Helsinki
Aalto University
University of Turku
University of Copenhagen
Aarhus University
Technical University of Denmark
University of Warsaw
Jagiellonian University
Charles University
Masaryk University
University of Lisbon
University of Porto
University of Barcelona
Autonomous University of Barcelona
Complutense University of Madrid
Autonomous University of Madrid
Pompeu Fabra University
University of Navarra
IE University
University of Bologna
Sapienza University of Rome
Politecnico di Milano
University of Milan
University of Padua
University of Florence
University of Pisa
University of Turin
University of Naples Federico II
Bocconi University
Aristotle University of Thessaloniki
National and Kapodistrian University of Athens
University of Crete
Moscow State University
Saint Petersburg State University
Novosibirsk State University
Higher School of Economics
University of Tartu
University of Latvia
Vilnius University
University of Zagreb
University of Belgrade
University of Bucharest
University of Ljubljana
Istanbul University
Bogazici University
Middle East Technical University
Koç University
Sabanci University
Cairo University
American University in Cairo
Ain Shams University
University of Nairobi
Makerere University
University of Ghana
University of Ibadan
Obafemi Awolowo University
University of Lagos
Stellenbosch University
University of the Witwatersrand
University of Pretoria
Rhodes University
University of Johannesburg
McGill University
University of Toronto
University of British Columbia
University of Alberta
McMaster University
University of Waterloo
Western University
Queen's University
University of Ottawa
University of Calgary
Dalhousie University
Simon Fraser University
University of Victoria
York University
Carleton University
University of Guelph
Concordia University
Université de Montréal
Laval University
University of Saskatchewan
University of Manitoba
Memorial University of Newfoundland
Monash University
University of Queensland
University of New South Wales
University of Western Australia
University of Adelaide
Macquarie University
RMIT University
University of Technology Sydney
Queensland University of Technology
Deakin University
Griffith University
University of Newcastle Australia
University of Tasmania
University of Auckland
University of Otago
Victoria University of Wellington
Massey University
University of Canterbury
University of Waikato
Auckland University of Technology
Fudan University
Shanghai Jiao Tong University
Zhejiang University
Nanjing University
University of Science and Technology of China
Wuhan University
Harbin Institute of Technology
Sun Yat-sen University
Xi'an Jiaotong University
Tongji University
Beihang University
Beijing Normal University
Renmin University of China
Nankai University
Tianjin University
Sichuan University
Shandong University
Jilin University
Xiamen University
Dalian University of Technology
Southeast University
South China University of Technology
Hunan University
Central South University
Chongqing University
Lanzhou University
Kyoto University
Osaka University
Tohoku University
Nagoya University
Hokkaido University
Kyushu University
Tokyo Institute of Technology
Waseda University
Keio University
Hitotsubashi University
University of Tsukuba
Kobe University
Hiroshima University
Chiba University
Kanazawa University
Okayama University
Korea University
Yonsei University
KAIST
POSTECH
Sungkyunkwan University
Hanyang University
Kyung Hee University
Ewha Womans University
University of Delhi
Indian Institute of Technology Bombay
Indian Institute of Technology Delhi
Indian Institute of Technology Madras
Indian Institute of Technology Kanpur
Indian Institute of Technology Kharagpur
Indian Institute of Science Bangalore
Jawaharlal Nehru University
University of Mumbai
University of Calcutta
Jadavpur University
Birla Institute of Technology and Science
Manipal Academy of Higher Education
Vellore Institute of Technology
Amity University
Aligarh Muslim University
Banaras Hindu University
University of Hyderabad
Anna University
Lahore University of Management Sciences
National University of Sciences and Technology Pakistan
Quaid-i-Azam University
University of the Punjab
University of Malaya
Universiti Kebangsaan Malaysia
Universiti Putra Malaysia
Universiti Sains Malaysia
Nanyang Technological University
Chulalongkorn University
Mahidol University
Kasetsart University
Chiang Mai University
Thammasat University
University of Indonesia
Gadjah Mada University
Bandung Institute of Technology
University of the Philippines
Ateneo de Manila University
De La Salle University
Tecnológico de Monterrey
Pontificia Universidad Católica de Chile
University of Chile
Universidad de Buenos Aires
Universidad de los Andes Colombia
University of the West Indies
""", cuts=(40, 100, 220, 420, 650))

add_question("geo-mountain-range", "Name a mountain range", """
Himalayas
Alps
Andes
Rocky Mountains
Pyrenees
Appalachians
Atlas Mountains
Urals
Caucasus
Karakoram
Hindu Kush
Sierra Nevada
Dolomites
Carpathians
Scottish Highlands
Drakensberg
Great Dividing Range
Southern Alps
Alaska Range
Cascade Range
Sierra Madre
Apennines
Balkan Mountains
Pennines
Grampians
Snowdonia
Cambrian Mountains
Mourne Mountains
Wicklow Mountains
MacGillycuddy's Reeks
Black Mountains
Brecon Beacons
Cuillin
Cairngorms
Mournes
Sperrin Mountains
Blue Ridge Mountains
Smoky Mountains
Green Mountains
White Mountains
Adirondacks
Catskill Mountains
Ozarks
Brooks Range
Coast Mountains
Mackenzie Mountains
Selkirk Mountains
Monashee Mountains
Purcell Mountains
Sawatch Range
Front Range
Wind River Range
Teton Range
Bitterroot Range
Wasatch Range
Uinta Mountains
Sangre de Cristo Mountains
San Juan Mountains
Absaroka Range
Bighorn Mountains
Olympic Mountains
Sierra Nevada Spain
Cantabrian Mountains
Sierra Morena
Sistema Central
Sistema Iberico
Picos de Europa
Montes de Toledo
Sierra de Gredos
Sierra de Guadarrama
Serra da Estrela
Serra do Geres
Massif Central
Jura Mountains
Vosges
Black Forest
Harz Mountains
Ore Mountains
Sudetes
Giant Mountains
Bohemian Forest
Tatra Mountains
Fagaras Mountains
Rila Mountains
Pirin Mountains
Rhodope Mountains
Dinaric Alps
Julian Alps
Pindus Mountains
Taygetus
Mount Olympus Range
Troodos Mountains
Pontic Mountains
Taurus Mountains
Anti-Taurus Mountains
Zagros Mountains
Elburz Mountains
Alborz
Kopet Dag
Pamir Mountains
Tien Shan
Altai Mountains
Kunlun Mountains
Qilian Mountains
Hengduan Mountains
Daxue Mountains
Greater Khingan
Lesser Khingan
Changbai Mountains
Taihang Mountains
Qinling Mountains
Wuyi Mountains
Nanling Mountains
Himalaya
Transhimalaya
Karakoram Range
Ladakh Range
Zanskar Range
Pir Panjal Range
Dhauladhar
Shivalik Hills
Aravalli Range
Vindhya Range
Satpura Range
Western Ghats
Eastern Ghats
Nilgiri Hills
Annamalai Hills
Cardamom Hills
Hajar Mountains
Asir Mountains
Hejaz Mountains
Sarawat Mountains
Lebanon Mountains
Anti-Lebanon Mountains
Mount Carmel Range
Judaean Mountains
Sinai Mountains
Rwenzori Mountains
Virunga Mountains
Ethiopian Highlands
Simien Mountains
Bale Mountains
Ahaggar Mountains
Tibesti Mountains
Aïr Mountains
Drakensberg Mountains
Magaliesberg
Cederberg
Swartberg
Outeniqua Mountains
Tsitsikamma Mountains
Mitumba Mountains
Livingstone Mountains
Uluguru Mountains
Usambara Mountains
Pare Mountains
Kilimanjaro Massif
Mount Kenya Massif
Aberdare Range
Mau Escarpment
Great Rift Valley Highlands
Atlas Mountains High
Rif Mountains
Tell Atlas
Saharan Atlas
Aurès Mountains
Hoggar Mountains
Fouta Djallon
Guinea Highlands
Cameroon Line
Adamawa Plateau
Mandara Mountains
Marrah Mountains
Nuba Mountains
Blue Mountains Jamaica
Sierra Maestra
Cordillera Central Dominican Republic
Cordillera de Talamanca
Sierra Madre Occidental
Sierra Madre Oriental
Sierra Madre del Sur
Trans-Mexican Volcanic Belt
Maya Mountains
Cordillera de los Andes
Sierra Nevada de Santa Marta
Cordillera Occidental Colombia
Cordillera Central Colombia
Cordillera Oriental Colombia
Sierra de Merida
Guiana Highlands
Serra do Mar
Serra da Mantiqueira
Serra do Espinhaço
Serra Geral
Chapada Diamantina
Brazilian Highlands
Andes Mountains
Cordillera Blanca
Cordillera Huayhuash
Cordillera Real
Cordillera Occidental Bolivia
Cordillera Oriental Bolivia
Sierras de Cordoba
Sierras Pampeanas
Patagonian Andes
Fuegian Andes
Darwin Range
Southern Alps New Zealand
Tararua Range
Ruahine Range
Kaimanawa Range
Raukumara Range
Coromandel Range
Waitakere Ranges
Southern Alps NZ
Arrowsmith Range
Kaikoura Ranges
Remarkables
Old Man Range
Paparoa Range
Victoria Range
Owen Stanley Range
Bismarck Range
Star Mountains
Maoke Mountains
Barisan Mountains
Crocker Range
Tenasserim Hills
Annamite Range
Hoang Lien Son
Arakan Mountains
Chin Hills
Naga Hills
Khasi Hills
Patkai Range
""", cuts=(25, 60, 130, 260, 400))

add_question("geo-bay", "Name a bay, gulf, or strait", """
Bay of Biscay
Gulf of Mexico
Strait of Gibraltar
English Channel
San Francisco Bay
Hudson Bay
Persian Gulf
Gulf of Aden
Bering Strait
Strait of Malacca
Gulf of Thailand
Bay of Bengal
Gulf of Oman
Chesapeake Bay
Bay of Fundy
Cook Strait
Bass Strait
Torres Strait
Dover Strait
North Channel
Irish Sea
Bristol Channel
Firth of Forth
Firth of Clyde
Moray Firth
Solway Firth
Cardigan Bay
Morecambe Bay
The Wash
Thames Estuary
Humber Estuary
Lyme Bay
Mount's Bay
Falmouth Bay
Plymouth Sound
Poole Harbour
Portsmouth Harbour
Southampton Water
Solent
Menai Strait
Strait of Hormuz
Strait of Magellan
Drake Passage
Davis Strait
Denmark Strait
Skagerrak
Kattegat
Oresund
Gulf of Bothnia
Gulf of Finland
Gulf of Riga
Gulf of Gdansk
Bay of Pomerania
Wadden Sea
Zuiderzee
English Channel
Strait of Dover
St George's Channel
North Minch
Little Minch
Sea of the Hebrides
Pentland Firth
Firth of Lorn
Firth of Tay
Dornoch Firth
Cromarty Firth
Luce Bay
Wigtown Bay
Killary Harbour
Galway Bay
Dingle Bay
Kenmare Bay
Bantry Bay
Cork Harbour
Dublin Bay
Belfast Lough
Strangford Lough
Lough Foyle
Donegal Bay
Sligo Bay
Clew Bay
Shannon Estuary
Tralee Bay
Roaringwater Bay
Gulf of Lion
Gulf of Genoa
Gulf of Naples
Gulf of Taranto
Strait of Messina
Strait of Otranto
Adriatic Sea
Ionian Sea
Aegean Sea
Sea of Marmara
Dardanelles
Bosporus
Gulf of Corinth
Saronic Gulf
Thermaic Gulf
Gulf of Evia
Sea of Crete
Gulf of Antalya
Gulf of Iskenderun
Red Sea
Gulf of Aqaba
Gulf of Suez
Bab-el-Mandeb
Gulf of Tadjoura
Mozambique Channel
Pemba Channel
Zanzibar Channel
Gulf of Guinea
Bight of Benin
Bight of Biafra
Bight of Bonny
Walvis Bay
Table Bay
False Bay
Algoa Bay
Mossel Bay
Plettenberg Bay
Saldanha Bay
St Helena Bay
Delagoa Bay
Maputo Bay
Gulf of Carpentaria
Shark Bay
Spencer Gulf
Gulf St Vincent
Port Phillip Bay
Botany Bay
Moreton Bay
Hervey Bay
Jervis Bay
Broken Bay
Sydney Harbour
Port Jackson
Coral Bay
Roebuck Bay
King Sound
Cambridge Gulf
Van Diemen Gulf
Beagle Gulf
Gulf of Papua
Milne Bay
Huon Gulf
Bismarck Sea
Solomon Sea
Bay of Plenty
Hauraki Gulf
Hawke Bay
Poverty Bay
Golden Bay
Tasman Bay
Pegasus Bay
Canterbury Bight
Foveaux Strait
Bay of Islands
Doubtful Sound
Milford Sound
Queen Charlotte Sound
Pelorus Sound
Monterey Bay
San Pablo Bay
Tomales Bay
Bodega Bay
Humboldt Bay
Coos Bay
Grays Harbor
Puget Sound
Strait of Juan de Fuca
Georgia Strait
Hecate Strait
Queen Charlotte Strait
Dixon Entrance
Chatham Strait
Icy Strait
Yakutat Bay
Prince William Sound
Cook Inlet
Bristol Bay Alaska
Kuskokwim Bay
Norton Sound
Kotzebue Sound
Gulf of Alaska
Gulf of California
Banderas Bay
Gulf of Tehuantepec
Gulf of Honduras
Gulf of Darien
Gulf of Panama
Gulf of Guayaquil
Gulf of Paria
Gulf of Venezuela
Lake Maracaibo
Samborombon Bay
Golfo Nuevo
Golfo San Jorge
Golfo San Matias
Bahia Blanca Bay
Guanabara Bay
Todos os Santos Bay
Bay of Campeche
Bay of Pigs
Guantanamo Bay
Tampa Bay
Mobile Bay
Galveston Bay
Pensacola Bay
Apalachee Bay
Florida Bay
Biscayne Bay
Delaware Bay
New York Bay
Long Island Sound
Narragansett Bay
Buzzards Bay
Cape Cod Bay
Massachusetts Bay
Casco Bay
Penobscot Bay
Passamaquoddy Bay
Fundy Bay
Chaleur Bay
Gulf of St Lawrence
Strait of Belle Isle
Cabot Strait
Northumberland Strait
""", cuts=(30, 80, 170, 320, 480))

add_question("geo-theme-park", "Name a theme park or amusement park", """
Disneyland
Walt Disney World
Magic Kingdom
Universal Studios
Universal Studios Hollywood
Universal Orlando
Alton Towers
Thorpe Park
Legoland
Epcot
Disney's Animal Kingdom
Disney's Hollywood Studios
Disneyland Paris
Tokyo Disneyland
Tokyo DisneySea
Shanghai Disneyland
Hong Kong Disneyland
Six Flags Magic Mountain
Six Flags Great Adventure
Cedar Point
Busch Gardens
Knott's Berry Farm
SeaWorld
Europa-Park
Efteling
PortAventura
Tivoli Gardens
Blackpool Pleasure Beach
Chessington World of Adventures
Drayton Manor
Paultons Park
Flamingo Land
Oakwood Theme Park
Lightwater Valley
Dreamland Margate
Pleasure Beach Great Yarmouth
Adventure Island
M&D's
Crealy
Gulliver's World
Gulliver's Kingdom
Gulliver's Land
Legoland Windsor
Legoland Billund
Legoland California
Legoland Florida
Legoland Deutschland
Legoland Malaysia
Legoland Dubai
Legoland Japan
Legoland Korea
Legoland New York
Universal Studios Japan
Universal Studios Singapore
Universal Studios Beijing
Islands of Adventure
Volcano Bay
Universal Epic Universe
Disney California Adventure
DisneySea Tokyo
Walt Disney Studios Park
Six Flags Over Texas
Six Flags Over Georgia
Six Flags Great America
Six Flags Fiesta Texas
Six Flags New England
Six Flags St Louis
Six Flags America
Six Flags Discovery Kingdom
Six Flags Darien Lake
Six Flags Frontier City
Six Flags Mexico
La Ronde
Canada's Wonderland
Kings Island
Kings Dominion
Carowinds
California's Great America
Worlds of Fun
Valleyfair
Dorney Park
Michigan's Adventure
Hersheypark
Dollywood
Silver Dollar City
Holiday World
Kennywood
Lake Compounce
Sesame Place
Busch Gardens Tampa Bay
Busch Gardens Williamsburg
SeaWorld Orlando
SeaWorld San Antonio
SeaWorld San Diego
Aquatica
Discovery Cove
Water Country USA
Adventure Cove Waterpark
Schlitterbahn
Kalahari Resorts
Great Wolf Lodge
Liseberg
Gröna Lund
TusenFryd
Dyrehavsbakken
Bakken
Fårup Sommerland
Djurs Sommerland
BonBon-Land
Tivoli Friheden
Phantasialand
Heide Park
Movie Park Germany
Hansa-Park
Holiday Park
Tripsdrill
Belantis
Fort Fun Abenteuerland
Serengeti Park
Ravensburger Spieleland
Parc Astérix
Futuroscope
Puy du Fou
Walibi Belgium
Walibi Holland
Walibi Rhône-Alpes
Parc Asterix
Nigloland
Le Pal
Fraispertuis City
Bagatelle
Dennlys Parc
Mer de Sable
Bellewaerde
Bobbejaanland
Plopsaland De Panne
Plopsa Coo
Walibi Belgium
Gardaland
Mirabilandia
Canevaworld
Movieland Park
Cinecittà World
Rainbow MagicLand
Italia in Miniatura
Fiabilandia
Zoosafari Fasanolandia
Etnaland
Parque Warner Madrid
Terra Mitica
Isla Magica
Parque de Atracciones Madrid
Tibidabo
Siam Park
Loro Parque
Aqualand Torremolinos
Ferrari Land
PortAventura World
Katmandu Park
Energylandia
Legendia
Majaland
Farma Iluzji
Luna Park Sydney
Dreamworld
Warner Bros Movie World
Sea World Australia
Wet'n'Wild Gold Coast
Adventure World Perth
Jamuna Future Park
Wonderla
Imagicaa
EsselWorld
Adlabs Imagica
Everland
Lotte World
Ocean Park Hong Kong
Happy Valley
Chimelong Paradise
Fantawild
Window of the World
OCT East
Sunway Lagoon
Genting SkyWorlds
Enchanted Kingdom
VinWonders
Sun World Ba Na Hills
Dream Park Egypt
Gold Reef City
Ratanga Junction
""", cuts=(25, 60, 130, 260, 400))

add_question("food-pizza-topping", "Name a pizza topping", """
Pepperoni
Mushrooms
Cheese
Mozzarella
Ham
Pineapple
Olives
Onions
Peppers
Sausage
Bacon
Chicken
Tomato
Basil
Anchovies
Jalapenos
Sweetcorn
Tuna
Prawns
Spinach
Rocket
Artichoke
Aubergine
Courgette
Garlic
Chilli
Chorizo
Salami
Prosciutto
Parma ham
Meatballs
Mince
Beef
Pulled pork
BBQ chicken
Buffalo chicken
Nduja
Spicy beef
Pepperoncini
Green peppers
Red peppers
Yellow peppers
Roasted peppers
Sun-dried tomatoes
Cherry tomatoes
Red onion
Spring onion
Capers
Gherkins
Pickles
Feta
Goat's cheese
Parmesan
Ricotta
Gorgonzola
Blue cheese
Cheddar
Burrata
Vegan cheese
Pesto
Tomato sauce
BBQ sauce
Hot sauce
Ranch
Alfredo sauce
Truffle oil
Oregano
Chilli flakes
Black pepper
Sea salt
Pine nuts
Walnuts
Egg
Potato
Broccoli
Asparagus
Peas
Caramelised onion
Balsamic glaze
Honey
Fig
Pear
Apple
Grapes
Sultanas
Smoked salmon
Clams
Mussels
Squid
Crab
Lobster
Capicola
Pancetta
Guanciale
Mortadella
Bresaola
Speck
Venison
Duck
Lamb
Hot dog
Corned beef
Fried chicken
Tofu
Tempeh
Seitan
Vegan sausage
Roasted garlic
Roasted aubergine
Roasted courgette
Grilled vegetables
Mixed vegetables
Four cheese
Quattro formaggi
Margherita topping
Diavola topping
Marinara topping
Hawaiian topping
Regina topping
Funghi topping
Capricciosa topping
Quattro stagioni topping
Seafood mix
Baby spinach
Kale
Arugula
Watercress
Red chilli
Green chilli
Scotch bonnet
Habanero
Bird's eye chilli
Chipotle
Serrano
Banana peppers
Peppadew
Roasted tomato
Semi-dried tomato
Black olives
Kalamata olives
Green olives
Stuffed olives
Mixed olives
Mushroom mix
Portobello mushroom
Porcini
Truffle
Wild mushrooms
Chestnut mushrooms
Button mushrooms
Shiitake
Oyster mushroom
Red Leicester
Monterey Jack
Provolone
Asiago
Pecorino
Grana Padano
Mascarpone
Stracciatella
Taleggio
Fontina
Emmental
Gruyere
Halloumi
Paneer
Sweet potato
Butternut squash
Pumpkin
Beetroot
Radish
Kimchi
Sauerkraut
Coleslaw
Mac and cheese
Fries
Onion rings
Jalapeno poppers
Mozzarella sticks
Ricotta dollops
Mashed potato
Corn
Edamame
Black beans
Kidney beans
Chickpeas
Lentils
Avocado
Guacamole
Sour cream
Crème fraîche
Ranch dressing
Blue cheese dressing
Caesar dressing
Garlic mayo
Peri peri sauce
Sriracha
Harissa
Chimichurri
Pesto rosso
Salsa
Pico de gallo
Fajita chicken
Tandoori chicken
Doner meat
Kebab meat
Shawarma
Gyro meat
Cajun chicken
Lemon chicken
Thai chicken
Satay chicken
Teriyaki chicken
Hoisin duck
Five spice duck
Maple bacon
Streaky bacon
Back bacon
Turkey bacon
Pastrami
Smoked ham
Honey roast ham
Gammon
Black pudding
Haggis
Square sausage
Chorizo picante
Chorizo dulce
Sobrassada
Andouille
Kielbasa
Bratwurst
Frankfurter
Italian sausage
Fennel sausage
Luganega
""", cuts=(25, 60, 130, 260, 400))

add_question("food-sandwich", "Name a sandwich", """
BLT
Ham and cheese
Cheese and pickle
Egg mayo
Tuna mayo
Chicken salad
Club sandwich
Grilled cheese
Bacon butty
Sausage sandwich
Fish finger sandwich
Philly cheesesteak
Reuben
Cuban sandwich
Po' boy
PB&J
Peanut butter and jelly
Turkey sandwich
Roast beef sandwich
Coronation chicken
Prawn mayo
Cucumber sandwich
Bacon lettuce tomato
Steak sandwich
Meatball sub
Pulled pork sandwich
Hot dog
Burger
Cheeseburger
Bacon cheeseburger
Veggie burger
Chicken burger
Fish burger
Sloppy joe
French dip
Muffuletta
Monte Cristo
Croque monsieur
Croque madame
Panini
Wrap
Burrito
Quesadilla
Torta
Banh mi
Gyro
Doner kebab
Shawarma
Falafel wrap
Chip butty
Crisp sandwich
Jam sandwich
Marmite sandwich
Cheese toastie
Toastie
Tuna melt
Patty melt
Lobster roll
Crab roll
Shrimp po'boy
Oyster po'boy
Italian beef
Beef on weck
Pastrami on rye
Smoked salmon bagel
Bagel and lox
Cream cheese bagel
Breakfast sandwich
Bacon egg and cheese
Sausage egg muffin
McMuffin
Egg McMuffin
Bacon roll
Bacon bap
Sausage bap
Chip bap
Butty
Sarnie
Sub
Hoagie
Hero
Grinder
Dagwood
Open sandwich
Smorrebrod
Tartine
Bruschetta
Pan bagnat
Croque provençal
Croque norvégien
Croque hawaïen
Francesinha
Bifana
Prego
Porchetta sandwich
Salt beef bagel
Beigel
Lox and schmear
Reuben sandwich
Rachel sandwich
Turkey club
Chicken club
Ham salad sandwich
Egg salad sandwich
Tuna salad sandwich
Pimento cheese sandwich
Fried chicken sandwich
Chicken katsu sando
Katsu sando
Wagyu katsu sando
Pork katsu sando
Egg sando
Tamago sando
Fruit sando
Cucumber tea sandwich
Watercress sandwich
Smoked salmon sandwich
Coronation egg sandwich
Cheese and onion sandwich
Cheese and tomato sandwich
Ploughman's sandwich
Ham and mustard sandwich
Ham and tomato sandwich
Roast chicken sandwich
Chicken and stuffing sandwich
Chicken and bacon sandwich
Turkey and cranberry sandwich
Christmas sandwich
Pigs in blankets sandwich
Brie and cranberry sandwich
Brie and bacon sandwich
Mozzarella and tomato panini
Tuna panini
Chicken tikka sandwich
Chicken tikka wrap
Coronation chickpea sandwich
Hummus wrap
Halloumi wrap
Veggie wrap
Caesar wrap
Buffalo chicken wrap
BBQ chicken wrap
Sweet chilli chicken wrap
Fajita wrap
Doner wrap
Kofte wrap
Adana wrap
Lamb shawarma
Chicken shawarma
Mixed shawarma
Sabich
Arepa
Pupusa
Cemita
Mollete
Chivito
Choripán
Medianoche
Tripleta
Pepito
Bocadillo
Montadito
Serranito
Bikini sandwich
Entrepà
Pambazo
Tlayuda
Gatsby
Bunny chow
Kota
Spatlo
Vetkoek
Braai broodjie
Gatsby sandwich
Dagwood sandwich
Slider
Mini burger
""", cuts=(25, 70, 150, 280, 420))

add_question("food-tea", "Name a type of tea", """
English Breakfast
Earl Grey
Green tea
Peppermint tea
Chamomile
Black tea
Matcha
Oolong
Jasmine tea
Chai
Darjeeling
Assam
Sencha
Lapsang Souchong
Rooibos
White tea
Hibiscus tea
Lemon and ginger
Fruit tea
Lady Grey
Yorkshire Tea
PG Tips
Builder's tea
Masala chai
Mint tea
Nettle tea
Fennel tea
Camomile tea
Lemon balm tea
Ginger tea
Turmeric tea
Dandelion tea
Rosehip tea
Echinacea tea
Lavender tea
Valerian tea
Passionflower tea
Liquorice tea
Cinnamon tea
Cardamom tea
Vanilla tea
Caramel tea
Honeybush
Yerba mate
Genmaicha
Hojicha
Gunpowder tea
Jasmine pearl
Dragon well
Longjing
Biluochun
Tieguanyin
Da Hong Pao
Pu-erh
Pu erh
Keemun
Ceylon
Nilgiri
Kenyan tea
Rwandan tea
Yunnan
Lapsang
Russian Caravan
Orange pekoe
Flowery orange pekoe
Silver needle
White peony
Bai Mudan
Bai Hao Yinzhen
Shou Mei
Gong Mei
Pai Mu Tan
Oolong tea
Milk oolong
Jin Xuan
Dong Ding
Ali Shan
Oriental Beauty
Wuyi rock tea
Rou Gui
Shui Xian
Phoenix Dan Cong
Tie Luo Han
Shui Jin Gui
Bai Ji Guan
Ban Tian Yao
Matcha latte
Genmaicha matcha
Kukicha
Bancha
Konacha
Mecha
Shincha
Gyokuro
Kabusecha
Tencha
Kamairicha
Tamaryokucha
Aracha
Fukamushi sencha
Asamushi sencha
Uji tea
Sayama tea
Kagoshima tea
Moroccan mint
Touareg tea
Gunpowder mint
Persian tea
Kashmiri chai
Noon chai
Pink tea
Butter tea
Po cha
Thai tea
Hong Kong milk tea
Bubble tea
Taiwanese oolong
Formosa oolong
Baozhong
Four Seasons oolong
High mountain oolong
Red oolong
Charcoal roasted oolong
Iron Goddess
Monkey picked oolong
Duck shit oolong
Ya Shi Xiang
Mi Lan Xiang
Huang Zhi Xiang
Zhi Lan Xiang
Song Zhong
Silver tips
Golden tips
Golden monkey
Yunnan gold
Dianhong
Golden needle
Tippy golden flowery orange pekoe
Irish Breakfast
Scottish Breakfast
Afternoon tea blend
Russian breakfast
English afternoon
London fog
Paris blend
Berlin breakfast
Chai latte
Dirty chai
Karak chai
Masala tea
Adrak chai
Elaichi chai
Tulsi chai
Ginger chai
Sulaimani tea
Kahwa
Kashmiri kahwa
Lemon tea
Peach tea
Apple tea
Mango tea
Strawberry tea
Raspberry tea
Blueberry tea
Blackcurrant tea
Pomegranate tea
Cherry tea
Passion fruit tea
Lychee tea
Rose tea
Osmanthus tea
Chrysanthemum tea
Lotus tea
Corn silk tea
Barley tea
Mugicha
Sobacha
Buckwheat tea
Brown rice tea
Mulberry tea
Sage tea
Thyme tea
Rosemary tea
Lemongrass tea
Verbena tea
Spearmint tea
Apple mint tea
Catnip tea
Holy basil tea
Tulsi
Ashwagandha tea
Moringa tea
Neem tea
Ginseng tea
Licorice root tea
Burdock tea
Milk thistle tea
Pau d'arco tea
Soursop tea
Graviola tea
Hibiscus cooler
Agua de jamaica
Kombucha
""", cuts=(25, 60, 130, 260, 400))

add_question("food-soft-drink", "Name a soft drink or soda", """
Coca-Cola
Pepsi
Sprite
Fanta
Dr Pepper
7Up
Mountain Dew
Irn-Bru
Lemonade
Ginger beer
Root beer
Cream soda
Tango
Lilt
Ribena
Lucozade
Schweppes
Tonic water
Club soda
Soda water
Cherry Coke
Diet Coke
Coke Zero
Pepsi Max
Diet Pepsi
Fanta Orange
Fanta Lemon
Sprite Zero
7Up Free
Dr Pepper Zero
Mountain Dew Code Red
Gatorade
Powerade
Monster Energy
Red Bull
Relentless
Rockstar
Prime
Oasis
Capri-Sun
Vimto
Dandelion and burdock
Tizer
Orangina
San Pellegrino
Perrier
Appletiser
J2O
Innocent smoothie
Naked juice
Lipton Ice Tea
Nestea
Arizona Iced Tea
Snapple
Fuze Tea
Honest Tea
Calypso
Rubicon
KA
Old Jamaica Ginger Beer
Barr
AG Barr
Cresta
Quatro
Rio Tropical
Umbro
Boost
Emerge
Purdey's
Vitamin Water
Glaceau
Ting
Jarritos
Inca Kola
Guarana Antarctica
Kvas
Kvass
Milo
Ovaltine
Horlicks
Yoo-hoo
Nesquik
Chocolate milk
Strawberry milk
Banana milk
Milkshake
Frappuccino
Iced coffee
Cold brew
Kombucha
Kefir
Lassi
Ayran
Doogh
Sikhye
Sujeonggwa
Calpis
Pocari Sweat
Ramune
C.C. Lemon
Mitsuya Cider
Bikkle
Oronamin C
Lipovitan
Lucozade Sport
Lucozade Energy
Lucozade Alert
Highland Spring sparkling
Strathmore
Harrogate Spring
Fever-Tree
Fentimans
Bundaberg
Belvoir
Cawston Press
Frobishers
Firefly
Press juice
This Water
Juice Burst
Sunny Delight
Sunny D
Tropicana
Minute Maid
Simply Orange
Florida's Natural
Ocean Spray
Welch's
Cranberry juice
Apple juice
Orange juice
Pineapple juice
Grape juice
Tomato juice
V8
Clamato
Big Red
Cheerwine
RC Cola
Sunkist
Crush
A&W Root Beer
Barq's
Mug Root Beer
Canada Dry
Vernors
Squirt
Fresca
Mello Yello
Surge
Sierra Mist
Starry
Mist Twst
Slice
Shasta
Faygo
Hawaiian Punch
Kool-Aid
Tang
Country Time
Crystal Light
MiO
Bubly
LaCroix
Spindrift
Waterloo
AHA
Topo Chico
Liquid Death
Celsius
C4 Energy
Bang Energy
Ghost Energy
Reign
Zoa
Bodyarmor
Propel
BioSteel
Prime Energy
Alani Nu
Bloom
Poppi
Olipop
Culture Pop
Health-Ade
GT's Kombucha
Kevita
Remedy Kombucha
Humm Kombucha
Wholly Kombucha
SodaStream cola
SodaStream flavours
Pepsi Blue
Crystal Pepsi
Coke Lime
Coke Lemon
Coke Vanilla
Coke Cherry Vanilla
Coke Orange Vanilla
Coke Starlight
Coke Dreamworld
Coke Spiced
Pepsi Mango
Pepsi Wild Cherry
Pepsi Vanilla
Nitro Pepsi
Mountain Dew Baja Blast
Mountain Dew Voltage
Mountain Dew LiveWire
Mountain Dew Major Melon
Mountain Dew Spark
Fanta Grape
Fanta Strawberry
Fanta Pineapple
Fanta Fruit Twist
Fanta Exotic
Sprite Cranberry
Sprite Ginger
Sprite Tropical Mix
""", cuts=(30, 70, 150, 300, 450))


add_question("food-ice-cream", "Name an ice cream flavour", """
Vanilla
Chocolate
Strawberry
Mint chocolate chip
Cookies and cream
Rocky road
Salted caramel
Cookie dough
Pistachio
Mango
Raspberry ripple
Rum and raisin
Neapolitan
Butter pecan
Coffee
Caramel
Toffee
Honeycomb
Bubblegum
Banana
Coconut
Lemon sorbet
Raspberry sorbet
Mango sorbet
Passion fruit
Cherry
Blackcurrant
Blueberry
Peach
Pistachio
Hazelnut
Praline
Ferrero Rocher
Nutella
Biscoff
Dulce de leche
Tiramisu
Stracciatella
Pistachio gelato
Strawberry cheesecake
Lemon cheesecake
Birthday cake
Cake batter
Red velvet
Chocolate fudge brownie
Chocolate chip
Double chocolate
Dark chocolate
White chocolate
Milk chocolate
Chocolate orange
Chocolate mint
Mint choc chip
After Eight
Jaffa Cake
Millionaire shortbread
Caramel shortbread
Sticky toffee pudding
Bakewell tart
Eton mess
Rhubarb and custard
Apple crumble
Apple pie
Cherry Bakewell
Banoffee
Peanut butter
Peanut butter cup
Peanut brittle
Maple walnut
Butter brickle
Butterscotch
Toffee fudge
Fudge
Clotted cream
Cornish ice cream
Honey
Lavender
Rose
Violet
Elderflower
Blackberry and apple
Black cherry
Cherry Garcia
Phish Food
Chunky Monkey
Half Baked
Ben and Jerry's Chocolate Therapy
Fish Food
Americone Dream
Karamel Sutra
The Tonight Dough
Peanut Butter Cup
New York Super Fudge Chunk
Chocolate Fudge Brownie
Vanilla Caramel Fudge
Caramel Chew Chew
Baked Alaska
Brown bread
Sea salt caramel
Miso caramel
Olive oil
Black sesame
Matcha
Green tea
Ube
Purple yam
Black coconut
Lychee
Yuzu
Sesame
Ginger
Cinnamon
Chai
Pumpkin spice
Eggnog
Christmas pudding
Mince pie
Candy cane
Marshmallow
S'mores
Rocky road
Tiger tail
Superman
Blue moon
Playdough
Cotton candy
Fairy floss
Tutti frutti
Spumoni
Cassata
Rum baba
Amaretto
Baileys
Whisky
Bourbon
Champagne
Prosecco
Gin and tonic
Mojito sorbet
Pina colada
Strawberry daiquiri
Lime
Key lime pie
Lemon meringue
Orange
Blood orange
Clementine
Grapefruit
Watermelon
Melon
Cantaloupe
Honeydew
Pineapple coconut
Pina colada
Banana split
Cherry vanilla
Vanilla bean
French vanilla
Madagascar vanilla
Tahitian vanilla
Bourbon vanilla
Sweet cream
Milk
Condensed milk
Malted milk
Malteser
Mars
Snickers
Twix
Bounty
Kit Kat
Oreo
Cadbury Dairy Milk
Crunchie
Flake
Galaxy
Toblerone
Kinder Bueno
Kinder
Reese's
M&M
Skittles
Smarties
Rolo
Daim
Drumstick
Magnum Classic
Magnum Almond
Magnum White
Cornetto
Solero
Twister
Feast
Fab
Mini Milk
Calippo
99 Flake
Mr Whippy
Soft serve vanilla
Soft serve chocolate
Whippy
Gelato
Sorbet
Sherbet
Granita
Semifreddo
Frozen yoghurt
Froyo
Dondurma
Kulfi
Mochi ice cream
Snow cream
Shaved ice
Italian ice
Paleta
Helado
Nice cream
Affogato
""", cuts=(25, 60, 130, 260, 420))

add_question("food-sausage", "Name a type of sausage", """
Cumberland sausage
Lincolnshire sausage
Chipolata
Frankfurter
Hot dog
Bratwurst
Chorizo
Salami
Pepperoni
Black pudding
White pudding
Haggis
Andouille
Boudin
Kielbasa
Merguez
Boerewors
Saveloy
Cocktail sausage
Pork sausage
Beef sausage
Vegetarian sausage
Glamorgan sausage
Lorne sausage
Square sausage
Breakfast sausage
Italian sausage
Toulouse sausage
Saucisson
Boudin blanc
Boudin noir
Blood sausage
Morcilla
Longaniza
Linguica
Chourico
Sujuk
Loukaniko
Sheftalia
Cevapi
Kranjska klobasa
Debrecener
Csabai
Gyulai
Kabanos
Wiejska
Silesian sausage
Weisswurst
Nurnberger
Currywurst
Bockwurst
Knackwurst
Teewurst
Mettwurst
Leberwurst
Liverwurst
Braunschweiger
Thuringer
Landjager
Berner Wurstel
Kasekrainer
Vienna sausage
Wiener
Salsiccia
Nduja
Cotechino
Zampone
Mortadella
Soppressata
Finocchiona
Guanciale
Pancetta
Sobrasada
Butifarra
Fuet
Salchichon
Chistorra
Morcilla de Burgos
Longaniza de Aragon
Botifarra
Chouriço de sangue
Alheira
Farinheira
Paio
Salpicao
Boerewors
Droewors
Rookworst
Ossenworst
Boterhamworst
Metworst
Snorkers
Pigs in blankets
Banger
Newmarket sausage
Oxford sausage
Manchester sausage
Marylebone sausage
Cumberland ring
Pork and leek sausage
Pork and apple sausage
Tomato sausage
Venison sausage
Wild boar sausage
Duck sausage
Lamb sausage
Chicken sausage
Turkey sausage
Chorizo picante
Chorizo dulce
Chorizo riojano
Chorizo iberico
Sobrassada de Mallorca
Lap cheong
Chinese sausage
Sai ua
Naem
Isan sausage
Moo yor
Cha lua
Gio lua
Nem chua
Tung lamaow
Yor
Urutan
Babi guling sausage
Vigan longganisa
Lucban longganisa
Chorizo de Cebu
Skinless longganisa
Chorizo de Bilbao
Hungarian sausage
Polish sausage
Smoked sausage
Summer sausage
Kielbasa krakowska
Kielbasa wiejska
Kielbasa mysliwska
Kabanosy
Serdelki
Parowki
Sremska kobasica
Kulen
Cajna kobasica
Sujuk sausage
Pastirma
Makanek
Nakanek
Sai krok isan
Mum
Goan sausage
Chorizo de Goa
Bangers
Snags
Sausage roll filling
Pudding sausage
""", cuts=(25, 60, 120, 240, 360))

add_question("food-curry", "Name a curry dish", """
Chicken tikka masala
Korma
Vindaloo
Butter chicken
Jalfrezi
Rogan josh
Madras
Balti
Bhuna
Dopiaza
Tandoori
Biryani
Thai green curry
Thai red curry
Massaman curry
Katsu curry
Dhansak
Pasanda
Phall
Ceylon
Pathia
Saag
Saag aloo
Aloo gobi
Chana masala
Daal
Dal makhani
Dal tadka
Tikka masala
Chicken korma
Lamb rogan josh
Beef madras
Prawn bhuna
Chicken jalfrezi
Vegetable biryani
Lamb biryani
Chicken biryani
Pilau
Keema
Keema aloo
Palak paneer
Paneer tikka masala
Matar paneer
Malai kofta
Butter paneer
Paneer butter masala
Chicken dopiaza
Lamb dopiaza
Chicken pathia
Lamb dhansak
Chicken dhansak
King prawn vindaloo
Chicken vindaloo
Pork vindaloo
Goan fish curry
Fish curry
Prawn curry
Kerala fish curry
Sri Lankan curry
Japanese curry
Panang curry
Yellow curry
Jungle curry
Red duck curry
Green chicken curry
Beef rendang
Rendang
Laksa
Nasi goreng curry
Mee kari
Kari ayam
Gulai
Sayur lodeh
Soto ayam
Opor ayam
Khao soi
Gaeng keow wan
Gaeng phed
Gaeng panang
Gaeng massaman
Gaeng som
Gaeng daeng
Tom kha gai
Tom yum
Durban curry
Bunny chow curry
Cape Malay curry
Bobotie
Xacuti
Cafreal
Sorpotel
Feijoada
Moqueca
Colombo
Jamaican curry goat
Curry goat
Curry chicken
Trinidadian curry
Guyanese curry
Chicken chettinad
Chettinad curry
Hyderabadi biryani
Lucknowi biryani
Kolkata biryani
Malabar biryani
Sindhi biryani
Thalassery biryani
Ambur biryani
Dum biryani
Nihari
Haleem
Kadhi
Kadhi pakora
Rajma
Chole
Pindi chole
Amritsari chole
Sarson da saag
Baingan bharta
Bhindi masala
Mushroom masala
Egg curry
Anda curry
Kofta curry
Nargisi kofta
Laal maas
Handi
Karahi
Chicken karahi
Lamb karahi
Balti chicken
Balti lamb
Achari
Achari chicken
Dahi chicken
Methi chicken
Kolhapuri
Xacuti chicken
Phaal
Naga curry
Curry mee
Fish head curry
Devil curry
Ethiopian doro wat
Doro wat
Misir wat
Tibs
Japanese beef curry
Katsu kare
Kare raisu
""", cuts=(25, 60, 130, 250, 380))

add_question("food-noodle", "Name a type of noodle", """
Spaghetti
Penne
Fusilli
Linguine
Ramen
Udon
Rice noodles
Egg noodles
Lasagne sheets
Tagliatelle
Fettuccine
Macaroni
Rigatoni
Farfalle
Orzo
Vermicelli
Soba
Pho noodles
Glass noodles
Instant noodles
Super noodles
Pot noodle
Hokkien noodles
Chow mein noodles
Lo mein noodles
Pad Thai noodles
Rice vermicelli
Flat rice noodles
Ho fun
Wonton noodles
Dan dan noodles
Knife-cut noodles
Hand-pulled noodles
Somen
Shirataki
Cellophane noodles
Bean thread noodles
Sweet potato noodles
Japchae noodles
Kalguksu
Naengmyeon
Jajangmyeon
Ramyeon
Udon noodles
Yaki udon
Miso ramen
Tonkotsu ramen
Shoyu ramen
Shio ramen
Tsukemen
Bibim guksu
Kongguksu
Makguksu
Mee goreng noodles
Laksa noodles
Kway teow
Bee hoon
Mee hoon
Mee sua
Misua
Pancit canton
Pancit bihon
Sotanghon
Lomi
Mami noodles
Batchoy noodles
Banh pho
Bun noodles
Mi quang
Cao lau
Hu tieu
Banh canh
Mien
Spätzle
Egg spaetzle
Pappardelle
Bucatini
Paccheri
Ziti
Cavatappi
Gemelli
Rotini
Trofie
Orecchiette
Cavatelli
Strozzapreti
Casarecce
Mafaldine
Mafalda
Campanelle
Radiatori
Fregola
Couscous
Israeli couscous
Pearl couscous
Ptitim
Acini di pepe
Ditalini
Tubetti
Anellini
Stelline
Alfabeto
Pastina
Conchiglie
Conchiglioni
Lumache
Pipe rigate
Tortiglioni
Sedani
Elicoidali
Garganelli
Bigoli
Pici
Chitarra
Tonnarelli
Trenette
Bavette
Fideua noodles
Fideos
Sopa de fideo
Seviyan
Sheer khurma noodles
Idiyappam
Sevai
Hoppers noodles
Falooda sev
Khanom chin
Sen lek
Sen yai
Sen mee
Ba mee
Woon sen
Kanom jeen
Mung bean noodles
Dongfen
Fen si
Dangmyeon
Harusame
Malony
Kishimen
Himokawa udon
Inaniwa udon
Sanuki udon
Hoto
Champon noodles
Sara udon
Pasta alla chitarra
Pizzoccheri
Tajarin
Bigoi
Strangozzi
Umbricelli
Ciriole
Fileja
Busiate
Lorighittas
Malloreddus
Culurgiones pasta
Fusi istriani
""", cuts=(25, 60, 130, 260, 400))

add_question("food-mushroom", "Name a mushroom", """
Button mushroom
Chestnut mushroom
Portobello
Shiitake
Oyster mushroom
Porcini
Chanterelle
Truffle
Morel
Enoki
Shimeji
King oyster
Cremini
White mushroom
Field mushroom
Penny bun
Cep
Girolle
Black truffle
White truffle
Maitake
Hen of the woods
Lion's mane
Wood ear
Cloud ear
Straw mushroom
Beech mushroom
Brown beech mushroom
White beech mushroom
Pioppino
Nameko
Matsutake
Caesar's mushroom
Chaga
Reishi
Turkey tail
Cordyceps
Birch polypore
Chicken of the woods
Puffball
Giant puffball
Parasol mushroom
Shaggy ink cap
Horse mushroom
Blewit
Wood blewit
Field blewit
Saffron milk cap
Lactarius deliciosus
Hedgehog mushroom
Sweet tooth
Black trumpet
Horn of plenty
Yellow foot
Winter chanterelle
Bay bolete
Slippery jack
Birch bolete
Red-cracked bolete
Scarletina bolete
Oak bolete
Amethyst deceiver
Deceiver
Fairy ring mushroom
St George's mushroom
Waxcap
Parrot waxcap
Scarlet waxcap
Meadow waxcap
Snowy waxcap
Honey fungus
Velvet shank
Oysterling
Elm oyster
Branched oyster
Summer truffle
Burgundy truffle
Perigord truffle
Alba truffle
Bianchetto truffle
Oregon truffle
Desert truffle
Jelly ear
Witch's butter
Yellow brain
Cauliflower fungus
Coral fungus
Yellow stagshorn
Beefsteak fungus
Dryad's saddle
Hen of the woods
Sulphur tuft
Common ink cap
Magpie ink cap
Shaggy parasol
Liberty cap
Fly agaric
Death cap
Destroying angel
Panther cap
Funeral bell
Deadly webcap
Fool's webcap
Ivory funnel
Sulphur knight
Yellow stainer
Brown roll-rim
Devil's bolete
Satan's bolete
False chanterelle
Jack o'lantern
False morel
Livid pinkgill
Angel wing
Deadly dapperling
Magic mushroom
Psilocybe cubensis
Psilocybe semilanceata
Golden teacher
Blue meanie
Shaggy mane
Lobster mushroom
Matsutake mushroom
Lemon disco
Blue roundhead
Scarlet elf cup
Orange peel fungus
Common earthball
Pigskin poison puffball
Stinkhorn
Common stinkhorn
Dog stinkhorn
Collared earthstar
Barometer earthstar
Cedar apple rust
King trumpet
Buna shimeji
Bunapi shimeji
Hon shimeji
Pholiota nameko
Poplar mushroom
Velvet pioppini
Almond mushroom
Paddy straw mushroom
Snow fungus
Silver ear
Tremella
Monkey head mushroom
Comb tooth
Bearded tooth
Himematsutake
Agaricus blazei
Splitgill mushroom
Lentinula edodes
Pleurotus ostreatus
Pleurotus eryngii
Grifola frondosa
Hericium erinaceus
Flammulina velutipes
Hypsizygus tessellatus
Hypsizygus ulmarius
Agrocybe aegerita
Volvariella volvacea
Auricularia auricula-judae
Auricularia polytricha
Tremella fuciformis
Ganoderma lucidum
Trametes versicolor
Inonotus obliquus
Ophiocordyceps sinensis
Morchella esculenta
Morchella conica
Cantharellus cibarius
Cantharellus tubaeformis
Craterellus cornucopioides
Craterellus tubaeformis
Boletus edulis
Boletus badius
Boletus chrysenteron
Suillus luteus
Leccinum scabrum
Hydnum repandum
Lactarius sanguifluus
Russula virescens
Agaricus campestris
Agaricus arvensis
Agaricus bisporus
Agaricus augustus
Macrolepiota procera
Coprinus comatus
Calocybe gambosa
Clitocybe nuda
Lepista nuda
Armillaria mellea
Flammulina velutipes
Cyclocybe aegerita
Pholiota microspora
Marasmius oreades
Tuber melanosporum
Tuber magnatum
Tuber aestivum
Tuber borchii
""", cuts=(25, 60, 130, 260, 420))

add_question("ani-horse-breed", "Name a horse breed", """
Arabian
Thoroughbred
Clydesdale
Shire
Shetland Pony
Mustang
Appaloosa
Friesian
Andalusian
Lipizzaner
Quarter Horse
Paint Horse
Morgan
Tennessee Walking Horse
Akhal-Teke
Hanoverian
Percheron
Belgian Draft
Irish Draught
Connemara Pony
Highland Pony
Welsh Pony
Fell Pony
Dales Pony
Exmoor Pony
Dartmoor Pony
New Forest Pony
Hackney Horse
Hackney Pony
Cleveland Bay
Suffolk Punch
Cob
Gypsy Vanner
Icelandic Horse
Fjord Horse
Haflinger
Paso Fino
Peruvian Paso
Standardbred
Missouri Fox Trotter
Rocky Mountain Horse
American Saddlebred
Warmblood
Dutch Warmblood
Oldenburg
Holsteiner
Trakehner
Westphalian
Selle Francais
KWPN
Belgian Warmblood
Irish Sport Horse
Lipizzan
Lusitano
PRE
Pura Raza Espanola
Mangalarga Marchador
Marwari
Kathiawari
Akhal Teke
Budyonny
Don Horse
Orlov Trotter
Russian Trotter
Vladimir Heavy Draft
Camargue Horse
Brumby
Australian Stock Horse
Waler
Stock Horse
Polo Pony
Criollo
Maremmano
Salerno
Bardigiano
Haflinger
Knabstrupper
Frederiksborg
Jutland
Faroese Horse
Gotland Pony
North Swedish Horse
Finnhorse
Estonian Horse
Latvian Horse
Lithuanian Heavy Draught
Konik
Hucul
Bosnian Mountain Horse
Nonius
Furioso-North Star
Shagya Arabian
Wielkopolski
Malopolski
Tersk
Kabardin
Karabakh Horse
Karachai Horse
Tushin
Megrel
Lokai
Iomud
Yomud
Novokirghiz
Kyrgyz Horse
Mongolian Horse
Przewalski's Horse
Takhi
Tibetan Pony
Bhutia Horse
Spiti Horse
Manipuri Pony
Zaniskari
Chincoteague Pony
Banker Horse
Florida Cracker Horse
Carolina Marsh Tacky
Choctaw Horse
Colonial Spanish Horse
Kiger Mustang
Pryor Mountain Mustang
Nokota Horse
Canadian Horse
Sable Island Horse
Newfoundland Pony
American Cream Draft
American Belgian Draft
Spotted Saddle Horse
Racking Horse
Kentucky Mountain Saddle Horse
Mountain Pleasure Horse
National Show Horse
Morab
Quarab
Pintabian
Welara
Pony of the Americas
Galiceno
Colorado Ranger
Azteca
Spanish Mustang
Warlander
Barock Pinto
Friesian Sport Horse
Ariegeois
Auxois
Boulonnais
Breton
Comtois
Poitevin
Mulassier
Ardennais
Trait du Nord
""", cuts=(25, 60, 130, 260, 400))

add_question("ani-snake", "Name a type of snake", """
Cobra
Python
Rattlesnake
Anaconda
Boa constrictor
Viper
Black mamba
Corn snake
King cobra
Grass snake
Adder
Garter snake
Milk snake
Rat snake
King snake
Copperhead
Water moccasin
Cottonmouth
Sea snake
Taipan
Coral snake
Boomslang
Bush viper
Gaboon viper
Puff adder
Green mamba
Inland taipan
Eastern brown snake
Tiger snake
Death adder
Fer-de-lance
Sidewinder
Ball python
Burmese python
Reticulated python
Royal python
Green tree python
Carpet python
Blood python
Indian python
African rock python
Emerald tree boa
Rainbow boa
Rosy boa
Sand boa
Rubber boa
Hognose snake
Bull snake
Gopher snake
Pine snake
Indigo snake
Coachwhip
Whip snake
Brown tree snake
Mangrove snake
Vine snake
Parrot snake
Flying snake
Cat snake
Wolf snake
Kukri snake
Keelback
Water snake
Dice snake
Smooth snake
Aesculapian snake
Four-lined snake
Leopard snake
Montpellier snake
Horseshoe whip snake
Nose-horned viper
Asp viper
European adder
Horned viper
Saw-scaled viper
Russell's viper
Temple viper
Wagler's pit viper
Eyelash viper
Bushmaster
Lancehead
Jararaca
Terciopelo
Moccasin
Massasauga
Pygmy rattlesnake
Timber rattlesnake
Eastern diamondback rattlesnake
Western diamondback rattlesnake
Mojave rattlesnake
Prairie rattlesnake
Black-tailed rattlesnake
Speckled rattlesnake
Tiger rattlesnake
Horned rattlesnake
Banded sea krait
Yellow-lipped sea krait
Olive sea snake
Beaked sea snake
Banded water cobra
Ringed water cobra
Spitting cobra
Mozambique spitting cobra
Red spitting cobra
Black-necked spitting cobra
Forest cobra
Cape cobra
Egyptian cobra
Indian cobra
Monocled cobra
Chinese cobra
Philippine cobra
Samar cobra
Caspian cobra
Snouted cobra
Mole snake
House snake
Egg-eating snake
Boomslang
Twig snake
Green vine snake
Asian vine snake
Long-nosed vine snake
Dragon snake
Elephant trunk snake
File snake
Tentacled snake
Sunbeam snake
Pipe snake
Wart snake
Blind snake
Thread snake
Worm snake
Flowerpot snake
Brahminy blind snake
Texas blind snake
Western blind snake
Mud snake
Rainbow snake
Queen snake
Kirtland's snake
Swamp snake
Crayfish snake
Brown snake
Red-bellied snake
Ring-necked snake
Crowned snake
Earth snake
Worm-eating snake
Scarlet snake
Long-nosed snake
Patch-nosed snake
Glossy snake
Night snake
Lyre snake
Cat-eyed snake
Mussurana
False coral snake
Coral pipe snake
Bandy-bandy
Yellow-bellied sea snake
Stokes's sea snake
Turtle-headed sea snake
Spiny-headed seasnake
Dubois' sea snake
Shaw's sea snake
""", cuts=(25, 60, 130, 260, 400))

add_question("ani-spider", "Name a type of spider", """
Tarantula
Black widow
Wolf spider
Daddy longlegs
Huntsman spider
Jumping spider
Orb weaver
Garden spider
House spider
Funnel-web spider
Brazilian wandering spider
Brown recluse
Camel spider
Trapdoor spider
Goliath birdeater
Redback spider
Money spider
Crab spider
Cellar spider
Banana spider
Golden orb weaver
Zebra spider
Peacock spider
Raft spider
Water spider
Fishing spider
Nursery web spider
Lynx spider
Sac spider
Tube web spider
Lace web spider
Mesh web spider
Velvet spider
Crevice weaver
Woodlouse spider
Spitting spider
Ogre-faced spider
Bolas spider
Bird-dropping spider
Leaf-curling spider
St Andrew's cross spider
Wasp spider
Marbled orb weaver
Cross orb weaver
Four-spot orb weaver
Garden cross spider
European garden spider
Barn spider
Missing sector orb weaver
Long-jawed orb weaver
Cave spider
Meta menardi
Giant house spider
Cardinal spider
Tegenaria domestica
Hobo spider
Grass spider
Sydney funnel-web
Sydney funnel-web spider
Tree funnel-web spider
Mouse spider
Red-headed mouse spider
Atrax robustus
Hadronyche
Hexathelidae
Mexican redknee tarantula
Pinktoe tarantula
Chilean rose tarantula
Texas brown tarantula
Desert blonde tarantula
Cobalt blue tarantula
Greenbottle blue tarantula
King baboon tarantula
Ornamental baboon tarantula
Indian ornamental tarantula
Salmon pink birdeater
Brazilian black tarantula
Curly hair tarantula
Skeleton tarantula
Pumpkin patch tarantula
Antilles pinktoe tarantula
Martinique pinktoe
Purple tree tarantula
Socotra island blue baboon
Gooty sapphire tarantula
Poecilotheria
Avicularia
Brachypelma
Grammostola
Theraphosa
Aphonopelma
Pterinochilus
Harpactira
Ceratogyrus
Psalmopoeus
Caribena
Ybyrapora
Lasiodora
Tliltocatl
Phidippus audax
Bold jumping spider
Regal jumping spider
Phidippus regius
Maratus volans
Maratus speciosus
Marpissa muscosa
Salticus scenicus
Zebra jumping spider
Portia spider
Fringed jumping spider
Myrmarachne
Ant-mimicking spider
Synemosyna
Bagheera kiplingi
Habronattus
Thomisus
Flower crab spider
Misumena vatia
Goldenrod crab spider
Xysticus
Ground crab spider
Diaea
Selenops
Giant crab spider
Heteropoda venatoria
Brown huntsman
Green huntsman
Holconia
Delena
Badge huntsman
Social huntsman
Loxosceles reclusa
Loxosceles laeta
Chilean recluse
Mediterranean recluse
Violin spider
Sicarius
Six-eyed sand spider
Latrodectus mactans
Latrodectus hasselti
Latrodectus geometricus
Latrodectus hesperus
Northern black widow
Southern black widow
Western black widow
Brown widow
False widow
Steatoda nobilis
Steatoda grossa
Cupboard spider
Noble false widow
Rabbit hutch spider
Argiope aurantia
Argiope bruennichi
Argiope keyserlingi
Argiope lobata
Nephila clavipes
Nephila pilipes
Trichonephila clavata
Joro spider
Cyrtophora
Tent-web spider
Micrathena
Spiny orb weaver
Gasteracantha
Spiny-backed orb weaver
Arrowhead spider
Araneus diadematus
Araneus cavaticus
Cyclosa
Trashline orb weaver
Uloborus
Hackled orb weaver
Deinopis
Net-casting spider
Dolomedes
Six-spotted fishing spider
Dark fishing spider
Great raft spider
Pisaura mirabilis
""", cuts=(25, 60, 130, 260, 420))


add_question("ani-shark", "Name a type of shark", """
Great white shark
Hammerhead shark
Tiger shark
Whale shark
Bull shark
Megalodon
Basking shark
Nurse shark
Goblin shark
Mako shark
Blacktip reef shark
Lemon shark
Thresher shark
Blue shark
Greenland shark
Sand tiger shark
Grey reef shark
Zebra shark
Leopard shark
Wobbegong
Sawshark
Angel shark
Cookiecutter shark
Frilled shark
Megamouth shark
Bonnethead shark
Scalloped hammerhead
Great hammerhead
Smooth hammerhead
Shortfin mako
Longfin mako
Salmon shark
Porbeagle
Oceanic whitetip shark
Silky shark
Dusky shark
Galapagos shark
Caribbean reef shark
Blacktip shark
Spinner shark
Bronze whaler
Copper shark
Sandbar shark
Bignose shark
Night shark
Silvertip shark
Grey nurse shark
Ragged-tooth shark
Smalltooth sand tiger
Bigeye thresher
Pelagic thresher
Common thresher
Bluntnose sixgill shark
Bigeye sixgill shark
Sharpnose sevengill shark
Broadnose sevengill shark
Spiny dogfish
Portuguese dogfish
Gulper shark
Kitefin shark
Lanternshark
Velvet belly lanternshark
Ninja lanternshark
Green lanternshark
Sleeper shark
Pacific sleeper shark
Little sleeper shark
Pygmy shark
Dwarf lanternshark
Cookie-cutter shark
Crocodile shark
Goblin shark
Mitsukurina
Horn shark
Port Jackson shark
Crested bullhead shark
Zebra bullhead shark
Galapagos bullhead shark
Epaulette shark
Bamboo shark
Brownbanded bamboo shark
Whitespotted bamboo shark
Blind shark
Nurse shark
Tawny nurse shark
Short-tail nurse shark
Whale shark
Carpet shark
Tasselled wobbegong
Spotted wobbegong
Ornate wobbegong
Banded wobbegong
Japanese wobbegong
Cobbler wobbegong
Northern wobbegong
Swellshark
Chain catshark
Small-spotted catshark
Nursehound
Pajama shark
Coral catshark
Leopard catshark
Pyjama shark
Swell shark
Draughtsboard shark
Australian swellshark
Balloon shark
Red-spotted catshark
White saddled catshark
Blackmouth catshark
Atlantic ghost catshark
Mouse catshark
Ghost catshark
Filetail catshark
New Zealand catshark
African sawtail catshark
Salamander shark
Frilled shark
Southern African frilled shark
Sharpnose sevengill
Broadnose sevengill
Tope shark
School shark
Soupfin shark
Houndshark
Starry smooth-hound
Common smooth-hound
Gummy shark
Tope
""", cuts=(25, 55, 100, 180, 280))

add_question("ani-whale", "Name a type of whale or dolphin", """
Blue whale
Killer whale
Dolphin
Humpback whale
Sperm whale
Orca
Bottlenose dolphin
Beluga whale
Narwhal
Minke whale
Grey whale
Fin whale
Sei whale
Right whale
Bowhead whale
Pilot whale
Harbour porpoise
Common dolphin
Spinner dolphin
Amazon river dolphin
Irrawaddy dolphin
Risso's dolphin
False killer whale
Pygmy sperm whale
Dwarf sperm whale
Beaked whale
Cuvier's beaked whale
Sowerby's beaked whale
Baird's beaked whale
Narwhal whale
North Atlantic right whale
North Pacific right whale
Southern right whale
Pygmy right whale
Bryde's whale
Omura's whale
Eden's whale
Humpback dolphin
Indo-Pacific humpback dolphin
Atlantic humpback dolphin
Australian humpback dolphin
Commerson's dolphin
Chilean dolphin
Heaviside's dolphin
Hector's dolphin
Maui dolphin
Pantropical spotted dolphin
Atlantic spotted dolphin
Striped dolphin
Clymene dolphin
Short-beaked common dolphin
Long-beaked common dolphin
Fraser's dolphin
Dusky dolphin
Hourglass dolphin
Peale's dolphin
Pacific white-sided dolphin
Atlantic white-sided dolphin
White-beaked dolphin
Rough-toothed dolphin
Melon-headed whale
Pygmy killer whale
Short-finned pilot whale
Long-finned pilot whale
Baiji
Yangtze river dolphin
South Asian river dolphin
Ganges river dolphin
Indus river dolphin
Tucuxi
Araguaian river dolphin
Bolivian river dolphin
La Plata dolphin
Franciscana
Dall's porpoise
Vaquita
Burmeister's porpoise
Spectacled porpoise
Finless porpoise
Yangtze finless porpoise
Narrow-ridged finless porpoise
Indo-Pacific finless porpoise
Harbor porpoise
""", cuts=(20, 45, 80, 130, 180))

add_question("ani-monkey", "Name a type of monkey or ape", """
Chimpanzee
Gorilla
Orangutan
Baboon
Lemur
Gibbon
Macaque
Capuchin
Mandrill
Bonobo
Howler monkey
Spider monkey
Squirrel monkey
Marmoset
Tamarin
Proboscis monkey
Langur
Colobus monkey
Vervet monkey
Rhesus macaque
Snow monkey
Golden lion tamarin
Tarsier
Loris
Aye-aye
Silverback gorilla
Mountain gorilla
Western lowland gorilla
Eastern lowland gorilla
Bornean orangutan
Sumatran orangutan
Tapanuli orangutan
Siamang
Lar gibbon
Hoolock gibbon
White-handed gibbon
Pileated gibbon
Müller's gibbon
Black crested gibbon
Nomascus
Gelada
Hamadryas baboon
Olive baboon
Yellow baboon
Chacma baboon
Guinea baboon
Drill
Mandrillus
Japanese macaque
Barbary macaque
Lion-tailed macaque
Pig-tailed macaque
Crab-eating macaque
Long-tailed macaque
Stump-tailed macaque
Bonnet macaque
Assamese macaque
Tibetan macaque
Formosan rock macaque
Celebes crested macaque
Black macaque
Toque macaque
Grey langur
Hanuman langur
Black-and-white colobus
Red colobus
Proboscis monkey
Snub-nosed monkey
Golden snub-nosed monkey
Douc langur
Red-shanked douc
Patas monkey
Green monkey
Blue monkey
Diana monkey
Mona monkey
De Brazza's monkey
Sykes' monkey
Talapoin
Allen's swamp monkey
Woolly monkey
Saki monkey
Uakari
Bald uakari
Titi monkey
Night monkey
Owl monkey
Emperor tamarin
Cotton-top tamarin
Pygmy marmoset
Common marmoset
Goeldi's marmoset
Silvery marmoset
White-faced capuchin
Tufted capuchin
Brown capuchin
Black-capped capuchin
Slow loris
Slender loris
Potto
Bushbaby
Galago
Ring-tailed lemur
Mouse lemur
Indri
Sifaka
Ruffed lemur
Aye aye
Sportive lemur
Fork-marked lemur
Woolly lemur
Pygmy slow loris
Bengal slow loris
Philippine tarsier
Spectral tarsier
Horsfield's tarsier
""", cuts=(25, 55, 100, 170, 250))

add_question("ani-parrot", "Name a type of parrot", """
African grey
Macaw
Budgie
Cockatoo
Parakeet
Lovebird
Cockatiel
Amazon parrot
Eclectus
Conure
Ring-necked parakeet
Scarlet macaw
Blue-and-gold macaw
Hyacinth macaw
Kakapo
Kea
Lorikeet
Quaker parrot
Monk parakeet
Senegal parrot
Caique
Pionus
Rosella
Budgerigar
Green-cheeked conure
Sun conure
Jenday conure
Nanday conure
Patagonian conure
Crimson rosella
Eastern rosella
Rainbow lorikeet
Lories and lorikeets
Palm cockatoo
Sulphur-crested cockatoo
Galah
Cockatiel
Major Mitchell's cockatoo
Umbrella cockatoo
Moluccan cockatoo
Goffin's cockatoo
Bare-eyed cockatoo
Black cockatoo
Red-tailed black cockatoo
Yellow-tailed black cockatoo
Carnaby's black cockatoo
Gang-gang cockatoo
Yellow-naped amazon
Blue-fronted amazon
Orange-winged amazon
Double yellow-headed amazon
Green-winged macaw
Military macaw
Severe macaw
Hahn's macaw
Illiger's macaw
Spix's macaw
Lear's macaw
Red-fronted macaw
Blue-throated macaw
Red-shouldered macaw
Great green macaw
Scarlet macaw
Hyacinthine macaw
Meyer's parrot
Red-bellied parrot
Cape parrot
Jardine's parrot
Ruppell's parrot
Brown-headed parrot
Alexandrine parakeet
Indian ringneck
Plum-headed parakeet
Derbyan parakeet
Moustached parakeet
Blossom-headed parakeet
Slaty-headed parakeet
Malabar parakeet
Rose-ringed parakeet
Red-rumped parrot
Turquoise parrot
Elegant parrot
Rock parrot
Swift parrot
Night parrot
Ground parrot
Bourke's parrot
Princess parrot
Superb parrot
Regent parrot
Australian king parrot
Red-winged parrot
Mulga parrot
Hooded parrot
Golden-shouldered parrot
Paradise parrot
Port Lincoln parrot
Twenty-eight parrot
Yellow-collared lovebird
Fischer's lovebird
Peach-faced lovebird
Masked lovebird
Black-cheeked lovebird
Nyasa lovebird
Red-headed lovebird
Grey-headed lovebird
Black-winged lovebird
Black-collared lovebird
Lilian's lovebird
Vasa parrot
Eclectus parrot
Red-sided eclectus
Great-billed parrot
Blue-naped parrot
Blue-backed parrot
Yellow-crowned parrot
Red-lored amazon
White-fronted amazon
Lilac-crowned amazon
Red-crowned amazon
Hispaniolan amazon
Cuban amazon
Puerto Rican amazon
St Lucia amazon
St Vincent amazon
Imperial amazon
""", cuts=(20, 50, 100, 170, 250))

add_question("ani-bear", "Name a type of bear", """
Grizzly bear
Polar bear
Panda
Brown bear
Black bear
Koala
Teddy bear
Sun bear
Sloth bear
Spectacled bear
Andean bear
Kodiak bear
American black bear
Asiatic black bear
Moon bear
Giant panda
Red panda
Kodiak brown bear
Kamchatka brown bear
Syrian brown bear
Eurasian brown bear
Himalayan brown bear
Atlas bear
California grizzly bear
Mexican grizzly bear
Ussuri brown bear
Marsican brown bear
Cantabrian brown bear
Gobi bear
Tibetan blue bear
Formosan black bear
Sri Lankan sloth bear
Indian sloth bear
Malayan sun bear
Bornean sun bear
Kermode bear
Spirit bear
Glacier bear
Cinnamon bear
Louisiana black bear
Florida black bear
Newfoundland black bear
Queen Charlotte black bear
Olympic black bear
Pizzly bear
Grolar bear
ABC Islands bear
Alaskan brown bear
Peninsular grizzly
Panda bear
Qinling panda
Sichuan panda
Cave bear
Short-faced bear
Arctodus
Tremarctos
Ice bear
Water bear
""", cuts=(10, 20, 35, 55, 75))

add_question("ani-duck", "Name a type of duck", """
Mallard
Donald Duck
Daffy Duck
Rubber duck
Muscovy duck
Pekin duck
Wood duck
Mandarin duck
Eider
Teal
Wigeon
Pochard
Tufted duck
Shoveler
Pintail
Shelduck
Goosander
Merganser
Goldeneye
Scaup
Gadwall
Garganey
Canvasback
Redhead
Ring-necked duck
Ruddy duck
Bufflehead
Long-tailed duck
Harlequin duck
Common eider
King eider
Spectacled eider
Steller's eider
Smew
Hooded merganser
Red-breasted merganser
Common merganser
Muscovy
American black duck
Mottled duck
Pacific black duck
Indian spot-billed duck
Eastern spot-billed duck
Yellow-billed duck
Laysan duck
Hawaiian duck
Mariana mallard
Philippine duck
Meller's duck
African black duck
Fulvous whistling duck
White-faced whistling duck
Black-bellied whistling duck
Spotted whistling duck
Plumed whistling duck
Wandering whistling duck
Lesser whistling duck
White-backed duck
Pink-eared duck
Freckled duck
Musk duck
Blue duck
Torrent duck
Steamer duck
Flying steamer duck
Magellanic steamer duck
Falkland steamer duck
White-headed steamer duck
Comb duck
Knob-billed duck
Hartlaub's duck
Muscovy duck
Wood duck
Mandarin duck
Australian wood duck
Maned duck
Ringed teal
Cotton pygmy goose
African pygmy goose
Green pygmy goose
Brazilian teal
Baikal teal
Eurasian teal
Green-winged teal
Blue-winged teal
Cinnamon teal
Red shoveler
Cape shoveler
Australasian shoveler
Northern shoveler
Marbled teal
Pink-headed duck
Red-crested pochard
Rosy-billed pochard
Southern pochard
Common pochard
Ferruginous duck
Madagascar pochard
Baer's pochard
Hardhead
New Zealand scaup
Greater scaup
Lesser scaup
""", cuts=(20, 45, 90, 160, 240))

add_question("ani-crab", "Name a type of crab or lobster", """
Lobster
Hermit crab
King crab
Blue crab
Fiddler crab
Spider crab
Dungeness crab
Snow crab
Brown crab
Edible crab
Coconut crab
Ghost crab
Red king crab
Stone crab
Horseshoe crab
Mud crab
Velvet crab
Shore crab
Yeti crab
Pea crab
Boxer crab
Pom-pom crab
Decorator crab
Arrow crab
Porcelain crab
Emerald crab
Mithrax crab
Sally Lightfoot crab
Japanese spider crab
European spider crab
Masked crab
Swimming crab
Soft-shell crab
Flower crab
Red rock crab
Jonah crab
Cancer crab
Peekytoe crab
Langoustine
Dublin Bay prawn
Norway lobster
Scampi
Spiny lobster
Rock lobster
Slipper lobster
Squat lobster
American lobster
European lobster
Maine lobster
Canadian lobster
Caribbean spiny lobster
California spiny lobster
Australian rock lobster
Southern rock lobster
Ornate rock lobster
Painted rock lobster
Moreton Bay bug
Balmain bug
Reef lobster
Blue crayfish
Signal crayfish
Red swamp crayfish
White-clawed crayfish
Yabby
Marron
Redclaw
Crawfish
Crawdad
Mudbug
Tasmanian giant crab
Giant crab
Snow crab
Opilio crab
Tanner crab
Bairdi crab
Queen crab
Horsehair crab
Chinese mitten crab
Shanghai hairy crab
Mangrove crab
Mud crab
Scylla serrata
Blue swimmer crab
Callinectes sapidus
Chesapeake blue crab
Florida stone crab
Jonah crab
Rock crab
Red crab
Christmas Island red crab
Robber crab
Terrestrial hermit crab
Caribbean hermit crab
Ecuadorian hermit crab
Strawberry hermit crab
Halloween hermit crab
""", cuts=(20, 45, 90, 160, 240))


add_question("ani-frog", "Name a type of frog or toad", """
Frog
Toad
Bullfrog
Poison dart frog
Tree frog
Common frog
Common toad
Cane toad
American bullfrog
Fire-bellied toad
Horned frog
Pac-Man frog
Glass frog
Red-eyed tree frog
Poison arrow frog
Strawberry poison dart frog
Blue poison dart frog
Golden poison frog
Tomato frog
African clawed frog
Surinam toad
Natterjack toad
Midwife toad
Spadefoot toad
European green toad
American toad
Fowler's toad
Woodhouse's toad
Western toad
Giant toad
Marine toad
Colorado River toad
Sonoran Desert toad
Psychoactive toad
Green tree frog
White's tree frog
Dumpy tree frog
Australian green tree frog
Gray tree frog
Spring peeper
Chorus frog
Cricket frog
Leopard frog
Pickerel frog
Wood frog
Mink frog
Green frog
Goliath frog
Pixie frog
African bullfrog
Budgett's frog
Argentine horned frog
Cranwell's horned frog
Amazon milk frog
Mission golden-eyed tree frog
Waxy monkey tree frog
Tiger-legged monkey frog
Borneo eared frog
Hairy frog
Wolverine frog
Vietnamese mossy frog
Purple frog
Indian purple frog
Turtle frog
Gastric-brooding frog
Darwin's frog
Mantella
Golden mantella
Green mantella
Painted mantella
Harlequin frog
Panamanian golden frog
Kihansi spray toad
Mountain yellow-legged frog
Sierra Nevada yellow-legged frog
Foothill yellow-legged frog
Oregon spotted frog
Columbia spotted frog
Northern leopard frog
Southern leopard frog
Plains leopard frog
Rio Grande leopard frog
Gopher frog
Crawfish frog
Dusky gopher frog
Pickerel frog
Moor frog
Agile frog
Pool frog
Edible frog
Marsh frog
Iberian water frog
Italian edible frog
Graf's hybrid frog
Perez's frog
Mediterranean tree frog
European tree frog
Japanese tree frog
Cuban tree frog
Squirrel tree frog
Pine woods tree frog
Barking tree frog
Cope's gray tree frog
Pacific tree frog
Northern Pacific tree frog
California tree frog
Canyon tree frog
Mountain tree frog
Baja California tree frog
""", cuts=(20, 45, 90, 150, 220))

add_question("ani-bee-ant", "Name a type of ant, bee, or wasp", """
Honey bee
Bumblebee
Wasp
Ant
Hornet
Fire ant
Carpenter ant
Army ant
Bullet ant
Leafcutter ant
Queen bee
Yellowjacket
Paper wasp
Mud dauber
Tarantula hawk
Cicada killer
Carpenter bee
Mason bee
Mining bee
Sweat bee
Cuckoo bee
Stingless bee
Killer bee
Africanised honey bee
European honey bee
Italian honey bee
Buff-tailed bumblebee
White-tailed bumblebee
Garden bumblebee
Red-tailed bumblebee
Tree bumblebee
Common carder bee
Early bumblebee
Heath bumblebee
Great yellow bumblebee
Shrill carder bee
Wool carder bee
Leafcutter bee
Blue orchard mason bee
Red mason bee
Tawny mining bee
Ashy mining bee
Plasterer bee
Colletes
Yellow-faced bee
Hylaeus
Honeybee
Dwarf honey bee
Giant honey bee
Asian honey bee
European hornet
Asian giant hornet
Asian hornet
Bald-faced hornet
Median wasp
German wasp
Common wasp
Red wasp
Executioner wasp
Potter wasp
Spider wasp
Velvet ant
Cow killer
Cuckoo wasp
Jewel wasp
Ichneumon wasp
Braconid wasp
Chalcid wasp
Gall wasp
Fig wasp
Wood wasp
Horntail
Sawfly
Black garden ant
Red ant
Wood ant
Yellow meadow ant
Pharaoh ant
Argentine ant
Odorous house ant
Pavement ant
Thief ant
Harvester ant
Weaver ant
Green ant
Bull ant
Jack jumper ant
Driver ant
Safari ant
Trap-jaw ant
Bullet ant
Turtle ant
Honeypot ant
Acrobat ant
Big-headed ant
Crazy ant
Raspberry crazy ant
Electric ant
Little fire ant
Red imported fire ant
Southern fire ant
Black imported fire ant
""", cuts=(20, 45, 90, 160, 240))

add_question("ani-breed-dog", "Name a dog name", """
Bella
Max
Luna
Charlie
Lucy
Cooper
Daisy
Milo
Bailey
Sadie
Rocky
Buddy
Molly
Bear
Lola
Duke
Zoe
Tucker
Jack
Stella
Toby
Lily
Bentley
Penny
Leo
Coco
Winston
Ruby
Ollie
Rosie
Zeus
Loki
Murphy
Maggie
Finn
Willow
Jax
Piper
Gus
Nala
Louie
Scout
Harley
Roxy
Archie
Millie
Dexter
Kona
Beau
Honey
Diesel
Poppy
Bruno
Ellie
Apollo
Frankie
Shadow
Chloe
Rex
Blue
Ace
Moose
Otis
Pepper
Maverick
Tank
Hank
Thor
Kobe
Simba
Bruno
Teddy
Riley
Louie
Marley
Jake
Buster
Lucky
Oscar
Sam
Murphy
Copper
Oakley
Bandit
Baxter
Gizmo
Boomer
Hunter
Gunther
Mocha
Ziggy
Samson
Bruce
Romeo
Prince
King
Ranger
Cash
Chief
Benny
Oreo
Peanut
Nacho
Waffles
Biscuit
Pickles
Nugget
Beans
Mochi
Chai
Maple
Olive
Ginger
Pepper
Cinnamon
Cookie
Brownie
Peaches
Pumpkin
Cleo
Sasha
Princess
Lady
Missy
Dixie
Belle
Gracie
Abby
Minnie
Sophie
Zoey
Phoebe
Hazel
Ivy
Nova
Freya
Athena
Leia
Raven
Storm
Sky
Aurora
Aspen
Juno
Violet
Pearl
Mabel
Winnie
Bonnie
Birdie
Hattie
Olive
Pippa
Maisie
Tilly
Lottie
Nellie
Dolly
Betty
Edie
Effie
Marnie
Mabel
Penny
Luna
Freddie
Alfie
Teddy
Reggie
Barney
Baxter
Oscar
Archie
Hugo
Monty
Rufus
Arlo
Jasper
Felix
Ernie
Stanley
Percy
Ralph
Louie
Herbie
Sidney
Chester
Frank
Albert
Arthur
George
Harry
Henry
Jack
Noah
Theo
Tommy
Billy
Bobby
Sammy
Teddy
Toby
Wally
Wilbur
Winston
Woody
Ziggy
Bandit
Bear
Beau
Benji
Benny
Blue
Bo
Bodhi
Brady
Brody
Brutus
Bubba
Buck
Buddy
Buster
Cash
Champ
Chance
Charlie
Chase
Chico
Cody
Colt
Cooper
Copper
Diesel
Duke
Elvis
Finn
Foster
Frankie
Gunner
Hank
Harley
Hudson
Hugo
Hunter
Jace
Jackson
Jasper
Koda
Kona
Levi
Mac
Mack
Major
Marley
Maverick
Maximus
Milo
Moose
Murphy
Nash
Oakley
Odin
Oliver
Ollie
Otis
Ozzie
Porter
Ranger
Remy
Rex
Rocco
Rocket
Roscoe
Rudy
Rusty
Ryder
Samson
Scooter
Shadow
Simba
Spike
Tank
Thor
Titan
Tucker
Tyson
Watson
Yogi
Zeus
""", cuts=(50, 120, 240, 420, 600))

add_question("ani-cat-name", "Name a cat name", """
Luna
Milo
Oliver
Leo
Loki
Bella
Charlie
Willow
Lucy
Simba
Nala
Max
Lily
Kitty
Cleo
Oreo
Shadow
Salem
Chloe
Sophie
Jasper
Tiger
Smokey
Mochi
Binx
Pumpkin
Felix
Ginger
Misty
Ollie
Coco
Tigger
Pepper
Mittens
Boots
Whiskers
Patches
Socks
Fluffy
Snowball
Midnight
Storm
Ash
Onyx
Sooty
Smudge
Misty
Pebbles
Marble
Dusty
Sunny
Goldie
Amber
Honey
Butterscotch
Caramel
Toffee
Mocha
Espresso
Latte
Chai
Cookie
Biscuit
Muffin
Cupcake
Brownie
Nacho
Taco
Bean
Peanut
Nugget
Pickles
Olive
Peaches
Mango
Apple
Blueberry
Pumpkin
Pepper
Cinnamon
Nutmeg
Sage
Basil
Gizmo
Yoda
Dobby
Frodo
Gollum
Stitch
Simba
Nala
Mufasa
Scar
Garfield
Tom
Sylvester
Figaro
Bagheera
Toulouse
Marie
Berlioz
Duchess
Aristocats
Lucifer
Azrael
Crookshanks
Mrs Norris
Puss
Toothless
Meowth
Hello Kitty
Salem
Binx
Thackery
Church
Jonesy
Goose
Captain Marvel
Goose Cat
Bob
Street Cat Bob
Grumpy Cat
Lil Bub
Maru
Nyan Cat
Keyboard Cat
Pusheen
Garfield Cat
Luna Lovegood Cat
Minerva
McGonagall
Professor McGonagall
Chairman Meow
Catniss
Paw McCartney
Meowly Cyrus
Catrick Swayze
Purrlock Holmes
Jennifurr
Fuzz Lightyear
Leonardo DiCatrio
David Meowie
Anderson Pooper
Cat Damon
Oprah Whisker
Cindy Clawford
Whisker Spears
Katy Purry
Puma Thurman
Genghis Cat
Kitty Purry
Paw Revere
Neil Pawstrong
Buzz Aldrin
Catalie Portman
Meow Zedong
Fidel Catstro
Che Guevara
Julius Cheeser
Abraham Lincol
Margaret Scratcher
Cleocatra
Pawdry Hepburn
Marilyn Meowroe
""", cuts=(40, 90, 180, 320, 480))


add_question("food-cereal", "Name a breakfast cereal", """
Corn Flakes
Weetabix
Cheerios
Rice Krispies
Coco Pops
Frosties
Crunchy Nut Corn Flakes
Shreddies
Special K
Granola
Muesli
Porridge
Ready Brek
Froot Loops
Lucky Charms
Cinnamon Toast Crunch
Frosted Mini-Wheats
Honey Nut Cheerios
Raisin Bran
Bran Flakes
All-Bran
Grape-Nuts
Cap'n Crunch
Golden Grahams
Cocoa Puffs
Trix
Reese's Puffs
Cookie Crisp
Count Chocula
Honey Smacks
Apple Jacks
Wheaties
Life Cereal
Kix
Chex
Rice Chex
Corn Chex
Wheat Chex
Honey Nut Chex
Cinnamon Chex
Chocolate Chex
Krave
Nesquik Cereal
Chocapic
Curiously Cinnamon
Crunchy Nut Clusters
Alpen
Jordans Country Crisp
Dorset Cereals
Surreal Cereal
Magic Spoon
Milo Cereal
Sultana Bran
Just Right
Sustain
Nutri-Grain
Coco Pops Crunchers
Coco Rocks
Honey Cheerios
Multigrain Cheerios
Cheerios Oat Crunch
Blueberry Cheerios
Chocolate Cheerios
Frosted Cheerios
Fruity Cheerios
Mini Wheats
Shredded Wheat
Bite Size Shredded Wheat
Shreddies Coco
Shreddies Frosted
Frosted Flakes
Frosties Chocolate
Sugar Puffs
Honey Monster Puffs
Rice Krispies Multigrain Shapes
Ricicles
Start
Country Store
Clusters
Oatibix
Oatibix Flakes
Weetos
Pops
Smacks
Lion Cereal
Nesquik Duo
Cini Minis
Fitness
Chocopic
Golden Nuggets
Sugar Stars
Cookie Crisp
Boo Berry
Franken Berry
Fruity Pebbles
Cocoa Pebbles
Honey Bunches of Oats
Great Grains
Raisin Nut Bran
Basic 4
Oatmeal Crisp
Total
Fiber One
Cracklin' Oat Bran
Quaker Oatmeal Squares
Quaker Granola
Quaker Life
Barbara's Puffins
Cascadian Farm
Nature's Path
Kashi Go
Kashi Heart to Heart
Erewhon
Three Wishes
Catalina Crunch
Premier Protein Cereal
Mueslix
Fruit 'n Fibre
Harvest Crunch
Vector
Mini-Wheats
Mighty Muesli
Bircher Muesli
Overnight Oats
Puffed Wheat
Puffed Rice
Corn Pops
Alpha-Bits
Honeycomb
French Toast Crunch
Waffle Crisp
Oreo O's
Marshmallow Mateys
Tootie Fruities
Crispy Rice
Berry Colossal Crunch
Dinosaurs
Cocoa Dyno-Bites
Frosted Flakes
""", cuts=(25, 60, 110, 180, 260))

add_question("food-cake", "Name a type of cake", """
Chocolate cake
Victoria sponge
Cheesecake
Carrot cake
Red velvet
Lemon drizzle
Black Forest gateau
Coffee cake
Fruit cake
Birthday cake
Cupcake
Brownie
Battemberg
Madeira cake
Swiss roll
Yule log
Pound cake
Sponge cake
Angel food cake
Devil's food cake
Tiramisu
Opera cake
Sachertorte
Black forest cake
Carrot cake
Banana bread
Banana cake
Hummingbird cake
Coconut cake
Pineapple upside-down cake
Bundt cake
Marble cake
Ice cream cake
Funfetti cake
Confetti cake
Rainbow cake
Layer cake
Sheet cake
Traybake
Fairy cake
Muffin
Eccles cake
Jaffa cake
Bakewell tart
Parkin
Gingerbread
Sticky toffee pudding cake
Christmas cake
Simnel cake
Dundee cake
Genoa cake
Bara brith
Welsh cake
Scone
Rock cake
Seed cake
Drizzle cake
Loaf cake
Tea loaf
Malt loaf
Rum baba
Baba au rhum
Panettone
Pandoro
Stollen
King cake
Galette des rois
Tres leches cake
Chiffon cake
Gooey butter cake
Boston cream pie
Whoopie pie
Mooncake
Castella
Pandan cake
Lamington
Pavlova
Dacquoise
Mille-feuille
Napoleon
Dobos torte
Esterhazy torte
Linzer torte
Prinzregententorte
Baumkuchen
Bienenstich
Bee sting cake
Kouign-amann
Far Breton
Canelé
Financier
Madeleine
Frangipane tart
Paris-Brest
Mille crepe cake
Crepe cake
Strawberry shortcake
Shortcake
Upside-down cake
Coffee and walnut cake
Walnut cake
Lemon cake
Orange cake
Lime cake
Drizzle cake
Polenta cake
Olive oil cake
Ricotta cake
Yogurt cake
Sour cream cake
Butter cake
Chiffon sponge
Genoise
Joconde
Pain d'épices
Spice cake
Apple cake
Pear cake
Plum cake
Cherry cake
Blueberry cake
Raspberry cake
Strawberry cake
Peach cake
Mango cake
Passionfruit cake
Chocolate fudge cake
Flourless chocolate cake
Molten lava cake
Mud cake
Mississippi mud cake
German chocolate cake
Texas sheet cake
Tunnel of fudge cake
Hummingbird cake
Lady Baltimore cake
Lane cake
Smith Island cake
Stack cake
Tipsy cake
Wacky cake
War cake
Tomato soup cake
Mayonnaise cake
Icebox cake
Jelly roll
Roulade
Swiss roll cake
Yodel
Ho Hos
Twinkie cake
Zebra cake
Tiger cake
Checkerboard cake
""", cuts=(25, 60, 130, 260, 400))

add_question("food-biscuit", "Name a type of biscuit or cookie", """
Chocolate chip cookie
Digestive
Oreo
Rich Tea
Custard cream
Bourbon
Hobnob
Shortbread
Ginger nut
Jammie Dodger
Fig roll
Jaffa Cake
Garibaldi
Malted Milk
Nice biscuit
Party Ring
Pink wafer
Wagon Wheel
Maryland cookie
Viennese whirl
Gingerbread man
Snickerdoodle
Oatmeal raisin cookie
Peanut butter cookie
Macaron
Macaroon
Biscotti
Fortune cookie
Anzac biscuit
Speculoos
Biscoff
Amaretti
Stroopwafel
Pizzelle
Linzer cookie
Lebkuchen
Springerle
Pfeffernusse
Russian tea cake
Mexican wedding cookie
Snowball cookie
Thumbprint cookie
Sugar cookie
Butter cookie
Empire biscuit
Tunnock's teacake
Tunnock's caramel wafer
Abernethy biscuit
Border biscuit
Penguin biscuit
Club biscuit
Fox's cream
Choco Leibniz
Leibniz biscuit
Bahlsen
Lotus Biscoff
Nutter Butter
Nilla Wafer
Chips Ahoy
Fig Newton
Graham cracker
Animal cracker
Teddy Grahams
Gingersnap
Brandy snap
Florentine
Tuiles
Langue de chat
Sable
Palmier
Milano
Pirouette
Wafer
Neapolitan wafer
Kit Kat biscuit
Twix biscuit
Chocolate digestive
Dark chocolate digestive
Chocolate hobnob
Hobnob cream
Chocolate fingers
Cadbury Fingers
Mikado
Pocky
Tim Tam
Iced Vovo
Kingston
Monte Carlo
Mint Slice
Tiny Teddy
Scotch finger
Shortcake biscuit
Morning Coffee
Marie biscuit
Rich Tea finger
Lincoln biscuit
Osborne biscuit
Arrowroot biscuit
Nice
Crawford's
McVitie's
Jacob's
Carr's
Belvita
Breakfast biscuit
Go Ahead
Nature Valley
Granola bar
Oat bar
Flapjack
Millionaire's shortbread
Caramel shortbread
Rocky road
Tiffin
Fifteen
Caramel wafer
Wafer bar
Blue Riband
Breakaway
Toffee Crisp
Gold bar
Drifter
Viscount
Trio
United
Taxi
Club Milk
Kimberley
Mikado biscuit
Coconut ring
Jam ring
Lemon puff
Jammy dodger
Dodger
Happy Face
BN biscuit
Mini BN
Trio biscuit
Disco biscuit
Iced gem
Iced ring
Party ring
Garibaldi biscuit
Squashed fly biscuit
Fly cemetery
Fruit shortcake
Shortcake
Custard cream
Bourbon cream
Nice cream
Jam cream
Oreo thin
Oreo double stuf
Golden Oreo
Oreo mega stuf
""", cuts=(30, 70, 140, 260, 400))

add_question("food-cheese-world", "Name a cheese from around the world", """
Cheddar
Brie
Camembert
Mozzarella
Parmesan
Feta
Stilton
Gouda
Halloumi
Gorgonzola
Roquefort
Edam
Emmental
Gruyere
Manchego
Wensleydale
Red Leicester
Blue cheese
Cream cheese
Cottage cheese
Ricotta
Mascarpone
Burrata
Pecorino
Provolone
Monterey Jack
Colby
Swiss cheese
Jarlsberg
Havarti
Comte
Reblochon
Taleggio
Fontina
Asiago
Paneer
Queso fresco
Oaxaca
Cotija
American cheese
Goat cheese
Chevre
Boursin
Babybel
Laughing Cow
Dairylea
Philadelphia
Lancashire
Cheshire
Double Gloucester
Caerphilly
Derby
Sage Derby
Shropshire Blue
Dorset Blue Vinny
Cornish Yarg
Stinking Bishop
Epoisses
Munster
Livarot
Pont-l'Eveque
Vacherin
Raclette
Tete de Moine
Appenzeller
Beaufort
Tomme de Savoie
Morbier
Cantal
Saint-Nectaire
Bleu d'Auvergne
Fourme d'Ambert
Crottin de Chavignol
Valencay
Selles-sur-Cher
Pouligny-Saint-Pierre
Picodon
Banon
Ossau-Iraty
Mimolette
Langres
Maroilles
Port Salut
Neufchatel
Brillat-Savarin
Fromage blanc
Petits-suisses
Bocconcini
Stracciatella
Scamorza
Caciocavallo
Burrino
Canestrato
Castelmagno
Grana Padano
Montasio
Piave
Ragusano
Robiola
Toma
Ubriaco
Pecorino Romano
Pecorino Sardo
Pecorino Toscano
Fiore Sardo
Bra
Bitto
Quartirolo Lombardo
Crescenza
Squacquerone
Taleggio DOP
Bel Paese
Gorgonzola Dolce
Gorgonzola Piccante
Dolcelatte
Cabrales
Mahon
Idiazabal
Tetilla
Zamorano
Roncal
Afuega'l Pitu
Garrotxa
Picos de Europa
Limburger
Tilsit
Bergkase
Allgauer Emmentaler
Butterkase
Quark
Handkase
Romadur
Weisslacker
Herve
Remoudou
Passendale
Wynendaele
Leyden
Maasdam
Leerdammer
Boerenkaas
Old Amsterdam
Beemster
Prima Donna
Danablu
Esrom
Havarti
Samsoe
Tilsiter
Vasterbotten
Herrgardsost
Svecia
Grevé
Prastost
Gammelost
Pultost
Brunost
Geitost
Gudbrandsdalsost
Norvegia
Jarlsberg
Ridder
Halloumi
Anari
Kefalotyri
Graviera
Metsovone
Kasseri
Manouri
Myzithra
Mizithra
Kopanisti
Ladotyri
Anevato
Anthotyros
Labneh
Nabulsi
Akkawi
Jibneh Arabieh
Shanklish
Kashkaval
Sirene
Bryndza
Oscypek
Twarog
Bryndza Podhalanska
Urdă
Cașcaval
Telemea
Kashk
Quesillo
Panela
Añejo
Chihuahua
Asadero
Queso blanco
Queso de bola
Oka
Cheese curds
Poutine curds
Pepper jack
String cheese
Easy Cheese
Velveeta
""", cuts=(35, 80, 180, 360, 560))


add_question("film-horror-villain", "Name a horror movie villain", """
Freddy Krueger
Jason Voorhees
Michael Myers
Chucky
Pennywise
Ghostface
Jigsaw
Leatherface
Pinhead
Dracula
Frankenstein's monster
Norman Bates
Hannibal Lecter
Xenomorph
Alien
Predator
The Terminator
Candyman
Saw Billy
Annabelle
The Nun
Samara
Regan
Damien
Pazuzu
Jack Torrance
Carrie
Annie Wilkes
Patrick Bateman
The Babadook
Bughuul
Art the Clown
M3GAN
Pearl
Esther
Valak
Bathsheba
La Llorona
Kayako
Sadako
Toshio
The Creeper
Victor Crowley
Leslie Vernon
Angela Baker
Pamela Voorhees
Ash Williams
Herbert West
The Tall Man
Blade
Pumpkinhead
Leprechaun
Wishmaster
Djinn
Phantasm Tall Man
Pinhead Cenobites
The Entity
Mr Babadook
Pyramid Head
Nemesis
Wesker
Lady Dimitrescu
Count Orlok
Nosferatu
Invisible Man
Wolf Man
Mummy
Creature from the Black Lagoon
Gill-man
Phantom of the Opera
Jekyll and Hyde
Mr Hyde
Dorian Gray
Medusa
Krampus
Krampus
Black Phillip
The Witch
Thomasin
Paimon
Annie Graham
The Fiend
Gabriel
Red
Adelaide Wilson
The Tethered
Midsommar cult
Pelle
Chief
Christian
Lars
Screaming ghost
Pale Man
Captain Vidal
Jang Kyung-chul
The Host
Sadako Yamamura
Kayako Saeki
Toshio Saeki
Samara Morgan
Sadako
Oiwa
Tomie
Kayako
Slender Man
Jeff the Killer
Eyeless Jack
Smile Entity
The Grabber
Crocodile
Brandon Breyer
Brightburn
Malignant Gabriel
Brahms
The Boy
Annabelle doll
Chucky doll
Tiffany Valentine
Seed of Chucky Glen
Dolls
Talky Tina
Zuni doll
Puppet Master
Blade puppet
Demogorgon
Vecna
Mind Flayer
Henry Creel
""", cuts=(25, 55, 100, 170, 250))

add_question("tv-animated", "Name an animated TV show", """
The Simpsons
SpongeBob SquarePants
South Park
Family Guy
Tom and Jerry
Looney Tunes
Scooby-Doo
Pokémon
Rick and Morty
Adventure Time
Futurama
Avatar: The Last Airbender
Dragon Ball Z
Peppa Pig
Paw Patrol
Teenage Mutant Ninja Turtles
Bob's Burgers
Archer
BoJack Horseman
The Flintstones
The Jetsons
He-Man
ThunderCats
Transformers
Batman: The Animated Series
X-Men
Spider-Man
Justice League
Phineas and Ferb
Gravity Falls
Regular Show
Ben 10
Dexter's Laboratory
Powerpuff Girls
Johnny Bravo
Courage the Cowardly Dog
Ed Edd n Eddy
Samurai Jack
Teen Titans
Total Drama
My Little Pony
Rugrats
Hey Arnold
Doug
CatDog
Rocko's Modern Life
Ren and Stimpy
Invader Zim
Fairly OddParents
Jimmy Neutron
Danny Phantom
Kim Possible
American Dad
King of the Hill
Beavis and Butt-Head
Daria
Clone High
Smiling Friends
Bluey
Peppa Pig
Ben and Holly
Fireman Sam
Postman Pat
Thomas and Friends
Bob the Builder
Shaun the Sheep
Wallace and Gromit
Danger Mouse
Count Duckula
Wacky Races
Top Cat
Yogi Bear
Huckleberry Hound
The Smurfs
Inspector Gadget
Moomin
Pingu
Arthur
Caillou
Clifford the Big Red Dog
Curious George
Dora the Explorer
Go Diego Go
Mickey Mouse Clubhouse
Jake and the Never Land Pirates
Doc McStuffins
Sofia the First
PJ Masks
Miraculous Ladybug
Steven Universe
Star vs. the Forces of Evil
The Owl House
Amphibia
DuckTales
Darkwing Duck
TaleSpin
Chip 'n Dale Rescue Rangers
Gargoyles
Recess
The Weekenders
Fillmore
Lilo & Stitch: The Series
House of Mouse
Big Hero 6: The Series
Tangled: The Series
Rapunzel's Tangled Adventure
Moana
Cars on the Road
Monsters at Work
Zootopia+
Iwájú
Winx Club
WITCH
Totally Spies
Code Lyoko
Martin Mystery
Sonic X
Naruto
One Piece
Bleach
Attack on Titan
Death Note
Fullmetal Alchemist
My Hero Academia
Demon Slayer
Jujutsu Kaisen
Sailor Moon
Cardcaptor Sakura
Yu-Gi-Oh
Beyblade
Bakugan
Digimon
Hello Kitty
Hamtaro
Shin Chan
Doraemon
Astro Boy
Speed Racer
Cowboy Bebop
Neon Genesis Evangelion
Akira
Ghost in the Shell
Studio Ghibli films series
Castlevania
Arcane
Cyberpunk Edgerunners
Love Death and Robots
Primal
Invincible
Harley Quinn
The Boys Presents Diabolical
Big Mouth
Human Resources
F Is for Family
Disenchantment
Paradise PD
Chicago Party Aunt
Mulligan
Captain Fall
In the Know
Carol and the End of the World
Blue Eye Samurai
Scavengers Reign
Hazbin Hotel
Helluva Boss
The Amazing Digital Circus
Murder Drones
Lackadaisy
Monkey Wrench
Metal Family
Camp Camp
RWBY
Red vs Blue
Homestar Runner
Eddsworld
Salad Fingers
Happy Tree Friends
""", cuts=(35, 80, 170, 320, 500))

add_question("tv-streaming", "Name a streaming TV series", """
Stranger Things
Wednesday
The Crown
Squid Game
Bridgerton
Breaking Bad
Game of Thrones
The Witcher
Money Heist
Ozark
The Mandalorian
Loki
WandaVision
Ted Lasso
Severance
The Boys
The Last of Us
House of the Dragon
Black Mirror
Narcos
Peaky Blinders
Dahmer
You
13 Reasons Why
Orange Is the New Black
The Umbrella Academy
Cobra Kai
Emily in Paris
Sex Education
Dark
The Queen's Gambit
Tiger King
Making a Murderer
Beef
Baby Reindeer
Fool Me Once
One Day
Ripley
Shogun
Fallout
True Detective
Succession
The Bear
Euphoria
White Lotus
Barry
Chernobyl
Watchmen
Mare of Easttown
Big Little Lies
Andor
Ahsoka
Obi-Wan Kenobi
The Book of Boba Fett
She-Hulk
Moon Knight
Ms Marvel
Hawkeye
Falcon and the Winter Soldier
What If
Echo
Agatha All Along
Daredevil Born Again
Reacher
Jack Ryan
The Terminal List
Citadel
Mr and Mrs Smith
Rings of Power
Wheel of Time
Good Omens
The Marvelous Mrs Maisel
Fleabag
The Grand Tour
Clarkson's Farm
Invincible
Gen V
Upload
Bosch
The Expanse
Foundation
Silo
For All Mankind
Slow Horses
Morning Show
Ted Lasso
Shrinking
Hijack
Monarch Legacy of Monsters
Masters of the Air
Palm Royale
Dark Matter
Sugar
Presumed Innocent
Land of Women
Disclaimer
Sunny
Bad Monkey
Pachinko
See
Servant
Mythic Quest
Schmigadoon
Loot
Platonic
Physical
Little America
The Afterparty
Trying
Acapulco
Bad Sisters
Dear Edward
Hello Tomorrow
Extrapolations
City on Fire
The Crowded Room
Swagger
Black Bird
Shining Girls
WeCrashed
The Essex Serpent
Roar
Suspicion
The Last Thing He Told Me
Surface
Five Days at Memorial
The Changeling
Invasion
Lisey's Story
Defending Jacob
The Mosquito Coast
Truth Be Told
Home Before Dark
Servant
Little Voice
Amazing Stories
Ghostwriter
Helpsters
Snoopy in Space
Fraggle Rock
Stillwater
Harriet the Spy
El Deafo
Puppy Place
Hello Jack
""", cuts=(35, 80, 170, 320, 500))

add_question("game-franchise", "Name a video game franchise", """
Mario
Pokémon
Call of Duty
Grand Theft Auto
Minecraft
FIFA
Zelda
Sonic the Hedgehog
Fortnite
Assassin's Creed
Halo
The Sims
Tetris
Final Fantasy
Resident Evil
Need for Speed
Mortal Kombat
Street Fighter
Donkey Kong
Lego games
Battlefield
Skyrim
Elder Scrolls
Fallout
Dark Souls
God of War
Uncharted
Tomb Raider
Crash Bandicoot
Spyro
Metal Gear Solid
Pac-Man
Space Invaders
Doom
Wolfenstein
Wii Sports
Animal Crossing
Kirby
Metroid
Star Fox
Splatoon
Fire Emblem
Super Smash Bros
Gran Turismo
Forza
Fable
Mass Effect
Dragon Age
BioShock
Borderlands
Far Cry
Just Cause
Hitman
Deus Ex
Thief
System Shock
Half-Life
Portal
Counter-Strike
Team Fortress
Left 4 Dead
Diablo
StarCraft
Warcraft
Overwatch
Hearthstone
Candy Crush
Angry Birds
Clash of Clans
Clash Royale
Brawl Stars
Subway Surfers
Temple Run
Fruit Ninja
Plants vs Zombies
Bejeweled
FarmVille
Roblox
Among Us
Five Nights at Freddy's
Cuphead
Undertale
Hollow Knight
Celeste
Stardew Valley
Terraria
Rocket League
Apex Legends
Valorant
League of Legends
Dota
World of Warcraft
Runescape
Genshin Impact
Destiny
The Division
Watch Dogs
Rainbow Six
Splinter Cell
Prince of Persia
Rayman
Rabbids
Just Dance
Civilization
Age of Empires
SimCity
RollerCoaster Tycoon
Total War
Football Manager
Championship Manager
Pro Evolution Soccer
Madden NFL
NBA 2K
WWE 2K
Tony Hawk
SSX
Burnout
Driver
Midnight Club
Forza Horizon
Gran Turismo
F1
Dirt
WRC
Monster Hunter
Persona
Yakuza
Like a Dragon
Shenmue
Nier
Drakengard
Kingdom Hearts
Bayonetta
Devil May Cry
Mega Man
Castlevania
Silent Hill
Dead Space
Bioshock
Dishonored
Prey
Wolfenstein
Quake
Unreal Tournament
Gears of War
Ratchet and Clank
Jak and Daxter
Sly Cooper
Infamous
Ghost of Tsushima
Horizon
Days Gone
Bloodborne
Sekiro
Elden Ring
Demon's Souls
LittleBigPlanet
Wipeout
MotorStorm
Driveclub
Killzone
Resistance
SOCOM
Twisted Metal
Parappa the Rapper
LocoRoco
Patapon
Medievil
Ape Escape
""", cuts=(40, 90, 180, 340, 520))

add_question("music-rapper", "Name a rapper or hip-hop artist", """
Eminem
Drake
Kanye West
Jay-Z
Snoop Dogg
Tupac
The Notorious B.I.G.
Kendrick Lamar
Nicki Minaj
50 Cent
Ice Cube
Dr Dre
Lil Wayne
Travis Scott
Post Malone
Cardi B
Doja Cat
Megan Thee Stallion
21 Savage
Future
J Cole
Nas
Outkast
Wu-Tang Clan
A$AP Rocky
Tyler the Creator
Mac Miller
Juice WRLD
XXXTentacion
Lil Uzi Vert
Playboi Carti
Childish Gambino
MF Doom
Stormzy
Skepta
Dizzee Rascal
Dave
Central Cee
AJ Tracey
Bugzy Malone
Aitch
Tinie Tempah
Wiley
Kano
Giggs
Loyle Carner
Slowthai
Little Simz
Headie One
J Hus
Nines
Fredo
K Trap
Digga D
Tion Wayne
Russ Millions
M Huncho
Unknown T
D-Block Europe
NLE Choppa
NBA YoungBoy
Lil Baby
DaBaby
Polo G
Roddy Ricch
Pop Smoke
Lil Durk
Gunna
Young Thug
Migos
Quavo
Offset
Takeoff
Lil Nas X
Jack Harlow
Chance the Rapper
Logic
Machine Gun Kelly
Big Sean
Pusha T
Rick Ross
Meek Mill
Wiz Khalifa
Busta Rhymes
Missy Elliott
Lauryn Hill
Queen Latifah
Lil Kim
Foxy Brown
Eve
Salt-N-Pepa
Run-DMC
LL Cool J
Public Enemy
NWA
Eazy-E
Ice-T
DMX
Method Man
Redman
Ghostface Killah
Raekwon
RZA
GZA
Ol' Dirty Bastard
Inspectah Deck
Masta Killa
U-God
Cappadonna
Big L
Big Pun
Fat Joe
Ja Rule
Nelly
Ludacris
T.I.
Jeezy
Gucci Mane
T-Pain
Flo Rida
Pitbull
Sean Paul
Shaggy
B.o.B
Kid Cudi
Lupe Fiasco
Common
Mos Def
Talib Kweli
Black Thought
The Roots
Q-Tip
A Tribe Called Quest
De La Soul
Pharrell Williams
Clipse
MF Grimm
Aesop Rock
Tech N9ne
Hopsin
Denzel Curry
Joey Badass
A$AP Ferg
Schoolboy Q
Ab-Soul
Jay Rock
Isaiah Rashad
SZA
Anderson .Paak
Earl Sweatshirt
Frank Ocean
Vince Staples
Freddie Gibbs
Danny Brown
JPEGMAFIA
Run The Jewels
Killer Mike
El-P
2 Chainz
French Montana
Waka Flocka Flame
Chief Keef
Lil Peep
Trippie Redd
6ix9ine
Ski Mask the Slump God
Yung Lean
Bladee
Bones
Pouya
Suicideboys
Denzel Curry
Ken Carson
Destroy Lonely
Yeat
Ice Spice
GloRilla
Latto
Sexyy Red
Flo Milli
Rapsody
Noname
Little Brother
Big K.R.I.T.
Yelawolf
Action Bronson
Riff Raff
""", cuts=(35, 90, 180, 350, 550))

add_question("music-pop-singer", "Name a pop singer", """
Taylor Swift
Beyonce
Rihanna
Ariana Grande
Ed Sheeran
Justin Bieber
Lady Gaga
Katy Perry
Bruno Mars
Adele
Dua Lipa
Harry Styles
Olivia Rodrigo
Billie Eilish
The Weeknd
Selena Gomez
Miley Cyrus
Shawn Mendes
Sabrina Carpenter
Doja Cat
Britney Spears
Madonna
Michael Jackson
Prince
Elton John
Whitney Houston
Mariah Carey
Celine Dion
Christina Aguilera
Pink
Kylie Minogue
Jennifer Lopez
Shakira
Justin Timberlake
Usher
Robbie Williams
George Michael
Cher
Janet Jackson
Spice Girls
Backstreet Boys
One Direction
BTS
Blackpink
Sam Smith
Lizzo
Halsey
Demi Lovato
Camila Cabello
Charlie Puth
Sia
Ava Max
Meghan Trainor
Carly Rae Jepsen
Troye Sivan
Lorde
Lana Del Rey
Hozier
Lewis Capaldi
Niall Horan
Zayn
Louis Tomlinson
Liam Payne
Chappell Roan
Gracie Abrams
Tate McRae
Reneé Rapp
Benson Boone
Teddy Swims
Noah Kahan
Alex Warren
Sombr
Jess Glynne
Ellie Goulding
Anne-Marie
Rita Ora
Zara Larsson
Tove Lo
Kim Petras
Charli XCX
Rina Sawayama
Kim Petras
Dove Cameron
Sabrina Claudio
Griff
Maisie Peters
Mimi Webb
Bea Miller
Madison Beer
Conan Gray
Omar Apollo
Ravyn Lenae
Khalid
Giveon
SZA
Summer Walker
Kehlani
Jhené Aiko
Tinashe
Normani
Victoria Monét
Coco Jones
Frank Ocean
The Kid Laroi
Jungkook
Jimin
V
Jin
RM
J-Hope
Suga
Rosé
Jennie
Lisa
Jisoo
Aespa
NewJeans
Twice
Stray Kids
Seventeen
Le Sserafim
Ive
Ateez
Enhypen
Tomorrow X Together
NCT
Exo
BigBang
G-Dragon
Taeyang
IU
Psy
Rain
BoA
Hyuna
Sunmi
Taemin
Kai
Baekhyun
Olivia Newton-John
Kylie Minogue
Dannii Minogue
Natalie Imbruglia
Sia
Delta Goodrem
Tina Arena
Jessica Mauboy
Vance Joy
Gotye
Dean Lewis
Conrad Sewell
Troye Sivan
The Kid Laroi
Kylie
Jason Donovan
Rick Astley
Peter Andre
Will Young
Leona Lewis
Alexandra Burke
James Blunt
Mika
Paloma Faith
Emeli Sande
Florence Welch
Birdy
Foxes
Ella Henderson
Fleur East
Becky Hill
Raye
Dua Lipa
Mabel
Gracey
JC Stewart
JC Chasez
Enrique Iglesias
Ricky Martin
Marc Anthony
Luis Fonsi
Maluma
J Balvin
Bad Bunny
Rosalia
Karol G
Becky G
Anitta
Pabllo Vittar
Gloria Estefan
Thalia
Paulina Rubio
Natalia Lafourcade
Mon Laferte
""", cuts=(40, 100, 200, 380, 580))

add_question("music-dj", "Name a famous DJ or electronic music artist", """
Calvin Harris
David Guetta
Tiësto
Avicii
Martin Garrix
Marshmello
Skrillex
Deadmau5
Daft Punk
Swedish House Mafia
Armin van Buuren
Diplo
Zedd
Kygo
The Chainsmokers
Fatboy Slim
Carl Cox
Pete Tong
Disclosure
Chemical Brothers
Prodigy
Aphex Twin
Seth Troxler
Nina Kraviz
Peggy Gou
Fred again..
Fisher
Dom Dolla
John Summit
Anyma
Charlotte de Witte
Amelie Lens
Richie Hawtin
Jeff Mills
Carl Craig
Paul Oakenfold
Sasha
John Digweed
Eric Prydz
Above & Beyond
Paul van Dyk
Ferry Corsten
ATB
Hardwell
Afrojack
Nicky Romero
Dimitri Vegas and Like Mike
W&W
Alesso
Steve Aoki
Kaskade
Porter Robinson
Madeon
Flume
ODESZA
Illenium
Seven Lions
Excision
Subtronics
Rezz
GRiZ
Pretty Lights
Bassnectar
Nero
Knife Party
Pendulum
Andy C
Goldie
Roni Size
Sub Focus
Dimension
Chase and Status
Netsky
Wilkinson
High Contrast
LTJ Bukem
Grooverider
Fabio
DJ Fresh
Sigma
Shy FX
EZ
Maya Jane Coles
Honey Dijon
Black Coffee
Solomun
Keinemusik
Rampa
Adam Port
&ME
Mochakk
Pawsa
Michael Bibi
Patrick Topping
Jamie Jones
Hot Since 82
Marco Carola
Loco Dice
Luciano
Ricardo Villalobos
Sven Vath
Dixon
Ame
Tale of Us
Maceo Plex
Solomon
Boris Brejcha
Claptone
Purple Disco Machine
Duke Dumont
Gorgon City
MK
Sonny Fodera
Chris Lake
Vintage Culture
Meduza
James Hype
Joel Corry
Jax Jones
Sigala
Nathan Dawe
Regard
Lost Frequencies
Robin Schulz
KSHMR
Don Diablo
Oliver Heldens
Tchami
Malaa
Wax Motif
Matroda
Chris Lorenzo
AC Slater
Taiki Nulight
Born Dirty
Valentino Khan
Joyryde
NGHTMRE
Slander
Svdden Death
Marauda
Wooli
Peekaboo
Ganja White Night
Boogie T
Dion Timmer
Kayzo
Crankdat
""" , cuts=(25, 70, 150, 300, 450))


add_question("tv-simpsons", "Name a Simpsons character", """
Homer Simpson
Marge Simpson
Bart Simpson
Lisa Simpson
Maggie Simpson
Mr Burns
Ned Flanders
Moe Szyslak
Krusty the Clown
Principal Skinner
Milhouse
Apu
Chief Wiggum
Barney Gumble
Ralph Wiggum
Nelson Muntz
Groundskeeper Willie
Comic Book Guy
Sideshow Bob
Troy McClure
Smithers
Patty Bouvier
Selma Bouvier
Abe Simpson
Grandpa Simpson
Kent Brockman
Mayor Quimby
Reverend Lovejoy
Dr Hibbert
Dr Nick
Carl Carlson
Lenny Leonard
Itchy
Scratchy
Santa's Little Helper
Snowball II
Kang
Kodos
Fat Tony
Snake Jailbird
Otto Mann
Bumblebee Man
Duffman
Lionel Hutz
Troy McClure
Sea Captain
Professor Frink
Superintendent Chalmers
Edna Krabappel
Martin Prince
Rod Flanders
Todd Flanders
Maude Flanders
Jimbo Jones
Kearney
Dolph
Sherri
Terri
Wendell
Database
Uter
Lunchlady Doris
Agnes Skinner
Jasper Beardly
Hans Moleman
Gil Gunderson
Blue-Haired Lawyer
Judge Snyder
Luigi
Cletus
Brandine
Disco Stu
Kirk Van Houten
Luann Van Houten
Mrs Krabappel
Elizabeth Hoover
Dewey Largo
Coach Krupt
Mrs Muntz
Cookie Kwan
Lindsey Naegle
Artie Ziff
Mona Simpson
Herb Powell
Bleeding Gums Murphy
Dr Marvin Monroe
Frank Grimes
Hank Scorpio
Lyle Lanley
Lionel Hutz
Troy McClure
Radioactive Man
Fallout Boy
Krusty Doll
Poochie
Sideshow Mel
Sideshow Raheem
Corporal Punishment
Miss Springfield
Lurleen Lumpkin
Mindy Simmons
Stacy Lovell
Malibu Stacy
Mr Plow
Plow King
McBain
Rainier Wolfcastle
Troy McClure
Declan Desmond
Birch Barlow
Hyman Krustofsky
Rabbi Krustofsky
Drederick Tatum
Lucius Sweet
Birchibald Barlow
Squeaky Voiced Teen
Jeremy Freedman
Wiseguy
Sarcastic Man
Yes Guy
""", cuts=(25, 60, 110, 180, 260))

add_question("tv-star-trek", "Name a Star Trek character", """
Captain Kirk
Spock
Picard
Data
Worf
Scotty
Uhura
McCoy
Sulu
Chekov
Riker
Geordi La Forge
Deanna Troi
Beverly Crusher
Wesley Crusher
Seven of Nine
Janeway
Chakotay
Tuvok
Odo
Quark
Sisko
Kira Nerys
Jadzia Dax
Miles O'Brien
Tom Paris
B'Elanna Torres
Harry Kim
The Doctor EMH
Neelix
Kes
Archer
T'Pol
Trip Tucker
Hoshi Sato
Malcolm Reed
Phlox
Travis Mayweather
Michael Burnham
Saru
Pike
Number One
La'an Noonien-Singh
Spock SNW
Nurse Chapel
M'Benga
Uhura SNW
James Kirk SNW
Khan
Borg Queen
Q
Guinan
Lwaxana Troi
Ro Laren
Tasha Yar
Gul Dukat
Garak
Rom
Nog
Jake Sisko
Morn
Weyoun
Damar
Martok
Gowron
Alexander Rozhenko
Lursa
B'Etor
Sela
Lore
Moriarty
Reginald Barclay
Admiral Janeway
Icheb
Naomi Wildman
Seska
The Caretaker
Borg Locutus
Hugh
Soji
Raffi Musiker
Jack Crusher
Agnes Jurati
Elnor
Rios
Laris
Shinzon
Nero
Khan Noonien Singh
Sybok
Saavik
David Marcus
Carol Marcus
Hikaru Sulu
Pavel Chekov
Janice Rand
Christine Chapel
Christopher Pike
Mr Spock
Leonard McCoy
Montgomery Scott
Nyota Uhura
Pavel Chekov
Hikaru Sulu
James T Kirk
Will Riker
Jean-Luc Picard
William T Riker
Geordi La Forge
Tasha Yar
Worf
Beverly Crusher
Deanna Troi
Data
Wesley Crusher
Guinan
""", cuts=(25, 60, 120, 200, 300))

add_question("film-disney-villain", "Name a Disney villain", """
Maleficent
Scar
Ursula
Jafar
Cruella de Vil
Hades
Captain Hook
Evil Queen
Gaston
Mother Gothel
Queen of Hearts
Lady Tremaine
Shere Khan
Clayton
Dr Facilier
Syndrome
Yzma
Hans
Frollo
Horned King
Sid Phillips
Hopper
Stinky Pete
Lotso
Ernesto de la Cruz
Tamatoa
King Magnifico
Te Ka
Dawn Bellwether
Turbo
Rourke
Commodore
Shan Yu
Ratcliffe
Kaa
Prince John
Sheriff of Nottingham
Mad Madam Mim
Professor Ratigan
Bill Sykes
Percival C McLeach
Madame Medusa
Edgar
Aunt Sarah
Si and Am
Stromboli
Honest John
Gideon
Monstro
Coachman
Chernabog
Willie the Giant
Lumpjaw
Headless Horseman
Brom Bones
Queen Narissa
Mor'du
Charles Muntz
King Candy
Yokai
Callaghan
Screenslaver
Evelyn Deavor
Nuka
Zira
Gantu
Dr Hamsterviel
Leroy
Marina Del Rey
Bradley Uppercrust III
Pete
Chernabog
Oogie Boogie
Lock Shock and Barrel
Mayor of Halloween Town
Randall Boggs
Henry J Waternoose
Chick Hicks
Miles Axlerod
Professor Z
Jackson Storm
Gabby Gabby
Ercole Visconti
Lord Farquaad
Fairy Godmother Shrek
Rumpelstiltskin
Humpty Dumpty
Jack Horner
Death Wolf
""", cuts=(25, 60, 120, 200, 300))

add_question("film-pixar", "Name a Pixar character", """
Woody
Buzz Lightyear
Nemo
Dory
Sulley
Mike Wazowski
Lightning McQueen
Mater
Mr Incredible
Elastigirl
WALL-E
EVE
Joy
Sadness
Remy
Miguel
Carl Fredricksen
Russell
Merida
Luca
Buzz
Jessie
Bo Peep
Slinky Dog
Rex
Hamm
Mr Potato Head
Mrs Potato Head
Andy
Sid
Lotso
Forky
Duke Caboom
Gabby Gabby
Crush
Squirt
Marlin
Gill
Bruce
Anger
Fear
Disgust
Bing Bong
Riley
Linguini
Colette
Anton Ego
Skinner
Emile
Alfredo
Ernesto de la Cruz
Hector
Mama Coco
Dante
Ellie
Dug
Kevin
Charles Muntz
Alpha
Edna Mode
Frozone
Syndrome
Dash
Violet
Jack-Jack
Mirage
Underminer
Screenslaver
Alberto
Giulia
Massimo
Ercole
Joe Gardner
22
Moonwind
Terry
Mei Lee
Ming Lee
Miriam
Priya
Abby
Ian Lightfoot
Barley Lightfoot
Luca Paguro
Ember
Wade
Gale
Clod
Arlo
Spot
Butch
Ramsey
Nash
Nemo
Hank
Destiny
Bailey
Flik
Hopper
Atta
Dot
Heimlich
Francis
Dim
""", cuts=(25, 60, 120, 200, 300))

add_question("tv-friends-character", "Name a Friends character", """
Rachel Green
Ross Geller
Monica Geller
Chandler Bing
Joey Tribbiani
Phoebe Buffay
Gunther
Janice
Mike Hannigan
Richard Burke
Emily Waltham
Carol Willick
Susan Bunch
Ben Geller
Emma Geller-Green
Jack Geller
Judy Geller
Ursula Buffay
Frank Buffay Jr
Estelle Leonard
Mr Heckles
Treeger
Tag Jones
Pete Becker
David the Scientist Guy
Charlie Wheeler
Mona
Kathy
Julie
Joshua
Paolo
Barry Farber
Mind Mindy Hunter
Dr Green
Amy Green
Jill Green
Nora Tyler Bing
Charles Bing
Helena Handbasket
Mr Zelner
Joanna
Sophie
Mr Treeger
Ugly Naked Guy
Marcel
Smelly Cat
Eddie Menuek
Kate Miller
Erica
Jack and Erica
Frank Jr Jr
Leslie
Chandler
Alice Knight
Leonard Green
Sandra Green
Bitsy Hannigan
Theodore Hannigan
Parker
Gavin Mitchell
Steve
Paul the Wine Guy
Fun Bobby
Alan
Janitor
Mr Douglas
Terry
Hoshi
Jasmine
Aurora
Susie Moss
Katie
Elizabeth Stevens
Molly
Clifford Burnett
""", cuts=(12, 25, 45, 75, 100))

add_question("tv-office-us", "Name a character from The Office (US)", """
Michael Scott
Dwight Schrute
Jim Halpert
Pam Beesly
Ryan Howard
Andy Bernard
Kevin Malone
Oscar Martinez
Angela Martin
Toby Flenderson
Stanley Hudson
Phyllis Vance
Meredith Palmer
Creed Bratton
Kelly Kapoor
Erin Hannon
Darryl Philbin
Holly Flax
Jan Levinson
David Wallace
Robert California
Nellie Bertram
Gabe Lewis
Roy Anderson
Karen Filippelli
Charles Miner
Jo Bennett
Clark Green
Pete Miller
Todd Packer
Mose Schrute
Helene Beesly
Bob Vance
Hank the Security Guard
Nate
Val
Deangelo Vickers
Will Ferrell
Packer
Lonny Collins
Madge Madsen
Hide
Glenn
Jerry
Louanne Kelley
Devon White
Tony Gardner
Martin Nash
Hannah Smoterich-Barr
Josh Porter
Cathy Simms
Danny Cordray
Brian the Boom Guy
Aunt Shirley
Zeke Schrute
Jeb Schrute
Fannie Schrute
Cameron Whitman
Esther Bruegger
Ravi
Senator Robert Lipton
Cathy
Jordan Garfield
Nate Nickerson
Isabel Poreba
Matt
Nick
Concierge Marie
Glove Girl
Donna
Katy Moore
Carol Stills
""", cuts=(15, 30, 55, 85, 110))

add_question("tv-breaking-bad", "Name a Breaking Bad character", """
Walter White
Jesse Pinkman
Saul Goodman
Hank Schrader
Skyler White
Gus Fring
Mike Ehrmantraut
Marie Schrader
Walter White Jr
Flynn
Todd Alquist
Lydia Rodarte-Quayle
Hector Salamanca
Tuco Salamanca
Jane Margolis
Skinny Pete
Badger
Gale Boetticher
Huell Babineaux
Steven Gomez
Don Eladio
Juan Bolsa
Krazy-8
Combo
Brock Cantillo
Andrea Cantillo
Tyrus Kitt
Victor
Gretchen Schwartz
Elliott Schwartz
Ted Beneke
Holly White
Saul Goodman
Kim Wexler
Chuck McGill
Howard Hamlin
Nacho Varga
Lalo Salamanca
Marco Salamanca
Leonel Salamanca
Francesca Liddy
Ed Galbraith
Jack Welker
Kenny
Matt
Declan
Emilio Koyama
Domingo Molina
Spooge
Tortuga
No-Doze
Gonzo
Lawson
Old Joe
Clovis
Wendy
Carmen Molina
Principal Carmen
Gretchen
Bogdan Wolynetz
Hector
Don Bolsa
Group Leader
""", cuts=(15, 30, 55, 85, 110))

add_question("film-marvel-movie", "Name a Marvel movie", """
Iron Man
The Avengers
Avengers: Endgame
Black Panther
Spider-Man: No Way Home
Thor
Captain America: The First Avenger
Guardians of the Galaxy
Doctor Strange
Avengers: Infinity War
Captain Marvel
Ant-Man
Deadpool
X-Men
Logan
Spider-Man: Homecoming
Thor: Ragnarok
Black Widow
Shang-Chi and the Legend of the Ten Rings
Eternals
The Incredible Hulk
Iron Man 2
Iron Man 3
Thor: The Dark World
Captain America: The Winter Soldier
Avengers: Age of Ultron
Ant-Man and the Wasp
Captain America: Civil War
Doctor Strange in the Multiverse of Madness
Thor: Love and Thunder
Black Panther: Wakanda Forever
Ant-Man and the Wasp: Quantumania
Guardians of the Galaxy Vol. 2
Guardians of the Galaxy Vol. 3
The Marvels
Deadpool & Wolverine
Spider-Man: Far From Home
Spider-Man 2
Spider-Man 3
The Amazing Spider-Man
The Amazing Spider-Man 2
X-Men: First Class
X-Men: Days of Future Past
X-Men: Apocalypse
X-Men: Dark Phoenix
X2
X-Men: The Last Stand
The Wolverine
Deadpool 2
New Mutants
Fantastic Four
Fantastic Four: Rise of the Silver Surfer
Fantastic Four (2015)
Blade
Blade II
Blade Trinity
Daredevil
Elektra
Ghost Rider
Ghost Rider: Spirit of Vengeance
Punisher
The Punisher
Punisher War Zone
Hulk
Morbius
Madame Web
Kraven the Hunter
Venom
Venom: Let There Be Carnage
Venom: The Last Dance
Spider-Man: Into the Spider-Verse
Spider-Man: Across the Spider-Verse
Captain America Brave New World
Thunderbolts
""", cuts=(20, 45, 85, 130, 170))

add_question("film-star-wars-planet", "Name a Star Wars planet or location", """
Tatooine
Death Star
Hoth
Endor
Naboo
Coruscant
Mustafar
Dagobah
Alderaan
Kashyyyk
Jakku
Ahch-To
Kamino
Geonosis
Yavin 4
Bespin
Cloud City
Jedi Temple
Mandalore
Scarif
Exegol
Crait
D'Qar
Takodana
Starkiller Base
Lothal
Mandalore
Nevarro
Tython
Jedha
Ferrix
Andor
Hosnian Prime
Sullust
Utapau
Kessel
Corellia
Dantooine
Ryloth
Mon Cala
Felucia
Christophsis
Mortis
Ilum
Cantonica
Canto Bight
Savareen
Vandor
Mimban
Pasaana
Kijimi
Ajan Kloss
Kef Bir
Pillio
Vardos
Lah'mu
Eadu
Wobani
Ring of Kafrene
Nur
Moraband
Korriban
Malachor
Atollon
Seelos
Dathomir
Bogano
Zeffo
Nur
Bracca
Koboh
Shili
Pantora
Manaan
Onderon
Saleucami
Ord Mantell
Nal Hutta
Nar Shaddaa
Wasskah
Florrum
Lotho Minor
Zygerria
Kadavo
Carlac
Serenno
Scipio
Rishi
Anaxes
Devaron
Wasskah
""", cuts=(20, 45, 85, 130, 170))


add_question("food-pie", "Name a type of pie or tart", """
Apple pie
Steak and kidney pie
Chicken pie
Pork pie
Shepherd's pie
Cottage pie
Pumpkin pie
Pecan pie
Lemon meringue pie
Banoffee pie
Key lime pie
Cherry pie
Mince pie
Cornish pasty
Quiche Lorraine
Treacle tart
Bakewell tart
Custard tart
Egg tart
Mississippi mud pie
Fish pie
Steak and ale pie
Meat pie
Pot pie
Blueberry pie
Sweet potato pie
Chess pie
Shoofly pie
Whoopie pie
French silk pie
Coconut cream pie
Banana cream pie
Chocolate cream pie
Peanut butter pie
Strawberry rhubarb pie
Rhubarb pie
Blackberry pie
Peach pie
Mixed berry pie
Gooseberry pie
Plum pie
Pear pie
Apple crumble pie
Dutch apple pie
Tarte tatin
Tarte au citron
Tarte aux fraises
Tarte aux pommes
Quiche
Flan
Egg custard tart
Portuguese custard tart
Pastel de nata
Butter tart
Tourtière
Stargazy pie
Melton Mowbray pork pie
Gala pie
Scotch pie
Bridie
Pasty
Empanada
Samosa
Spanakopita
Tiropita
Borek
Pirozhki
Pierogi
Fatayer
Meat and potato pie
Cheese and onion pie
Chicken and mushroom pie
Chicken and leek pie
Steak pie
Beef and onion pie
Game pie
Venison pie
Rabbit pie
Lamb pie
Curry pie
Balti pie
Butter pie
Cheese pie
Scotch egg pie
Homity pie
Woolton pie
Fidget pie
Bedfordshire clanger
Banbury cake
Eccles cake
Chorley cake
Maids of honour tart
Manchester tart
Gypsy tart
Kentish gypsy tart
Treacle tart
Jam tart
Lemon tart
Chocolate tart
Frangipane tart
Pear and almond tart
Fruit tart
Custard slice
Vanilla slice
Mille-feuille
Napoleon
Coconut tart
Pineapple tart
Nectarine tart
Fig tart
Plum tart
""", cuts=(25, 55, 100, 170, 240))

add_question("food-salad", "Name a salad", """
Caesar salad
Greek salad
Coleslaw
Potato salad
Garden salad
Cobb salad
Caprese salad
Pasta salad
Tuna salad
Egg salad
Chicken salad
Waldorf salad
Nicoise salad
Fattoush
Tabbouleh
Panzanella
Russian salad
Olivier salad
Bean salad
Rice salad
Couscous salad
Quinoa salad
Kale salad
Arugula salad
Wedge salad
Chef salad
Taco salad
Burrito bowl
Poke bowl
Buddha bowl
Grain bowl
Asian chicken salad
Chinese chicken salad
Thai beef salad
Larb
Som tam
Papaya salad
Green papaya salad
Mango salad
Seaweed salad
Wakame salad
Cucumber salad
Tomato salad
Beetroot salad
Carrot salad
Broccoli salad
Corn salad
Three bean salad
Five bean salad
Mixed bean salad
Chickpea salad
Lentil salad
Edamame salad
Caprese
Tricolore
Insalata mista
Panzanella
Panzanella Toscana
Fattoush
Shirazi salad
Israeli salad
Arab salad
Shopska salad
Horiatiki
Dakos
Tzatziki salad
Raita
Kachumber
Acar
Kerabu
Yum woon sen
Glass noodle salad
Soba noodle salad
Sesame noodle salad
Ramen salad
Nam khao
Laap
Gado-gado
Karedok
Pecel
Urap
Rojak
Pasembur
Jellied salad
Aspic
Ambrosia salad
Watergate salad
Frog eye salad
Snickers salad
Strawberry pretzel salad
Seven-layer salad
Layered salad
Jello salad
Congealed salad
Salad Olivier
Dressed herring
Vinegret
Mimosa salad
Crab Louie
Shrimp Louie
Salade Lyonnaise
Frisée aux lardons
Salade landaise
Salade perigourdine
Salade chevre chaud
Mesclun
Salade verte
Rocket salad
Spinach salad
""", cuts=(25, 55, 100, 170, 240))

add_question("food-street-food", "Name a street food", """
Hot dog
Burger
Taco
Kebab
Fish and chips
Crepe
Falafel
Pretzel
Churros
Bao bun
Corn dog
Empanada
Samosa
Spring roll
Dumpling
Nachos
Burrito
Shawarma
Gyro
Pad Thai
Satay
Takoyaki
Okonomiyaki
Banh mi
Arepa
Poutine
Doughnut
Waffle
Ice cream
Cotton candy
Roasted chestnuts
Jerk chicken
Currywurst
Bratwurst
Pierogi
Langos
Chimney cake
Gelato
Arancini
Pizza al taglio
Suppli
Panzerotti
Focaccia
Piadina
Sfenj
Msemen
Maakouda
Tacos al pastor
Elote
Esquites
Tamale
Tostada
Quesadilla
Gordita
Sope
Huarache
Chilaquiles
Ceviche
Anticuchos
Picarones
Choripan
Completo
Coxinha
Pastel
Acaraje
Tapioca
Pao de queijo
Kati roll
Vada pav
Pav bhaji
Pani puri
Bhel puri
Chaat
Dosa
Idli
Paratha roll
Jianbing
Cong you bing
Roujiamo
Chuanr
Stinky tofu
Baozi
Xiaolongbao
Shengjianbao
Youtiao
Bubble tea
Taiyaki
Dango
Imagawayaki
Yakitori
Taiwanese fried chicken
Gua bao
Oyster omelette
Lu rou fan
Tteokbokki
Hotteok
Gimbap
Mandu
Sundae Korean
Bungeoppang
Tornado potato
Corn on the cob
Roasted corn
Grilled corn
Elotes locos
Mango sticky rice
Roti
Roti canai
Murtabak
Apam balik
Cendol
Ais kacang
Lok lok
Satay celup
Otak-otak
Kerak telor
Martabak
Siomay
Batagor
Gorengan
Bakso
Mie ayam
Soto
Nasi goreng
""", cuts=(25, 60, 130, 260, 400))

add_question("food-rice-dish", "Name a rice dish", """
Paella
Risotto
Fried rice
Biryani
Jambalaya
Sushi rice
Pilaf
Nasi goreng
Congee
Jollof rice
Bibimbap
Rice pudding
Egg fried rice
Special fried rice
Chicken fried rice
Mushroom risotto
Seafood risotto
Arancini
Onigiri
Rice and peas
Hainanese chicken rice
Kedgeree
Dolma
Stuffed peppers
Arroz con pollo
Dirty rice
Red beans and rice
Cajun rice
Spanish rice
Mexican rice
Coconut rice
Lemon rice
Tomato rice
Jeera rice
Pilau rice
Saffron rice
Yellow rice
Basmati rice
Jasmine rice
Sticky rice
Mango sticky rice
Thai sticky rice
Zongzi
Risotto alla milanese
Risotto ai funghi
Suppli
Tahdig
Chelow
Polo
Kabsa
Mandi
Maqluba
Mujadara
Koshari
Nasi lemak
Nasi uduk
Nasi kuning
Nasi campur
Nasi padang
Nasi goreng kampung
Nasi ayam
Hainan chicken rice
Claypot rice
Yangzhou fried rice
Pineapple fried rice
Kimchi fried rice
Omurice
Takikomi gohan
Chahan
Donburi
Katsudon
Gyudon
Oyakodon
Unadon
Chirashi
Poke bowl
Sushi
Sashimi bowl
Bibimbap
Dolsot bibimbap
Bokkeumbap
Gimbap
Jumeokbap
Arroz de pato
Arroz de marisco
Arroz negro
Arroz a la cubana
Arancino
Suppli al telefono
Riso al salto
Timballo
Sartù
Torta di riso
Rice cake
Idli
Dosa batter rice
Puttu
Appam
Pongal
Khichdi
Pulao
Tehri
Tahar
Zarda
Kheer
Payasam
Firni
Phirni
Rice kheer
Congee
Jook
Okayu
Lugaw
Arroz caldo
Champorado
Bubur
Bubur ayam
Risengrød
Rice porridge
Horseradish rice
Wild rice pilaf
Rice salad
""", cuts=(25, 60, 120, 220, 340))

add_question("food-hot-drink", "Name a hot drink", """
Tea
Coffee
Hot chocolate
Cappuccino
Latte
Espresso
Mocha
Americano
Hot cider
Mulled wine
Green tea
Chai
Matcha
Flat white
Macchiato
Irish coffee
Hot toddy
Ovaltine
Horlicks
Milo
Bovril
Bone broth
Hot Ribena
Lemsip
Herbal tea
Peppermint tea
Chamomile tea
Earl Grey
English Breakfast
Black coffee
White coffee
Filter coffee
Instant coffee
French press
Pour over
Cortado
Piccolo
Ristretto
Long black
Affogato
Turkish coffee
Greek coffee
Arabic coffee
Ethiopian coffee
Vietnamese coffee
Cafe au lait
Cafe con leche
Café bombón
Café de olla
Mazagran
Red eye
Black eye
Dirty chai
Chai latte
London fog
Pumpkin spice latte
Gingerbread latte
Caramel macchiato
White chocolate mocha
Hazelnut latte
Vanilla latte
Toffee nut latte
Cinnamon dolce latte
Eggnog latte
Hot milk
Steamed milk
Warm milk
Golden milk
Turmeric latte
Matcha latte
Hojicha latte
Beetroot latte
Rose latte
Lavender latte
Hot lemon
Honey and lemon
Ginger tea
Masala chai
Karak chai
Kashmiri chai
Pink tea
Butter tea
Sahlab
Salep
Atole
Champurrado
Mexican hot chocolate
Spanish hot chocolate
Italian hot chocolate
Cioccolata calda
Drinking chocolate
Cacao
Cocoa
Wassail
Glogg
Gluhwein
Mulled cider
Hot buttered rum
Grog
Posset
Caudle
Sbiten
Yuenyeung
Teh tarik
Kopi
Kopi tubruk
Bandrek
Bajigur
Wedang jahe
Sujeonggwa
Yuanyang
Hong Kong milk tea
Tibetan butter tea
Po cha
Mate cocido
Canelazo
Api morado
""", cuts=(25, 55, 100, 180, 260))


add_question("nature-flower", "Name a garden flower", """
Rose
Tulip
Daisy
Sunflower
Lily
Daffodil
Orchid
Lavender
Poppy
Marigold
Carnation
Peony
Hydrangea
Iris
Bluebell
Snowdrop
Crocus
Dahlia
Geranium
Pansy
Petunia
Begonia
Chrysanthemum
Foxglove
Hollyhock
Sweet pea
Wisteria
Jasmine
Hibiscus
Camellia
Azalea
Rhododendron
Magnolia
Cherry blossom
Buttercup
Dandelion
Forget-me-not
Primrose
Violet
Freesia
Gladiolus
Zinnia
Aster
Cosmos
Anemone
Ranunculus
Snapdragon
Delphinium
Lupin
Allium
Amaryllis
Bird of paradise
Bougainvillea
Calla lily
Coneflower
Cornflower
Dianthus
Fuchsia
Gardenia
Gerbera
Honeysuckle
Hyacinth
Impatiens
Lilac
Morning glory
Nasturtium
Nigella
Osteospermum
Passion flower
Pelargonium
Phlox
Protea
Scabious
Stock
Sweet William
Verbena
Wallflower
Yarrow
Aubrieta
Alyssum
Calendula
Canna
Celosia
Clarkia
Cleome
Coreopsis
Cyclamen
Echinacea
Gaillardia
Gazania
Geum
Gypsophila
Helenium
Heliotrope
Hellebore
Heuchera
Hosta flower
Lantana
Larkspur
Lobelia
Lupine
Monarda
Nemesia
Nicotiana
Penstemon
Periwinkle
Phacelia
Platycodon
Rudbeckia
Salvia
Sedum
Statice
Tithonia
Trillium
Trollius
Verbascum
Veronica
Viola
Zantedeschia
Achillea
Agapanthus
Alstroemeria
Aquilegia
Armeria
Astilbe
Bergenia
Campanula
Centaurea
Crocosmia
Dicentra
Digitalis
Echinops
Eryngium
Euphorbia
Gaura
Hemerocallis
Kniphofia
Liatris
Limonium
Lysimachia
Monkshood
Nepeta
Physostegia
Polemonium
Pulmonaria
Sidalcea
Solidago
Stachys
Thalictrum
Tradescantia
""", cuts=(30, 70, 150, 280, 420))

add_question("nature-cactus", "Name a cactus or succulent", """
Cactus
Aloe vera
Jade plant
Agave
Prickly pear
Saguaro
Barrel cactus
Christmas cactus
Echeveria
Succulent
Peyote
San Pedro cactus
Barrel cactus
Golden barrel
Bunny ears cactus
Moon cactus
Star cactus
Bishop's cap
Old man cactus
Organ pipe cactus
Cholla
Jumping cholla
Fishhook cactus
Hedgehog cactus
Pincushion cactus
Feather cactus
Brain cactus
Rat tail cactus
Queen of the night
Dragon fruit cactus
Peruvian apple cactus
Totem pole cactus
Blue candle cactus
Fairy castle cactus
African milk tree
Crown of thorns
Pencil cactus
String of pearls
String of bananas
String of hearts
Burro's tail
Donkey tail
Panda plant
Zebra plant
Haworthia
Gasteria
Lithops
Living stone
Stone plant
Kalanchoe
Mother of thousands
Paddle plant
Flapjack
Desert rose
Adenium
Hens and chicks
Sempervivum
Aeonium
Crassula
Sedum
Ice plant
Ghost plant
Graptopetalum
Pachyphytum
Senecio
Agave americana
Century plant
Blue agave
Yucca
Joshua tree
Ocotillo
Euphorbia
Candelabra tree
Baseball plant
Living rock cactus
Ariocarpus
Astrophytum
Lophophora
Mammillaria
Gymnocalycium
Rebutia
Echinopsis
Ferocactus
Echinocactus
Opuntia
Cylindropuntia
Carnegiea
Pachycereus
Lophocereus
Stenocereus
Myrtillocactus
Hylocereus
Epiphyllum
Rhipsalis
Schlumbergera
Hatiora
Disocactus
Selenicereus
Stapelia
Carrion flower
Huernia
Hoodia
Lithops aucampiae
Lithops lesliei
Lithops optica
Conophytum
Pleiospilos
Fenestraria
Baby toes
Haworthia cooperi
Haworthia fasciata
Aloe aristata
Aloe brevifolia
Aloe ferox
Tiger aloe
Gasteria verrucosa
Echeveria elegans
Echeveria lilacina
Graptopetalum paraguayense
Pachyveria
Sedum morganianum
Sedum rubrotinctum
Crassula ovata
Crassula perforata
Kalanchoe tomentosa
Kalanchoe thyrsiflora
Senecio rowleyanus
Senecio radicans
""", cuts=(25, 60, 110, 200, 300))

add_question("nature-tree", "Name a type of tree", """
Oak
Pine
Maple
Birch
Willow
Apple tree
Cherry tree
Palm tree
Christmas tree
Baobab
Redwood
Sequoia
Cedar
Elm
Ash
Beech
Sycamore
Horse chestnut
Sweet chestnut
Hazel
Holly
Yew
Rowan
Hawthorn
Blackthorn
Elder
Alder
Poplar
Aspen
Lime tree
Linden
Walnut
Hickory
Magnolia
Olive tree
Fig tree
Lemon tree
Orange tree
Pear tree
Plum tree
Peach tree
Acacia
Banyan
Eucalyptus
Gum tree
Bamboo
Cypress
Juniper
Spruce
Fir
Larch
Douglas fir
Scots pine
Silver birch
Weeping willow
Cork oak
English oak
Sessile oak
Holm oak
Live oak
White oak
Red oak
Japanese maple
Sugar maple
Field maple
Norway maple
London plane
Plane tree
Tulip tree
Sweetgum
Monkey puzzle
Araucaria
Ginkgo
Maidenhair tree
Dogwood
Crab apple
Mulberry
Medlar
Quince
Damson
Sloe
Laburnum
Wisteria tree
Judas tree
Redbud
Catalpa
Paulownia
Tree of heaven
Ailanthus
Sumac
Smoke tree
Tamarisk
Mesquite
Palo verde
Joshua tree
Dragon tree
Frankincense tree
Myrrh tree
Sandalwood
Teak
Mahogany
Ebony
Rosewood
Balsa
Kapok
Rubber tree
Cacao tree
Coffee tree
Cinnamon tree
Clove tree
Nutmeg tree
Avocado tree
Mango tree
Papaya tree
Coconut palm
Date palm
Oil palm
Banana plant
Breadfruit
Jackfruit
Durian tree
Mangosteen tree
Lychee tree
Rambutan tree
Longan tree
Starfruit tree
Guava tree
Pomegranate tree
Persimmon tree
Loquat tree
Kumquat tree
Grapefruit tree
Tangerine tree
Lime tree
Bergamot tree
Neem tree
Bodhi tree
Peepal tree
Banyan fig
Strangler fig
Moreton Bay fig
Rubber fig
Kapok tree
Silk cotton tree
Flame tree
Jacaranda
Royal poinciana
African tulip tree
Frangipani
Ylang-ylang
Camphor tree
Bay laurel
Sassafras
Sweet bay
Southern magnolia
Star magnolia
Saucer magnolia
Cucumber tree
Bigleaf maple
Vine maple
Paper birch
River birch
Yellow birch
White birch
Grey alder
Italian alder
Black poplar
White poplar
Lombardy poplar
Balsam poplar
Cottonwood
Quaking aspen
Crack willow
Goat willow
Pussy willow
Osier
White willow
Bay willow
Almond tree
Apricot tree
Nectarine tree
Olive
Carob
Pistachio tree
Cashew tree
Macadamia tree
Pecan tree
Butternut
Black walnut
""", cuts=(35, 80, 170, 340, 520))

add_question("nature-grass", "Name a type of grass or grain", """
Wheat
Rice
Corn
Barley
Oats
Bamboo
Rye
Sugarcane
Lawn grass
Maize
Sorghum
Millet
Quinoa
Buckwheat
Spelt
Amaranth
Teff
Fonio
Wild rice
Bulrush
Pampas grass
Lemongrass
Kentucky bluegrass
Ryegrass
Fescue
Bermuda grass
Zoysia
Buffalo grass
Timothy grass
Meadow grass
Orchard grass
Switchgrass
Miscanthus
Elephant grass
Fountain grass
Feather reed grass
Blue fescue
Mondo grass
Black mondo grass
Sedge
Papyrus
Cattail
Reed
Common reed
Marram grass
Dune grass
Sea oats
Eelgrass
Seagrass
Turf grass
Bentgrass
St Augustine grass
Centipede grass
Bahia grass
Carpet grass
Crabgrass
Johnson grass
Foxtail
Barnyard grass
Goosegrass
Dallisgrass
Quackgrass
Couch grass
Wheatgrass
Durum wheat
Einkorn
Emmer
Khorasan wheat
Kamut
Triticale
Pearl millet
Finger millet
Foxtail millet
Proso millet
Barnyard millet
Little millet
Kodo millet
Teff grass
Canary grass
Job's tears
Adlay
Coix
Oat grass
Annual ryegrass
Perennial ryegrass
Italian ryegrass
Tall fescue
Fine fescue
Red fescue
Sheep fescue
Hard fescue
Creeping bent
Colonial bent
Velvet bent
Sweet vernal grass
Yorkshire fog
Cocksfoot
Meadow fescue
Crested dog's-tail
Annual meadow grass
Rough meadow grass
Smooth meadow grass
Wood meadow grass
Purple moor-grass
Molinia
Ribbon grass
Zebra grass
Silver grass
Chinese silver grass
Giant reed
Arundo donax
Vetiver
Citronella grass
Palmarosa
Lemon grass
""", cuts=(20, 45, 90, 160, 240))

add_question("sci-metal", "Name a metal or alloy", """
Gold
Silver
Iron
Copper
Bronze
Steel
Aluminium
Titanium
Tin
Lead
Platinum
Brass
Mercury
Zinc
Nickel
Cobalt
Chromium
Tungsten
Stainless steel
Pewter
Magnesium
Manganese
Uranium
Lithium
Sodium
Potassium
Calcium
Silicon
Palladium
Rhodium
Iridium
Osmium
Plutonium
Radium
Bismuth
Antimony
Arsenic
Cadmium
Gallium
Indium
Thallium
Vanadium
Molybdenum
Niobium
Tantalum
Zirconium
Hafnium
Rhenium
Ruthenium
Scandium
Yttrium
Beryllium
Strontium
Barium
Caesium
Rubidium
Francium
Actinium
Thorium
Protactinium
Neptunium
Americium
Curium
Berkelium
Californium
Einsteinium
Fermium
Mendelevium
Nobelium
Lawrencium
Rutherfordium
Dubnium
Seaborgium
Bohrium
Hassium
Meitnerium
Darmstadtium
Roentgenium
Copernicium
Nihonium
Flerovium
Moscovium
Livermorium
Cast iron
Wrought iron
Pig iron
Carbon steel
Tool steel
Alloy steel
Damascus steel
Mild steel
High-speed steel
Spring steel
Inconel
Monel
Hastelloy
Nichrome
Cupronickel
Electrum
Sterling silver
White gold
Rose gold
Solder
Babbitt
Duralumin
Magnalium
Alnico
Permalloy
Mu-metal
Invar
Constantan
Manganin
Gunmetal
Bell metal
Phosphor bronze
Aluminium bronze
Silicon bronze
Speculum metal
Type metal
Wood's metal
Rose's metal
Field's metal
Galinstan
Amalgam
Nitinol
Stellite
Elinvar
Fernico
Kovar
""", cuts=(30, 70, 140, 260, 400))

add_question("sci-unit", "Name a unit of measurement", """
Metre
Kilogram
Second
Litre
Mile
Kilometre
Celsius
Fahrenheit
Inch
Foot
Pound
Ounce
Gram
Centimetre
Millimetre
Gallon
Pint
Degree
Watt
Volt
Ampere
Hertz
Joule
Newton
Pascal
Kelvin
Mole
Candela
Lumen
Lux
Decibel
Calorie
Horsepower
Acre
Hectare
Tonne
Stone
Yard
Nautical mile
Knot
Bar
PSI
Byte
Bit
Pixel
Hertz
Megahertz
Gigahertz
Millilitre
Centilitre
Decilitre
Cubic metre
Cubic centimetre
Milligram
Microgram
Nanogram
Ton
Metric ton
Carat
Grain
Dram
Fluid ounce
Quart
Bushel
Peck
Gill
Tablespoon
Teaspoon
Cup
Fathom
Chain
Furlong
League
Rod
Perch
Pole
Hand
Cubit
Span
Light-year
Parsec
Astronomical unit
Angstrom
Micron
Nanometre
Picometre
Femtometre
Electronvolt
British thermal unit
Therm
Erg
Dyne
Poise
Stokes
Gauss
Tesla
Weber
Henry
Farad
Ohm
Siemens
Coulomb
Becquerel
Gray
Sievert
Katal
Radian
Steradian
Revolution
RPM
DPI
Baud
Bit per second
Megabyte
Gigabyte
Terabyte
Petabyte
Kilobyte
Kelvin degree
Rankine
Réaumur
Newton scale
Delisle
Smoot
Banana equivalent dose
Mickey
Beard-second
""", cuts=(30, 70, 140, 260, 400))

add_question("sci-car-part", "Name a part of a car", """
Engine
Wheel
Tyre
Brake
Steering wheel
Seat
Door
Window
Bonnet
Boot
Headlight
Wing mirror
Gearbox
Clutch
Accelerator
Exhaust
Bumper
Windscreen
Dashboard
Airbag
Radiator
Battery
Alternator
Suspension
Axle
Chassis
Fuel tank
Muffler
Catalytic converter
Seatbelt
Speedometer
Indicator
Wiper
Horn
Handbrake
Gear stick
Pedal
Ignition
Spark plug
Piston
Crankshaft
Camshaft
Cylinder
Turbocharger
Supercharger
Intercooler
Oil filter
Air filter
Fuel pump
Fuel injector
Carburettor
Distributor
Timing belt
Fan belt
Serpentine belt
Water pump
Thermostat
Coolant reservoir
Radiator fan
AC compressor
Condenser
Evaporator
Heater core
Blower motor
Fuse box
ECU
OBD port
ABS module
Brake pad
Brake disc
Brake caliper
Brake drum
Brake line
Master cylinder
Brake fluid reservoir
Shock absorber
Strut
Coil spring
Leaf spring
Control arm
Ball joint
Tie rod
Sway bar
CV joint
Drive shaft
Differential
Transmission
Torque converter
Flywheel
Clutch plate
Pressure plate
Release bearing
Gear selector
Shift linkage
Steering column
Steering rack
Power steering pump
Track rod
Hub
Wheel bearing
Lug nut
Alloy wheel
Spare tyre
Jack
Glove box
Centre console
Armrest
Cup holder
Sun visor
Rear view mirror
Door handle
Lock
Key fob
Immobiliser
Alarm
Tow bar
Roof rack
Aerial
Antenna
Spoiler
Diffuser
Splitter
Grille
Badge
Number plate
Fog light
Tail light
Brake light
Reverse light
Hazard lights
Sunroof
Moonroof
Convertible roof
Soft top
Hard top
Roll bar
""", cuts=(30, 70, 150, 280, 420))

add_question("sci-muscle", "Name a human muscle", """
Biceps
Triceps
Abs
Quadriceps
Hamstrings
Glutes
Calf
Pectorals
Deltoids
Trapezius
Latissimus dorsi
Obliques
Forearm muscles
Hip flexors
Groin
Abdominals
Rectus abdominis
Pectoralis major
Pectoralis minor
Biceps brachii
Triceps brachii
Deltoid
Trapezius muscle
Latissimus dorsi
Rhomboid
Erector spinae
Serratus anterior
External oblique
Internal oblique
Transverse abdominis
Gluteus maximus
Gluteus medius
Gluteus minimus
Quadriceps femoris
Rectus femoris
Vastus lateralis
Vastus medialis
Vastus intermedius
Hamstring
Biceps femoris
Semitendinosus
Semimembranosus
Gastrocnemius
Soleus
Tibialis anterior
Achilles tendon
Sartorius
Gracilis
Adductor longus
Adductor magnus
Adductor brevis
Pectineus
Iliopsoas
Psoas major
Iliacus
Tensor fasciae latae
Piriformis
Quadratus lumborum
Multifidus
Rotator cuff
Supraspinatus
Infraspinatus
Teres minor
Subscapularis
Teres major
Levator scapulae
Brachialis
Brachioradialis
Pronator teres
Supinator
Flexor carpi radialis
Flexor carpi ulnaris
Extensor carpi radialis
Extensor carpi ulnaris
Palmaris longus
Flexor digitorum
Extensor digitorum
Thenar muscles
Hypothenar muscles
Interossei
Lumbricals
Diaphragm
Intercostal muscles
Sternocleidomastoid
Scalenes
Masseter
Temporalis
Orbicularis oculi
Orbicularis oris
Buccinator
Frontalis
Occipitalis
Platysma
Zygomaticus
Mentalis
Risorius
Levator labii
Depressor anguli oris
Nasalis
Procerus
Corrugator supercilii
Tongue muscles
Genioglossus
Styloglossus
Hyoglossus
Palatoglossus
Pharyngeal muscles
Laryngeal muscles
Pelvic floor
Levator ani
Coccygeus
Bulbospongiosus
Ischiocavernosus
Sphincter urethrae
External anal sphincter
Internal anal sphincter
Cremaster
Detrusor
""", cuts=(20, 50, 100, 180, 280))

add_question("sci-cloud", "Name a type of cloud", """
Cumulus
Stratus
Cirrus
Cumulonimbus
Nimbostratus
Fog
Storm cloud
Thundercloud
Altocumulus
Altostratus
Stratocumulus
Cirrocumulus
Cirrostratus
Contrail
Lenticular cloud
Mammatus
Noctilucent cloud
Nacreous cloud
Asperitas
Kelvin-Helmholtz cloud
Roll cloud
Shelf cloud
Wall cloud
Funnel cloud
Pyrocumulus
Flammagenitus
Cumulus humilis
Cumulus mediocris
Cumulus congestus
Cumulonimbus calvus
Cumulonimbus capillatus
Cumulonimbus incus
Stratus fractus
Stratus nebulosus
Stratocumulus stratiformis
Stratocumulus lenticularis
Stratocumulus castellanus
Altocumulus lenticularis
Altocumulus castellanus
Altocumulus floccus
Altocumulus stratiformis
Altostratus undulatus
Cirrus fibratus
Cirrus uncinus
Cirrus spissatus
Cirrus castellanus
Cirrus floccus
Cirrostratus fibratus
Cirrostratus nebulosus
Cirrocumulus stratiformis
Cirrocumulus lenticularis
Cirrocumulus castellanus
Cirrocumulus floccus
Nimbostratus pannus
Virga
Fallstreak hole
Hole punch cloud
Morning glory cloud
Arcus cloud
Actinoform cloud
Banner cloud
Pileus
Velum
Pannus
Praecipitatio
Incus
Murus
Cauda
Flumen
Tuba
Asperitas cloud
Volutus
Cavum
Fluctus
Homogenitus
Homomutatus
Silvagenitus
Cataractagenitus
Fractus
Humilis
Mediocris
Congestus
Calvus
Capillatus
Spissatus
Castellanus
Floccus
Stratiformis
Nebulosus
Lenticularis
Fibratus
Uncinus
Radiatus
Vertebratus
Lacunosus
Duplicatus
Translucidus
Perlucidus
Opacus
Undulatus
""", cuts=(10, 20, 40, 70, 100))

add_question("sci-programming-concept", "Name a programming concept or term", """
Variable
Function
Loop
Array
Bug
Algorithm
Class
Object
String
Boolean
Integer
If statement
For loop
While loop
API
Database
Compiler
Debugging
Git
Recursion
Inheritance
Encapsulation
Polymorphism
Abstraction
Interface
Module
Library
Framework
Package
Dependency
Repository
Branch
Commit
Merge
Pull request
Stack
Queue
Hash table
Dictionary
Linked list
Tree
Binary tree
Graph
Pointer
Reference
Memory leak
Garbage collection
Thread
Process
Concurrency
Parallelism
Asynchronous
Synchronous
Callback
Promise
Async await
Closure
Lambda
Higher-order function
Pure function
Side effect
Immutability
Mutable
Data type
Float
Double
Char
Null
Undefined
Exception
Try catch
Throw
Error handling
Unit test
Integration test
TDD
CI CD
DevOps
Frontend
Backend
Full stack
REST
GraphQL
JSON
XML
YAML
HTTP
HTTPS
TCP
UDP
IP
DNS
URL
URI
SSL
TLS
SSH
OAuth
JWT
Token
Cookie
Session
Cache
CDN
Load balancer
Microservice
Monolith
Serverless
Container
Docker
Kubernetes
Virtual machine
Linux
Shell
Terminal
CLI
GUI
IDE
Text editor
Syntax
Semantics
Runtime
Compile time
Interpreter
Bytecode
Machine code
Assembly
Source code
Open source
Version control
Refactoring
Code review
Pair programming
Agile
Scrum
Sprint
Kanban
Waterfall
Pseudocode
Flowchart
UML
Design pattern
Singleton
Factory
Observer
MVC
MVVM
ORM
SQL
NoSQL
Index
Query
Schema
Migration
Primary key
Foreign key
Normalization
ACID
Transaction
Deadlock
Race condition
Mutex
Semaphore
Big O notation
Time complexity
Space complexity
Binary search
Sorting
Quicksort
Mergesort
Bubble sort
Heap
Dynamic programming
Greedy algorithm
Machine learning
Neural network
Artificial intelligence
API endpoint
Webhook
Middleware
Regex
Regular expression
""", cuts=(35, 80, 160, 300, 450))

add_question("sci-fabric", "Name a type of fabric or textile", """
Cotton
Wool
Silk
Denim
Leather
Polyester
Linen
Velvet
Nylon
Cashmere
Suede
Fleece
Tweed
Satin
Corduroy
Chiffon
Lace
Canvas
Jersey
Spandex
Lycra
Elastane
Acrylic
Rayon
Viscose
Modal
Tencel
Bamboo fabric
Hemp
Jute
Burlap
Hessian
Muslin
Calico
Flannel
Felt
Gingham
Houndstooth
Herringbone
Tartan
Plaid
Seersucker
Poplin
Chambray
Twill
Gabardine
Organza
Tulle
Netting
Mesh
Brocade
Damask
Jacquard
Tapestry
Batik
Ikat
Paisley
Toile
Crepe
Georgette
Voile
Batiste
Lawn
Cambric
Percale
Sateen
Oxford cloth
Broadcloth
Chenille
Boucle
Terry cloth
Towelling
Microfibre
Neoprene
Gore-Tex
Ripstop
Taffeta
Moiré
Dupioni
Shantung
Charmeuse
Crepe de chine
Mikado
Faille
Grosgrain
Organza silk
Raw silk
Mulberry silk
Tussar silk
Eri silk
Muga silk
Angora
Mohair
Alpaca
Llama wool
Camel hair
Vicuna
Qiviut
Merino wool
Shetland wool
Lambswool
Melton
Boiled wool
Felted wool
Worsted
Gabardine wool
Bouclé wool
Donegal tweed
Harris tweed
Waxed cotton
Oilskin
Moleskin
Velour
Velveteen
Crushed velvet
Faux fur
Sherpa
Shearling
Suede leather
Patent leather
Nubuck
Full-grain leather
Top-grain leather
Bonded leather
Faux leather
Pleather
Vegan leather
PU leather
PVC
Vinyl
Oilcloth
Tarpaulin
Kevlar
Nomex
Spandex blend
Jersey knit
Rib knit
Interlock
Ponte
Double knit
French terry
Sweatshirt fleece
Polar fleece
Microfleece
Sherpa fleece
""", cuts=(30, 70, 140, 260, 400))

add_question("garden-tool", "Name a tool used in gardening", """
Spade
Rake
Trowel
Hoe
Watering can
Lawn mower
Secateurs
Pruning shears
Fork
Wheelbarrow
Shovel
Hose
Shears
Hedge trimmer
Strimmer
Chainsaw
Leaf blower
Dibber
Garden fork
Hand fork
Loppers
Pruning saw
Axe
Mattock
Pickaxe
Scythe
Sickle
Billhook
Edging shears
Grass shears
Lawn edger
Scarifier
Aerator
Roller
Sprinkler
Hose reel
Spray bottle
Mister
Pressure sprayer
Watering wand
Soaker hose
Drip irrigation
Compost bin
Incinerator
Garden shredder
Chipper
Cultivator
Rotavator
Tiller
Plough
Seed drill
Bulb planter
Dibber
Seed tray
Propagator
Cold frame
Greenhouse
Cloches
Plant labels
Twine
Garden line
Kneeling pad
Garden kneeler
Wheelbarrow
Garden cart
Trug
Bucket
Pot
Planter
Hanging basket
Window box
Trellis
Obelisk
Plant support
Cane
Stake
Garden netting
Fleece
Mulch mat
Weed membrane
Landscape fabric
Soil sieve
Riddle
pH tester
Moisture meter
Thermometer
Rain gauge
Garden gloves
Wellington boots
Sun hat
Kneeler
Garden bench
Potting bench
Compost aerator
Manure fork
Bulldog fork
Border fork
Digging fork
Border spade
Digging spade
Lawn rake
Leaf rake
Spring-tine rake
Soil rake
Dutch hoe
Draw hoe
Onion hoe
Oscillating hoe
Stirrup hoe
Warren hoe
Hori hori
Soil knife
Pruning knife
Grafting knife
Budding knife
Multi-tool
Garden scissors
Flower snips
Harvesting knife
Sickle
Grass hook
Long-handled shears
Topiary shears
Pole pruner
Pole saw
Tree lopper
Anvil loppers
Bypass loppers
Ratchet loppers
Bypass secateurs
Anvil secateurs
Snips
Deadheading snips
""", cuts=(25, 60, 120, 220, 340))

add_question("misc-knot", "Name a type of knot", """
Reef knot
Bowline
Granny knot
Slipknot
Figure of eight
Clove hitch
Shoelace knot
Double knot
Noose
Overhand knot
Sheet bend
Square knot
Half hitch
Two half hitches
Timber hitch
Taut-line hitch
Fisherman's knot
Double fisherman's knot
Water knot
Carrick bend
Sheepshank
Monkey's fist
Turk's head
Alpine butterfly
Bowline on a bight
Running bowline
French bowline
Spanish bowline
Triple bowline
Figure-eight loop
Figure-eight follow through
Figure-eight bend
Stevedore knot
Stopper knot
Ashley's stopper knot
Barrel knot
Blood knot
Surgeon's knot
Surgeon's loop
Palomar knot
Improved clinch knot
Uni knot
Trilene knot
Snell knot
Nail knot
Arbor knot
Bimini twist
Albright knot
FG knot
PR knot
Dropper loop
Perfection loop
Klemheist knot
Prusik knot
Bachmann knot
Distel hitch
Blake's hitch
Cow hitch
Lark's head
Girth hitch
Constrictor knot
Strangle knot
Miller's knot
Packer's knot
Bottle sling
Jug sling
Barrel hitch
Barrel sling
Handcuff knot
Fireman's chair knot
Tom fool's knot
Trucker's hitch
Versatackle
Zeppelin bend
Hunter's bend
Ashley's bend
Butterfly bend
Beer knot
Lineman's loop
Alpine coil
Butterfly coil
Chain sinnet
Monkey chain
Daisy chain
Crown knot
Wall knot
Matthew Walker knot
Diamond knot
Sailor's knife lanyard knot
Thief knot
Cat's paw
Anchor bend
Rolling hitch
Icicle hitch
Cleat hitch
Pile hitch
Round turn and two half hitches
Buntline hitch
Highwayman's hitch
Mooring hitch
Slipped buntline hitch
""", cuts=(20, 50, 100, 170, 250))


add_question("film-bond-villain", "Name a James Bond villain or actor", """
James Bond
Daniel Craig
Sean Connery
Pierce Brosnan
Roger Moore
Goldfinger
Jaws
Blofeld
Le Chiffre
Oddjob
Dr No
Javier Bardem
Mads Mikkelsen
Christoph Waltz
Rami Malek
Timothy Dalton
George Lazenby
Alec Trevelyan
Xenia Onatopp
Max Zorin
Scaramanga
Francisco Scaramanga
Rosa Klebb
Emilio Largo
Hugo Drax
Karl Stromberg
Kamal Khan
Elliot Carver
Elektra King
Raoul Silva
Dominic Greene
Mr White
General Orlov
Aris Kristatos
Franz Sanchez
Brad Whitaker
Necros
Georgi Koskov
May Day
Mr Kil
Nick Nack
Tee Hee
Solitaire
Sheriff J W Pepper
Baron Samedi
Jinx
Wai Lin
Vesper Lynd
Camille Montes
Madeleine Swann
Paloma
Nomi
M
Q
Miss Moneypenny
Felix Leiter
Bill Tanner
Valdo Obruchev
Primo
Safin
Lyutsifer Safin
Dr Kananga
Mr Big
Whisper
Dario
Milton Krest
Stamper
Xenia Onatopp
General Ourumov
Boris Grishenko
Valentin Zukovsky
Henry Gupta
Mr Stamper
Gabor
Renard
Davidov
Colonel Moon
Gustav Graves
Miranda Frost
Zao
Vlad
Mr Hinx
Cigar Girl
""", cuts=(15, 35, 70, 120, 170))

add_question("music-country", "Name a country music artist", """
Johnny Cash
Dolly Parton
Taylor Swift
Luke Combs
Morgan Wallen
Shania Twain
Kenny Rogers
Willie Nelson
Garth Brooks
Chris Stapleton
Blake Shelton
Carrie Underwood
Tim McGraw
Faith Hill
Keith Urban
Kacey Musgraves
John Denver
Patsy Cline
Glen Campbell
Reba McEntire
Zach Bryan
Jelly Roll
Lainey Wilson
Luke Bryan
Jason Aldean
Kane Brown
George Strait
Alan Jackson
Brooks and Dunn
Brad Paisley
Dierks Bentley
Eric Church
Miranda Lambert
Maren Morris
The Chicks
Dixie Chicks
Sheryl Crow
Loretta Lynn
Tammy Wynette
June Carter Cash
Hank Williams
Hank Williams Jr
Merle Haggard
Waylon Jennings
Kris Kristofferson
Townes Van Zandt
Emmylou Harris
Gram Parsons
Dwight Yoakam
Randy Travis
Vince Gill
Travis Tritt
Clint Black
Billy Ray Cyrus
Miley Cyrus
LeAnn Rimes
Martina McBride
Trisha Yearwood
Wynonna Judd
The Judds
Naomi Judd
Alabama
Rascal Flatts
Lady A
Lady Antebellum
Little Big Town
Zac Brown Band
Florida Georgia Line
Old Dominion
Thomas Rhett
Sam Hunt
Dan + Shay
Maddie and Tae
Kelsea Ballerini
Carly Pearce
Ashley McBryde
Gabby Barrett
Ingrid Andress
Scotty McCreery
Lauren Alaina
Chris Young
Dustin Lynch
Cole Swindell
Jordan Davis
Riley Green
Parker McCollum
Bailey Zimmerman
Cody Johnson
Tyler Childers
Sturgill Simpson
Colter Wall
Orville Peck
Charley Crockett
Sierra Ferrell
Billy Strings
Molly Tuttle
Tyler Hubbard
Brian Kelley
Kip Moore
Brantley Gilbert
Lee Brice
Jimmie Allen
Ernest
Hardy
Warren Zeiders
Megan Moroney
Hailey Whitters
Priscilla Block
Tenille Arts
Runaway June
""", cuts=(25, 60, 120, 220, 340))

add_question("music-rock-song", "Name a famous rock or metal song", """
Bohemian Rhapsody
Stairway to Heaven
Smells Like Teen Spirit
Back in Black
Sweet Child O' Mine
Hotel California
Enter Sandman
Livin' on a Prayer
Don't Stop Believin'
Smoke on the Water
Wonderwall
Nothing Else Matters
Highway to Hell
Paranoid
Iron Man
Whole Lotta Love
Born to Run
Purple Haze
We Will Rock You
Another Brick in the Wall
Comfortably Numb
Dream On
November Rain
Paint It Black
Sweet Home Alabama
Free Bird
Mr Brightside
Seven Nation Army
American Idiot
Basket Case
Californication
Under the Bridge
Chop Suey
In the End
Numb
Bring Me to Life
Welcome to the Black Parade
All the Small Things
Everlong
The Pretender
Best of You
Learn to Fly
My Hero
Times Like These
Monkey Wrench
Break Stuff
Nookie
Bodies
Killing in the Name
Bulls on Parade
Testify
Guerrilla Radio
Duality
Before I Forget
Psychosocial
Master of Puppets
One
Fade to Black
Creeping Death
For Whom the Bell Tolls
The Unforgiven
Sad but True
Raining Blood
Angel of Death
War Ensemble
Ace of Spades
Overkill
Holy Wars
Symphony of Destruction
Peace Sells
Hallowed Be Thy Name
The Trooper
Run to the Hills
Fear of the Dark
Number of the Beast
Breaking the Law
Painkiller
You've Got Another Thing Comin'
Crazy Train
Mr Crowley
Bark at the Moon
War Pigs
Black Sabbath
Iron Man
Heaven and Hell
Rock You Like a Hurricane
Wind of Change
The Final Countdown
Eye of the Tiger
Africa
Jump
Panama
Hot for Teacher
Pour Some Sugar on Me
Photograph
Hysteria
Rock of Ages
Come As You Are
Lithium
Heart-Shaped Box
All Apologies
Black Hole Sun
Alive
Jeremy
Even Flow
Man in the Box
Rooster
Would?
Plush
Interstate Love Song
Creep
Karma Police
No Surprises
Paranoid Android
Zombie
Linger
Bitter Sweet Symphony
Song 2
Parklife
Common People
Don't Look Back in Anger
Champagne Supernova
Live Forever
""", cuts=(30, 70, 150, 300, 460))

add_question("sport-basketball", "Name a basketball player", """
Michael Jordan
LeBron James
Kobe Bryant
Stephen Curry
Shaquille O'Neal
Magic Johnson
Larry Bird
Kevin Durant
Giannis Antetokounmpo
Luka Doncic
Nikola Jokic
Tim Duncan
Kareem Abdul-Jabbar
Wilt Chamberlain
Allen Iverson
Dwyane Wade
Charles Barkley
Hakeem Olajuwon
Scottie Pippen
Dirk Nowitzki
Jayson Tatum
Joel Embiid
Damian Lillard
Kyrie Irving
James Harden
Russell Westbrook
Chris Paul
Anthony Davis
Kawhi Leonard
Paul George
Jimmy Butler
Carmelo Anthony
Vince Carter
Tracy McGrady
Ray Allen
Kevin Garnett
Paul Pierce
Dwight Howard
Steve Nash
Jason Kidd
Penny Hardaway
Grant Hill
Dennis Rodman
Isiah Thomas
John Stockton
Karl Malone
David Robinson
Patrick Ewing
Clyde Drexler
Julius Erving
Bill Russell
Oscar Robertson
Jerry West
Elgin Baylor
Bob Cousy
George Mikan
Moses Malone
Dominique Wilkins
Pistol Pete Maravich
Rick Barry
Walt Frazier
Reggie Miller
Manu Ginobili
Tony Parker
Pau Gasol
Yao Ming
Dikembe Mutombo
Alonzo Mourning
Ben Wallace
Chris Webber
Rasheed Wallace
Chauncey Billups
Gary Payton
Shawn Kemp
Latrell Sprewell
Amar'e Stoudemire
Derrick Rose
Blake Griffin
DeMarcus Cousins
Draymond Green
Klay Thompson
Ja Morant
Zion Williamson
Anthony Edwards
Tyrese Haliburton
Devin Booker
Donovan Mitchell
Trae Young
LaMelo Ball
Shai Gilgeous-Alexander
Victor Wembanyama
Chet Holmgren
Paolo Banchero
Bam Adebayo
Jaylen Brown
Jrue Holiday
Khris Middleton
Brook Lopez
DeMar DeRozan
Zach LaVine
Karl-Anthony Towns
Rudy Gobert
Jalen Brunson
Tyrese Maxey
Domantas Sabonis
De'Aaron Fox
Pascal Siakam
Fred VanVleet
OG Anunoby
Mikal Bridges
Jaren Jackson Jr
Brandon Ingram
CJ McCollum
Jamal Murray
Aaron Gordon
Michael Porter Jr
Kristaps Porzingis
Al Horford
Marcus Smart
Julius Randle
RJ Barrett
Cade Cunningham
Scottie Barnes
Franz Wagner
Paolo Banchero
Evan Mobley
Alperen Sengun
Walker Kessler
Lauri Markkanen
Andrew Wiggins
Jordan Poole
Tyler Herro
Desmond Bane
Jalen Williams
Josh Giddey
Coby White
Nikola Vucevic
Deandre Ayton
Bradley Beal
Kyle Lowry
Kevin Love
Andre Iguodala
Serge Ibaka
Marc Gasol
Joakim Noah
Rajon Rondo
Joe Johnson
Zach Randolph
Metta World Peace
Ron Artest
Peja Stojakovic
Vlade Divac
Andrei Kirilenko
Detlef Schrempf
Toni Kukoc
Drazen Petrovic
Arvydas Sabonis
Sarunas Marciulionis
Tony Kukoc
Dino Radja
Rik Smits
Luc Longley
Bill Laimbeer
Robert Parish
Kevin McHale
Bob McAdoo
James Worthy
Wes Unseld
Elvin Hayes
Nate Archibald
Dave Cowens
Sam Jones
Klay Thompson
""", cuts=(35, 90, 180, 350, 550))

add_question("sport-cricket", "Name a cricket player", """
Sachin Tendulkar
Virat Kohli
MS Dhoni
Don Bradman
Shane Warne
Ben Stokes
Joe Root
James Anderson
Brian Lara
Viv Richards
Ricky Ponting
Jacques Kallis
Wasim Akram
Imran Khan
Kapil Dev
AB de Villiers
Steve Smith
Pat Cummins
Kane Williamson
Chris Gayle
Jofra Archer
Stuart Broad
Alastair Cook
Andrew Flintoff
Kevin Pietersen
Ian Botham
Geoffrey Boycott
Glenn McGrath
Adam Gilchrist
Brett Lee
Mitchell Starc
David Warner
Muttiah Muralitharan
Kumar Sangakkara
Mahela Jayawardene
Lasith Malinga
Babar Azam
Shaheen Afridi
Shahid Afridi
Shoaib Akhtar
Javed Miandad
Waqar Younis
Inzamam-ul-Haq
Younis Khan
Misbah-ul-Haq
Rohit Sharma
Jasprit Bumrah
Ravindra Jadeja
Ravichandran Ashwin
Rahul Dravid
Sourav Ganguly
Virender Sehwag
Anil Kumble
Harbhajan Singh
Yuvraj Singh
Zaheer Khan
Sunil Gavaskar
Hardik Pandya
KL Rahul
Rishabh Pant
Shubman Gill
Suryakumar Yadav
Mohammed Shami
Mohammed Siraj
Kuldeep Yadav
Rashid Khan
Mujeeb Ur Rahman
Trent Boult
Tim Southee
Ross Taylor
Brendon McCullum
Martin Crowe
Richard Hadlee
Daniel Vettori
Kagiso Rabada
Dale Steyn
AB de Villiers
Faf du Plessis
Quinton de Kock
Hashim Amla
Graeme Smith
Shaun Pollock
Allan Donald
Makhaya Ntini
Jonty Rhodes
Jos Buttler
Jonny Bairstow
Harry Brook
Moeen Ali
Adil Rashid
Mark Wood
Chris Woakes
Liam Livingstone
Sam Curran
Zak Crawley
Ollie Pope
Ben Duckett
Graeme Swann
Monty Panesar
Michael Vaughan
Nasser Hussain
Alec Stewart
Graham Gooch
David Gower
Ian Bell
Paul Collingwood
Marcus Trescothick
Eoin Morgan
Jason Roy
Jos Buttler
Joss Hazlewood
Josh Hazlewood
Nathan Lyon
Usman Khawaja
Marnus Labuschagne
Travis Head
Mitchell Marsh
Glenn Maxwell
Cameron Green
Alex Carey
Matthew Hayden
Justin Langer
Damien Martyn
Michael Clarke
Mark Waugh
Steve Waugh
Shane Watson
Michael Hussey
Mike Hussey
Mitchell Johnson
Ryan Harris
Peter Siddle
Jason Gillespie
Dennis Lillee
Jeff Thomson
Allan Border
Richie Benaud
Clive Lloyd
Garfield Sobers
Curtly Ambrose
Courtney Walsh
Malcolm Marshall
Michael Holding
Joel Garner
Andy Roberts
Gordon Greenidge
Desmond Haynes
Shivnarine Chanderpaul
Ramnaresh Sarwan
Carl Hooper
Darren Sammy
Kieron Pollard
Andre Russell
Dwayne Bravo
Sunil Narine
Nicholas Pooran
Shai Hope
Jason Holder
Kemar Roach
Alzarri Joseph
Tamim Iqbal
Shakib Al Hasan
Mushfiqur Rahim
Mustafizur Rahman
Mashrafe Mortaza
Taskin Ahmed
Angelo Mathews
Dimuth Karunaratne
Dinesh Chandimal
Kusal Mendis
Wanindu Hasaranga
Thisara Perera
Sanath Jayasuriya
Arjuna Ranatunga
Tillakaratne Dilshan
""", cuts=(35, 90, 180, 350, 540))

add_question("sport-wrestler", "Name a WWE or wrestling star", """
The Rock
John Cena
Hulk Hogan
Stone Cold Steve Austin
Undertaker
Roman Reigns
Triple H
Randy Orton
Brock Lesnar
Rey Mysterio
Shawn Michaels
Bret Hart
Ric Flair
Andre the Giant
CM Punk
Seth Rollins
Becky Lynch
Charlotte Flair
Ronda Rousey
Logan Paul
Big Show
Kane
Mick Foley
Mankind
Chris Jericho
Edge
Batista
Eddie Guerrero
Kurt Angle
AJ Styles
Cody Rhodes
Drew McIntyre
Gunther
Jey Uso
Jimmy Uso
Solo Sikoa
LA Knight
Sami Zayn
Kevin Owens
Rhea Ripley
Bianca Belair
Bayley
Asuka
Iyo Sky
Dominik Mysterio
Damian Priest
Finn Balor
JD McDonagh
Sheamus
The Miz
Kofi Kingston
Xavier Woods
Big E
Braun Strowman
Bray Wyatt
Dean Ambrose
Jon Moxley
Daniel Bryan
Bryan Danielson
Jeff Hardy
Matt Hardy
The Hardy Boyz
Dudley Boyz
Bubba Ray Dudley
D-Von Dudley
Christian
Rob Van Dam
Booker T
Goldberg
Sting
Macho Man Randy Savage
Ultimate Warrior
Jake The Snake Roberts
Rowdy Roddy Piper
Mr Perfect
Razor Ramon
Scott Hall
Kevin Nash
Diesel
Lex Luger
Yokozuna
Ted DiBiase
Million Dollar Man
Sgt Slaughter
Iron Sheik
Nikolai Volkoff
British Bulldog
Owen Hart
Jim Neidhart
Honky Tonk Man
Greg Valentine
Brutus Beefcake
Junkyard Dog
Dusty Rhodes
Big Boss Man
Earthquake
Typhoon
Rikishi
Umaga
Vader
Bam Bam Bigelow
King Kong Bundy
Paul Bearer
Mr Fuji
Bobby Heenan
Paul Heyman
William Regal
Sheamus
Wade Barrett
Bad News Barrett
Alberto Del Rio
Cesaro
Claudio Castagnoli
PAC
Neville
Dolph Ziggler
Zack Ryder
Matt Cardona
Carmella
Alexa Bliss
Nikki Bella
Brie Bella
Trish Stratus
Lita
Chyna
Beth Phoenix
Mickie James
Nia Jax
Shayna Baszler
Tiffany Stratton
Liv Morgan
Raquel Rodriguez
Jade Cargill
Naomi
Chelsea Green
Piper Niven
Zelina Vega
""", cuts=(30, 70, 140, 280, 420))

add_question("sport-f1-team", "Name a Formula 1 team or constructor", """
Ferrari
Mercedes
Red Bull Racing
McLaren
Williams
Aston Martin
Alpine
Haas
AlphaTauri
Alfa Romeo
Lotus
Renault
Benetton
Jordan
Sauber
Toro Rosso
Racing Point
Force India
Minardi
Brabham
Tyrrell
Ligier
BAR
Honda
Toyota
BMW Sauber
Jaguar
Stewart
Arrows
Footwork
March
BRM
Cooper
Maserati
Vanwall
Matra
Shadow
Hesketh
Surtees
Penske
Wolf
Fittipaldi
ATS
Osella
Zakspeed
Dallara
Lola
Larrousse
Coloni
AGS
EuroBrun
Rial
Onyx
Leyton House
Fondmetal
Andrea Moda
Simtek
Pacific
Forti
Venturi
Prost
Super Aguri
Spyker
Midland
Manor
HRT
Caterham
Virgin Racing
Marussia
Brawn GP
Mercedes GP
Racing Bulls
RB
Visa Cash App RB
Kick Sauber
Stake F1 Team
Alfa Romeo Racing
Alpha Tauri
Scuderia Toro Rosso
Red Bull
Force India
Sahara Force India
Racing Point Force India
Aston Martin Racing
Renault F1 Team
Lotus F1 Team
Lotus Renault GP
Renault Sport F1
Alpine F1 Team
McLaren F1 Team
McLaren Mercedes
McLaren Honda
Williams Racing
Williams Martini Racing
Williams Mercedes
Haas F1 Team
Scuderia Ferrari
Mercedes-AMG Petronas
Oracle Red Bull Racing
Cooper Climax
BRM P57
Lotus Climax
Tyrrell Ford
Brabham Ford
McLaren Ford
Ferrari V12
Williams Honda
Williams Renault
Benetton Ford
Benetton Renault
Red Bull Renault
Mercedes AMG
""", cuts=(15, 35, 70, 120, 180))

add_question("sport-racehorse", "Name a famous racehorse", """
Red Rum
Shergar
Frankel
Secretariat
Seabiscuit
Black Beauty
Desert Orchid
Kauto Star
Arkle
Best Mate
Tiger Roll
Sprinter Sacre
Golden Miller
Nijinsky
Sea The Stars
Enable
Stradivarius
Galileo
Phar Lap
Man o' War
Citation
Seattle Slew
Affirmed
American Pharoah
Justify
Winx
Black Caviar
Makybe Diva
Yeats
Istabraq
Hurricane Fly
Faugheen
Annie Power
Honeysuckle
Denman
Altior
Native Dancer
War Admiral
Whirlaway
Count Fleet
Assault
Omaha
Gallant Fox
Sir Barton
Zenyatta
Rachel Alexandra
Ruffian
Smarty Jones
Funny Cide
California Chrome
Big Brown
I'll Have Another
Barbaro
Spectacular Bid
Sunday Silence
Cigar
Northern Dancer
Dancing Brave
Mill Reef
Brigadier Gerard
Shergar
Dubai Millennium
Montjeu
High Chaparral
Rock of Gibraltar
Giant's Causeway
Daylami
Fantastic Light
Singspiel
Lammtarra
Generous
Reference Point
Dancing Brave
Troy
Alleged
The Minstrel
Grundy
Bustino
Dahlia
Allez France
Ribot
Sea Bird
Vaguely Noble
Exterminator
Kelso
Forego
John Henry
Dr Fager
Buckpasser
Damascus
Bold Ruler
Nashua
Swaps
Tom Fool
Riva Ridge
Canonero II
Foolish Pleasure
Genuine Risk
Winning Colors
Go For Wand
Personal Ensign
Lady's Secret
Desert Stormer
Silver Charm
Real Quiet
Charismatic
War Emblem
Mine That Bird
Animal Kingdom
Orb
Nyquist
Exaggerator
Always Dreaming
Country House
Maximum Security
Authentic
Tiz the Law
Mandaloun
Medina Spirit
Rich Strike
Mystik Dan
Dawn Approach
Kingman
Baaeed
Equinox
Auguste Rodin
City of Troy
""", cuts=(25, 55, 100, 180, 260))


add_question("world-currency", "Name a world currency", """
Dollar
Euro
Pound
Yen
Franc
Rupee
Peso
Won
Yuan
Renminbi
Rouble
Ruble
Krone
Krona
Lira
Real
Rand
Baht
Ringgit
Rupiah
Dirham
Riyal
Shekel
Dinar
Zloty
Forint
Koruna
Leu
Lev
Hryvnia
Tenge
Dong
Kip
Riel
Kyat
Taka
Ngultrum
Rufiyaa
Afghani
Somoni
Manat
Lari
Dram
Tugrik
Pataca
New Taiwan Dollar
Hong Kong Dollar
Singapore Dollar
Australian Dollar
New Zealand Dollar
Canadian Dollar
US Dollar
Swiss Franc
Swedish Krona
Norwegian Krone
Danish Krone
Icelandic Krona
Czech Koruna
Polish Zloty
Hungarian Forint
Romanian Leu
Bulgarian Lev
Croatian Kuna
Serbian Dinar
Macedonian Denar
Bosnia Convertible Mark
Albanian Lek
Turkish Lira
Israeli New Shekel
UAE Dirham
Saudi Riyal
Qatari Riyal
Kuwaiti Dinar
Bahraini Dinar
Omani Rial
Jordanian Dinar
Lebanese Pound
Egyptian Pound
Moroccan Dirham
Tunisian Dinar
Algerian Dinar
Libyan Dinar
South African Rand
Nigerian Naira
Ghanaian Cedi
Kenyan Shilling
Ugandan Shilling
Tanzanian Shilling
Ethiopian Birr
Rwandan Franc
CFA Franc
West African CFA Franc
Central African CFA Franc
Congolese Franc
Zambian Kwacha
Malawian Kwacha
Mozambican Metical
Botswana Pula
Namibian Dollar
Mauritian Rupee
Seychellois Rupee
Indian Rupee
Pakistani Rupee
Sri Lankan Rupee
Nepalese Rupee
Bangladeshi Taka
Bhutanese Ngultrum
Maldivian Rufiyaa
Chinese Yuan
Japanese Yen
South Korean Won
North Korean Won
Thai Baht
Vietnamese Dong
Malaysian Ringgit
Indonesian Rupiah
Philippine Peso
Cambodian Riel
Lao Kip
Myanmar Kyat
Brunei Dollar
Mongolian Tugrik
Kazakhstani Tenge
Uzbekistani Som
Turkmenistani Manat
Kyrgyzstani Som
Tajikistani Somoni
Azerbaijani Manat
Georgian Lari
Armenian Dram
Mexican Peso
Brazilian Real
Argentine Peso
Chilean Peso
Colombian Peso
Peruvian Sol
Bolivian Boliviano
Paraguayan Guarani
Uruguayan Peso
Venezuelan Bolivar
Guyanese Dollar
Surinamese Dollar
Panamanian Balboa
Costa Rican Colon
Guatemalan Quetzal
Honduran Lempira
Nicaraguan Cordoba
Belize Dollar
Jamaican Dollar
Cuban Peso
Dominican Peso
Haitian Gourde
Bahamian Dollar
Barbadian Dollar
East Caribbean Dollar
Trinidad and Tobago Dollar
Bermudian Dollar
Cayman Islands Dollar
Aruban Florin
Netherlands Antillean Guilder
CFP Franc
Fijian Dollar
Samoan Tala
Tongan Paanga
Vanuatu Vatu
Papua New Guinean Kina
Solomon Islands Dollar
Bitcoin
""", cuts=(25, 60, 120, 220, 320))

add_question("world-language", "Name a language", """
English
Spanish
French
German
Chinese
Japanese
Arabic
Italian
Portuguese
Russian
Hindi
Korean
Dutch
Greek
Turkish
Polish
Swedish
Mandarin
Cantonese
Bengali
Punjabi
Urdu
Vietnamese
Thai
Indonesian
Malay
Swahili
Hebrew
Latin
Irish
Welsh
Scottish Gaelic
Norwegian
Danish
Finnish
Icelandic
Czech
Slovak
Hungarian
Romanian
Bulgarian
Croatian
Serbian
Ukrainian
Persian
Farsi
Tamil
Telugu
Marathi
Gujarati
Kannada
Malayalam
Burmese
Khmer
Lao
Tagalog
Filipino
Javanese
Sundanese
Hausa
Yoruba
Igbo
Zulu
Xhosa
Afrikaans
Amharic
Somali
Maltese
Estonian
Latvian
Lithuanian
Slovene
Albanian
Macedonian
Bosnian
Montenegrin
Georgian
Armenian
Azerbaijani
Kazakh
Uzbek
Turkmen
Kyrgyz
Tajik
Mongolian
Tibetan
Nepali
Sinhala
Pashto
Kurdish
Dari
Uyghur
Maori
Hawaiian
Samoan
Tongan
Fijian
Tahitian
Cherokee
Navajo
Quechua
Guarani
Aymara
Nahuatl
Mayan
Inuktitut
Greenlandic
Basque
Catalan
Galician
Occitan
Breton
Cornish
Manx
Luxembourgish
Yiddish
Esperanto
Klingon
Sign Language
British Sign Language
American Sign Language
Ancient Greek
Old English
Sanskrit
Pali
Aramaic
Coptic
Old Norse
Sumerian
Akkadian
Phoenician
Hittite
Swahili
Lingala
Wolof
Fula
Zulu
Sesotho
Tswana
Shona
Kinyarwanda
Kirundi
Luganda
Oromo
Tigrinya
Malagasy
Creole
Haitian Creole
Papiamento
Tok Pisin
Bislama
Pidgin English
Cantonese
Hokkien
Hakka
Shanghainese
Wu
Min Nan
Teochew
Fuzhou
Xiang
Gan
Uyghur
Tibetan
Dzongkha
Bodo
Assamese
Odia
Konkani
Sindhi
Kashmiri
Sanskrit
Manipuri
Santali
Maithili
Dogri
Rajasthani
Haryanvi
Bhojpuri
Awadhi
Chhattisgarhi
Magahi
Tulu
Kodava
Beary
Sylheti
Chittagonian
Rohingya
Mon
Karen
Shan
Kachin
Chin
Acehnese
Balinese
Batak
Buginese
Minangkabau
Sasak
Tetum
Cebuano
Ilocano
Hiligaynon
Waray
Bikol
Kapampangan
Pangasinan
Maranao
Maguindanao
Tausug
Khmer
Lao
Hmong
Mien
Lisu
Akha
Lahu
Zhuang
Miao
Yi
Bai
Naxi
Dong
Tujia
Bouyei
Li
Gelao
Hani
Dai
Wa
Lahu
Sui
Jingpo
Pumi
Nu
De'ang
Daur
Monguor
Dongxiang
Bonan
Yugur
Salar
Tatar
Bashkir
Chuvash
Udmurt
Mari
Komi
Karelian
Veps
Erzya
Moksha
Sami
Nenets
Khanty
Mansi
Evenki
Yakut
Tuvan
Buryat
Kalmyk
Chechen
Avar
Lezgian
Kabardian
Ossetian
Abkhaz
Adyghe
Ingush
Lak
Dargwa
Tabasaran
Aromanian
Romansh
Friulian
Ladin
Sardinian
Corsican
Sicilian
Neapolitan
Venetian
Piedmontese
Lombard
Emilian
Romagnol
Ligurian
Franco-Provençal
Walloon
Picard
Norman
Anglo-Norman
Jèrriais
Guernésiais
Sercquiais
Scots
Ulster Scots
Frisian
Low German
Pennsylvania Dutch
Plautdietsch
Luxembourgish
Alsatian
Limburgish
Zeelandic
Faroese
Norn
Old Norse
Elfdalian
Gutnish
Scanian
Dalecarlian
Jamtlandic
Kven
Meänkieli
Livonian
Votic
Ingrian
Vepsian
Ludic
Kashubian
Silesian
Sorbian
Polabian
Rusyn
Pomeranian
Moravian
""", cuts=(40, 100, 220, 420, 650))

add_question("misc-phobia", "Name a phobia", """
Arachnophobia
Claustrophobia
Acrophobia
Agoraphobia
Social phobia
Fear of heights
Fear of spiders
Fear of snakes
Fear of the dark
Fear of flying
Glossophobia
Trypophobia
Mysophobia
Nyctophobia
Ophidiophobia
Cynophobia
Aerophobia
Aquaphobia
Hemophobia
Thanatophobia
Emetophobia
Trypanophobia
Dentophobia
Astraphobia
Coulrophobia
Entomophobia
Phasmophobia
Monophobia
Xenophobia
Nomophobia
Autophobia
Anthophobia
Atychiphobia
Batrachophobia
Belonephobia
Bibliophobia
Cacophobia
Catoptrophobia
Chionophobia
Chromophobia
Chronophobia
Cyberphobia
Daemonophobia
Dendrophobia
Domatophobia
Ecclesiophobia
Elurophobia
Entomophobia
Ephebiphobia
Equinophobia
Ergophobia
Gamophobia
Genuphobia
Gerascophobia
Germophobia
Globophobia
Gymnophobia
Haphephobia
Heliophobia
Hippopotomonstrosesquippedaliophobia
Hylophobia
Hypochondria
Iatrophobia
Ichthyophobia
Insectophobia
Koumpounophobia
Lepidopterophobia
Lilapsophobia
Lockiophobia
Mechanophobia
Melissophobia
Microphobia
Musophobia
Myrmecophobia
Necrophobia
Neophobia
Nosocomephobia
Nosophobia
Numerophobia
Obesophobia
Octophobia
Ombrophobia
Ornithophobia
Osmophobia
Panphobia
Papaphobia
Pathophobia
Pediophobia
Phagophobia
Philematophobia
Phobophobia
Phonophobia
Pogonophobia
Porphyrophobia
Pteromerhanophobia
Pyrophobia
Radiophobia
Ranidaphobia
Samhainophobia
Scopophobia
Selenophobia
Siderodromophobia
Sociophobia
Somniphobia
Spectrophobia
Tachophobia
Taphephobia
Technophobia
Tetraphobia
Thalassophobia
Thermophobia
Tokophobia
Toxiphobia
Traumatophobia
Trichophobia
Triskaidekaphobia
Uranophobia
Vaccinophobia
Venustraphobia
Verminophobia
Vestiophobia
Zoophobia
Ailurophobia
Alektorophobia
Algophobia
Androphobia
Anthropophobia
Apiphobia
Arachibutyrophobia
Atelophobia
Atomosophobia
Automatonophobia
Barophobia
Bathmophobia
Chaetophobia
Chemophobia
Cherophobia
Chiroptophobia
Cleithrophobia
Coprophobia
Decidophobia
Dipsophobia
Doraphobia
Dromophobia
Eisoptrophobia
Emetophobia
Enochlophobia
Ergasiophobia
Erythrophobia
Genophobia
Gephyrophobia
Graphophobia
Haphephobia
Harpaxophobia
Hedonophobia
Helminthophobia
Herpetophobia
Hexakosioihexekontahexaphobia
Hodophobia
Homophobia
Hypnophobia
Kakorrhaphiophobia
Katsaridaphobia
Kenophobia
Kinemortophobia
Kleptophobia
Koinoniphobia
Kosmikophobia
Lachanophobia
Leukophobia
Mageirocophobia
Masklophobia
Megalophobia
Metathesiophobia
Methyphobia
Monachophobia
Motorphobia
Necrophobia
Nelophobia
Nephophobia
Noctiphobia
Oikophobia
Oneirophobia
Onomatophobia
Ostraconophobia
Panophobia
Paruresis
Pedophobia
Peniaphobia
Pharmacophobia
Philophobia
Photophobia
Plutophobia
Pnyctophobia
Pogonophobia
Pseudodysphagia
Psychophobia
Pupaphobia
Pyrophobia
Rhytiphobia
Rupophobia
Samhainophobia
Satanophobia
Scriptophobia
Scotophobia
Selenophobia
Selachophobia
Siderophobia
Sitophobia
Soteriophobia
Spectrophobia
Stasiphobia
Stygiophobia
Suriphobia
Symbolophobia
Tachophobia
Taeniophobia
Teleophobia
Teratophobia
Testophobia
Thaasophobia
Theophobia
Tomophobia
Tonitrophobia
Topophobia
Tropophobia
Trypophobia
Urophobia
Verminophobia
Wiccaphobia
Xanthophobia
Xerophobia
Xylophobia
Zelophobia
""", cuts=(30, 70, 150, 300, 480))

add_question("misc-hat", "Name a type of hat", """
Baseball cap
Beanie
Top hat
Cowboy hat
Fedora
Beret
Sombrero
Bucket hat
Bowler hat
Sun hat
Straw hat
Trilby
Flat cap
Hard hat
Helmet
Crown
Santa hat
Party hat
Witch hat
Pirate hat
Graduation cap
Mortarboard
Balaclava
Ushanka
Fez
Turban
Bonnet
Boater
Panama hat
Cloche
Deerstalker
Pith helmet
Bicorne
Tricorne
Kepi
Peaked cap
Newsboy cap
Gatsby cap
Visor
Snapback
Trucker hat
Dad hat
Five-panel cap
Knit cap
Toque
Tuque
Bobble hat
Pom-pom hat
Chullo
Fascinator
Pillbox hat
Cocktail hat
Homburg
Pork pie hat
Stetson
Gambler hat
Outback hat
Akubra
Booney hat
Safari hat
Tilley hat
Rain hat
Fishing hat
Wide-brimmed hat
Floppy hat
Picture hat
Cartwheel hat
Gainsborough hat
Cavalier hat
Musketeer hat
Bycocket
Chaperon
Coif
Wimple
Hennin
Mob cap
Mop cap
Nightcap
Tam o' shanter
Glengarry
Balmoral bonnet
Beret basque
Caubeen
Pakol
Karakul
Astrakhan
Papakha
Kalpak
Taqiyah
Kufi
Songkok
Peci
Kippah
Yarmulke
Shtreimel
Spodik
Kolkhoznik
Mitre
Zucchetto
Biretta
Camauro
Galero
Saturno
Cappello romano
Sombrero vueltiao
Sombrero cordobés
Charro hat
Mariachi hat
Conical hat
Non la
Rice hat
Coolie hat
Asian conical hat
Salakot
Kasa
Jingasa
Sugegasa
Ajirogasa
Gat
Dastar
Pagri
Safa
Pheta
Mysore Peta
Gandhi cap
Topi
Taqiya
Doppa
Tubeteika
Chapan hat
Telpek
Fur hat
Cossack hat
Papaha
Busby
Bearskin
Shako
Pickelhaube
Stahlhelm
Brodie helmet
M1 helmet
Pith sun helmet
Firefighter helmet
Construction helmet
Bicycle helmet
Motorcycle helmet
Cricket helmet
Batting helmet
Ski helmet
Climbing helmet
Space helmet
Diving helmet
Football helmet
Hockey helmet
Lacrosse helmet
Riding helmet
Equestrian helmet
""", cuts=(25, 60, 120, 220, 340))

add_question("misc-shoe", "Name a type of shoe", """
Sneakers
Boots
Sandals
High heels
Flip-flops
Trainers
Loafers
Slippers
Wellington boots
Crocs
Brogues
Oxfords
Pumps
Stilettos
Platform shoes
Clogs
Moccasins
Espadrilles
Ballet flats
Doc Martens
Converse
Running shoes
Football boots
Hiking boots
Timberlands
Ugg boots
Chelsea boots
Ankle boots
Knee-high boots
Cowboy boots
Combat boots
Work boots
Steel-toe boots
Rain boots
Snow boots
Moon boots
Desert boots
Chukka boots
Dress shoes
Monk strap shoes
Derby shoes
Wingtip shoes
Boat shoes
Deck shoes
Driving shoes
Penny loafers
Tassel loafers
Horsebit loafers
Mary Janes
T-bar shoes
Court shoes
Wedges
Peep-toe heels
Kitten heels
Block heels
Cone heels
Slingbacks
Mules
Slides
Gladiator sandals
Birkenstocks
Tevas
Jelly shoes
Water shoes
Aqua shoes
Sea shoes
Cycling shoes
Golf shoes
Bowling shoes
Wrestling shoes
Boxing boots
Ballet shoes
Pointe shoes
Tap shoes
Jazz shoes
Character shoes
Dance sneakers
Skate shoes
Vans
Air Jordans
Nike Air Max
Adidas Stan Smith
Adidas Superstar
Puma Suede
New Balance
Reebok Classics
Skechers
Heelys
Roller shoes
Ice skates
Roller skates
Rollerblades
Inline skates
Ski boots
Snowboard boots
Climbing shoes
Approach shoes
Trail running shoes
Walking shoes
Cross trainers
Basketball shoes
Tennis shoes
Cricket spikes
Rugby boots
Baseball cleats
Track spikes
Wrestling shoes
Surgical clogs
Garden clogs
Wooden clogs
Sabots
Geta
Zori
Waraji
Huaraches
Jutti
Mojari
Khussa
Kolhapuri chappals
Peshawari chappal
Opanak
Tsarouchi
Abarka
Espardenya
Alpargata
""", cuts=(30, 70, 140, 260, 400))

add_question("brand-clothing", "Name a clothing brand", """
Nike
Adidas
Zara
H&M
Gucci
Levi's
Uniqlo
Ralph Lauren
Calvin Klein
North Face
Primark
Next
M&S
Marks and Spencer
ASOS
Shein
Louis Vuitton
Chanel
Prada
Versace
Burberry
Hugo Boss
Tommy Hilfiger
Lacoste
New Balance
Puma
Reebok
Under Armour
Patagonia
Supreme
Balenciaga
Dior
Armani
Moncler
Stone Island
Carhartt
Dickies
Vans
Converse
Dr Martens
Timberland
Superdry
Jack & Jones
River Island
Topshop
Urban Outfitters
Boohoo
PrettyLittleThing
Mango
Massimo Dutti
Pull & Bear
Bershka
Stradivarius
COS
Arket
Weekday
Monki
Gap
Old Navy
Banana Republic
Abercrombie & Fitch
Hollister
American Eagle
Lululemon
Gymshark
Fabletics
Alo Yoga
Vuori
Sweaty Betty
The North Face
Columbia
Arc'teryx
Berghaus
Regatta
Kathmandu
Canada Goose
Barbour
Belstaff
Fred Perry
Lyle & Scott
Ben Sherman
Pretty Green
CP Company
Palace
Stussy
BAPE
Off-White
Fear of God
Essentials
Palm Angels
Amiri
Rhude
Vetements
Maison Margiela
Givenchy
Saint Laurent
Celine
Fendi
Bottega Veneta
Loewe
Hermes
Kenzo
Issey Miyake
Comme des Garcons
Yohji Yamamoto
Acne Studios
Ganni
Reformation
Everlane
AllSaints
Reiss
Ted Baker
French Connection
Whistles
Jigsaw
Phase Eight
Hobbs
Boden
FatFace
White Stuff
Joules
Seasalt
Mint Velvet
Matalan
George at Asda
F&F
Tu
Nutmeg
Matalan
New Look
Peacocks
Bonmarche
Yours
Simply Be
""", cuts=(35, 85, 180, 340, 520))

add_question("brand-car-model", "Name a car model", """
Ford Mustang
Volkswagen Golf
Toyota Corolla
Honda Civic
Mini Cooper
Porsche 911
Tesla Model 3
BMW 3 Series
Audi A4
Mercedes C-Class
Range Rover
Jeep Wrangler
Ford Fiesta
Vauxhall Corsa
Volkswagen Beetle
Ferrari F40
Lamborghini Countach
Chevrolet Corvette
Aston Martin DB5
Land Rover Defender
Nissan Qashqai
Toyota Yaris
Ford Focus
Volkswagen Polo
Renault Clio
Peugeot 208
Fiat 500
BMW 5 Series
Audi A3
Mercedes A-Class
Honda Jazz
Hyundai i10
Kia Sportage
Nissan Juke
Toyota RAV4
Mazda MX-5
Subaru Impreza
Mitsubishi Lancer
Volvo XC90
Jaguar E-Type
Ford GT40
Dodge Charger
Chevrolet Camaro
Pontiac Firebird
Plymouth Barracuda
Shelby GT500
Dodge Challenger
Chevrolet Impala
Cadillac Escalade
GMC Yukon
Ford F-150
Dodge Ram
Toyota Hilux
Nissan Navara
Ford Ranger
Volkswagen Transporter
Ford Transit
Mercedes Sprinter
Tesla Model S
Tesla Model X
Tesla Model Y
Tesla Cybertruck
Rivian R1T
Lucid Air
Polestar 2
Porsche Taycan
BMW i4
Audi e-tron
Mercedes EQC
Hyundai Ioniq 5
Kia EV6
Nissan Leaf
Renault Zoe
Peugeot e-208
Vauxhall Corsa-e
MG4
BYD Atto 3
Toyota Prius
Honda Accord
Honda CR-V
Toyota Camry
Toyota Land Cruiser
Lexus RX
Lexus LS
Mazda 3
Mazda CX-5
Subaru Outback
Subaru Forester
Suzuki Swift
Suzuki Jimny
Dacia Duster
Dacia Sandero
Skoda Octavia
Skoda Fabia
Seat Leon
Seat Ibiza
Cupra Formentor
Volkswagen Passat
Volkswagen Tiguan
Volkswagen Touareg
BMW X5
BMW X3
BMW M3
BMW M5
Audi Q5
Audi Q7
Audi RS6
Mercedes E-Class
Mercedes S-Class
Mercedes G-Wagon
AMG GT
Porsche Cayenne
Porsche Macan
Porsche Boxster
Porsche Cayman
Lamborghini Aventador
Lamborghini Huracan
Lamborghini Urus
Ferrari 488
Ferrari Roma
Ferrari SF90
McLaren 720S
McLaren F1
Bugatti Veyron
Bugatti Chiron
Pagani Zonda
Pagani Huayra
Koenigsegg Agera
Koenigsegg Jesko
Aston Martin DB11
Aston Martin Vantage
Bentley Continental
Bentley Bentayga
Rolls-Royce Phantom
Rolls-Royce Ghost
Rolls-Royce Cullinan
Maserati GranTurismo
Alfa Romeo Giulia
Alfa Romeo Stelvio
Fiat Panda
Fiat 124 Spider
Citroen C3
Citroen DS3
Peugeot 3008
Peugeot 508
Renault Megane
Renault Captur
Volvo V90
Volvo XC60
Saab 900
Saab 9-3
DeLorean DMC-12
Ford Escort
Ford Sierra
Ford Capri
Ford Mondeo
Ford Ka
Ford Puma
Vauxhall Astra
Vauxhall Insignia
Vauxhall Vectra
Rover Mini
Austin Mini
Morris Minor
Triumph Spitfire
MG MGB
Lotus Elise
Lotus Exige
Caterham Seven
Morgan Plus Four
TVR Griffith
Jaguar F-Type
Jaguar XF
Jaguar XJ
Land Rover Discovery
Range Rover Sport
Range Rover Evoque
Range Rover Velar
Jeep Cherokee
Jeep Grand Cherokee
Hummer H1
Hummer H2
""", cuts=(40, 100, 220, 420, 650))

add_question("brand-fast-food", "Name a fast food chain or restaurant", """
McDonald's
KFC
Burger King
Subway
Domino's
Pizza Hut
Nando's
Greggs
Starbucks
Costa
Five Guys
Taco Bell
Wendy's
Popeyes
Krispy Kreme
Dunkin'
Pret A Manger
Leon
Wagamama
PizzaExpress
Wimpy
Tim Hortons
Chipotle
Shake Shack
Kebab shop
Harry Ramsden's
YO! Sushi
Wasabi
Itsu
Franco Manca
Honest Burgers
Byron
Gourmet Burger Kitchen
GBK
TGI Fridays
Harvester
Beefeater
Hungry Horse
Toby Carvery
Frankie & Benny's
Bella Italia
Ask Italian
Zizzi
Carluccio's
Caffe Nero
Joe & The Juice
Gail's
Paul
Patisserie Valerie
Millie's Cookies
Ben & Jerry's
Baskin-Robbins
Häagen-Dazs
Auntie Anne's
Cinnabon
Little Caesars
Papa John's
Papa Murphy's
Domino's Pizza
Pizza Express
MOD Pizza
Blaze Pizza
Wingstop
Buffalo Wild Wings
Slim Chickens
Raising Cane's
Chick-fil-A
Zaxby's
Bojangles
El Pollo Loco
Qdoba
Del Taco
Jack in the Box
In-N-Out Burger
Whataburger
Culver's
Sonic Drive-In
Arby's
Hardee's
Carl's Jr
White Castle
A&W
Dairy Queen
Jimmy John's
Jersey Mike's
Firehouse Subs
Panera Bread
Einstein Bros Bagels
Panda Express
Pei Wei
Yoshinoya
Teriyaki Madness
Sarku Japan
Jollibee
Chowking
Mang Inasal
Bonchon
bb.q Chicken
Marugame Udon
Din Tai Fung
Wagamama
Pho
Banana Tree
Busaba
Rosa's Thai
Giggling Squid
Turtle Bay
Las Iguanas
Chiquito
Barburrito
Tortilla
Burrito Kitchen
Chilango
El Mexicana
German Doner Kebab
Dixy Chicken
Chicken Cottage
Morley's
Sam's Chicken
Perfect Fried Chicken
Favorite Chicken
Dallas Chicken
Roosters Piri Piri
Pepe's Piri Piri
Oporto
Red Rooster
Hungry Jack's
Mos Burger
Lotteria
Freshness Burger
Supermac's
Abrakebabra
Eddie Rocket's
Apache Pizza
Four Star Pizza
Papa John's UK
Pizza GoGo
Chicago Town
""", cuts=(30, 75, 160, 320, 500))

add_question("brand-chocolate-world", "Name a chocolate bar or chocolate brand", """
Cadbury Dairy Milk
Snickers
Kit Kat
Mars
Twix
Ferrero Rocher
Galaxy
Toblerone
Lindt
Hershey's
Milky Way
Bounty
Crunchie
Flake
Aero
Wispa
Yorkie
Maltesers
Reese's
Kinder Bueno
Kinder Surprise
Twirl
Double Decker
Lion
Picnic
Starbar
Boost
Drifter
Fuse
Time Out
Caramel
Chomp
Curly Wurly
Fudge
Freddo
Buttons
Creme Egg
Mini Eggs
Roses
Heroes
Quality Street
Celebrations
Milk Tray
After Eight
Matchmakers
Thorntons
Green & Black's
Hotel Chocolat
Lindt Lindor
Lindor
Ghirardelli
Godiva
Guylian
Neuhaus
Leonidas
Valrhona
Côte d'Or
Milka
Ritter Sport
Kinder
Nutella
Bueno
Kinder Country
Kinder Delice
Raffaello
Mon Chéri
Rocher
Tony's Chocolonely
Montezuma's
Divine
Whittaker's
Cadbury
Nestle
Dove
Galaxy Ripple
Galaxy Minstrels
M&M's
Peanut M&M's
Smarties
Minstrels
Revels
Topic
Toffee Crisp
Rocky
Munchies
Rolo
Daim
Skor
Heath
Butterfinger
Baby Ruth
PayDay
100 Grand
Almond Joy
Mounds
3 Musketeers
Charleston Chew
Milk Duds
Whoppers
Junior Mints
York Peppermint Pattie
Andes Mints
Ghirardelli Square
See's Candies
Terry's Chocolate Orange
Terry's All Gold
Fry's Chocolate Cream
Fry's Turkish Delight
Fry's Peppermint Cream
Bournville
Old Jamaica
Whole Nut
Fruit and Nut
Dairy Milk Caramel
Dairy Milk Oreo
Dairy Milk Fruit & Nut
Dairy Milk Whole Nut
Caramilk
Crunch
Mr Big
Coffee Crisp
Aero Mint
Aero Orange
Kit Kat Chunky
Kit Kat Dark
Kit Kat White
Kit Kat Matcha
Lion Bar
Milo Bar
Violet Crumble
Cherry Ripe
Crunchie Violet Crumble
Flake 99
""", cuts=(30, 75, 150, 280, 420))

add_question("drink-coffee", "Name a coffee drink", """
Latte
Cappuccino
Espresso
Americano
Flat white
Mocha
Macchiato
Iced coffee
Frappe
Cortado
Irish coffee
Ristretto
Affogato
Cold brew
Frappuccino
Turkish coffee
Café au lait
Long black
Piccolo
Red eye
Doppio
Lungo
Cafe bombon
Cafe con leche
Vienna coffee
Galao
Bicerin
Espresso con panna
Caffe corretto
Marocchino
Cappuccino freddo
Freddo espresso
Freddo cappuccino
Iced latte
Iced americano
Iced mocha
Nitro cold brew
Pour over
Filter coffee
Drip coffee
French press
AeroPress
Moka pot
Percolator
Siphon coffee
Chemex
V60
Clever dripper
Batch brew
Cafe crema
Demi-tasse
Cafe noisette
Cortado leche y leche
Barraquito
Carajillo
Espresso romano
Espresso tonic
Coffee tonic
Shakerato
Mazagran
Thai iced coffee
Vietnamese iced coffee
Ca phe sua da
Egg coffee
Coconut coffee
Dalgona coffee
Bulletproof coffee
Keto coffee
Protein coffee
Oat milk latte
Almond milk latte
Soy latte
Coconut latte
Vanilla latte
Caramel latte
Hazelnut latte
Pumpkin spice latte
Gingerbread latte
Cinnamon latte
Toffee nut latte
Honey latte
Rose latte
Lavender latte
Dirty chai
Chai latte
Matcha latte
London fog
Hot chocolate mocha
White chocolate mocha
Peppermint mocha
Salted caramel mocha
Tiramisu latte
""", cuts=(20, 50, 100, 180, 260))

add_question("transport-ship", "Name a famous ship or boat", """
Titanic
Mayflower
HMS Victory
Endeavour
Santa Maria
Cutty Sark
Bounty
Beagle
Ark Royal
Queen Mary
USS Enterprise
HMS Beagle
Black Pearl
Nautilus
Queen Elizabeth
Queen Elizabeth 2
QE2
HMS Hood
Bismarck
Yamato
USS Missouri
HMS Dreadnought
Mary Rose
Golden Hind
HMS Belfast
SS Great Britain
Flying Dutchman
Kon-Tiki
Lusitania
Britannic
Olympic
Carpathia
USS Constitution
HMS Warrior
Hindenburg
Noah's Ark
PT-109
USS Arizona
HMAS Sydney
Rainbow Warrior
Calypso
Endurance
Terra Nova
Discovery
Fram
Gjoa
Victoria
Pinta
Nina
Santa Maria
HMS Bounty
HMS Pandora
USS Monitor
CSS Virginia
Merrimack
USS Maine
Admiral Graf Spee
Scharnhorst
Prinz Eugen
U-96
U-47
Red October
Yellow Submarine
Blackbeard's Queen Anne's Revenge
Queen Anne's Revenge
Whydah Gally
Adventure Galley
Royal Fortune
Fancy
CSS Alabama
USS Indianapolis
USS Johnston
PT-109
HMHS Britannic
Costa Concordia
RMS Empress of Ireland
MV Wilhelm Gustloff
SS Andrea Doria
MS Estonia
Herald of Free Enterprise
Torrey Canyon
Exxon Valdez
Prestige
HMS Erebus
HMS Terror
HMS Resolute
HMS Investigator
RRS Sir David Attenborough
Boaty McBoatface
RV Calypso
SS Normandie
SS United States
RMS Queen Mary 2
Symphony of the Seas
Oasis of the Seas
Harmony of the Seas
Wonder of the Seas
Icon of the Seas
Norwegian Epic
MSC World Europa
""", cuts=(25, 60, 120, 220, 340))

add_question("transport-aircraft", "Name a famous aircraft or plane", """
Boeing 747
Spitfire
Concorde
Airbus A380
Harrier Jump Jet
Red Arrow
Hurricane
Lancaster
F-16
Black Hawk
Wright Flyer
Boeing 737
Airbus A320
F-22 Raptor
F-35 Lightning
Eurofighter Typhoon
Tornado
Vulcan
Messerschmitt Bf 109
Focke-Wulf 190
Mustang P-51
B-17 Flying Fortress
B-52 Stratofortress
Stealth Bomber
B-2 Spirit
SR-71 Blackbird
U-2 Spy Plane
Enola Gay
Spirit of St Louis
Sopwith Camel
Fokker Dr.I
Red Baron triplane
Boeing 777
Boeing 787 Dreamliner
Airbus A350
Airbus A330
Airbus A340
Boeing 767
Boeing 757
Boeing 727
Boeing 707
Douglas DC-3
Concorde
Tupolev Tu-144
Antonov An-225
C-130 Hercules
Chinook
Apache
Osprey V-22
Sea King
Lynx
Puma
Merlin
Gazelle
MiG-29
MiG-21
Sukhoi Su-27
Su-57
Rafale
Mirage 2000
Gripen
F-15 Eagle
F-14 Tomcat
F/A-18 Hornet
A-10 Warthog
Cessna 172
Piper Cub
Jumbo Jet
Hawker Hunter
Gloster Meteor
English Electric Lightning
Avro Vulcan
Handley Page Victor
Vickers Valiant
De Havilland Mosquito
Hawker Typhoon
Supermarine Seafire
Fairey Swordfish
Bristol Beaufighter
Avro Shackleton
Vickers VC10
BAC 1-11
Hawker Siddeley Trident
De Havilland Comet
Airbus Beluga
Boeing Dreamlifter
Spruce Goose
H-4 Hercules
Global Hawk
Predator drone
Reaper drone
MQ-9
F-117 Nighthawk
X-15
Space Shuttle
Voyager
Rutan Voyager
Bell X-1
""", cuts=(25, 60, 120, 220, 340))


add_question("media-podcast", "Name a podcast", """
The Joe Rogan Experience
Serial
This American Life
Stuff You Should Know
Crime Junkie
My Favourite Murder
The Daily
Call Her Daddy
TED Talks Daily
Huberman Lab
SmartLess
Off Menu
No Such Thing As A Fish
The Rest Is Politics
Diary of a CEO
Shagged Married Annoyed
Newscast
Pod Save America
Conan O'Brien Needs a Friend
WTF with Marc Maron
Armchair Expert
Morbid
Rotten Mango
Casefile
True Crime Obsessed
Lex Fridman Podcast
The Tim Ferriss Show
Freakonomics Radio
Planet Money
How I Built This
Revisionist History
Radiolab
99% Invisible
Hidden Brain
Science Vs
Ologies
You're Wrong About
Maintenance Phase
The Rest Is History
Hardcore History
Empire
History Extra
Uncanny
Ghosts
The Battersea Poltergeist
Have A Word
Parenting Hell
Happy Place
The Guilty Feminist
Table Manners
Dish
Desert Island Discs
Grounded with Louis Theroux
The Louis Theroux Podcast
RHLSTP
Athletico Mince
That Peter Crouch Podcast
Football Weekly
The Overlap
Stick to Football
New Heights
Pat McAfee Show
Pardon My Take
All-In Podcast
Acquired
My First Million
The Ramsey Show
Modern Wisdom
Jordan B Peterson Podcast
Making Sense
The Ezra Klein Show
Honestly with Bari Weiss
Triggernometry
The News Agents
The Rest Is Money
The Rest Is Entertainment
Unholy
Help I Sexted My Boss
JaackMaate's Happy Hour
The Fellas
Saving Grace
Anything Goes with James English
The Joe Budden Podcast
Drink Champs
Million Dollaz Worth of Game
Club Shay Shay
Impaulsive
Flagrant
H3 Podcast
Bad Friends
TigerBelly
Your Mom's House
2 Bears 1 Cave
Kill Tony
The Always Sunny Podcast
Office Ladies
New Heights with Jason and Travis Kelce
Welcome to Night Vale
Lore
The Magnus Archives
Critical Role
The Adventure Zone
Dungeons and Daddies
Not Another D&D Podcast
My Brother My Brother and Me
Sawbones
The Dollop
Behind the Bastards
You're Dead to Me
Noiser
Fall of Civilizations
Dan Carlin's Hardcore History
Cautionary Tales
""", cuts=(25, 60, 120, 220, 340))

add_question("brand-perfume", "Name a perfume or fragrance brand", """
Chanel No. 5
Dior Sauvage
Jo Malone
Hugo Boss
Calvin Klein CK One
YSL Black Opium
Tom Ford
Versace
Gucci
Armani
Marc Jacobs Daisy
Jean Paul Gaultier
Paco Rabanne
Viktor & Rolf
Burberry
Dolce & Gabbana
Givenchy
Hermès
Lancôme
Prada
Bleu de Chanel
Acqua di Gio
La Vie Est Belle
J'adore
Miss Dior
Coco Mademoiselle
Chance
Allure
CK Be
Obsession
Eternity
Euphoria
One Million
Invictus
Lady Million
Olympéa
Phantom
Le Male
Classique
Scandal
Good Girl
Black Opium
Libre
Mon Paris
Y
L'Homme
Poison
Hypnotic Poison
Fahrenheit
Sauvage Elixir
Light Blue
The One
Flowerbomb
Spicebomb
Angel
Alien
Mugler
Aventus
Creed
Baccarat Rouge 540
Maison Francis Kurkdjian
Byredo
Le Labo
Santal 33
Diptyque
Penhaligon's
Acqua di Parma
Montblanc
Bvlgari
Issey Miyake
Kenzo
Narciso Rodriguez
Chloé
Thierry Mugler
Azzaro
Davidoff Cool Water
Lacoste
Abercrombie & Fitch Fierce
Hollister
Old Spice
Axe
Lynx
Body Shop
Lush
Sol de Janeiro
Kayali
Ariana Grande Cloud
Billie Eilish Eilish
Glossier You
Phlur
D.S. & Durga
Initio
Parfums de Marly
Xerjoff
Amouage
Roja Parfums
Clive Christian
Kilian
Escentric Molecules
Molecule 01
Joop
Davidoff
Cool Water
Drakkar Noir
Brut
Old Spice
Aramis
Polo Ralph Lauren
Polo Blue
Polo Red
Polo Black
Tommy Hilfiger Tommy
Cool Water
Eternity for Men
Boss Bottled
Hugo
Acqua di Gio Profumo
Emporio Armani Stronger With You
Valentino Born in Roma
Spicebomb Extreme
Ultramale
Le Beau
""", cuts=(25, 60, 120, 220, 340))

add_question("misc-bag", "Name a type of bag or luggage", """
Backpack
Handbag
Suitcase
Wallet
Purse
Rucksack
Tote bag
Briefcase
Duffel bag
Messenger bag
Clutch bag
Carrier bag
Shopping bag
Plastic bag
Bin bag
School bag
Gym bag
Bumbag
Fanny pack
Satchel
Crossbody bag
Shoulder bag
Hobo bag
Bucket bag
Drawstring bag
Laptop bag
Camera bag
Makeup bag
Toiletry bag
Wash bag
Pencil case
Lunch box
Cool bag
Picnic basket
Garment bag
Suit carrier
Travel bag
Weekender bag
Holdall
Trunk
Chest
Vanity case
Hat box
Saddle bag
Pannier
Basket
Wicker basket
String bag
Net bag
Jute bag
Canvas bag
Paper bag
Gift bag
Party bag
Goody bag
Sleeping bag stuff sack
Dry bag
Compression sack
Packing cube
Money belt
Belt bag
Wristlet
Pouch
Coin purse
Card holder
Card wallet
Passport holder
Document wallet
Portfolio
Attaché case
Flight bag
Pilot bag
Doctor's bag
Gladstone bag
Carpet bag
Barrel bag
Bowling bag
Boston bag
Kit bag
Sea bag
Ditty bag
Haversack
Knapsack
Bergen
Daypack
Hydration pack
CamelBak
Bum bag
Waist pack
Hip pack
Sling bag
Chest bag
Man bag
Murse
Beach bag
Market bag
Shopper
Grocery bag
Trolley bag
Rolling suitcase
Carry-on
Cabin bag
Checked luggage
Hard-shell suitcase
Soft-shell suitcase
Spinner suitcase
Wheeled duffel
Garment carrier
Steamer trunk
Footlocker
""", cuts=(25, 60, 120, 220, 340))

add_question("media-superhero-team", "Name a superhero team", """
Avengers
Justice League
X-Men
Fantastic Four
Guardians of the Galaxy
Teen Titans
Suicide Squad
Defenders
Inhumans
Eternals
X-Force
New Mutants
Young Avengers
Thunderbolts
Illuminati
Sinister Six
Brotherhood of Mutants
Legion of Doom
Watchmen
The Boys
Umbrella Academy
Doom Patrol
Birds of Prey
Justice Society
Legion of Super-Heroes
Alpha Flight
Excalibur
Runaways
Champions
Midnight Sons
Dark Avengers
New Avengers
Mighty Avengers
Secret Avengers
Uncanny Avengers
West Coast Avengers
Great Lakes Avengers
A-Force
Invaders
Howling Commandos
S.H.I.E.L.D. team
Power Rangers
Ninja Turtles
Titans
Outsiders
Young Justice
Green Lantern Corps
Sinestro Corps
Red Lantern Corps
Blue Lantern Corps
Black Lantern Corps
Suicide Squad
Task Force X
Freedom Fighters
All-Star Squadron
Seven Soldiers
Metal Men
Challengers of the Unknown
Hellfire Club
Marauders
Acolytes
Horsemen of Apocalypse
Freedom Force
Generation X
X-Factor
X-Statix
New Warriors
Heroes for Hire
Power Pack
Nextwave
Annihilators
Starjammers
Imperial Guard
Winter Guard
Big Hero 6
The Incredibles
The Seven
Payback
Teen Team
Guardians of the Globe
""", cuts=(15, 40, 80, 140, 200))


# ============================================================
# TOP-UPS FOR EXISTING QUESTIONS
# Make sure every question has as many real answers as possible.
# (For domains with fewer than 1000 real answers, we add all that exist.)
# ============================================================

# Extra colours (big list of named colours/shades)
topup_tiered("lang-color", """
Absolute Zero
Acid green
Aero
Aero blue
African violet
Air superiority blue
Alabaster
Alice blue
Alloy orange
Almond
Amaranth
Amaranth deep purple
Amaranth pink
Amaranth purple
Amaranth red
Amazon
Amber
Amethyst
Android green
Antique brass
Antique bronze
Antique fuchsia
Antique ruby
Antique white
Apricot
Aqua
Aquamarine
Arctic lime
Army green
Artichoke
Arylide yellow
Ash gray
Asparagus
Atomic tangerine
Auburn
Aureolin
Avocado
Azure
Baby blue
Baby blue eyes
Baby pink
Baby powder
Baker-Miller pink
Banana Mania
Barbie pink
Barn red
Battleship grey
Beau blue
Beaver
Beige
B'dazzled blue
Big dip o'ruby
Bisque
Bistre
Bistre brown
Bitter lemon
Bitter lime
Bittersweet
Bittersweet shimmer
Black
Black bean
Black coral
Black leather jacket
Black olive
Black Shadows
Blanched almond
Blast-off bronze
Bleu de France
Blizzard blue
Blond
Blood red
Blue
Blue bell
Blue-gray
Blue-green
Blue jeans
Blue sapphire
Blue-violet
Blue yonder
Bluetiful
Blush
Bole
Bone
Bottle green
Brandy
Brick red
Bright green
Bright lilac
Bright maroon
Bright navy blue
Bright yellow
Brilliant rose
Brink pink
British racing green
Bronze
Brown
Brown sugar
Brunswick green
Bud green
Buff
Burgundy
Burlywood
Burnished brown
Burnt orange
Burnt sienna
Burnt umber
Byzantine
Byzantium
Cadet
Cadet blue
Cadet grey
Cadmium green
Cadmium orange
Cadmium red
Cadmium yellow
Cafe au lait
Cafe noir
Cambridge blue
Camel
Cameo pink
Canary
Canary yellow
Candy apple red
Candy pink
Capri
Caput mortuum
Cardinal
Caribbean green
Carmine
Carnation pink
Carnelian
Carolina blue
Carrot orange
Castleton green
Catawba
Cedar Chest
Celadon
Celeste
Celtic blue
Cerise
Cerulean
Cerulean blue
Cerulean frost
Cerulean Crayola
Champagne
Champagne pink
Charcoal
Charleston green
Charm pink
Chartreuse
Cherry blossom pink
Chestnut
Chili red
China pink
Chinese red
Chinese violet
Chocolate
Chrome yellow
Cinereous
Cinnabar
Cinnamon Satin
Citrine
Citron
Claret
Cobalt blue
Cocoa brown
Coconut
Coffee
Columbia Blue
Congo pink
Cool grey
Copper
Copper penny
Copper red
Copper rose
Coquelicot
Coral
Coral pink
Cordovan
Corn
Cornflower blue
Cornsilk
Cosmic cobalt
Cosmic latte
Coyote brown
Cotton candy
Cream
Crimson
Cultured
Cyan
Cyber grape
Cyber yellow
Cyclamen
Dark blue
Dark blue-gray
Dark brown
Dark byzantium
Dark cyan
Dark electric blue
Dark goldenrod
Dark green
Dark jungle green
Dark khaki
Dark lava
Dark liver
Dark magenta
Dark moss green
Dark olive green
Dark orange
Dark orchid
Dark pastel green
Dark purple
Dark red
Dark salmon
Dark sea green
Dark sienna
Dark sky blue
Dark slate blue
Dark slate gray
Dark spring green
Dark turquoise
Dark violet
Dartmouth green
Davy's grey
Deep cerise
Deep champagne
Deep chestnut
Deep jungle green
Deep pink
Deep saffron
Deep sky blue
Deep Space Sparkle
Deep taupe
Denim
Denim blue
Desert
Desert sand
Dim gray
Dodger blue
Dogwood rose
Drab
Duke blue
Dutch white
Earth yellow
Ebony
Ecru
Eerie black
Eggplant
Eggshell
Egyptian blue
Electric blue
Electric green
Electric indigo
Electric lime
Electric purple
Electric violet
Emerald
Eminence
English green
English lavender
English red
English vermillion
English violet
Erin
Eton blue
Fallow
Falu red
Fandango
Fandango pink
Fashion fuchsia
Fawn
Feldgrau
Fern green
Field drab
Fiery rose
Firebrick
Fire engine red
Fire opal
Flame
Flax
Flirt
Floral white
Fluorescent blue
Forest green
French beige
French bistre
French blue
French fuchsia
French lilac
French lime
French mauve
French pink
French raspberry
French rose
French sky blue
French violet
Frostbite
Fuchsia
Fuchsia purple
Fulvous
Fuzzy Wuzzy
""", cuts=(50, 120, 260, 500, 800))

# Extra world cities for geo-city
topup_tiered("geo-city", """
Abidjan
Abu Dhabi
Abuja
Accra
Addis Ababa
Adelaide
Ahmedabad
Aleppo
Alexandria
Algiers
Almaty
Amman
Amsterdam
Anchorage
Andorra la Vella
Angkor
Ankara
Antananarivo
Antwerp
Apia
Ashgabat
Asmara
Astana
Asuncion
Athens
Atlanta
Auckland
Austin
Baghdad
Baku
Baltimore
Bamako
Bandar Seri Begawan
Bandung
Bangalore
Bangkok
Bangui
Banjul
Barcelona
Barranquilla
Basel
Basra
Bath
Beijing
Beirut
Belfast
Belgrade
Belize City
Bellingham
Belo Horizonte
Benin City
Bergen
Berlin
Bern
Bhubaneswar
Bilbao
Birmingham
Bishkek
Bissau
Bogota
Bologna
Bordeaux
Boston
Brasilia
Bratislava
Brazzaville
Bremen
Bridgetown
Brisbane
Bristol
Brno
Bruges
Brussels
Bucharest
Budapest
Buenos Aires
Buffalo
Bujumbura
Bukhara
Bulawayo
Busan
Cairns
Cairo
Calgary
Cali
Canberra
Cancun
Cape Town
Caracas
Cardiff
Cartagena
Casablanca
Castries
Catania
Cebu
Changsha
Charlotte
Chengdu
Chennai
Chiang Mai
Chicago
Chisinau
Chittagong
Christchurch
Cincinnati
Cologne
Colombo
Columbus
Conakry
Copenhagen
Cordoba
Cork
Curitiba
Da Nang
Dakar
Dallas
Damascus
Dar es Salaam
Darwin
Davao
Delhi
Denpasar
Denver
Detroit
Dhaka
Dili
Djibouti
Dodoma
Doha
Douala
Dresden
Dubai
Dublin
Dubrovnik
Durban
Durham
Dushanbe
Dusseldorf
Edinburgh
Edmonton
El Paso
Faisalabad
Fez
Florence
Fortaleza
Frankfurt
Freetown
Fukuoka
Funafuti
Gaborone
Galway
Gdansk
Geneva
Genoa
Georgetown
Ghent
Gibraltar
Glasgow
Gothenburg
Granada
Graz
Guadalajara
Guangzhou
Guatemala City
Guayaquil
Hamburg
Hamilton
Hanoi
Harare
Harbin
Havana
Helsinki
Hiroshima
Ho Chi Minh City
Hobart
Hong Kong
Honiara
Honolulu
Houston
Hyderabad
Ibadan
Indianapolis
Innsbruck
Islamabad
Istanbul
Izmir
Jacksonville
Jaipur
Jakarta
Jeddah
Jerusalem
Johannesburg
Kabul
Kampala
Kano
Kanpur
Kansas City
Kaohsiung
Karachi
Kathmandu
Khartoum
Kigali
Kingston
Kingstown
Kinshasa
Kobe
Kolkata
Krakow
Kuala Lumpur
Kunming
Kuwait City
Kyiv
Kyoto
La Paz
Lagos
Lahore
Las Vegas
Lausanne
Leeds
Leipzig
Leon
Lhasa
Libreville
Lilongwe
Lima
Limassol
Lisbon
Ljubljana
Lome
London
Los Angeles
Luanda
Lucknow
Lusaka
Luxembourg
Lviv
Lyon
Macau
Madrid
Majuro
Malabo
Malaga
Male
Managua
Manama
Manchester
Mandalay
Manila
Maputo
Marseille
Maseru
Mashhad
Mbabane
Mecca
Medan
Medellin
Melbourne
Memphis
Mendoza
Merida
Mexico City
Miami
Milan
Milwaukee
Minneapolis
Minsk
Mogadishu
Mombasa
Monaco
Monrovia
Monterrey
Montevideo
Montreal
Moroni
Moscow
Mumbai
Munich
Muscat
Nagoya
Nairobi
Nanjing
Naples
Nashville
Nassau
Naypyidaw
N'Djamena
New Delhi
New Orleans
New York
Newcastle
Niamey
Nice
Nicosia
Nizhny Novgorod
Norfolk
Nouakchott
Noumea
Novosibirsk
Nuku'alofa
Nur-Sultan
Odessa
Oran
Osaka
Oslo
Ottawa
Ouagadougou
Palermo
Palma
Panama City
Papeete
Paramaribo
Paris
Patna
Perth
Philadelphia
Phnom Penh
Phoenix
Phuket
Pittsburgh
Podgorica
Port Elizabeth
Port Louis
Port Moresby
Port of Spain
Port Vila
Port-au-Prince
Portland
Porto
Porto-Novo
Prague
Praia
Pretoria
Pristina
Providence
Pune
Pyongyang
Quebec City
Quito
Rabat
Raleigh
Rangoon
Recife
Reykjavik
Riga
Rio de Janeiro
Riyadh
Rome
Roseau
Rotterdam
Sacramento
Saint Petersburg
Salvador
Salzburg
Samarkand
San Antonio
San Diego
San Francisco
San Jose
San Juan
San Marino
San Salvador
Sanaa
Santa Fe
Santiago
Santo Domingo
Sao Paulo
Sapporo
Sarajevo
Seattle
Semarang
Seoul
Seville
Shanghai
Sharjah
Sheffield
Shenzhen
Siem Reap
Singapore
Skopje
Sofia
St George's
St John's
St Louis
Stockholm
Strasbourg
Stuttgart
Sucre
Surabaya
Surat
Suva
Suzhou
Sydney
Tabriz
Taipei
Tallinn
Tampa
Tashkent
Tbilisi
Tegucigalpa
Tehran
Tel Aviv
Thessaloniki
Thimphu
Tianjin
Tijuana
Tirana
Tokyo
Toronto
Toulouse
Tripoli
Tunis
Turin
Ulaanbaatar
Vaduz
Valencia
Valletta
Vancouver
Vatican City
Venice
Verona
Victoria
Vienna
Vientiane
Vilnius
Warsaw
Washington DC
Wellington
Windhoek
Winnipeg
Wuhan
Xi'an
Yamoussoukro
Yangon
Yaounde
Yekaterinburg
Yerevan
Yokohama
Zagreb
Zanzibar City
Zurich
""", cuts=(80, 180, 350, 600, 850))


# Write output
os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(EXTRA, f, indent=0, ensure_ascii=False)
print(f"Wrote {OUT_PATH}")
print(f"Questions: {len(EXTRA)}")
total = sum(len(v.get('answers', [])) for v in EXTRA.values())
print(f"Total answers: {total}")
