from .util import Q, R

BANKS = [
    Q("uk-supermarket", "Name a UK supermarket",
      p="""Tesco
Asda
Sainsbury's|Sainsburys
Morrisons
Aldi
Lidl
Co-op|The Co-operative
Waitrose
Iceland
Marks and Spencer|M&S
Poundland
Boots
Wilko
Home Bargains
B&M
Spar
Nisa
Budgens
Londis
Costcutter
One Stop
Premier
Farmfoods
Heron Foods
""",
      t="""Marks and Spencer Food|M&S Food
Waitrose & Partners
Whole Foods
Harrods
Harvey Nichols
Selfridges
Fortnum and Mason
Booths
Dunnes Stores
SuperValu
Centra
Musgrave
Kwik Save
Somerfield
Safeway
Gateway
Fine Fare
International Stores
Victor Value
Liptons
Galbraiths
""",
      s="""Amazon Fresh
Ocado
Getir
Gorillas
Zapp
Weezy
Jiffy
Deliveroo Hop
Just Eat
Snappy Shopper
Beelivery
Morrisons Daily
Tesco Express
Tesco Metro
Tesco Extra
Sainsbury's Local
Sainsbury's Central
Asda Express
Asda On the Move
Little Waitrose
M&S Simply Food
Aldi Local
Iceland Food Warehouse
Food Warehouse
Poundshop
Quality Save
Poundstretcher
Dealz
Fultons Foods
Poundworld
Jack Fulton
Heron Frozen Foods
Cool Trader
Icelands
Lidl Plus
""",
      r="""Booths
Dobbies Foodhall
Garden Centre
Fenwick Food Hall
Harvey Nichols Foodmarket
Partridges
Bayley and Sage
Macknade
Ludlow Farm Shop
Daylesford
Rhug Estate
Chatsworth Farm Shop
Cowdray Farm Shop
Wigmore Farm Shop
Macknade Fine Foods
Fodder
Cranstons
Booths of Ripon
Village Greens
Gonalston Farm Shop
Welbeck Farm Shop
Ravensdale
Coombs
Hoggs
Bromfields
Andrews
Rookery Farm
Newlyns
Secretts
Macknade
Chapel Down
""",
      d="""Cargo
Cargo Community Store
Kindred
Village Green
Scoop
Bulk Market
Beautiful Planet
Harmony
Infinity Foods
Unicorn Grocery
Green Valley
Wild Oats
Essential Trading
Suma
Green City
Locavore
Food for Thought
Alara
Whole Earth
Biona
Clearspring
Ecotricity
Riverford
Abel and Cole
Mindful Chef
Gousto
HelloFresh
Muscle Food
Wonky Veg
Oddbox
Approved Food
Least of All
Earth Food Love
Hisbe
Daily Bread
Nabhi
Blue Mountain
Food Lovers
Realfoods
""",
      k="""Hisbe
Beal Organic
Cargo of Leith
Locavore
Unicorn Grocery
Infinity Foods
Harmony Wholefoods
Essential Trading
Suma Wholefoods
Tamar Valley
Radford Mill
Daily Bread
Nabhi
Earth Food Love
Rainbow Wholefoods
Bulk Market
Scoop Wholefoods
Approved Food"""),

    Q("uk-chocolate", "Name a British chocolate bar or sweet",
      p="""Dairy Milk|Cadbury Dairy Milk
Galaxy
Mars Bar
Snickers
Twix
Kit Kat
Yorkie
Bounty
Maltesers
Wispa
Flake
Crunchie
Double Decker
Boost
Topic
Picnic
Star Bar
Creme Egg
Mini Eggs
Haribo
Skittles
Smarties
Munchies
Rolo
Aero
Milky Way
Buttons
Freddo
Curly Wurly
Chomp
Fudge
Toffee Crisp
York Fruits
Wine Gums
Jelly Babies
Jelly Tots
Rowntree's Fruit Pastilles
Randoms
Skips
Polo
Extra Strong Mints
Werther's Original
Fox's Glacier Mints
Murray Mints
Butterkist
Parma Violets
Love Hearts
Refreshers
Drumstick
Black Jack
Double Dip
Wham
Swizzels
Sherbet Fountain
Flying Saucer
Cola Bottles
Bubblegum
Chewits
Opal Fruits|Starburst
Maoam
Haribo Starmix
Haribo Tangfastics
Fruit Salad
""",
      t="""Wispa Gold
Dairy Milk Caramel
Dairy Milk Whole Nut
Cadbury Fingers
Cadbury Twirl
Crunchie Blast
Double Decker
Toffee Crisp
Lion Bar
Yorkie Raisin and Biscuit
Maltesers Teasers
Galaxy Caramel
Galaxy Ripple
Galaxy Minstrels
Terry's Chocolate Orange
Terry's All Gold
Green and Blacks
Bournville
Old Jamaica
Rum and Butter
Aztec Bar
Texas Bar
Cabana
Amazin Raisin
Nutty Bar
Golden Cup
Five Boys
Fry's Turkish Delight
Fry's Cream
Fry's Chocolate Cream
Pink Panther
Tiffin
Romance
Bounty Dark
Milkybar
Milkybar Choo
Nestle Crunch
Nestle Animal Bar
Blue Riband
Penguin
Breakaway
Viscount
Club Biscuit
Wagon Wheel
Tunnocks Caramel Wafer
Tunnocks Teacake
Snowball
Teacake
""",
      s="""Lion Bar
Maverick
Toffee Crisp
Nuts About Caramel
Cadbury Marvellous Creations
Cadbury Oreo
Cadbury Daim
Cadbury Egg and Spoon
Cadbury Dairy Milk Oreo
Cadbury Heroes
Cadbury Roses
Cadbury Miniatures
Cadbury Buttons
Cadbury Caramel Nibbles
Cadbury Bitsa Wispa
Cadbury Chomp
Cadbury Curly Wurly
Cadbury Fudge
Cadbury Freddo
Cadbury Dairy Milk Buttons
Nestle Quality Street
Nestle After Eight
Nestle Rolo
Nestle Aero
Nestle Mint Aero
Nestle Drifter
Nestle Toffee Crisp
Nestle Yorkie
Rowntree's Fruit Gums
Rowntree's Randoms
Rowntree's Jelly Tots
Rowntree's Fruit Pastilles
Bassett's Liquorice Allsorts
Bassett's Jelly Babies
Bassett's Wine Gums
Bassett's Murray Mints
Bassett's Sherbet Fountain
Maynards Bassetts
Trebor Extra Strong Mints
Trebor Softmints
Trebor Spearmint
Trebor Mighty Mints
Polo Original
Polo Spearmint
Polo Sugar Free
Fox's Glacier Fruits
Fox's Glacier Mints
Fox's Glacier Kisses
Barratt's Sherbet Fountain
Barratt's Wham
Barratt's Refreshers
Barratt's Spacedust
Barratt's Candy Sticks
Barratt's Flumps
Barratt's Nougat
Refreshers Bar
Swizzels Drumstick
Swizzels Love Hearts
Swizzels Parma Violets
Swizzels Double Lollies
Swizzels Fizzers
Swizzels Rainbow Drops
Swizzels Snap
Swizzels Traffic Lights
Swizzels Mini Love Hearts
Swizzels Drumstick Squashies""",
      r="""Bassett's Liquorice Allsorts
Bassett's Pontefract Cakes
Lion Confectionery
Sharps Toffee
Walkers Toffee
Thorntons Continental
Thorntons Special Toffee
Thorntons Alpini
Thorntons Viennese Truffle
Charbonnel et Walker
Prestat
Rococo
William Curley
Paul A Young
Hotel Chocolat
Amelia Rope
Artisan du Chocolat
Melt Chocolates
La Maison du Chocolat
Pierre Marcolini
Neuhaus
Godiva
Lindt
Sprüngli
Läderach
Vosges
Dolfin
Côte d'Or
Valrhona
Michel Cluizel
Bonnat
Pralus
Amedei
Domori
Taza
Askinosie
Patric
Rogue
Mast Brothers
Dick Taylor
Raaka
""",
      d="""Pontefract Cakes
Liquorice root
Liquorice torpedoes
Liquorice comfits
Liquorice pipes
Liquorice allsorts
Panda liquorice
Salty liquorice
Dutch drop
Zoute drop
Double salt
Heksehyl
Katjes
Haribo Panda
Bassett's Imperials
Bassett's Black Jacks
Bassett's Fruit Salads
Bassett's Sherbet Fountains
Bassett's Dib Dabs
Bassett's Flying Saucers
Bassett's Golf Ball
Bassett's Aniseed Balls
Bassett's Rhubarb and Custard
Bassett's Pear Drops
Bassett's Bon Bons
Bassett's Toffee Bon Bons
Bassett's Mint Imperials
Bassett's Chocolate Limes
Bassett's Kola Cubes
Bassett's Winter Mixture
Bassett's Everton Mints
Bassett's Cough Candy
Bassett's Pineapple Chunks
Bassett's Barley Sugar
Bassett's Rosey Apples
Bassett's Stoned Dates
Bassett's Yorkshire Mixture
Bassett's Uncle Joe's Mint Balls
Uncle Joe's
Everton Mint
Bulls Eyes
Gobstoppers
Aniseed Twists
Black Bullets
Chocolate Tools
""",
      k="""Uncle Joe's Mint Balls
Pontefract Cakes
Everton Mints
Bulls Eyes
Gobstoppers
Aniseed Twists
Black Bullets
Chocolate Tools
Barley Sugar
Cough Candy
Winter Mixture
Yorkshire Mixture
Rhubarb and Custard
Pear Drops
Kola Cubes
Chocolate Limes
Mint Imperials
Toffee Bon Bons
Dib Dab
Flying Saucer
Sherbet Pips
Space Dust
Anglo Bubbly
Barratt's Anglia
Taveners
Needlers
Blue Bird Toffee
Sharps
Riley's Toffee Rolls"""),

    Q("uk-biscuit", "Name a British biscuit",
      p="""Digestive
Rich Tea
Hobnob
Custard Cream
Bourbon
Jammie Dodger
Shortbread
Ginger Nut
Malted Milk
Nice biscuit
Custard Cream
Party Ring
Fig Roll
Garibaldi
Fruit Shortcake
Oat Biscuit
Chocolate Digestive
Chocolate Hobnob
Chocolate Bourbon
Chocolate Custard Cream
Chocolate Finger
Penguin
Club
Viscount
Wagon Wheel
Jaffa Cake
Maryland Cookie
Cookie
Crackers
Cream Cracker
Water Biscuit
Cheese Biscuit
Ritz
TUC
Cheddars
Jacob's
Hovis
Carr's
Fox's
Border
Walkers
McVitie's
""",
      t="""Bourbon Cream
Custard Cream
Malted Milk
Morning Coffee
Osborne
Rich Tea Finger
Marie
Aberffraw
Petticoat Tails
Pitcaithly Bannock
Shortbread Finger
All Butter Shortbread
Empire Biscuit
Jam Sandwich
Melting Moment
Viennese Whirl
Coconut Ring
Coconut Macaroon
Florentine
Brandy Snap
Tuile
Langue de Chat
Cigarette
Wafer
Pink Wafer
Pink Panther
Ice Cream Wafer
Neapolitan
Monte Carlo
Gipsy Cream
Honeycomb
Caramel Log
Caramel Wafer
Snowball
Teacake
Empire
Millionaire Shortbread
Caramel Shortcake
Flapjack
""",
      s="""Bath Oliver
Boudoir
Savoy
Berger
Sponge Finger
Ladyfinger
Spoon
Ratton
Ratafia
Macaroon
Amaretti
Cantuccini
Biscotti
Pfeffernusse
Springerle
Lebkuchen
Speculoos
Stroopwafel
Krumiri
Cantuccio
Panellets
Polvoron
Alfajores
Bizcocho
Mantecados
Roscos
Tejas
Tortas
Reganadas
Empanada
Galette
Sablé
Palet Breton
Galette Nantaise
Trou de Dame
Cerises
Dame Blanche
Cigarettes Russes
Cornet
Gaufrette
Langues de Chat
Croquant
Praline
""",
      r="""Garibaldi
Nice
Osborne
Albert
Royal Scot
Petticoat Tail
Pitcaithly Bannock
Aberffraw
Farl
Bannock
Oatcake
Staffordshire Oatcake
Derbyshire Oatcake
Bara Brith
Bakestone
Singing Hinny
Fat Rascal
Chorley Cake
Eccles Cake
Banbury Cake
Bakewell Pudding
Bakewell Tart
Gypsy Tart
Manchester Tart
Bakewell
Chorley
Eccles
Banbury
Maids of Honour
Chelsea Bun
Bath Bun
Sally Lunn
Hot Cross Bun
Lardy Cake
Dough Cake
Saffron Bun
""",
      d="""Berger
Boudoir
Savoy
Bath Oliver
Aberdeen
Bosworth Jumbles
Ashbourne
Shrewsbury
Banbury
Huntley and Palmers
Peek Frean
Carr's
Huntley and Palmers
Wright's
Fox's
Crawford's
Tunnock's
Border
Paterson's
Simmers
Nairn's
Stoats
Walker's Shortbread
Campbell's
Macfarlane Lang
Victoria
Marks and Spencer
Sainsbury's
Waitrose
Aldi
Lidl
Tesco
Asda
Morrisons
Co-op
""",
      k="""Bosworth Jumbles
Ashbourne Biscuit
Shrewsbury Biscuit
Aberffraw Cake
Pitcaithly Bannock
Petticoat Tail
Maids of Honour
Gypsy Tart
Chorley Cake
Fat Rascal
Singing Hinny
Bara Brith
Staffordshire Oatcake
Derbyshire Oatcake
Bakewell Pudding
Manchester Tart
Sally Lunn
Lardy Cake
Chelsea Bun
Bath Bun
Saffron Bun
Dough Cake
Banbury Cake
Eccles Cake"""),

    Q("uk-crisp", "Name a crisp flavour or brand",
      p="""Ready salted
Salt and vinegar
Cheese and onion
Prawn cocktail
Smoky bacon
Roast chicken
Salt and black pepper
Worcestershire sauce
Beef and onion
Pickled onion
Salt and shake
Walkers
McCoys
Hula Hoops
Quavers
Wotsits
Skips
Monster Munch
Discos
Frazzles
Nik Naks
Bombay Mix
Pringles
Doritos
Kettle Chips
Tyrrells
Seabrook
Golden Wonder
Smith's
Square Crisps
Chipsticks
Mini Cheddars
Twiglets
Twiglets
Scampi Fries
Bacon Fries
Frazzles
""",
      t="""Roast chicken
Roast beef
Steak and onion
Ham and mustard
Marmite
Branston pickle
Cheese and chive
Mature cheddar
Sour cream and chive
Sea salt
Sea salt and cider vinegar
Sweet chilli
Thai sweet chilli
Chilli and lime
Paprika
Barbecue
Smoked paprika
Truffle
Parmesan
Balsamic vinegar
Tomato ketchup
Pizza
Curry
Chicken tikka
Balti
Vindaloo
Korma
Tikka masala
Nando's peri peri
Peri peri
Flame grilled
Salt and malt vinegar
Cheddar and onion
Spring onion
Chives
""",
      s="""Tomato
Prawn cocktail
Spring onion
Cheese and onion
Pickled onion
Onion ring
Scampi
Beef
Oxtail
Oxo
Marmite
Bovril
Roast chicken
Turkey and stuffing
Pigs in blankets
Christmas dinner
Sprouts
Brussels sprouts
Pigs in blankets
Mince pie
Mulled wine
Pigs in blanket
Turkey
Sage and onion
Smoked bacon
Maple bacon
Honey roast ham
Honey glazed
Sweet potato
Vegetable
Beetroot
Parsnip
Swede
Carrot
Pea
Lentil
Pulses
""",
      r="""Nik Naks
Frazzles
Bacon Fries
Scampi Fries
Chipsticks
Skips
Quavers
Wotsits
Discos
Hula Hoops
Monster Munch
Ringos
Space Raiders
Transform-A-Snack
Chip Shop
Fish and chips
Pie and chips
Sausage and chips
Battered sausage
Chip buttie
Cheesy chips
Chips and curry sauce
Gravy
Mushy peas
Pickled egg
Pineapple fritter
Spam fritter
Scraps
Scratchings
Pork scratchings
Crackling
Black pudding
Haggis
White pudding
Faggot
Bombay duck
""",
      d="""Hula Hoops Big Hoops
Hula Hoops Puft
Monster Munch Flamin Hot
Monster Munch Pickled Onion
Wotsits Giants
Quavers Salt and Vinegar
Skips Prawn Cocktail
Discos Salt and Vinegar
Frazzles Bacon
Bacon Fries
Scampi Fries
Chipsticks Salt and Vinegar
Smiths Square Crisps
Smiths Crispy Tubes
Smiths Salt and Shake
Golden Wonder Ringos
Golden Wonder Wotsits
Golden Wonder Nik Naks
Golden Wonder Wheat Crunchies
Wheat Crunchies
Crispy Tubes
Burtons Potato Puffs
Burtons Fish and Chips
Burtons Daily Bread
Tudor Crisps
KP Nuts
KP Skips
KP Hula Hoops
Planters
Bob Martin
Sainsbury's Basics
Tesco Value
Asda Smart Price
No Frills
""",
      k="""Wheat Crunchies
Burtons Potato Puffs
Burtons Fish and Chips
Smiths Crispy Tubes
Tudor Crisps
Golden Wonder Ringos
Space Raiders
Transform-A-Snack
Chip Shop
Scratchings
Scraps
Pineapple Fritter
Spam Fritter
Pickled Egg
Bombay Duck
Faggot
White Pudding
Haggis
Crackling
Pork Scratchings"""),

    Q("uk-takeaway", "Name a British takeaway food",
      p="""Fish and chips
Chinese
Indian
Kebab
Pizza
Burger
Chicken and chips
Doner kebab
Battered sausage
Chips
Curry
Balti
Tikka masala
Korma
Vindaloo
Biryani
Naan
Poppadom
Samosas
Onion bhaji
Sweet and sour chicken
Chow mein
Crispy chilli beef
Egg fried rice
Spring roll
Spare ribs
Salt and pepper chips
Pancake roll
Satay
Chicken balls
Pizza
Pepperoni pizza
Margherita
Garlic bread
Calzone
Kebab
Shish kebab
Chicken shish
Kofta kebab
Halloumi wrap
Fried chicken
Southern fried chicken
Wings
Hot wings
Burger
Cheeseburger
Chicken burger
Veggie burger
Milkshake
""",
      t="""Patty and chips
Pie and chips
Steak pie
Chicken and mushroom pie
Pastie
Cornish pasty
Sausage roll
Bacon butty
Chip butty
Chip barm
Scallop
Battered mars bar
Battered pizza
Battered haggis
Haggis supper
White pudding supper
Red pudding
King rib
Smoked sausage
Chicken nuggets
Doner meat and chips
Mixed grill
Souvlaki
Gyros
Peri peri chicken
Nando's
Wingstop
KFC
McDonald's
Burger King
Domino's
Papa John's
Pizza Hut
Greggs
Subway
Pret
Leon
Itsu
""",
      s="""Fish supper
Single fish
Battered burger
Chicken supper
Sausage supper
Pudding supper
Haggis supper
Black pudding supper
Fruit pudding
Red pudding supper
White pudding
King rib supper
Smoked sausage supper
Scallop supper
Mock chop
Mock duck
Braised steak
Chips and gravy
Chips and curry
Chips and cheese
Poutine
Cheesy chips
Loaded fries
Dirty fries
Halloumi fries
Doner wrap
Chicken doner
Lamb doner
Adana kebab
Iskender
Kofte
Shish
Tikka
Seekh kebab
Malai boti
Chapli kebab
Kathi roll
Naan wrap
Tikka roll
Bun kebab
Shawarma
Falafel
""",
      r="""Tarka dal
Chana masala
Aloo gobi
Saag aloo
Bombay aloo
Mushroom bhaji
Bindi bhaji
Chicken tikka
Lamb rogan josh
Prawn puri
Chicken chat
Mixed starter
Meat thali
Vegetable thali
Set meal for two
Banana fritter
Kulfi
Gulab jamun
Rasmalai
Jalebi
Barfi
Ladoo
Halwa
Peshwari naan
Keema naan
Garlic naan
Cheese naan
Stuffed paratha
Chapati
Tandoori roti
Pickle tray
Mango chutney
Mint sauce
Raita
Lime pickle
Onion salad
""",
      d="""Peshwari naan
Keema naan
Garlic naan
Cheese naan
Kulcha
Bhatura
Chole bhature
Dosa
Masala dosa
Idli
Vada
Uttapam
Pav bhaji
Chaat
Panipuri
Bhel puri
Sev puri
Dahi vada
Aloo tikki
Samosa chaat
Papri chaat
Kathi roll
Frankie
Vada pav
Misal pav
Poha
Upma
Dhokla
Khandvi
Fafda
Jalebi
Gulab jamun
Rasgulla
Rasmalai
Kheer
Phirni
Halwa
Ladoo
Barfi
Soan papdi
Mysore pak
Kaju katli
Penda
Sandesh
Mishti doi
Shrikhand""",
      k="""Chicken balti
Birmingham balti
Balti pie
Balti naan
Phall
Tindaloo
Naga
Ghost chilli curry
Lamb karahi
Chicken handi
Desi chicken
Desi lamb
Achari
Patiala
Chicken pakora
Haggis pakora
Pakora
Battered haggis
Red pudding
King rib
Smoked sausage"""),

    Q("uk-dish", "Name a traditional British dish",
      p="""Fish and chips
Roast dinner
Sunday roast
Shepherd's pie
Cottage pie
Bangers and mash
Toad in the hole
Full English breakfast
Full English
Black pudding
Yorkshire pudding
Beef wellington
Steak and kidney pie
Cornish pasty
Ploughman's lunch
Bubble and squeak
Bread and butter pudding
Sticky toffee pudding
Spotted dick
Treacle tart
Eton mess
Trifle
Apple crumble
Rhubarb crumble
Scones
Cream tea
Afternoon tea
Welsh rarebit
Scotch egg
Pie and mash
Jellied eels
Haggis
Neeps and tatties
Cullen skink
Scotch broth
Cheddar cheese
Bakewell tart
Chelsea bun
Battenberg cake
Victoria sponge
Fairy cakes
""",
      t="""Bubble and squeak
Colcannon
Champ
Clapshot
Rumbledethumps
Kedgeree
Bubble and squeak
Faggots and peas
Liver and onions
Lancashire hotpot
Cumberland sausage
Pork pie
Melton Mowbray pork pie
Gala pie
Pasty
Bedfordshire clanger
Stargazy pie
Fidget pie
Bacon and egg pie
Homity pie
Squash pie
Devizes pie
Veal and ham pie
Chicken and mushroom pie
Steak and ale pie
Steak and kidney pudding
Sussex pond pudding
Spotted dick
Sussex blanket
Dead fly pie
Dorset apple cake
Sally Lunn bun
Bath bun
Chelsea bun
Saffron cake
Thar cake
""",
      s="""Toad in the hole
Yorkshire pudding
Sunday roast
Roast beef and Yorkshire pudding
Lancashire hotpot
Mutton hotpot
Cottage pie
Shepherd's pie
Cumberland pie
Homity pie
Pan haggerty
Bubble and squeak
Colcannon
Champ
Clapshot
Rumbledethumps
Kedgeree
Fish pie
Starry gazy pie
Pie and mash
Pie and liquor
Jellied eels
Stewed eels
Cockles
Whelks
Mussels
Oysters
Dressed crab
Crab sandwich
Potted shrimp
Potted crab
Potted beef
Bloater
Kipper
Arbroath smokie
Finnan haddie
Cullen skink
Scotch broth
Leek and potato soup
Cock-a-leekie
Mulligatawny
""",
      r="""Sussex pond pudding
Bedfordshire clanger
Stargazy pie
Devizes pie
Fidget pie
Bacon and egg pie
Homity pie
Squash pie
Dorset apple cake
Dead fly pie
Thar cake
Saffron cake
Banbury cake
Eccles cake
Chorley cake
Manchester tart
Gypsy tart
Bakewell pudding
Bakewell tart
Treacle tart
Treacle sponge
Jam roly poly
Spotted dick
Sussex blanket
Sticky toffee pudding
Date pudding
Figgy pudding
Christmas pudding
Plum pudding
Sponge pudding
Queen of puddings
Cabinet pudding
College pudding
Eve's pudding
Apple Charlotte
Bread and butter pudding
Semolina pudding
Rice pudding
Tapioca pudding
Sago pudding
Blancmange
Angel delight
""",
      d="""Saveloy
Battered sausage
Spam fritter
Pineapple fritter
Scraps
Pease pudding
Faggots
Dripping cake
Dripping toast
Beef dripping
Bread and dripping
Lardy cake
Fat rascal
Singing hinny
Staffordshire oatcake
Derbyshire oatcake
Bara brith
Laverbread
Cockles and laverbread
Welsh cakes
Bara lawr
Crempog
Pikelet
Bakestone cake
Cornish splits
Saffron bun
Heavy cake
Figgy duff
Tatties and neeps
Clootie dumpling
Dundee cake
Selkirk bannock
Bannock
Oatcake
Parkin
Bonfire toffee
Cinder toffee
Honeycomb
Treacle toffee
""",
      k="""Bedfordshire clanger
Stargazy pie
Devizes pie
Fidget pie
Sussex pond pudding
Sussex blanket
Dead fly pie
Thar cake
Saffron cake
Crempog
Bara lawr
Laverbread
Clootie dumpling
Figgy duff
Selkirk bannock
Dundee cake
Bonfire toffee
Cinder toffee
Parkin
Singing hinny
Fat rascal
Lardy cake
Dripping cake
Pease pudding"""),

    Q("uk-tvchannel", "Name a British TV channel or station",
      p="""BBC One
BBC Two
ITV
Channel 4
Channel 5
Sky
Sky One
Sky Sports
BT Sport|TNT Sports
Dave
E4
More4
Film4
ITV2
ITV3
ITV4
Really
Yesterday
Drama
Gold
Alibi
W
Sky Atlantic
Sky Cinema
Sky News
BBC News
BBC Three
BBC Four
CBBC
CBeebies
CITV
Nickelodeon
Disney Channel
Cartoon Network
CBBC
""",
      t="""UKTV
Dave
Drama
Yesterday
Really
Gold
Alibi
W
Eden
Blaze
PBS America
Together
That's TV
Talking Pictures TV
Great Movies
Legend
Horror Channel
Sky Arts
Sky Max
Sky Witness
Sky Comedy
Sky Crime
Sky History
Sky Documentaries
Sky Nature
Sky Sci-Fi
Sky Kids
Sky Sports F1
Sky Sports Cricket
Sky Sports Golf
Sky Sports Racing
Sky Sports News
Sky Sports Mix
Sky Sports Action
Sky Sports Arena
Sky Sports Football
Sky Sports Main Event
Sky Sports Premier League
TNT Sports 1
TNT Sports 2
TNT Sports 3
TNT Sports 4
Eurosport
Eurosport 1
Eurosport 2
Discovery
Discovery Plus
Animal Planet
National Geographic
Nat Geo Wild
Crime and Investigation
Investigation Discovery
""",
      s="""BBC Scotland
BBC Wales
BBC Northern Ireland
BBC Alba
S4C
STV
UTV
ITV Cymru
ITV Border
ITV Granada
ITV London
ITV Meridian
ITV Tyne Tees
ITV Anglia
ITV West
ITV Westcountry
ITV Central
ITV Yorkshire
ITV Calendar
ITV Wales
Grampian
Scottish Television
Border Television
Tyne Tees
Yorkshire Television
Granada
Thames Television
London Weekend Television
Associated Rediffusion
ABC Television
ATV
Southern Television
Westward Television
TSW
Television South
Meridian
Carlton
Channel Television
HTV
Harlech
Teledu Cymru
Grampian Television
""",
      r="""Sky Replay
Sky Showcase
Sky Mix
Sky Witness
Sky Crime
Sky History 2
Sky Comedy
Sky Max
Sky Arts
Sky Nature
Sky Documentaries
Sky Kids
Sky Sports Box Office
Sky Cinema Premiere
Sky Cinema Hits
Sky Cinema Greats
Sky Cinema Disney
Sky Cinema Family
Sky Cinema Action
Sky Cinema Comedy
Sky Cinema Thriller
Sky Cinema Drama
Sky Cinema Sci-Fi
Sky Cinema Animation
Sky Cinema Summer
Sky Cinema Christmas
Sky Cinema Bond
Sky Cinema Harry Potter
Sky Cinema Tom Cruise
""",
      d="""Blaze
Together TV
That's TV
Talking Pictures
Great Movies
Legend
Horror Channel
Rewind TV
Narrative Entertainment
GB News
Talk TV
TalkTV
BBC Parliament
BBC Red Button
BBC iPlayer
ITVX
All 4
My5
UKTV Play
Sky Go
Now TV
NOW
BritBox
Discovery Plus
Paramount Plus
Hayu
Starzplay
Lionsgate Plus
Mubi
BFI Player
Curzon Home Cinema
Shudder
Arrow
""",
      k="""Grampian Television
Border Television
Westward Television
Television South
Harlech Television
Teledu Cymru
ABC Television
Associated Rediffusion
Southern Television
Thames Television
London Weekend Television
Carlton Television
Meridian Broadcasting
Channel Television
HTV Wales
Scottish Television
Grampian
Ulster Television
Channel 4 Wales
S4C
BBC Alba
Rewind TV
Talking Pictures TV"""),

    Q("uk-competition", "Name a British TV competition or reality show",
      p="""Strictly Come Dancing
Britain's Got Talent
The X Factor
I'm a Celebrity Get Me Out of Here|I'm a Celeb
Big Brother
Love Island
The Great British Bake Off|Bake Off
MasterChef
The Apprentice
Dancing on Ice
The Voice
The Masked Singer
Celebrity Big Brother
Pop Idol
Popstars
Fame Academy
The Games
Splash
Dancing on Ice
Bake Off
Great British Sewing Bee
The Great Pottery Throw Down
Great British Menu
MasterChef The Professionals
Celebrity MasterChef
Junior Bake Off
Interior Design Masters
The Great British Sewing Bee
Glow Up
The Rap Game
The Piano
The Traitors
Survival of the Fittest
""",
      t="""The Traitors
Race Across the World
The Circle
Taskmaster
Would I Lie to You
Mock the Week
8 Out of 10 Cats
8 Out of 10 Cats Does Countdown
Have I Got News for You
QI
Never Mind the Buzzcocks
The Ranganation
The Last Leg
Cats Does Countdown
Richard Osman's House of Games
House of Games
Only Connect
University Challenge
Mastermind
Countdown
The Chase
Eggheads
Pointless
The Weakest Link
Who Wants to Be a Millionaire
Family Fortunes
Catchphrase
Blankety Blank
Bullseye
Blockbusters
The Crystal Maze
Knightmare
The Krypton Factor
""",
      s="""Gladiators
The Cube
Total Wipeout
Ninja Warrior UK
Wipeout
Paddy's TV Guide
Don't Tell the Bride
Married at First Sight UK
Love Is Blind
Too Hot to Handle
Perfect Match
The Ultimatum
Naked Attraction
First Dates
Gogglebox
Googlebox
Celebrity Gogglebox
The Undateables
My Big Fat Gypsy Wedding
Geordie Shore
The Only Way Is Essex|TOWIE
Made in Chelsea
The Valleys
Desperate Scousewives
Jersey Shore
Ex on the Beach
Celebs Go Dating
Dating in the Dark
Take Me Out
Blind Date
The Bachelor
The Bachelorette
""",
      r="""Shipwrecked
Castaway
The Island with Bear Grylls
Bear Grylls Mission Survive
Survivor UK
The Challenge
The Mole
Hunted
Celebrity Hunted
The Heist
The Bridge
Rise and Fall
Squid Game The Challenge
Physical
The Peak
The Summit
The Fortune Hotel
The Trust
The Inheritance
The Anonymous
Traitors Uncloaked
Deal or No Deal
Golden Balls
The Bank Job
Million Pound Drop
The Colour of Money
Divided
The Vault
""",
      d="""The Adventure Game
The Crystal Maze
Knightmare
The Krypton Factor
Blockbusters
Catchphrase
Bullseye
The Generation Game
Bruce Forsyth's Generation Game
Play Your Cards Right
The Price Is Right
Sale of the Century
Family Fortunes
Bob's Full House
Pot Black
Superstars
It's a Knockout
Jeux Sans Frontieres
The Golden Shot
Opportunity Knocks
New Faces
Search for a Star
Stars in Their Eyes
Star for a Night
Popstars The Rivals
Fame Academy
Any Dream Will Do
How Do You Solve a Problem Like Maria
I'd Do Anything
Over the Rainbow
Grease Is the Word
Dancing on Ice
Skating with Celebrities
""",
      k="""The Adventure Game
Jeux Sans Frontieres
The Golden Shot
Opportunity Knocks
Bob's Full House
Pot Black
Sale of the Century
Divided
The Vault
The Bank Job
The Colour of Money
The Heist
The Bridge
The Trust
The Inheritance
The Anonymous
Physical
The Peak
The Summit
The Fortune Hotel"""),

    Q("uk-comedian", "Name a British comedian",
      p="""Peter Kay
Billy Connolly
Michael McIntyre
Ricky Gervais
John Cleese
Rowan Atkinson
Steve Coogan
Jack Whitehall
James Corden
Russell Howard
Lee Evans
Frankie Boyle
Jimmy Carr
Sarah Millican
Miranda Hart
David Walliams
Matt Lucas
Catherine Tate
Dawn French
Jennifer Saunders
Victoria Wood
Julie Walters
Paul Whitehouse
Harry Enfield
Hugh Laurie
Stephen Fry
Rob Brydon
Rhod Gilbert
Jason Manford
John Bishop
Micky Flanagan
Lee Mack
Tim Vine
Eddie Izzard
Dara O Briain
Dylan Moran
Tommy Tiernan
Frank Skinner
David Baddiel
Alan Carr
Graham Norton
""",
      t="""Sean Lock
Jon Richardson
Joe Lycett
Josh Widdicombe
Rob Beckett
Romesh Ranganathan
Katherine Ryan
Sara Pascoe
Aisling Bea
Nish Kumar
Joel Dommett
Rosie Jones
Ellie Taylor
Sindhu Vee
Ahir Shah
Mae Martin
Phil Wang
James Acaster
Ed Gamble
Ivo Graham
Rhys James
Nish Kumar
Sofie Hagen
Luisa Omielan
Angela Barnes
Mark Steel
Alexei Sayle
Ben Elton
Rik Mayall
Ade Edmondson
Adrian Edmondson
Mayall
Derek and Clive
""",
      s="""Ken Dodd
Eric Morecambe
Ernie Wise
Tommy Cooper
Les Dawson
Frankie Howerd
Tony Hancock
Spike Milligan
Peter Sellers
Harry Secombe
Michael Bentine
Ronnie Barker
Ronnie Corbett
Eric Idle
Terry Jones
Terry Gilliam
Graham Chapman
Michael Palin
Bill Oddie
Tim Brooke-Taylor
Graeme Garden
John Bird
John Fortune
Rory Bremner
Alistair McGowan
Jon Culshaw
Dead Ringers
Jan Ravens
Steve Punt
Hugh Dennis
David Mitchell
Robert Webb
Richard Ayoade
Noel Fielding
Julian Barratt
Matt Berry
Richard Herring
Stewart Lee
""",
      r="""Tony Slattery
Greg Davies
Alex Horne
Tim Key
Mark Watson
Miles Jupp
Jarred Christmas
Marcus Brigstocke
Adam Buxton
Joe Cornish
Richard Glover
Daniel Kitson
Simon Munnery
Boothby Graffoe
Milton Jones
Timmy Mallett
Harry Hill
Al Murray
Stewart Francis
Mark Lamarr
Sean Hughes
John Hegley
Hattie Hayridge
Jeremy Hardy
Andy Parsons
Russell Kane
Andi Osho
Shappi Khorsandi
Omid Djalili
Jeff Green
Brendon Burns
Glenn Wool
Simon Evans
Josh Howie
""",
      d="""Paul Foot
Tony Law
Marcel Lucont
Doc Brown
Rob Deering
Tim FitzHigham
Alexis Dubus
Sarah Kendall
Sam Simmons
David O'Doherty
Maeve Higgins
Tommy Tiernan
Dylan Moran
Ardal O'Hanlon
Jason Byrne
Tommy Fleming
Neil Delamere
Andrew Maxwell
Karl Spain
Patrick Kielty
Jimeoin
Adam Hills
Josh Widdicombe
Russell Kane
Seann Walsh
Justin Moorhouse
Steve Royle
Ted Robbins
Dave Spikey
Peter Kay
Paddy McGuinness
Jason Manford
John Bishop
""",
      k="""Marcel Lucont
Paul Foot
Tony Law
Tim FitzHigham
Alexis Dubus
Simon Munnery
Boothby Graffoe
Doc Brown
Sarah Kendall
Sam Simmons
David O'Doherty
Daniel Kitson
Hattie Hayridge
Jeremy Hardy
John Hegley
Tim Key
Glenn Wool
Brendon Burns
Simon Evans"""),

    Q("uk-actor", "Name a British actor",
      p="""Daniel Craig
Benedict Cumberbatch
Tom Hiddleston
Emma Watson
Idris Elba
Tom Hardy
Judi Dench
Maggie Smith
Helen Mirren
Ian McKellen
Michael Caine
Anthony Hopkins
Hugh Grant
Colin Firth
Keira Knightley
Kate Winslet
Emma Thompson
Olivia Colman
Rowan Atkinson
Hugh Laurie
Stephen Fry
Ricky Gervais
John Cleese
Julie Walters
Bill Nighy
Alan Rickman
Gary Oldman
Ewan McGregor
Sean Connery
Roger Moore
Pierce Brosnan
Ralph Fiennes
Christian Bale
Orlando Bloom
Rupert Grint
Emily Blunt
Rachel Weisz
Naomie Harris
Dev Patel
Daniel Kaluuya
""",
      t="""Olivia Colman
Phoebe Waller-Bridge
Fiona Shaw
Kristin Scott Thomas
Imelda Staunton
Brenda Blethyn
Julie Christie
Vanessa Redgrave
Joan Collins
Richard Burton
Peter O'Toole
Richard Harris
Albert Finney
Michael Gambon
Jim Broadbent
Timothy Spall
Bob Hoskins
Ray Winstone
Brian Blessed
Tom Wilkinson
Toby Jones
Simon Pegg
Nick Frost
Martin Freeman
Matthew Goode
Damian Lewis
James McAvoy
Michael Fassbender
Gerard Butler
Robbie Coltrane
Alan Bates
Ben Kingsley
Jeremy Irons
Charles Dance
Richard E Grant
Rufus Sewell
Mark Strong
Jason Statham
Danny Dyer
Vinnie Jones
""",
      s="""Chiwetel Ejiofor
David Oyelowo
Lennie James
Adrian Lester
Paterson Joseph
Sophie Okonedo
Thandie Newton
Carmen Ejogo
Marianne Jean-Baptiste
Ashley Walters
Stephen Graham
Kieran Culkin
Riz Ahmed
Kingsley Ben-Adir
Malachi Kirby
Skandar Keynes
Taron Egerton
Jamie Bell
Andrew Garfield
Tom Holland
Robert Pattinson
Daniel Radcliffe
Nicholas Hoult
Eddie Redmayne
Charlie Hunnam
Henry Cavill
Aaron Taylor-Johnson
Sam Claflin
Douglas Booth
Max Irons
Freddie Fox
Jack Lowden
Callum Turner
George MacKay
Joe Alwyn
Josh O'Connor
Rory Kinnear
Tom Burke
Harry Lloyd
""",
      r="""Celia Imrie
Penelope Wilton
Harriet Walter
Eileen Atkins
Sheila Hancock
Prunella Scales
Patricia Routledge
Stephanie Cole
Alison Steadman
Pauline Collins
Janet Suzman
Frances de la Tour
Geraldine James
Phyllida Law
Sian Phillips
Diana Rigg
Honor Blackman
Joanna Lumley
Felicity Kendal
Patsy Rowlands
Beryl Reid
Hattie Jacques
Irene Handl
Margaret Rutherford
Joyce Grenfell
Thora Hird
Liz Smith
Patricia Hayes
Dora Bryan
Peggy Mount
""",
      d="""Anna Massey
Sylvia Syms
Wendy Hiller
Peggy Ashcroft
Edith Evans
Michael Redgrave
Corin Redgrave
Vanessa Redgrave
Lynn Redgrave
Jemma Redgrave
Toby Stephens
Robert Stephens
Maggie Smith
Ian McKellen
Derek Jacobi
Michael Bryant
John Gielgud
Ralph Richardson
Alec Guinness
Laurence Olivier
Peggy Ashcroft
Cyril Cusack
Siobhan McKenna
Fiona Shaw
Stephen Rea
Gabriel Byrne
Brendan Gleeson
Liam Neeson
Ciarán Hinds
Aidan Gillen
Colin Morgan
""",
      k="""Boothby Graffoe
Hattie Jacques
Irene Handl
Margaret Rutherford
Joyce Grenfell
Thora Hird
Liz Smith
Patricia Hayes
Dora Bryan
Peggy Mount
Beryl Reid
Patsy Rowlands
Anna Massey
Sylvia Syms
Wendy Hiller
Peggy Ashcroft
Edith Evans
Cyril Cusack
Siobhan McKenna"""),

    Q("uk-slang", "Name a British slang word",
      p="""Chuffed
Gobsmacked
Knackered
Bollocks
Bloke
Mate
Lad
Bird
Cheeky
Fancy
Dodgy
Minging
Gutted
Naff
Wicked
Sorted
Rubbish
Barmy
Daft
Miffed
Faff
Kip
Cuppa
Brew
Biscuit
Fiver
Tenner
Quid
Posh
Northerner
Geordie
Scouser
Cockney
Brummie
Yorkshire
Manc
Jock
Taff
Paddy
""",
      t="""Bob's your uncle
Fanny about
Faff about
Chinwag
Gassing
Natter
Blether
Yap
Kip
Kip down
Doss
Dossing
Skiving
Bunking
Wagging
Mitching
Bunking off
Plonker
Wazzock
Numpty
Divvy
Muppet
Bellend
Knobhead
Twat
Tosser
Wanker
Prat
Git
Twerp
Nitwit
Daft apeth
Silly beggar
Sod
Bugger
Blimey
Crikey
Gordon Bennett
Stone the crows
""",
      s="""Pear shaped
Gone pear shaped
Bob on
Bang on
Sorted
Sound
Safe
Sound as a pound
Lush
Mint
Buzzing
Gassed
Chirpsing
Creps
Kicks
Garms
Fit
Butters
Bare
Wagwan
Peng
Allow it
Long
Peak
Wasteman
Dead
Gassed
Merked
Wavey
Sick
Bless
Innit
Bruv
Blud
Fam
Gyal
Mandem
Gassed off
""",
      r="""Nesh
Mardy
Mafting
Mithered
Twagging
Croggy
Bobbins
Chuddy
Ginnel
Snicket
Jitty
Twitchel
Breadcake
Barm
Cob
Batch
Butty
Bap
Stottie
Roasting
Bait
Scran
Nibbles
Snap
Dinner
Tea
Supper
Pudding
Afters
Spice
Chippy
Fishy
Og
Sesh
Bezzies
""",
      d="""Bogging
Boggin
Minging
Honking
Reekin
Clatty
Clarty
Glaikit
Dour
Wheesht
Hauld yer wheesht
Peely-wally
Muckle
Wee
Dreich
Smirr
Sleekit
Feart
Crabbit
Gallus
Glaikit
Chancer
Chancing
Ned
Neddish
Schemie
Weegie
Teuchter
Sassenach
Bairn
Wean
Lassie
Laddie
Hen
Mucker
Pallaver
Palaver
Stramash
Shoogle
""",
      k="""Peely-wally
Wheesht
Clatty
Glaikit
Sleekit
Feart
Crabbit
Gallus
Schemie
Teuchter
Smirr
Stramash
Shoogle
Pallaver
Mithered
Mafting
Twagging
Croggy
Bobbins
Chuddy
Jitty
Twitchel
Stottie
Breadcake"""),

    Q("uk-motorway", "Name a British road or motorway",
      p="""M25
M1
M6
M4
M5
M62
M60
A1
A1(M)
M11
M40
M42
M56
M3
M23
M20
M2
M8
M9
M74
M80
M90
A30
A38
A38
A roads
North Circular
South Circular
A406
A40
A4
A3
A5
A6
A10
A14
A19
A34
A46
A50
A66
""",
      t="""M6 Toll
M48
M49
M50
M53
M54
M55
M57
M58
M61
M65
M66
M67
M69
M73
M77
M81
M898
M876
M876
M8
M74
M80
M90
M9
M876
A720
Edinburgh City Bypass
A14
A12
A11
A47
A17
A15
A16
A18
A43
A45
A49
A52
A53
A56
A57
A58
A59
A61
A63
A64
A65
A69
A70
A74
A75
A77
""",
      s="""A68
A82
A83
A84
A85
A86
A87
A88
A9
A99
A96
A97
A93
A92
A91
A90
A93
A94
A95
A98
A836
A838
A837
A839
A897
A9
A939
A938
A93
A924
A923
A926
A933
A935
A937
A92
A930
A914
A915
A916
A917
A918
A919
A92
A1107
A1087
A198
A199
A1
""",
      r="""A272
A281
A283
A286
A287
A3
A31
A32
A33
A35
A36
A37
A39
A38
A39
A44
A418
A43
A420
A420
A429
A435
A436
A438
A417
A419
A420
A424
A429
A431
A433
A46
A4135
A433
A46
A470
A48
A466
A40
A465
A469
A470
A472
A4042
A4043
A4051
A4059
A4060
A4061
A470
""",
      d="""B4000
B4100
B4150
B4200
B4300
B4400
B4500
B4600
B4700
B4800
B5000
B5100
B5200
B5300
B5400
B5500
B5600
B5700
B5800
B5900
B6000
B6100
B6200
B6300
B6400
B6500
B6600
B6700
B6800
B6900
""",
      k="""M898
M876
M83
M82
M81
M80
A720
A59
A56
A57
A58
A61
A63
A64
A65
A66
A67
A68
A69
A70
A71
A72
A73
A74
A76
A77
A78
A79
A79
A80
A81
A82
A83
A84
A85
A86
A87
A88
A89
A90
A91
A92
A93
A94
A95
A96
A97
A98
A99"""),

    Q("uk-station", "Name a UK railway station",
      p="""King's Cross
St Pancras
Euston
Paddington
Waterloo
Victoria
Liverpool Street
London Bridge
Charing Cross
Cannon Street
Birmingham New Street
Manchester Piccadilly
Manchester Victoria
Leeds
Edinburgh Waverley
Glasgow Central
Glasgow Queen Street
Cardiff Central
Bristol Temple Meads
Liverpool Lime Street
Sheffield
Newcastle
York
Nottingham
Leicester
Coventry
Reading
Oxford
Cambridge
Brighton
Southampton Central
Portsmouth Harbour
Plymouth
Exeter St Davids
Norwich
Ipswich
Derby
Stoke-on-Trent
Crewe
Preston
Blackpool North
Lancaster
Carlisle
Swansea
Newport
Aberdeen
Dundee
Inverness
Belfast Central
""",
      t="""Fenchurch Street
Moorgate
Blackfriars
City Thameslink
Farringdon
Old Street
Barbican
Marylebone
Waterloo East
Vauxhall
Clapham Junction
Wimbledon
Richmond
Surbiton
Kingston
Twickenham
Hampton Court
Epsom
Croydon
East Croydon
West Croydon
Purley
Redhill
Gatwick Airport
Three Bridges
Haywards Heath
Lewes
Eastbourne
Hastings
Ashford International
Ebbsfleet International
Stratford International
Dover Priory
Folkestone Central
Ramsgate
Margate
Sittingbourne
Gillingham
Chatham
Rochester
Gravesend
Dartford
Sevenoaks
Tonbridge
Tunbridge Wells
""",
      s="""Basingstoke
Winchester
Salisbury
Andover
Newbury
Didcot Parkway
Swindon
Chippenham
Bath Spa
Bristol Parkway
Weston-super-Mare
Taunton
Bridgwater
Tiverton Parkway
Newton Abbot
Torquay
Paignton
Totnes
Penzance
Truro
St Austell
Bodmin Parkway
Liskeard
Hayle
Camborne
Redruth
Falmouth
Newquay
Barnstaple
Exmouth
Honiton
Axminster
Yeovil Junction
Sherborne
Dorchester
Weymouth
Bournemouth
Poole
Wareham
Swanage
Christchurch
Southampton Airport
Eastleigh
Fareham
Havant
Chichester
Bognor Regis
Littlehampton
Worthing
""",
      r="""Hebden Bridge
Todmorden
Mytholmroyd
Sowerby Bridge
Halifax
Brighouse
Mirfield
Dewsbury
Batley
Morley
Wakefield Kirkgate
Wakefield Westgate
Castleford
Pontefract
Knottingley
Goole
Selby
Howden
Brough
Beverley
Cottingham
Hull
Barton-on-Humber
Grimsby Town
Cleethorpes
Scunthorpe
Doncaster
Retford
Worksop
Shireoaks
Kiveton Park
Darnall
Meadowhall
Rotherham Central
Swinton
Wombwell
Barnsley
Elsecar
Chapeltown
Penistone
""",
      d="""Sugar Loaf
Cilmeri
Llangammarch
Llanwrtyd
Llandovery
Llandeilo
Ammanford
Pantyffynnon
Pontarddulais
Llanelli
Bynea
Gowerton
Swansea
Neath
Briton Ferry
Port Talbot Parkway
Pyle
Bridgend
Pencoed
Llanharan
Pontyclun
Radyr
Cathays
Cardiff Queen Street
Grangetown
Cogan
Dinas Powys
Eastbrook
Cadoxton
Barry Docks
Barry Island
Rhoose
Llantwit Major
Aberthaw
""",
      k="""Booths
Sugar Loaf
Cilmeri
Llangammarch
Llanwrtyd
Llandovery
Pant y ffynnon
Bynea
Gowerton
Briton Ferry
Pyle
Pencoed
Llanharan
Pontyclun
Radyr
Cathays
Grangetown
Cogan
Dinas Powys
Eastbrook
Cadoxton
Barry Docks
Barry Island
Rhoose
Llantwit Major
Aberthaw"""),

    Q("uk-university", "Name a UK university",
      p="""Oxford
Cambridge
Imperial College London
University College London|UCL
King's College London
London School of Economics|LSE
Edinburgh
Manchester
Bristol
Warwick
Durham
Leeds
Sheffield
Nottingham
Southampton
Glasgow
Birmingham
York
Exeter
Bath
St Andrews
Newcastle
Liverpool
Cardiff
Queen Mary
Lancaster
Surrey
Leicester
Loughborough
Sussex
Reading
East Anglia
Essex
Kent
Hull
Swansea
Aberdeen
Dundee
Queens Belfast
Ulster
Strathclyde
LSE
""",
      t="""Royal Holloway
Goldsmiths
Birkbeck
City University
Brunel
Kingston
Middlesex
Greenwich
East London
West London
South Bank
London Metropolitan
Westminster
Roehampton
St Mary's
St George's
Queen Mary
Courtauld
Royal College of Art
Royal Academy of Music
Royal College of Music
Trinity Laban
Guildhall School
Central School of Speech and Drama
RADA
LAMDA
Italia Conti
Mountview
Arts Educational
London Film School
National Film and Television School
""",
      s="""Aston
Bournemouth
Bradford
Brighton
Central Lancashire
Coventry
De Montfort
Derby
Edge Hill
Gloucestershire
Hertfordshire
Huddersfield
Humberside
Keele
Lincoln
Liverpool John Moores
Manchester Metropolitan
Northumbria
Nottingham Trent
Oxford Brookes
Plymouth
Portsmouth
Salford
Sheffield Hallam
Staffordshire
Sunderland
Teesside
Wolverhampton
Worcester
York St John
Winchester
Bath Spa
Canterbury Christ Church
Chichester
Bedfordshire
Anglia Ruskin
Buckingham
Buckinghamshire New
Chester
Cumbria
""",
      r="""Aberystwyth
Bangor
Cardiff Metropolitan
South Wales
Trinity Saint David
Wrexham
Glyndwr
Robert Gordon
Edinburgh Napier
Glasgow Caledonian
West of Scotland
Highlands and Islands
Queen Margaret
Abertay
Dundee
Stirling
Strathclyde
Heriot-Watt
Napier
Open University
Birkbeck
Institute of Education
School of Advanced Study
Royal Veterinary College
Heythrop
London Business School
Cass Business School
Henley Business School
Warwick Business School
Judge Business School
Said Business School
Ashridge
Cranfield
""",
      d="""Bishop Grosseteste
York St John
Leeds Trinity
Leeds Arts
Leeds Beckett
Liverpool Hope
Bishop Burton
Askham Bryan
Hartpury
RAC
Royal Agricultural University
Harper Adams
Writtle
Plumpton
Shuttleworth
Riseholme
Sparsholt
Hadlow
Capel Manor
Pershore
Moulton
Newton Rigg
Scale Hayne
Duchy
Bicton
Cannington
""",
      k="""Bishop Grosseteste
Bishop Burton
Askham Bryan
Harper Adams
Writtle
Plumpton
Shuttleworth
Riseholme
Sparsholt
Hadlow
Capel Manor
Pershore
Moulton
Newton Rigg
Scale Hayne
Bicton
Cannington
Houghall
Holme Lacy"""),

    Q("uk-monarch", "Name a British monarch",
      p="""Elizabeth I
Elizabeth II
Victoria
Henry VIII
Henry VII
Richard III
Richard I
William the Conqueror
George III
George V
George VI
Charles I
Charles II
Charles III
James I
James II
Edward I
Edward II
Edward III
Edward IV
Edward V
Edward VI
Edward VII
Edward VIII
Mary I
Mary II
Anne
William III
Henry V
Henry VI
Henry IV
John
Stephen
""",
      t="""Edward the Confessor
Athelstan
Edmund Ironside
Cnut
Canute
Harold Godwinson
Harold II
Harthacnut
Ethelred the Unready
Edgar the Peaceful
Edwy
Edred
Edmund I
Athelstan
Alfred the Great
Edward the Elder
Ethelwulf
Egbert
Offa
Rhodri Mawr
Kenneth MacAlpine
Robert the Bruce
Malcolm III
Duncan I
Macbeth
Lulach
James III
James IV
James V
Mary Queen of Scots
James VI
""",
      s="""Richard II
Henry III
Henry II
William II
Rufus
Matilda
Empress Matilda
Henry I
William Rufus
Lady Jane Grey
Oliver Cromwell
Richard Cromwell
George I
George II
George IV
William IV
Queen Anne
Caroline
Augusta
Victoria
Albert
Prince Consort
Elizabeth Bowes-Lyon
Queen Mother
Queen Alexandra
Queen Mary
Queen Maud
Diana
Princess of Wales
""",
      r="""Edward the Martyr
Edgar
Ethelred
Sweyn Forkbeard
Cnut
Harold Harefoot
Harthacnut
Athelred
Eadwig
Eadred
Edmund
Ethelstan
Alfred
Ethelwulf
Ethelbald
Ethelbert
Egbert
Offa of Mercia
Penda
Eadwine
Edwin of Northumbria
Oswiu
Oswald
Edwin
Rædwald
Aethelberht
Vortigern
Cadwallon
Constantine
Cuneda
Anarawd
Hywel Dda
""",
      d="""Edward the Elder
Aethelstan
Edmund I
Eadred
Eadwig
Edgar the Peaceful
Edward the Martyr
Aethelred the Unready
Sweyn Forkbeard
Edmund Ironside
Cnut the Great
Harold Harefoot
Harthacnut
Edward the Confessor
Harold Godwinson
Edgar the Aetheling
William II
Henry I
Stephen
Henry II
Richard I
John
Henry III
Edward I
Edward II
Edward III
Richard II
Henry IV
Henry V
Henry VI
Edward IV
Edward V
Richard III
""",
      k="""Sweyn Forkbeard
Harold Harefoot
Edgar the Aetheling
Aethelred the Unready
Edwy the Fair
Eadwig
Eadred
Edmund Ironside
Harthacnut
Rædwald
Vortigern
Cadwallon
Cuneda
Hywel Dda
Rhodri Mawr
Offa of Mercia"""),
]
