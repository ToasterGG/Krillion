from .util import Q

BANKS = [
    Q("geo-ukcity", "Name a town or city in the UK",
      p="""London
Manchester
Birmingham
Liverpool
Leeds
Glasgow
Edinburgh
Bristol
Sheffield
Newcastle
Cardiff
Belfast
Nottingham
Leicester
Brighton
Oxford
Cambridge
York
Bath
Coventry
Southampton
Portsmouth
Plymouth
Aberdeen
Swansea
Norwich
Exeter
Derby
Stoke-on-Trent|Stoke
Hull|Kingston upon Hull
Middlesbrough
Sunderland
Reading
Luton
Wolverhampton
Bolton
Blackpool
Preston
Bradford
Huddersfield
Blackburn
Burnley
Oldham
Rochdale
Stockport
Wigan
Salford
Warrington
Chester
Crewe
Macclesfield
Wrexham
Newport
Swansea
Bangor
Inverness
Dundee
Stirling
Perth
Dumfries
Ayr
Kilmarnock
Paisley
Livingston
Falkirk
Motherwell
Cumbernauld
East Kilbride
Londonderry|Derry
Lisburn
Newry
Armagh
Coleraine
Ballymena
Enniskillen
Omagh
Dungannon
Portadown
Craigavon
Newtownards
Bangor
Holywood
Carrickfergus
Larne
Antrim
Ballyclare
Comber
Donaghadee
Warwick
Leamington Spa|Royal Leamington Spa
Stratford-upon-Avon|Stratford
Cheltenham
Gloucester
Swindon
Salisbury
Winchester
Chichester
Canterbury
Dover
Maidstone
Guildford
Woking
Croydon
Watford
Slough
High Wycombe
Aylesbury
Basingstoke
Andover
Bournemouth
Poole
Weymouth
Torquay
Penzance
Truro
Newquay
Falmouth
Barnstaple
Taunton
Yeovil
Wells
Dorchester
Shaftesbury
Bridport
Sherborne
Blandford Forum
Wimborne
Christchurch
Lymington
Ryde
Newport
Cowes
Sandown
Shanklin
Ventnor
Bembridge
Freshwater
Yarmouth
Totland""",
      t="""Ipswich
Colchester
Chelmsford
Southend-on-Sea|Southend
Basildon
Harlow
Stevenage
Hemel Hempstead
St Albans
Hatfield
Welwyn Garden City
Bishop's Stortford
Braintree
Clacton-on-Sea|Clacton
Walton-on-the-Naze|Walton
Frinton-on-Sea|Frinton
Harwich
Felixstowe
Lowestoft
Great Yarmouth
Cromer
Sheringham
King's Lynn
Peterborough
Ely
Huntingdon
St Neots
March
Wisbech
Spalding
Boston
Grantham
Lincoln
Grimsby
Scunthorpe
Doncaster
Rotherham
Barnsley
Wakefield
Dewsbury
Halifax
Keighley
Skipton
Harrogate
Ripon
Scarborough
Whitby
Bridlington
Beverley
Goole
Selby
Tadcaster
Wetherby
Otley
Ilkley
Settle
Kirkby Lonsdale
Kendal
Windermere
Ambleside
Keswick
Penrith
Carlisle
Workington
Whitehaven
Barrow-in-Furness|Barrow
Ulverston
Lancaster
Morecambe
Fleetwood
Cleveleys
Lytham St Annes
Kirkham
Chorley
Leyland
Accrington
Darwen
Clitheroe
Nelson
Colne
Bacup
Rawtenstall
Ramsbottom
Bury
Heywood
Middleton
Chadderton
Failsworth
Royton
Shaw
Uppermill
Glossop
Buxton
Matlock
Bakewell
Ashbourne
Ilkeston
Heanor
Ripley
Alfreton
Chesterfield
Worksop
Retford
Mansfield
Newark
Southwell
Loughborough
Coalville
Hinckley
Nuneaton
Bedworth
Rugby
Kenilworth
Solihull
Sutton Coldfield
Walsall
Wednesbury
West Bromwich
Dudley
Stourbridge
Halesowen
Kidderminster
Bewdley
Bromsgrove
Redditch
Worcester
Malvern
Evesham
Pershore
Tewkesbury
Cirencester
Stroud
Chippenham
Devizes
Trowbridge
Frome
Radstock
Midsomer Norton
Keynsham
Yate
Thornbury
Nailsea
Clevedon
Portishead
Weston-super-Mare
Burnham-on-Sea
Bridgwater
Glastonbury
Street
Shepton Mallet
Castle Cary
Wincanton
Gillingham
Sherborne
Sturminster Newton
Blandford
Wareham
Swanage
Weymouth
Portland
Bridport
Lyme Regis
Seaton
Sidmouth
Exmouth
Dawlish
Teignmouth
Newton Abbot
Totnes
Dartmouth
Kingsbridge
Ivybridge
Plympton
Saltash
Liskeard
Bodmin
Wadebridge
Padstow
St Ives
Hayle
Camborne
Redruth
Helston
Porthleven
Penryn
St Austell
St Blazey
Bodmin
Launceston
Okehampton
Tiverton
Cullompton
Honiton
Axminster
Chard
Ilminster
Somerton
Street
Wells
Shepton
Glastonbury""",
      s="""Ashford
Folkestone
Dover
Deal
Sandwich
Ramsgate
Margate
Broadstairs
Herne Bay
Whitstable
Faversham
Sittingbourne
Sheerness
Chatham
Gillingham
Rochester
Gravesend
Dartford
Sevenoaks
Tonbridge
Tunbridge Wells|Royal Tunbridge Wells
Crowborough
Uckfield
Lewes
Newhaven
Seaford
Eastbourne
Bexhill
Hastings
St Leonards
Rye
Battle
Crawley
Horsham
Haywards Heath
Burgess Hill
East Grinstead
Reigate
Redhill
Epsom
Ewell
Kingston upon Thames|Kingston
Richmond
Twickenham
Hounslow
Uxbridge
Southall
Ealing
Brentford
Hammersmith
Kensington
Chelsea
Westminster
Camden
Islington
Hackney
Tower Hamlets
Greenwich
Woolwich
Bexleyheath
Bromley
Beckenham
Sutton
Merton
Wimbledon
Tooting
Streatham
Dulwich
Deptford
Lewisham
Catford
Eltham
Erith
Romford
Hornchurch
Dagenham
Barking
Ilford
Walthamstow
Leyton
Edmonton
Enfield
Potters Bar
Barnet
Finchley
Hendon
Harrow
Wealdstone
Stanmore
Edgware
Borehamwood
Radlett
St Albans
Harpenden
Berkhamsted
Tring
Chesham
Amersham
Beaconsfield
Marlow
Maidenhead
Windsor
Eton
Ascot
Bracknell
Camberley
Farnborough
Aldershot
Farnham
Godalming
Haslemere
Petersfield
Horndean
Waterlooville
Havant
Emsworth
Chichester
Bognor Regis
Littlehampton
Worthing
Shoreham
Steyning
Henfield
Hassocks
Burgess Hill""",
      r="""Aberystwyth
Llanelli
Carmarthen
Haverfordwest
Pembroke
Tenby
Cardigan
New Quay
Aberaeron
Lampeter
Brecon
Builth Wells
Llandrindod Wells
Rhayader
Newtown
Welshpool
Oswestry
Shrewsbury
Ludlow
Bridgnorth
Telford
Stafford
Cannock
Lichfield
Tamworth
Burton upon Trent
Swadlincote
Ashby-de-la-Zouch
Coalville
Melton Mowbray
Oakham
Stamford
Bourne
Spalding
Holbeach
Long Sutton
Skegness
Mablethorpe
Louth
Horncastle
Sleaford
Grantham
Bourne
Market Deeping
Deeping St James
Yaxley
Ramsey
St Ives
Godmanchester
Royston
Saffron Walden
Haverhill
Sudbury
Halstead
Witham
Maldon
Burnham-on-Crouch
South Woodham Ferrers
Wickford
Benfleet
Hadleigh
Rayleigh
Leigh-on-Sea
Southend
Shoeburyness
Canvey Island
Stanford-le-Hope
Grays
Tilbury
Purfleet
Rainham
Upminster
Ockendon
Brentwood
Ingatestone
Billericay
Basildon
Wickford
Chelmsford
Great Dunmow
Bishop's Stortford
Saffron Walden
Royston
Letchworth
Baldock
Hitchin
Biggleswade
Sandy
St Neots
Cambridge
Newmarket
Bury St Edmunds
Thetford
Diss
Attleborough
Wymondham
Dereham
Fakenham
Holt
Sheringham
North Walsham
Stalham
Wroxham
Aylsham
Reepham
Swaffham
Downham Market
Wisbech
Chatteris
March
Whittlesey
Yaxley
Peterborough
Oundle
Thrapston
Kettering
Corby
Wellingborough
Rushden
Daventry
Towcester
Brackley
Banbury
Bicester
Witney
Burford
Carterton
Faringdon
Wantage
Didcot
Abingdon
Oxford
Kidlington
Thame
Aylesbury
Buckingham
Bletchley
Milton Keynes
Newport Pagnell
Olney
Woburn
Leighton Buzzard
Dunstable
Luton
Hitchin""",
      d="""Amlwch
Holyhead
Llangefni
Pwllheli
Porthmadog
Blaenau Ffestiniog
Dolgellau
Bala
Machynlleth
Aberdovey
Barmouth
Harlech
Criccieth
Caernarfon
Bangor
Llandudno
Colwyn Bay
Rhyl
Prestatyn
Flint
Mold
Denbigh
Ruthin
Corwen
Llangollen
Chirk
Wrexham
Buckley
Connah's Quay
Ellesmere Port
Neston
Heswall
Bebington
Birkenhead
Wallasey
Hoylake
West Kirby
Formby
Southport
Ormskirk
Skelmersdale
St Helens
Widnes
Runcorn
Northwich
Winsford
Middlewich
Sandbach
Congleton
Alsager
Kidsgrove
Newcastle-under-Lyme
Leek
Cheadle
Stone
Uttoxeter
Rugeley
Hednesford
Brownhills
Bloxwich
Willenhall
Bilston
Tipton
Oldbury
Smethwick
Rowley Regis
Cradley Heath
Brierley Hill
Kingswinford
Amblecote
Wordsley
Sedgley
Coseley
Bilston
Wednesfield
Bentley
Darlaston
Pelsall
Aldridge
Streetly
Shenstone
Fazeley
Atherstone
Polesworth
Coleshill
Castle Bromwich
Chelmsley Wood
Shirley
Knowle
Dorridge
Hockley Heath
Earlswood
Tanworth-in-Arden
Alcester
Studley
Astwood Bank
Inkberrow
Feckenham
Hanbury
Droitwich
Ombersley
Hartlebury
Stourport
Bewdley
Cleobury Mortimer
Tenbury Wells
Bishop's Castle
Church Stretton
Craven Arms
Clun
Knighton
Presteigne
Hay-on-Wye
Talgarth
Crickhowell
Abergavenny
Monmouth
Chepstow
Caldicot
Magor
Usk
Pontypool
Cwmbran
Newport
Risca
Blackwood
Ebbw Vale
Tredegar
Brynmawr
Abertillery
Blaina
Nantyglo
Bargoed
Caerphilly
Ystrad Mynach
Bargoed
Merthyr Tydfil
Aberdare
Mountain Ash
Pontypridd
Tonypandy
Porth
Treorchy
Maesteg
Bridgend
Porthcawl
Port Talbot
Neath
Swansea
Gorseinon
Llanelli
Burry Port
Kidwelly
Carmarthen
Whitland
Narberth
Tenby
Pembroke Dock
Milford Haven
Haverfordwest
Fishguard
Cardigan
Newcastle Emlyn
Llandysul
Llanybydder
Llandovery
Llanwrtyd Wells
Builth Wells
Llanfairpwllgwyngyll""",
      k="""Llanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogogoch
Llanfairpwll
Bishop's Castle
Whitby
Bourton-on-the-Water
Cheddar
Castle Combe
Bibury
Rye
Portmeirion
Mousehole
Robin Hood's Bay
Staithes
Shaftesbury
Fowey
Polperro
Mevagissey
Clovelly
Lynton
Lynmouth
Bowness-on-Windermere
Hawkshead
Kirkby Lonsdale
Skipton
Grassington
Hawes
Masham
Helmsley
Pickering
Kirkbymoorside
Grosmont
Goathland
Saltaire
Haworth
Hebden Bridge
Todmorden
Mytholmroyd
Sowerby Bridge
Holmfirth
Marsden
Slaithwaite
Delph
Dobcross
Uppermill
Diggle
Scapegoat Hill
Bacup
Rawtenstall
Ramsbottom
Edenfield
Helmshore
Haslingden
Great Harwood
Rishton
Oswaldtwistle
Church
Clayton-le-Moors
Padiham
Brierfield
Barnoldswick
Earby
Foulridge
Trawden
Winewall
Wycoller
Sabden
Mellor
Mellor Brook
Pleasington
Hoghton
Brindle
Whittle-le-Woods
Bamber Bridge
Walton-le-Dale
Much Hoole
Croston
Mawdesley
Parbold
Appley Bridge
Wrightington
Standish
Coppull
Adlington
Heapey
Anglezarke
Rivington
Belmont
Turton
Edgworth
Darwen
Hoddlesden
Tockholes
Chapeltown
Egerton
Bromley Cross
Harwood
Bradshaw
Farnworth
Kearsley
Little Lever
Radcliffe
Whitefield
Prestwich
Unsworth
Simister
Rhodes
Alkrington
Middleton
Chadderton
Hollinwood
Lees
Springhead
Grotton
Lydgate
Denshaw
Delph"""),

    Q("geo-river", "Name a river",
      p="""Thames
Nile
Amazon
Mississippi
Yangtze
Seine
Danube
Rhine
Mersey
Severn
Trent
Clyde
Tyne
Humber
Avon
Shannon
Loire
Volga
Ganges
Euphrates
Tigris
Colorado
Missouri
Ob
Congo
Niger
Zambezi
Mekong
Yellow River
Indus
Brahmaputra
Rhone
Elbe
Oder
Vistula
Don
Dnieper
Ural
Amur
Lena
Yenisei
Murray
Darling
Orinoco
Parana
Paraguay
Uruguay
Rio Grande
Yukon
Mackenzie
St Lawrence
Hudson
Potomac
Ohio
Tennessee
Arkansas
Red River
Brazos
Pecos
Snake
Columbia
Fraser
Nelson
Churchill
Saskatchewan
Peace
Athabasca
Slave
Cameron
Seine
Somme
Marne
Oise
Garonne
Dordogne
Loire
Cher
Vienne
Creuse
Charente
Durance
Isere
Saone
Meuse
Moselle
Weser
Main
Neckar
Spree
Havel
Saale
Ems
Lippe
Ruhr
Lech
Inn
Salzach
Morava
Drava
Sava
Tisza
Prut
Dniester
Bug
Neman
Daugava
Neva
Volkhov
Svir
Pechora
Mezen
Onega
Northern Dvina
Kama
Oka
Don
Kuban
Terek
Kura
Aras
Helmand
Syr Darya
Amu Darya
Ili
Irtysh
Tobol
Ishim
Angara
Aldan
Vilyuy
Kolyma
Yukon
Kuskokwim
Copper
Nass
Skeena
Fraser
Thompson
Okanagan
Kootenay
Flathead
Green
San Juan
Gila
Salt
Verde
Platte
Republican
Niobrara
Kansas
Osage
White
Wabash
Illinois
Wisconsin
Minnesota
Des Moines
Cedar
Iowa
Platte
Wabash
Cumberland
Kentucky
Allegheny
Monongahela
Delaware
Susquehanna
Lehigh
Schuylkill
Shenandoah
James
Roanoke
Savannah
Altamaha
Chattahoochee
Alabama
Tombigbee
Pearl
Mobile""",
      t="""Test
Itchen
Hampshire Avon
Bristol Avon
Warwickshire Avon
Devon Avon
Dart
Exe
Tamar
Tavy
Fowey
Camel
Torridge
Taw
Lyn
Erme
Yealm
Teign
Otter
Clyst
Parrett
Brue
Axe
Frome
Kennet
Loddon
Wey
Mole
Thames
Cherwell
Evenlode
Windrush
Coln
Leach
Churn
Isis
Pang
Lambourn
Wye
Severn
Teme
Lugg
Arrow
Onny
Clun
Vyrnwy
Dee
Clwyd
Teifi
Towy
Taf
Tawe
Neath
Usk
Wye
Ebbw
Rhymney
Cynon
Taff
Ogmore
Llynfi
Afan
Gwendraeth
Taf
Cleddau
Tywi
Irfon
Elan
Wye
Ystwyth
Rheidol
Dovey
Dyfi
Mawddach
Conwy
Ogwen
Glaslyn
Tyweryn
Alwen
Alyn
Wheelock
Weaver
Dane
Bollin
Tame
Goyt
Etherow
Medlock
Irk
Irwell
Roch
Croal
Douglas
Yarrow
Lostock
Chor
Sankey
Glaze
Mersey
Dee
Weaver
Gowy
Ellesmere
Widnes
Sankey
Alt
Crossens
Ribble
Darwen
Hodder
Calder
Lune
Wyre
Conder
Lune
Cocker
Derwent
Greta
Eden
Eamont
Lowther
Irthing
Tyne
North Tyne
South Tyne
Wear
Tees
Swale
Ure
Nidd
Wharfe
Aire
Calder
Don
Rother
Dearne
Sheaf
Porter
Loxley
Rivelin
Don
Trent
Soar
Tame
Blythe
Anker
Mease
Dove
Manifold
Churnet
Tern
Rodney
Severn
Worcester
Stour
Avon""",
      s="""Yamuna
Ghaghara
Son
Gandak
Kosi
Chambal
Betwa
Narmada
Tapti
Godavari
Krishna
Kaveri
Mahanadi
Sabarmati
Sutlej
Beas
Ravi
Chenab
Jhelum
Kabul
Kunar
Swat
Hunza
Shyok
Zanskar
Teesta
Meghna
Padma
Irrawaddy
Salween
Chao Phraya
Red River
Song Da
Perfume River
Mekong
Tonle Sap
Srepok
Sekong
Mahakam
Barito
Kapuas
Rajang
Musi
Indragiri
Kampar
Klang
Perak
Pahang
Kelantan
Chindwin
Sittaung
Kraburi
Han
Yangtze
Jialing
Min
Wu
Lancang
Yalong
Dad
Huai
Hai
Liao
Songhua
Nen
Ussuri
Sungari
Yalu
Tumen
Onon
Kherlen
Selenge
Orkhon
Tuul
Ili
Tarim
Yarkand
Aksu
Hotan
Keriya
Cherchen
Shule
Heihe
Wei
Jing
Luo
Fen
Yongding
Zhui
Xiang
Gan
Mei
Qiantang
Ou
Jiao
Yuan
Zi
Wu
Chu
Huai""",
      r="""Nile tributaries
Atbara
Blue Nile
White Nile
Sobat
Bahr el Ghazal
Bahr el Jebel
Kagera
Ruvubu
Rusizi
Malagarasi
Rufiji
Wami
Pangani
Tana
Athi
Galana
Juba
Shebelle
Awash
Omo
Baro
Benue
Kaduna
Sokoto
Ogun
Osun
Cross
Sanaga
Ogooue
Kouilou
Congo
Ubangi
Kasai
Lualaba
Lomami
Aruwimi
Ituri
Ruzizi
Malagarasi
Luangwa
Kafue
Chambeshi
Shire
Zambezi
Cuando
Kafue
Save
Runde
Limpopo
Olifants
Crocodile
Komati
Maputo
Usutu
Pongola
Tugela
Umzimvubu
Great Fish
Orange
Vaal
Caledon
Molopo
Nossob
Auob
Okavango
Cuito
Cunene
Cubango
Zambezi
Chobe
Luangwa
Luapula
Tanganyika
Malagarasi
Ruzizi
Lukuga
Lualaba
Kasai
Sankuru
Lulonga
Ruki
Tshuapa
Mongala
Itimbiri
Aruwimi""",
      d="""Yenisei
Angara
Lower Tunguska
Stony Tunguska
Kotuy
Olenyok
Anabar
Khatanga
Olenek
Indigirka
Alazeya
Kolyma
Anadyr
Penzhina
Okhotsk
Uda
Tugur
Amgun
Bureya
Zeya
Shilka
Argun
Kerulen
Ning
Sungacha
Iman
Bikin
Koppi
Tumnin
Samarga
Kema
Avvakumovka
Razdolnaya
Tumen
Chongchon
Taedong
Han
Imjin
Geum
Yeongsan
Seomjin
Nakdong
Hyeongsan
Taehwa
Osip
Samcheok
Yangyang
Gangneung
Jusu
Boseong""",
      k="""Wharfe
Churn
Hull
Gypsey Race
Nene
Welland
Witham
Bain
Bure
Wensum
Yare
Waveney
Alde
Deben
Stour
Orwell
Colne
Chelmer
Crouch
Roach
Thames
Darent
Medway
Stour
Rother
Cuckmere
Ouse
Adur
Arun
Rother
Brede
Tillingham
Pannel
Bexhill
Combe Haven
Bourne
Walland
Denge
Pent
Colne
Brain
Blackwater
Chelmer
Ter
Pant
Roman River
Colne
Stour
Box
Brett
Gipping
Orwell
Deben
Alde
Butley
Ore
Yox
Minsmere
Dunwich
Blyth
Waveney
Yare
Wensum
Tud
Nar
Wissey
Little Ouse
Lark
Thet
Wensum
Bure
Ant
Thurne
Hickling
Heigham Sound
Candle Dyke"""),

    Q("geo-ukcounty", "Name a county of the UK",
      p="""Yorkshire
Lancashire
Devon
Cornwall
Kent
Essex
Sussex
Norfolk
Suffolk
Somerset
Dorset
Hampshire
Surrey
Cheshire
Cumbria
Lincolnshire
Derbyshire
Staffordshire
Nottinghamshire
Leicestershire
Warwickshire
Worcestershire
Shropshire
Herefordshire
Gloucestershire
Oxfordshire
Buckinghamshire
Berkshire
Wiltshire
Hertfordshire
Bedfordshire
Cambridgeshire
Northamptonshire
Durham
Northumberland
Tyne and Wear
Merseyside
Greater Manchester
West Midlands
South Yorkshire
West Yorkshire
North Yorkshire
East Yorkshire
East Sussex
West Sussex
Midlands
Anglesey
Gwynedd
Powys
Ceredigion
Pembrokeshire
Carmarthenshire
Swansea
Cardiff
Monmouthshire
Denbighshire
Flintshire
Wrexham
Conwy
Highland
Lothian
Fife
Aberdeenshire
Ayrshire
Dumfries and Galloway
Borders
Strathclyde
Argyll
Perthshire
Stirlingshire
Lanarkshire
Renfrewshire
Antrim
Down
Armagh
Tyrone
Fermanagh
Londonderry
Derry
Belfast
Ulster
Munster
Leinster
Connacht""",
      t="""Rutland
Isle of Wight
Isles of Scilly
Greater London
City of London
Bristol
Medway
Warrington
Halton
Thurrock
Southend-on-Sea
Luton
Reading
Slough
Windsor and Maidenhead
Bracknell Forest
West Berkshire
Wokingham
Milton Keynes
Peterborough
Cambridgeshire
Huntingdonshire
Isle of Ely
North Lincolnshire
North East Lincolnshire
East Riding of Yorkshire
South Gloucestershire
North Somerset
Bath and North East Somerset
Swindon
Plymouth
Torbay
Bournemouth
Poole
Christchurch
Portsmouth
Southampton
Isle of Wight
Brighton and Hove
Eastbourne
Hastings
Canterbury
Dover
Thanet
Shepway
Folkestone and Hythe
Ashford
Maidstone
Tonbridge and Malling
Sevenoaks
Dartford
Gravesham
Swale
Medway
Rochester
Gillingham
Chatham
Sittingbourne
Faversham
Ramsgate
Margate
Broadstairs""",
      s="""Ceredigion
Radnorshire
Brecknockshire
Montgomeryshire
Merionethshire
Denbighshire
Flintshire
Caernarfonshire
Anglesey
Cardiganshire
Carmarthenshire
Pembrokeshire
Glamorgan
Gwent
Clwyd
Dyfed
Gwynedd
Powys
West Glamorgan
Mid Glamorgan
South Glamorgan
Gwent
Midlothian
East Lothian
West Lothian
Berwickshire
Roxburghshire
Selkirkshire
Peeblesshire
Dumfriesshire
Kirkcudbrightshire
Wigtownshire
Ayrshire
Renfrewshire
Lanarkshire
Dunbartonshire
Stirlingshire
Clackmannanshire
Kinross-shire
Perthshire
Angus
Kincardineshire
Aberdeenshire
Banffshire
Morayshire
Nairnshire
Inverness-shire
Ross-shire
Cromartyshire
Sutherland
Caithness
Argyll
Bute
Orkney
Shetland
Western Isles
Na h-Eileanan Siar
Stirlingshire
Dumbarton
Clydebank
Bearsden
Milngavie
Cumbernauld
East Kilbride
Hamilton
Motherwell
Airdrie
Coatbridge
Paisley
Greenock
Port Glasgow
Johnstone
Kilmarnock
Irvine
Ayr
Troon
Prestwick
Dumfries
Stranraer
Kirkcudbright
Wigtown
Hawick
Galashiels
Jedburgh
Peebles
Selkirk
Kelso
Duns
Haddington
North Berwick
Musselburgh
Dalkeith
Penicuik
Livingston
Bathgate
Linlithgow
Bo'ness
Falkirk
Grangemouth
Stirling
Alloa
Dunfermline
Kirkcaldy
Glenrothes
Leven
Cowdenbeath
Dundee
Perth
Forfar
Arbroath
Montrose
Brechin
Aberdeen
Peterhead
Fraserburgh
Banff
Buckie
Elgin
Forres
Nairn
Inverness
Dingwall
Fort William
Oban
Campbeltown
Lochgilphead
Rothesay
Stornoway
Kirkwall
Lerwick""",
      r="""Huntingdonshire
Holland
Kesteven
Lindsey
Holderness
Ravensbourne
Richmondshire
Allerdale
Copeland
Barrow
Eden
South Lakeland
Craven
Hambleton
Ryedale
Selby
Harrogate
Scarborough
York
Beverley
Boothferry
Holderness
Cleethorpes
Grimsby
Great Grimsby
Scunthorpe
Glanford
Brigg
Lincoln
North Kesteven
South Kesteven
West Lindsey
East Lindsey
Boston
South Holland
Waveney
Suffolk Coastal
Babergh
Mid Suffolk
Forest Heath
St Edmundsbury
Ipswich
Colchester
Tendring
Braintree
Uttlesford
Harlow
Epping Forest
Brentwood
Chelmsford
Maldon
Rochford
Castle Point
Basildon
Thurrock
Southend
Billericay
Brentwood
Romford
Hornchurch""",
      d="""Radnorshire
Montgomeryshire
Brecknockshire
Cromartyshire
Kinross-shire
Clackmannanshire
Nairnshire
Banffshire
Kincardineshire
Berwickshire
Peeblesshire
Selkirkshire
Roxburghshire
Wigtownshire
Kirkcudbrightshire
Bute
Caithness
Sutherland
Ross-shire
Inverness-shire
Morayshire
Aberdeenshire
Angus
Perthshire
Stirlingshire
Dunbartonshire
Renfrewshire
Ayrshire
Lanarkshire
Lothian
Dumfriesshire
Fifeshire
Orkney
Zetland
Shetland
Haddingtonshire
Edinburghshire
Linlithgowshire
Dumbartonshire
Forfarshire
Elginshire
Nairn
Cromarty
Inverness
Ross
Sutherland
Caithness
Stirling
Clackmannan
Kinross
Fife
Dunbarton
Renfrew
Ayr
Lanark
Wigton
Kirkcudbright
Dumfries
Roxburgh
Selkirk
Peebles
Berwick
Haddington
Edinburgh
Linlithgow
Bute
Argyll
Perth
Forfar
Kincardine
Banff
Aberdeen
Moray
Nairn
Inverness
Ross and Cromarty
Sutherland
Orkney and Shetland""",
      k="""Middlesex
Monmouthshire
Huntingdonshire
Westmorland
Cumberland
Rutland
Soke of Peterborough
Isle of Ely
Liberty of Ely
Cinque Ports
Romney Marsh
Denge Marsh
Windsor Forest
Rockingham Forest
Whittlewood Forest
Salcey Forest
Sherwood Forest
Charnwood Forest
Delamere Forest
Epping Forest
Hainault Forest
Waltham Forest
Enfield Chase
Barnes Common
Wimbledon Common
Banstead Downs
Epsom Downs
Walton Heath
Ashdown Forest
St Leonard's Forest
Tilgate Forest
Alice Holt Forest
Woolmer Forest
Bere Forest
New Forest
Chasewater
Cannock Chase
Needwood Forest
Feckenham Forest
Malvern Chase
Kingswood Forest"""),

    Q("geo-uklandmark", "Name a UK landmark",
      p="""Big Ben
London Eye
Tower Bridge
Buckingham Palace
Stonehenge
The Shard
Tower of London
Westminster Abbey
St Paul's Cathedral
Trafalgar Square
Piccadilly Circus
Hyde Park
Windsor Castle
Edinburgh Castle
Loch Ness
Giant's Causeway
Snowdon
Ben Nevis
White Cliffs of Dover
Blackpool Tower
Angel of the North
Clifton Suspension Bridge
The Gherkin
Hadrian's Wall
Balmoral Castle
Holyrood Palace
Millennium Dome|O2 Arena
Tate Modern
British Museum
National Gallery
Natural History Museum
Victoria and Albert Museum|V&A
Royal Albert Hall
Hampton Court Palace
Kew Gardens
Chester Zoo
Alton Towers
Thorpe Park
Legoland Windsor
Cheddar Gorge
Durdle Door
Jurassic Coast
Seven Sisters
Beachy Head
Land's End
St Michael's Mount
Eden Project
Roman Baths
Royal Crescent
Salisbury Cathedral
York Minster
Durham Cathedral
Canterbury Cathedral
Winchester Cathedral
Stratford-upon-Avon
Anne Hathaway's Cottage
Warwick Castle
Alnwick Castle
Bamburgh Castle
Bodiam Castle
Conwy Castle
Caernarfon Castle
Harlech Castle
Tintagel Castle
Corfe Castle
Dover Castle
Leeds Castle
Hever Castle
Hampton Court
Blenheim Palace
Chatsworth House
Castle Howard
Waddesdon Manor
Highclere Castle
Hogwarts Express
Glenfinnan Viaduct
Forth Bridge
Forth Road Bridge
Queensferry Crossing
Arthur's Seat
Calton Hill
Royal Mile
Princes Street
Scott Monument
Kelvingrove
Loch Lomond
Glen Coe
Isle of Skye
Fingal's Cave
Callanish Stones
Skara Brae
Ring of Brodgar
Brough of Birsay
Dunrobin Castle
Culloden
Bannockburn
Scone Palace
Stirling Castle
Urquhart Castle
Eilean Donan
Inveraray Castle
Cairngorms
Neist Point
Old Man of Storr
Quiraing
Fairy Pools
Ben More
Suilven
Scafell Pike
Helvellyn
Catbells
Lake Windermere
Ullswater
Derwentwater
Buttermere
Wastwater
Aira Force
Hardknott Pass
Wrynose Pass
Malham Cove
Gordale Scar
Ingleborough
Pen-y-ghent
Whernside
Three Peaks
Kinder Scout
Mam Tor
Stanage Edge
Chatsworth
Peak Cavern
Speedwell Cavern
Blue John Cavern
Cheddar Caves
Wookey Hole
Glastonbury Tor
Avebury
Silbury Hill
West Kennet Long Barrow
Lacock
Castle Combe
Bibury
Bourton-on-the-Water
Cotswolds
Blenheim
Oxford University
Cambridge University
King's College Chapel
Radcliffe Camera
Bridge of Sighs
Bodleian Library
Christ Church
Trinity College
St John's College
Magdalene College
Eton College
Harrow School
Winchester College
Rugby School
Charterhouse
Westminster School
St Paul's School
Harrow
Wembley Stadium
Lord's
The Oval
Twickenham Stadium
Ascot Racecourse
Epsom Downs
Aintree
Cheltenham Racecourse
Goodwood
Silverstone
Old Trafford
Anfield
Etihad Stadium
Emirates Stadium
Tottenham Hotspur Stadium
Stamford Bridge
Villa Park
St James' Park
Elland Road
Hillsborough
Molineux
Goodison Park
Selhurst Park
Craven Cottage
Brentford Community Stadium
London Stadium
Principality Stadium
Murrayfield
Aviva Stadium
Croke Park
Hampden Park
Celtic Park
Ibrox""",
      t="""Portmeirion
Blenheim Palace
Chatsworth House
Castle Howard
Blenheim
Waddesdon
Stourhead
Studley Royal
Fountains Abbey
Rievaulx Abbey
Bolton Abbey
Whitby Abbey
Tintern Abbey
Glastonbury Abbey
Glastonbury Tor
Tintagel
Dunstanburgh Castle
Warkworth Castle
Lindisfarne Castle
Lindisfarne Priory
Bamburgh
Dunstanburgh
Chillingham Castle
Alnwick Garden
Cragside
Wallington
Housesteads
Vindolanda
Birdoswald
Chesters
Coria
Arbeia
Segedunum
Binchester
Piercebridge
Richborough
Portchester
Pevensey
Hastings
Battle Abbey
Bodiam
Scotney
Sissinghurst
Hever
Penshurst
Knole
Ightham Mote
Chartwell
Hever Castle
Leeds Castle
Dover Castle
Walmer Castle
Deal Castle
Sandwich
Richborough
Reculver
Canterbury
St Augustine's Abbey
St Martin's Church
Dover
Folkestone
Romney Marsh
Dungeness
Rye
Camber Castle
Winchelsea
Battle
Herstmonceux
Bodiam""",
      s="""Forth Bridge
Queensferry Crossing
Forth Road Bridge
Tay Bridge
Royal Border Bridge
Glenfinnan Viaduct
Ribblehead Viaduct
Ouse Valley Viaduct
Digswell Viaduct
Welwyn Viaduct
Harringworth Viaduct
Leaderfoot Viaduct
Cullen Viaduct
Findhorn Viaduct
Dandry Mire Viaduct
Smardale Viaduct
Arten Gill Viaduct
Ais Gill
Blea Moor
Batty Moss
Ribblehead
Garsdale
Dent Head
Shotlock
Crosby Garrett
Orton Scar
Sunbiggin
Great Asby
Hoff
Colby
Appleby
Kirkby Thore
Long Marton
Culgaith
Langwathby
Lazonby
Armathwaite
Wetheral
Carlisle
Haltwhistle
Bardon Mill
Haydon Bridge
Hexham
Corbridge
Riding Mill
Stocksfield
Prudhoe
Wylam
Blaydon
Newcastle
Gateshead
Chester-le-Street
Durham
Ferryhill
Darlington
Northallerton
Thirsk
York
Selby
Doncaster
Retford
Newark
Grantham
Peterborough
Huntingdon
St Neots
Sandy
Stevenage
Knebworth
Welwyn
Hatfield
Potters Bar
Finsbury Park
King's Cross
St Pancras
Euston
Paddington
Waterloo
Victoria
Liverpool Street
Fenchurch Street
Cannon Street
Charing Cross
London Bridge
Blackfriars
City Thameslink
Farringdon
Barbican
Moorgate
Old Street
Shoreditch
Bethnal Green
Mile End
Stratford
West Ham
Barking
Upminster
Romford
Shenfield
Chelmsford
Colchester
Ipswich
Norwich
Diss
Stowmarket
Bury St Edmunds
Cambridge
Ely
March
Peterborough""",
      r="""Skara Brae
Maeshowe
Ring of Brodgar
Stones of Stenness
Callanish
Dun Carloway
Gearrannan
Blackhouse
Bostadh
Jarlshof
Mousa Broch
Clickimin
Broch of Gurness
Midhowe
Unstan
Cuween
Quoyness
Knap of Howar
Papa Westray
Noltland
Links of Noltland
Westray
Rousay
Eday
Stronsay
Sanday
North Ronaldsay
Papa Stronsay
Shapinsay
Hoy
Flotta
Fara
Cava
Rysa
Swona
Stroma
Pentland Firth
Duncansby Stacks
John o' Groats
Dunnet Head
Thurso
Wick
Dunbeath
Helmsdale
Brora
Golspie
Dornoch
Tain
Invergordon
Dingwall
Beauly
Muir of Ord
Conon Bridge
Alness
Evanton
Fearn
Portmahomack
Tarbat
Shandwick
Nigg
Cromarty
Rosemarkie
Fortrose
Avoch
Munlochy
Kessock
Inverness""",
      d="""Cerne Abbas Giant
Long Man of Wilmington
Uffington White Horse
Westbury White Horse
Alton Barnes White Horse
Hackpen White Horse
Marlborough White Horse
Cherhill White Horse
Broad Town White Horse
Pewsey White Horse
Devizes White Horse
Osmington White Horse
Weymouth White Horse
Litlington White Horse
Hindhead White Horse
Woolbury White Horse
Pimperne White Horse
Sutton Veny White Horse
Rockley White Horse
Liddington White Horse
Barbury White Horse
Bratton White Horse
Eddington White Horse
Inkpen White Horse
Ham Hill White Horse
Fovant Badges
Bulford Kiwi
Sham Castle
Lansdown Monument
Beckford's Tower
Brown Willy
Rough Tor
Cheesewring
Jamaica Inn
Bodmin Moor
Dozmary Pool
Hurlers
Cheesewring
Men-an-Tol
Lanyon Quoit
Chûn Quoit
Mên Scryfa
Carn Euny
Chysauster
Pendeen Watch
Cape Cornwall
Land's End
Nanjizal
Porthcurno
Minack
Treen
Porthgwarra
Lamorna
Mousehole
Newlyn
Penzance
St Michael's Mount
Marazion
Praa Sands
Porthleven
Loe Bar
Gunwalloe
Mullion
Kynance
Lizard Point
Cadgwith
Coverack
St Keverne
Helford
Mawnan
Falmouth
St Mawes
Pendennis
St Anthony
Portscatho
Veryan
Nare Head
Dodman Point
Mevagissey
Charlestown
Par
Fowey
Polperro
Looe
Whitsand
Rame Head
Maker
Cawsand
Kingsand
Devonport
Plymouth Hoe
Smeaton's Tower
Royal Citadel
Mount Edgcumbe
Cremyll
Torpoint
Antony
St Germans
Port Eliot
Trematon
Saltash
Tamar
Calstock
Cotehele
Morwellham
Bere Alston
Yelverton
Princetown
Dartmoor
Haytor
Hound Tor
Bowerman's Nose
Wistman's Wood
Lydford Gorge
Brent Tor
Sharp Tor
Sheepstor
Burrator""",
      k="""Dunmore Pineapple
A la Ronde
Blaise Hamlet
Brodick Castle
Culzean Castle
Dunrobin
Duns Castle
Fyvie Castle
Craigievar
Crathes
Drum Castle
Muchalls
Dunnottar
Crathes
Balfluig
Leith Hall
Fyvie
Haddo House
House of Dun
Edzell
Glamis
Cortachy
Careston
Fern
Ethie
Guthrie
Letham
Kinblethmont
Aldbar
Brechin
Aberlemno
Meigle
Eassie
Glamis
Kinnaird
Lochlee
Tarff
Tarfside
Clova
Prosen
Cortachy
Airlie
Isla
Ericht
Shee
Clunie
Mar
Muick
Gairn
Dee
Don
Ugie
Ythan
Formartine
Buchan
Mormond
Strichen
Aden
Ugie
Fergus"""),

    Q("geo-london", "Name a London landmark or area",
      p="""Big Ben
Tower Bridge
London Eye
Buckingham Palace
Tower of London
Trafalgar Square
Piccadilly Circus
Leicester Square
Oxford Street
Regent Street
Bond Street
Covent Garden
Soho
Camden
Shoreditch
Brick Lane
Borough Market
South Bank
Westminster
The Shard
Canary Wharf
Greenwich
Kew Gardens
Hyde Park
Regent's Park
St James's Park
Green Park
Hampstead Heath
Richmond Park
Wimbledon
Wembley
St Paul's Cathedral
Westminster Abbey
British Museum
Tate Modern
National Gallery
Natural History Museum
Science Museum
V&A
Royal Albert Hall
King's Cross
Paddington
Victoria
Waterloo
Liverpool Street
Euston
St Pancras
Charing Cross
London Bridge
Blackfriars
Bank
Monument
Tower Gateway
Aldgate
Whitechapel
Bethnal Green
Mile End
Stratford
Hackney
Dalston
Islington
Angel
Highbury
Finsbury Park
Holloway
Archway
Kentish Town
Hampstead
Belsize Park
Swiss Cottage
Kilburn
Willesden
Wembley Park
Ealing
Acton
Shepherd's Bush
White City
Notting Hill
Portobello Road
Ladbroke Grove
Kensington
Chelsea
Belgravia
Pimlico
Vauxhall
Lambeth
Elephant and Castle
Bermondsey
Peckham
Camberwell
Brixton
Clapham
Battersea
Wandsworth
Putney
Fulham
Hammersmith
Chiswick
Brentford
Ealing
Hanwell
Southall
Hayes
Uxbridge
Ruislip
Harrow
Wealdstone
Stanmore
Edgware
Hendon
Golders Green
Finchley
Barnet
Southgate
Palmers Green
Enfield
Edmonton
Tottenham
Wood Green
Alexandra Palace
Muswell Hill
Crouch End
Hornsey
Seven Sisters
Walthamstow
Leyton
Leytonstone
Wanstead
Ilford
Romford
Hornchurch
Dagenham
Barking
East Ham
West Ham
Plaistow
Canning Town
Custom House
Beckton
Thamesmead
Woolwich
Eltham
Sidcup
Bexleyheath
Erith
Dartford
Bromley
Beckenham
Croydon
Sutton
Morden
Wimbledon
Raynes Park
Kingston
Surbiton
Teddington
Twickenham
Richmond
Hampton
Bushy Park
Hampton Court
East Molesey
Esher
Cobham
Weybridge
Walton
Chertsey
Staines
Ashford
Sunbury
Shepperton
Feltham
Hounslow
Cranford
Harlington
Hayes
West Drayton
Yiewsley
Uxbridge""",
      t="""Greenwich Observatory
Cutty Sark
Old Royal Naval College
Painted Hall
Eltham Palace
Horniman Museum
Dulwich Picture Gallery
Syon House
Kew Palace
Richmond Palace
Ham House
Marble Hill
Strawberry Hill
Walpole
Osterley
Boston Manor
Pitzhanger
Gunnersbury
Chiswick House
Hogarth's House
Syon
Kew Bridge
Kew Green
Richmond Green
Petersham
Ham
Kingston
Teddington Lock
Molesey Lock
Sunbury Lock
Walton Lock
Shepperton Lock
Chertsey Lock
Penton Hook
Bell Weir
Old Windsor
Romney Lock
Boveney
Bray
Cookham
Marlow
Hurley
Hambleden
Shiplake
Sonning
Caversham
Mapledurham
Pangbourne
Whitchurch
Goring
Streatley
Moulsford
Wallingford
Benson
Dorchester
Clifton Hampden
Culham
Abingdon
Nuneham
Sandford
Iffley
Osney
Eynsham
Pinkhill
Buscot
Lechlade
Cricklade
Ashton Keynes
Somerford Keynes""",
      s="""Abbey Road
Baker Street
Downing Street
Fleet Street
Threadneedle Street
Lombard Street
Cornhill
Cheapside
Poultry
Cannon Street
Queen Victoria Street
Ludgate Hill
St Paul's Churchyard
Amen Corner
Paternoster Square
Cheapside
King William Street
Leadenhall
Bishopsgate
Houndsditch
Aldgate
Minories
Tower Hill
Great Tower Street
Lower Thames Street
Upper Thames Street
Victoria Embankment
Albert Embankment
Chelsea Embankment
Millbank
Vauxhall Bridge Road
Horseferry Road
Millbank
Parliament Street
Whitehall
Downing Street
The Mall
Birdcage Walk
Horse Guards
Whitehall
Northumberland Avenue
Trafalgar Square
Cockspur Street
Pall Mall
St James's Street
Piccadilly
Regent Street
Oxford Street
New Bond Street
Old Bond Street
Savile Row
Conduit Street
Great Marlborough Street
Carnaby Street
Berwick Street
Wardour Street
Dean Street
Firth Street
Old Compton Street
Greek Street
Romilly Street
Bateman Street
Frerick Street""",
      r="""Charing Cross
Trafalgar Square
National Gallery
St Martin-in-the-Fields
Admiralty Arch
Horse Guards Parade
Banqueting House
Cabinet War Rooms
Downing Street
Ministry of Defence
Parliament Square
Palace of Westminster
Big Ben
Elizabeth Tower
Victoria Tower
Westminster Bridge
Lambeth Bridge
Vauxhall Bridge
Chelsea Bridge
Albert Bridge
Battersea Bridge
Wandsworth Bridge
Putney Bridge
Hammersmith Bridge
Barnes Bridge
Chiswick Bridge
Kew Bridge
Richmond Bridge
Teddington Bridge
Kingston Bridge
Hampton Court Bridge
Walton Bridge
Shepperton Bridge
Chertsey Bridge
Staines Bridge
Albert Bridge
Rotherhithe Tunnel
Blackwall Tunnel
Dartford Tunnel
Rotherhithe
Blackwall
Dartford
Woolwich Ferry
Greenwich Foot Tunnel
Island Gardens
Masthouse Terrace
Canary Wharf Pier
Tower Millennium Pier
London Bridge City Pier
Bankside Pier
Blackfriars Pier
Embankment Pier
Westminster Pier
Millbank Pier
Vauxhall Pier
Battersea Power Station Pier
Cadogan Pier
Chelsea Harbour Pier
Wandsworth Riverside Pier
Putney Pier
Hammersmith Pier
Kew Pier
Richmond Pier""",
      d="""Postman's Park
Bunhill Fields
Crossbones Graveyard
Nunhead Cemetery
Highgate Cemetery
Brompton Cemetery
Kensal Green Cemetery
Abney Park
Tower Hamlets Cemetery
West Norwood Cemetery
Camberwell New Cemetery
Hither Green Cemetery
Elmers End Cemetery
Morden Cemetery
Streatham Cemetery
Tooting Cemetery
Wandsworth Cemetery
Putney Vale Cemetery
Barnes Cemetery
Mortlake Cemetery
Richmond Cemetery
Teddington Cemetery
Hampton Cemetery
Sunbury Cemetery
Feltham Cemetery
Hounslow Cemetery
Southall Cemetery
Greenford Cemetery
Hanwell Cemetery
Uxbridge Cemetery
Hayes Cemetery
Ruislip Cemetery
Pinner Cemetery
Harrow Cemetery
Wealdstone Cemetery
Stanmore Cemetery
Edgwarebury Cemetery
Hendon Cemetery
Golders Green Crematorium
East Finchley Cemetery
Islington Cemetery
St Pancras Cemetery
Highgate Cemetery
Trent Park
Forty Hall
Grovelands
Broomfield Park
Oak Hill Park
Arnos Park
Trent Country Park
Whitewebbs""",
      k="""Severndroog Castle
Vanbrugh Castle
Charlton House
Ranger's House
Morden Hall
Morden Hall Park
Wandle Industrial Museum
Merton Priory
Nonsuch Palace
Nonsuch Park
Cheam
Whitehall
Cheam School
Sutton
Carshalton
Honeywood
Little Holland House
Beddington Park
Carew Manor
Croydon Minster
Addington Palace
Shirley Hills
Coombe
Norwood Grove
Streatham Common
Rookery
Tooting Bec Lido
Brockwell Lido
Parliament Hill Lido
London Fields Lido
Hampstead Ponds
Highgate Ponds
Kenwood Ladies Pond
Mixed Pond
Serpentine Lido
Tooting Bec
Brockwell
Charlton Lido
Hillingdon Lido
Crystal Palace
Sydenham Wells
Beckenham Place
Kelsey Park
Cator Park
Alexandra Recreation Ground
Crystal Palace Park
Dinosaur Court
Paxton Tunnel
Sydenham Hill Wood
Dulwich Wood
College Road
Cox's Walk
Horniman Gardens
Dulwich Village
Dulwich Park
Belair
Brockwell Park
Ruskin Park
Myatt's Fields
Kennington Park
Vauxhall Park
Larkhall Park
Clapham Common
Wandsworth Common
Tooting Common
Streatham Common"""),

    Q("geo-beach", "Name a beach",
      p="""Bondi Beach
Copacabana
Waikiki
Miami Beach
Brighton Beach
Blackpool Beach
Bournemouth Beach
Sandbanks
Newquay
St Ives
Fistral Beach
Perranporth
Woolacombe
Croyde
Padstow
Polzeath
Watergate Bay
Porthcurno
Sennen
Whitsand Bay
Bantham
Bigbury
Blackpool Sands
Slapton Sands
Lyme Regis
West Bay
Weymouth
Swanage
Sandbanks
Hengistbury Head
Highcliffe
Mudeford
Milford on Sea
Calshot
Lee on Solent
Hayling Island
West Wittering
Bognor Regis
Littlehampton
Worthing
Brighton
Hove
Saltdean
Rottingdean
Peacehaven
Newhaven
Seaford
Cuckmere Haven
Birling Gap
Belle Tout
Eastbourne
Pevensey Bay
Bexhill
Hastings
St Leonards
Camber Sands
Jury's Gap
Greatstone
Littlestone
Dymchurch
Hythe
Sandgate
Folkestone
Dover
St Margaret's Bay
Deal
Walmer
Sandwich Bay
Ramsgate
Broadstairs
Margate
Westgate
Birchington
Herne Bay
Whitstable
Leysdown
Minster
Sheerness
Clacton
Frinton
Walton
Holland-on-Sea
Jaywick
Mersea
West Mersea
Brightlingsea
Southend
Thorpe Bay
Shoeburyness
Canvey Island
Great Yarmouth
Gorleston
Lowestoft
Southwold
Walberswick
Dunwich
Aldeburgh
Thorpeness
Sizewell
Minsmere
Kessingland
Pakefield
Hunstanton
Holme
Thornham
Brancaster
Burnham Overy
Wells-next-the-Sea
Blakeney
Cley
Salthouse
Sheringham
Cromer
Overstrand
Mundesley
Bacton
Walcott
Happisburgh
Sea Palling
Winterton
Caister
Skegness
Ingoldmells
Chapel St Leonards
Mablethorpe
Sutton on Sea
Trusthorpe
Cleethorpes
Humberston
Bridlington
Filey
Scarborough
Whitby
Sandsend
Runswick Bay
Staithes
Saltburn
Redcar
Marske
Seaton Carew
Hartlepool
Crimdon
Easington
Seaham
Roker
Sunderland
Whitburn
South Shields
Tynemouth
Whitley Bay
Cullercoats
Seaton Sluice
Blyth
Cambois
Newbiggin
Lynemouth
Amble
Warkworth
Alnmouth
Boulmer
Craster
Embleton
Beadnell
Seahouses
Bamburgh
Budle Bay
Holy Island
Goswick
Cocklawburn
Spittal
Berwick
Eyemouth
Coldingham
St Abbs
Dunbar
North Berwick
Gullane
Portobello
Leith
Edinburgh""",
      t="""Porthminster
Porthmeor
Carbis Bay
Hayle
Gwithian
Godrevy
Portreath
Porthtowan
Perran Sands
Holywell Bay
Crantock
Mawgan Porth
Treyarnon
Constantine
Harlyn
Trebarwith
Crackington
Widemouth
Bude
Northcott
Sandy Mouth
Instow
Westward Ho!
Croyde Bay
Saunton
Putsborough
Ilfracombe
Combe Martin
Lynmouth
Porlock
Minehead
Watchet
Burnham-on-Sea
Brean
Berrow
Weston-super-Mare
Sand Bay
Clevedon
Portishead
Ladye Bay
Kern
Anchor Head
Uphill
Brean Down
St Mary's Bay
Babbacombe
Oddicombe
Maidencombe
Shaldon
Ness
Teignmouth
Dawlish Warren
Dawlish
Holcombe
Coryton
Ladram Bay
Budleigh Salterton
Exmouth
Sandy Bay
Orcombe""",
      s="""Praia da Marinha
Praia da Rocha
Praia do Vau
Praia de Alvor
Praia da Luz
Meia Praia
Praia de Faro
Praia de Cabanas
Praia da Falésia
Praia de Vilamoura
Praia Grande
Praia das Maçãs
Praia de Guincho
Praia da Comporta
Praia de Troia
Praia de Galapinhos
Praia da Ursa
Praia do Guincho
Praia de Odeceixe
Praia da Amoreira
Praia de Monte Clerigo
Praia do Carvoeiro
Praia de Benagil
Praia da Marinha
San Sebastian
La Concha
Playa de Gros
Zarautz
Getaria
Biarritz
Bidart
Saint-Jean-de-Luz
Hossegor
Capbreton
Lacanau
Arcachon
Pyla
Biscarrosse
Mimizan
Les Landes
Contis
Vieux-Boucau
Seignosse
Labenne
Anglet
Hendaye
Socoa
Guéthary
Ciboure""",
      r="""Kynance Cove
Lizard Point
Poldhu
Mullion
Cadgwith
Kennack Sands
Coverack
Porthoustock
Pendower
Carne
Pendower
Veryan
Portscatho
Porthcurnick
Pendower
Nare Head
Gerrans
St Mawes
Summers Beach
Castle Beach
Swanpool
Gyllyngvase
Maenporth
Mawnan Smith
Durgan
Helford
Trebah
Porthallow
Porthkerris
Coverack
Kennack
Black Head
Cadgwith
Poltesco
Porthoustock
Porthallow
Swanpool
Falmouth
Pendennis
St Just
Falmouth Bay
Swanpool
Gyllyngvase
Castle
Tunnel
Meadfoot
Beacon Cove
Anstey's Cove
Babbacombe
Oddicombe
Petitor
Maidencombe
Watcombe
Labrador Bay
Ness Cove
Shaldon
Teignmouth
Dawlish Warren
Dawlish
Holcombe
Teignmouth""",
      d="""Zlatni Rat
Pasjaca
Punta Rata
Sveti Stefan
Kotor
Budva
Petrovac
Sutomore
Bar
Ulcinj
Ada Bojana
Velika Plaza
Copacabana
Ipanema
Leblon
Barra da Tijuca
Flamengo
Botafogo
Arpoador
Sao Conrado
Grumari
Prainha
Praia Vermelha
Joatinga
Recreio
Macumba
Pontal
Itacoatiara
Camburi
Maresias
Juquehy
Baleia
Sao Sebastiao
Ubatuba
Paraty
Trindade
Lopes Mendes
Angra dos Reis
Ilha Grande
Buzios
Arraial do Cabo
Cabo Frio
Araruama
Saquarema
Marica
Niteroi
Icaraí
Itaipu
Piratininga
Camboinhas
Itaipuacu
Grumari""",
      k="""Compton Bay
Freshwater Bay
Totland Bay
Colwell Bay
Yarmouth
Bembridge
Whitecliff Bay
Sandown
Shanklin
Ventnor
Bonchurch
Steephill Cove
Blackgang
Niton
St Catherine's
Brook
Brighstone
Grange Chine
Shippards Chine
Compton Chine
Hanover Point
Alum Bay
Scratchell's Bay
Needles
Totland"""),
]
