#!/usr/bin/env python3
"""Build data/booster.json - hand written answers appended to thin prompts.

Each build run merges these on top of whatever the prompt already has, then
de-duplicates. Keeping them in data/ (rather than in the generated bank) means
`tools/build_bank.py` can always rebuild from the original HTML.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

B = {}


def add(pid, tier, text):
    B.setdefault(pid, {"tier": tier, "answers": []})["answers"].extend(
        [line.strip() for line in text.strip().split("\n") if line.strip()])


# ---------------------------------------------------------------- geography
add("geo-oceania", "schooler", """
Australia
New Zealand
Papua New Guinea
Fiji
Samoa
Tonga
Vanuatu
Solomon Islands
Kiribati
Tuvalu
Nauru
Palau
Marshall Islands
Federated States of Micronesia
Norfolk Island
Christmas Island
Cocos Keeling Islands
Pitcairn Islands
Wallis and Futuna
Tokelau
Niue
Cook Islands
French Polynesia
New Caledonia
American Samoa
Guam
Northern Mariana Islands
Wake Island
Midway Atoll
Johnston Atoll
Baker Island
Howland Island
Jarvis Island
Kingman Reef
Palmyra Atoll
Easter Island
Hawaii
Lord Howe Island
Ashmore and Cartier Islands
Coral Sea Islands
Banaba
Rotuma
Chatham Islands
Bougainville
West Papua
""")

add("geo-europe", "schooler", """
England
Scotland
Wales
Northern Ireland
Aland Islands
Svalbard
Jan Mayen
Madeira
Azores
Canary Islands
Ceuta
Melilla
Akrotiri and Dhekelia
Mount Athos
Herm
Jethou
Brecqhou
Lihou
Busingen am Hochrhein
Campione d Italia
Livigno
Sealand
Crimea
""")

add("geo-asia", "deepcut", """
Hong Kong
Macau
Tibet
Kashmir
Gaza
West Bank
Golan Heights
Andaman Islands
Nicobar Islands
Lakshadweep
Socotra
Kurdistan
East Timor
Burma
Jeju
Sakhalin
Kuril Islands
Kamchatka
Siberia
Ryukyu Islands
Okinawa
Hainan
Spratly Islands
Paracel Islands
Chagos Archipelago
""")

add("geo-americas", "deepcut", """
Nevis
Tobago
Barbuda
Redonda
Saint Pierre and Miquelon
Clipperton Island
Navassa Island
Serranilla Bank
Bajo Nuevo Bank
San Andres
Providencia
Isla de la Juventud
Cozumel
Roatan
Guanaja
Utila
Corn Islands
San Blas Islands
Galapagos Islands
Juan Fernandez Islands
Chiloe
Tierra del Fuego
South Georgia
South Sandwich Islands
Patagonia
Barbados
Curacao
Bonaire
""")

add("geo-africa", "deepcut", """
Zanzibar
Pemba
Bioko
Annobon
Principe
Cabinda
Sinai
Western Sahara
Ogaden
Darfur
Nubia
Katanga
Biafra
Azawad
Cabo Delgado
Casamance
Puntland
Jubaland
Galmudug
Socotra
Mafia Island
""")

add("geo-city", "schooler", """
London
Paris
New York
Tokyo
Beijing
Shanghai
Mumbai
Delhi
Dhaka
Cairo
Lagos
Nairobi
Johannesburg
Cape Town
Sao Paulo
Rio de Janeiro
Buenos Aires
Mexico City
Bogota
Lima
Santiago
Caracas
Havana
Toronto
Vancouver
Montreal
Chicago
Los Angeles
San Francisco
Seattle
Boston
Washington
Miami
Houston
Dallas
Atlanta
Detroit
Philadelphia
Las Vegas
Madrid
Barcelona
Lisbon
Porto
Rome
Milan
Naples
Turin
Venice
Florence
Berlin
Munich
Hamburg
Frankfurt
Cologne
Stuttgart
Dresden
Vienna
Zurich
Geneva
Amsterdam
Rotterdam
The Hague
Brussels
Antwerp
Copenhagen
Stockholm
Oslo
Helsinki
Reykjavik
Dublin
Belfast
Edinburgh
Glasgow
Cardiff
Manchester
Birmingham
Leeds
Liverpool
Sheffield
Bristol
Newcastle
Nottingham
Leicester
Coventry
Southampton
Portsmouth
Brighton
Oxford
Cambridge
York
Bath
Warsaw
Krakow
Prague
Budapest
Bucharest
Sofia
Athens
Istanbul
Ankara
Moscow
Saint Petersburg
Kyiv
Minsk
Riga
Vilnius
Tallinn
Belgrade
Zagreb
Sarajevo
Skopje
Tirana
Dubai
Abu Dhabi
Doha
Riyadh
Jeddah
Tehran
Baghdad
Beirut
Amman
Jerusalem
Tel Aviv
Kuwait City
Muscat
Karachi
Lahore
Islamabad
Kabul
Tashkent
Almaty
Bangkok
Hanoi
Ho Chi Minh City
Phnom Penh
Vientiane
Kuala Lumpur
Singapore
Jakarta
Manila
Seoul
Busan
Osaka
Kyoto
Nagoya
Taipei
Sydney
Melbourne
Brisbane
Perth
Adelaide
Auckland
Wellington
Christchurch
Suzhou
Chengdu
Chongqing
Hong Kong
Macau
""")

add("geo-volcano", "deepcut", """
Etna
Vesuvius
Stromboli
Krakatoa
Krakatau
Tambora
Merapi
Semeru
Fuji
Sakurajima
Mauna Loa
Kilauea
Mount St Helens
Rainier
Hood
Shasta
Lassen
Redoubt
Augustine
Eyjafjallajokull
Katla
Hekla
Bardarbunga
Grimsvotn
Laki
Teide
Cumbre Vieja
Fogo
Pico
Santorini
Nisyros
Methana
Camp Flegrei
Vulcano
Lipari
Vulsini
Larderello
Puy de Dome
Cantal
Mont Dore
Eifel
Laacher See
Chaine des Puys
Surtsey
Kerguelen
Heard Island
Erebus
Terror
Deception Island
Nevado del Ruiz
Cotopaxi
Chimborazo
Tungurahua
Pichincha
Reventador
Sangay
Villarrica
Llaima
Osorno
Hudson
Lascar
Ojos del Salado
Aconcagua
Popocatepetl
Colima
Fuego
Pacaya
Masaya
Arenal
Poas
Turrialba
Concepcion
Momotombo
Telica
Cerro Negro
Kick em Jenny
Soufriere Hills
La Soufriere
Pelee
Diablo
Stromboli
Vulcano
Empedocles
Kolumbo
""")

# ---------------------------------------------------------------- food
add("food-nut", "schooler", """
Peanut
Almond
Cashew
Walnut
Pecan
Hazelnut
Pistachio
Macadamia
Brazil nut
Chestnut
Pine nut
Sunflower seed
Pumpkin seed
Sesame seed
Poppy seed
Chia seed
Flaxseed
Linseed
Hemp seed
Safflower seed
Mustard seed
Cumin seed
Coriander seed
Fennel seed
Cardamom
Caraway
Nigella
Fenugreek
Celery seed
Dill seed
Aniseed
Watermelon seed
Melon seed
Grape seed
Apricot kernel
Sweet almond
Bitter almond
Coconut
Cobnut
Filbert
Kentish cob
Beech nut
Sweet chestnut
Horse chestnut
Acorn
Kola nut
Betel nut
Areca nut
Candlenut
Shea nut
Tiger nut
Chufa
Water chestnut
Lotus seed
Ginkgo nut
Mongongo
Sacha inchi
Cacao nib
Groundnut
Monkey nut
Goober
Pili nut
Nangai
Okari
Canarium
Kukui nut
Paradise nut
Sapucaia nut
Pachira nut
Alfalfa seed
Clover seed
Radish seed
Turnip seed
Broccoli seed
Cabbage seed
Cottonseed
Rapeseed
Canola
Soybean
Edamame
Chickpea
Lentil
Split pea
Black bean
Kidney bean
Pinto bean
Haricot bean
Butter bean
Borlotti bean
Adzuki bean
Mung bean
Fava bean
Broad bean
Pigeon pea
Black eyed pea
Quinoa
Buckwheat
Amaranth
Teff
Millet
Barley
Oat
Rye
Wheat
Spelt
Kamut
Job s tears
Sorghum
Durum wheat
Sweetcorn
Popcorn kernel
Pine kernel
Cashew nut
Chestnut flour
Conker
Sunflower heart
Coco de mer
""")

add("food-cheese", "schooler", """
Cheddar
Red Leicester
Double Gloucester
Single Gloucester
Lancashire
Cheshire
Wensleydale
Stilton
Shropshire Blue
Derby
Sage Derby
Caerphilly
Dunlop
Crowdie
Caboc
Bonchester
Swaledale
Ragstone
Tornegus
Lairo
Slack
Curd cheese
Cottage cheese
Cream cheese
Brie
Camembert
Roquefort
Bleu d Auvergne
Fourme d Ambert
Comte
Beaufort
Reblochon
Munster
Livarot
Pont l Eveque
Neufchatel
Coulommiers
Chaource
Brillat Savarin
Saint Marcellin
Saint Felicien
Valencay
Crottin de Chavignol
Chabichou
Picodon
Banon
Ossau Iraty
Tomme de Savoie
Abondance
Emmental
Gruyere
Appenzeller
Tete de Moine
Raclette
Vacherin
Tilsit
Limburger
Butterkase
Handkase
Harzer
Bergkase
Allgauer Emmentaler
Gouda
Edam
Leerdammer
Maasdam
Beemster
Old Amsterdam
Leyden
Friesian clove
Roquefort
Manchego
Idiazabal
Roncal
Mahon
Cabrales
Zamorano
Tetilla
San Simon
Gorgonzola
Parmesan
Parmigiano Reggiano
Pecorino Romano
Pecorino Toscano
Grana Padano
Asiago
Provolone
Fontina
Taleggio
Gorgonzola Dolce
Mascarpone
Ricotta
Mozzarella
Burrata
Scamorza
Caciocavallo
Ragusano
Canestrato
Casu Marzu
Feta
Kefalotyri
Graviera
Halloumi
Anari
Kasseri
Manouri
Mizithra
Lighvan
Beyaz Peynir
Kashkaval
Tulum
Otlu
White cheese
Bryndza
Ostiepok
Korbacik
Parenica
Liptauer
Ementaller
Edamski
Oscypek
Bundz
Siret
Kashk
Ackawi
Majdoule
Shanklish
Nabulsi
Jibneh
Testouri
Domiati
Istanbuli
Ras
Mish
Turbo
Brinza
Sulguni
Imeruli
Guda
Chanakh
Lori
Motal
Chechil
Halloumi
Queso Fresco
Queso Blanco
Oaxaca
Cotija
Chihuahua
Manchego
Anejo
Asadero
Panela
Queso de Bola
Kesong Puti
Paneer
Chhena
Bandhavgarh
Bhutan
Chhurpi
Yak cheese
Datshi
Ras Malai
Kalari
Khoa
Mozzarella di Bufala
Buffalo mozzarella
Sheep cheese
Goat cheese
Ewe cheese
Smoked cheese
Blue cheese
Soft cheese
Hard cheese
Semi hard cheese
Processed cheese
Cheese spread
Cheese string
Halloumi
""")

add("food-bread", "schooler", """
White loaf
Wholemeal loaf
Granary loaf
Sourdough
Baguette
Ciabatta
Focaccia
Pitta
Naan
Chapati
Roti
Paratha
Tortilla
Wrap
Bagel
Brioche
Croissant
Pain au chocolat
Danish pastry
Pumpernickel
Rye bread
Soda bread
Wheaten bread
Barmbrack
Blaa
Bannock
Staffordshire oatcake
Crumpet
Pikelet
English muffin
Muffin
Teacake
Bath bun
Chelsea bun
Hot cross bun
Iced bun
Currant bun
Belgian bun
Doughnut
Challah
Matzo
Bagel
Pretzel
Bretzel
Laugenbrot
Bauernbrot
Vollkornbrot
Schwarzbrot
Mischbrot
Roggenbrot
Knackebrot
Pumpernickel
Sauerteigbrot
Zopf
Kaisersemmel
Semmel
Baguette
Pain de campagne
Pain complet
Pain de mie
Boule
Batard
Ficelle
Epis
Pain aux cereales
Fougasse
Campagne
Tabatiere
Brioche
Croissant
Pain viennois
Chausson aux pommes
Cornetto
Grissini
Taralli
Pane casereccio
Pane toscano
Pane pugliese
Pane integrale
Ciabatta
Rosetta
Michetta
Pandoro
Panettone
Colomba
Piadina
Pizza bianca
Focaccia genovese
Schiacciata
Pita
Lavash
Barbari
Sangak
Taftan
Simit
Bazlama
Yufka
Gözleme
Kulcha
Bhatura
Puri
Dosa
Idli
Appam
Hoppers
Roti canai
Parotta
Naan
Kulcha
Sheermal
Bakarkhani
Tandoori roti
Missi roti
Bajra roti
Jowar roti
Makki roti
Mantou
Baozi
Bing
Shaobing
Youtiao
Jianbing
Wotou
Steamed bun
Rice bread
Mochi
Senbei
Melon pan
Anpan
Shokupan
Curry bread
Dorayaki
Taiyaki
Baguette
Banh mi
Banh bao
Hopper
Naan
Mantou
Piadina
Damper
Bush bread
Johnnycake
Cornbread
Spoonbread
Hushpuppy
Biscuit
Skillet cornbread
Sourdough
San Francisco sourdough
Rye
Pumpernickel
Bagel
Bialy
Pumpernickel
Rugbrød
Knackerbrod
Crispbread
Ryvita
Tunnbrod
Lefse
Knekkebrod
Flatbrod
Hvetebrod
Skorpor
Kavring
Limpa
Vörtbröd
Falu
Pulla
Karelian pasty
Borodinsky
Rizhsky
Karavai
Lavash
Matnakash
Shotis puri
Tonir
Gata
Lavash
Baguette
""")

add("food-cake", "schooler", """
Victoria sponge
Chocolate cake
Carrot cake
Cheesecake
Red velvet
Lemon drizzle
Coffee and walnut
Battenberg
Fruit cake
Christmas cake
Simnel cake
Dundee cake
Madeira cake
Angel food cake
Devils food cake
Pound cake
Sponge cake
Genoise
Chiffon cake
Swiss roll
Yule log
Black Forest gateau
Sachertorte
Opera cake
Mille feuille
Fraisier
Tarte tatin
Bakewell tart
Treacle tart
Eccles cake
Chorley cake
Banbury cake
Bara brith
Lardy cake
Dripping cake
Fat rascal
Sally Lunn
Chelsea bun
Bath bun
Hot cross bun
Teacake
Saffron cake
Welsh cake
Staffordshire oatcake
Flapjack
Brownie
Blondie
Lemon polenta cake
Olive oil cake
Yoghurt cake
Seed cake
Coconut cake
Banana bread
Pumpkin bread
Muffin
Cupcake
Fairy cake
Butterfly cake
Bundt cake
Upside down cake
Lava cake
Flourless chocolate
Torte
Linzer torte
Stollen
Panettone
Kulich
Babka
Tiramisu
Ice cream cake
Arctic roll
Viennetta
Gateau
Charlotte russe
Tres leches
Mooncake
Castella
Baumkuchen
Frankfurter kranz
Coffee cake
Date and walnut loaf
Ginger cake
Parkin
Pontefract cake
Rock cake
Seed cake
Marble cake
Rainbow cake
Pinata cake
Drip cake
Naked cake
Mermaid cake
Wedding cake
Birthday cake
Christmas pudding
Spotted dick
Sticky toffee pudding
Eve s pudding
Queen of puddings
Bakewell pudding
Sussex pond pudding
Kentish pudding
Cabinet pudding
College pudding
Roly poly
Jam roly poly
Syrup sponge
Treacle sponge
Marmalade pudding
Lemon meringue pie
Key lime pie
Banoffee pie
Mississippi mud pie
Pecan pie
Pumpkin pie
Cherry pie
Apple pie
Mince pie
Gypsy tart
Manchester tart
Treacle tart
Custard tart
Portuguese custard tart
Egg custard
Cheese cake
Lemon cheesecake
Basque cheesecake
New York cheesecake
Japanese cheesecake
""")

add("food-breakfast", "schooler", """
Cereal
Cornflakes
Weetabix
Shredded wheat
Bran flakes
Muesli
Granola
Porridge
Overnight oats
Bircher muesli
Toast
Sourdough toast
Crumpets
Pikelets
English muffin
Bagel
Croissant
Pain au chocolat
Danish pastry
Pancakes
American pancakes
Scotch pancakes
Waffles
French toast
Eggs
Fried egg
Scrambled egg
Poached egg
Boiled egg
Dippy egg
Omelette
Kippers
Kedgeree
Bubble and squeak
Devilled kidneys
Black pudding
White pudding
Bacon
Sausage
Hash browns
Beans
Grilled tomato
Mushrooms
Full English
Full Scottish
Full Welsh
Ulster fry
Veggie breakfast
Avocado toast
Smoked salmon and scrambled egg
Eggs Benedict
Eggs Florentine
Eggs royale
Breakfast burrito
Breakfast muffin
Sausage sandwich
Bacon butty
Chip butty
Fish finger sandwich
Yoghurt
Greek yoghurt
Skyr
Fruit salad
Berries
Banana
Grapefruit
Melon
Orange juice
Apple juice
Tea
Coffee
Latte
Cappuccino
Espresso
Flat white
Mocha
Hot chocolate
Smoothie
Protein shake
Bacon roll
Sausage roll
Pastry
Cinnamon bun
Doughnut
Fruit loaf
Bara brith
Teacake
Barm cake
Stottie cake
Oatcake
Potato bread
Soda farl
Tattie scone
Pancake stack
Pop tart
Breakfast bar
Cereal bar
Rice krispies
Coco pops
Frosties
Lucky charms
Cheerios
Special K
Bran buds
Nutri grain
""")

add("food-soup", "schooler", """
Tomato soup
Chicken soup
Leek and potato
Potato and leek
Mushroom soup
French onion
Onion soup
Vegetable soup
Minestrone
Lentil soup
Split pea soup
Ham and pea
Scotch broth
Cock a leekie
Cullen skink
Bouillabaisse
Borscht
Goulash
Gazpacho
Salmorejo
Ajo blanco
Tortilla soup
Chicken noodle
Wonton soup
Hot and sour soup
Egg drop soup
Miso soup
Ramen
Pho
Tom yum
Tom kha
Laksa
Curry laksa
Wonton
Congee
Pumpkin soup
Butternut squash soup
Carrot and coriander
Parsnip soup
Nettle soup
Watercress soup
Broccoli and stilton
Cauliflower cheese soup
Cheddar and ale
Spinach soup
Sorrel soup
Cabbage soup
Kale soup
Beetroot soup
Celery soup
Artichoke soup
Asparagus soup
Chestnut soup
Sweet potato soup
Red pepper soup
Roasted tomato
Roasted vegetable
Corn chowder
Clam chowder
Seafood chowder
Fish soup
Crab bisque
Lobster bisque
Prawn bisque
Oxtail soup
Beef broth
Beef and barley
Chicken and rice
Turkey soup
Duck soup
Pork broth
Mutton broth
Ham hock soup
Sausage and bean
Cassoulet
Ribollita
Pasta e fagioli
Acqua pazza
Zuppa di pesce
Stracciatella
Wedding soup
Kale and chorizo
Caldo verde
Fasolada
Tuscan bean
Chickpea soup
Harissa chickpea
Dhal
Mulligatawny
Coronation soup
Pea and ham
Stilton and broccoli
Winter vegetable
Vegetable broth
Mushroom and barley
Wild mushroom
Cream of mushroom
Cream of chicken
Cream of tomato
Cream of celery
Vichyssoise
President soup
Mock turtle soup
Turtle soup
Shark fin soup
Bird nest soup
""")

add("food-dessert", "schooler", """
Bakewell slice
Flapjack
Chocolate concrete
Jam roly poly
Spotted dick
Apple charlotte
Eve s pudding
Bakewell pudding
Sticky toffee pudding
Treacle sponge
Syrup sponge
Summer pudding
Queen of puddings
Syllabub
Eton mess
Trifle
Tiramisu
Panna cotta
Creme brulee
Creme caramel
Chocolate mousse
Lemon posset
Rice pudding
Tapioca pudding
Semolina pudding
Sago pudding
Blancmange
Angel delight
Arctic roll
Viennetta
Ice cream
Gelato
Sorbet
Affogato
Knickerbocker glory
Banana split
Sundae
Waffle
Crepe
Pancake
Doughnut
Churros
Profiteroles
Eclair
Mille feuille
Cannoli
Baklava
Cheesecake
Brownie
Blondie
Crumble
Apple crumble
Rhubarb crumble
Peach crumble
Fruit crumble
Cobbler
Buckle
Pandowdy
Clafoutis
Tarte tatin
Lemon tart
Treacle tart
Custard tart
Portuguese custard tart
Mince pie
Apple pie
Cherry pie
Pecan pie
Pumpkin pie
Key lime pie
Banoffee pie
Mississippi mud pie
Lemon meringue pie
Chocolate tart
Frangipane
Galette
Strudel
Apple strudel
Sachertorte
Black Forest gateau
Opera cake
Bat mizva
Tres leches
Flan
Churros
Fried ice cream
Baked Alaska
Cherries jubilee
Crepes suzette
Steamed pudding
Figgy pudding
Christmas pudding
Clootie dumpling
Duff
Fruit fool
Gooseberry fool
Raspberry fool
Raspberry ripple
Peach melba
Poached pear
Belle Helene
Tarte aux pommes
""")

add("food-fruit", "schooler", """
Apple
Pear
Banana
Orange
Lemon
Lime
Grapefruit
Satsuma
Tangerine
Clementine
Mandarin
Kumquat
Pomelo
Bergamot
Grape
Strawberry
Raspberry
Blackberry
Blueberry
Cranberry
Redcurrant
Blackcurrant
Whitecurrant
Gooseberry
Elderberry
Bilberry
Mulberry
Loganberry
Boysenberry
Cloudberry
Lingonberry
Cherry
Plum
Damson
Greengage
Peach
Nectarine
Apricot
Almond
Nectarine
Pineapple
Mango
Papaya
Guava
Passion fruit
Dragon fruit
Lychee
Rambutan
Longan
Mangosteen
Durian
Jackfruit
Breadfruit
Soursop
Custard apple
Cherimoya
Sapodilla
Pomegranate
Persimmon
Fig
Date
Kiwi
Kiwano
Star fruit
Feijoa
Tamarillo
Physalis
Cape gooseberry
Quince
Medlar
Sloe
Crab apple
Rosehip
Hawthorn berry
Sea buckthorn
Jujube
Olive
Avocado
Tomato
Cucumber
Pepper
Chilli
Aubergine
Courgette
Pumpkin
Squash
Melon
Watermelon
Cantaloupe
Honeydew
Galia
Rockmelon
Coconut
Plantain
Banana
Clementine
Pixie
Mineola
Ugli fruit
Yuzu
Sudachi
Kabosu
Calomondin
Buddha s hand
Citron
Limequat
Naranjilla
Bael
Wood apple
Monstera
Acerola
Camu camu
Goji berry
Acai
Maqui
Sea grape
Barberry
Buffaloberry
Chokeberry
Serviceberry
Juneberry
Salmonberry
Thimbleberry
Wineberry
""")

add("food-veg", "schooler", """
Potato
Carrot
Parsnip
Turnip
Swede
Beetroot
Radish
Kohlrabi
Celeriac
Parsley root
Horseradish
Jerusalem artichoke
Sweet potato
Yam
Cassava
Taro
Cassava
Onion
Red onion
White onion
Shallot
Spring onion
Leek
Garlic
Wild garlic
Chive
Cabbage
Red cabbage
Savoy cabbage
White cabbage
Spring greens
Kale
Cavolo nero
Broccoli
Calabrese
Cauliflower
Romanesco
Sprouts
Purple sprouting
Pak choi
Bok choy
Choy sum
Chinese cabbage
Spinach
Chard
Beet greens
Watercress
Rocket
Lettuce
Iceberg
Romaine
Little gem
Butterhead
Lollo rosso
Radicchio
Endive
Chicory
Frissee
Mizuna
Mache
Peas
Mange tout
Sugar snap
Green beans
Runner beans
Broad beans
French beans
Edamame
Asparagus
Globe artichoke
Courgette
Marrow
Cucumber
Pumpkin
Butternut squash
Squash
Bell pepper
Chilli
Aubergine
Tomato
Sweetcorn
Okra
Plantain
Bamboo shoot
Bean sprout
Water chestnut
Lotus root
Seaweed
Samphire
Fennel
Celery
Celeriac
Rhubarb
Mushroom
Chestnut mushroom
Oyster mushroom
Shiitake
Portobello
Enoki
Truffle
""")

add("plant-veg", "schooler", """
Potato
Carrot
Parsnip
Turnip
Swede
Beetroot
Radish
Kohlrabi
Celeriac
Jerusalem artichoke
Sweet potato
Yam
Cassava
Taro
Onion
Shallot
Spring onion
Leek
Garlic
Cabbage
Red cabbage
Savoy cabbage
Kale
Cavolo nero
Broccoli
Cauliflower
Romanesco
Brussels sprout
Pak choi
Spinach
Chard
Watercress
Rocket
Lettuce
Iceberg
Romaine
Little gem
Radicchio
Endive
Chicory
Pea
Mange tout
Sugar snap
Green bean
Runner bean
Broad bean
French bean
Asparagus
Globe artichoke
Courgette
Marrow
Cucumber
Pumpkin
Butternut squash
Bell pepper
Chilli
Aubergine
Tomato
Sweetcorn
Okra
Plantain
Bamboo shoot
Bean sprout
Water chestnut
Lotus root
Samphire
Fennel
Celery
Rhubarb
Mushroom
Shiitake
Oyster mushroom
Truffle
""")

add("food-spice", "deepcut", """
Jalapeno
Habanero
Serrano
Poblano
Anaheim
Pepperoncini
Tabasco
Scotch bonnet
Birds eye
Ghost pepper
Carolina Reaper
7 pot
Shishito
Padron
Piquillo
Chipotle
Guajillo
Ancho
Pasilla
Mulato
Cascabel
Pequin
Chiltepin
Costenos
Morita
Cascabella
Santa Fe Grande
Aleppo
Cubanelle
Fresno
Hungarian wax
Pimiento
Peter pepper
Chilaca
Chilhuacle
Chimayo
Cheongyang
Dangjo
De Arbol
Facing heaven
Friggitelli
Guntur chilli
Italian sweet
Korean chili
Medusa
Mirasol
NuMex
Peperone crusco
Piment d Espelette
Prik kee nu
Siling mahaba
Xcatik
Bishops crown
Aji limon
Baklouti
Rocoto
Malagueta
Erjingtiao
Zidantou
Cumari
Adjuma
Aji dulce
Datil
Hainan yellow lantern
Infinity chilli
Madame Jeanette
Naga morich
Naga viper
Fatalii
Pepper X
Big Jim
Peperoncino
Red savina
Trinidad scorpion
Kambuzi
Labuyo
Xiao mi la
Aji panca
Aji amarillo
Aji charapa
Aji cereza
Bishop s hat
Cascabel
Chiltepin
Goat pepper
Hinkelhatz
Jwala
Kashmiri chilli
Kung pao
Mombasa
Pequin
Puya
Santaka
Sanaam
""")

add("food-spirit", "schooler", """
Whisky
Whiskey
Bourbon
Rye whiskey
Scotch
Single malt
Blended whisky
Irish whiskey
Japanese whisky
Gin
Vodka
Rum
White rum
Dark rum
Spiced rum
Navy rum
Cachaca
Tequila
Mezcal
Sotol
Brandy
Cognac
Armagnac
Calvados
Pisco
Grappa
Marc
Eau de vie
Kirsch
Schnapps
Obstler
Slivovitz
Palinka
Rakia
Ouzo
Pastis
Absinthe
Aniseed spirit
Arak
Raki
Sambuca
Limoncello
Amaro
Campari
Aperol
Fernet
Vermouth
Sherry
Port
Madeira
Marsala
Moscatel
Bitters
Angostura
Pimm s
Sloe gin
Damson gin
Elderflower gin
Pink gin
Flavoured gin
Vodka
Sake
Shochu
Soju
Makkoli
Baijiu
Awamori
Umeshu
Plum wine
Mead
Cyser
Melomel
Cider
Perry
Poitin
Moonshine
Everclear
Aquavit
Akvavit
Brennivin
Korn
Mastika
Tuzemak
Becherovka
Zubrowka
Krupnik
Medovukha
Horilka
Samogon
Tequila blanco
Tequila reposado
Tequila anejo
Liqueur
Cream liqueur
Baileys
Coffee liqueur
Kahlua
Tia Maria
Amaretto
Frangelico
Cointreau
Triple sec
Grand Marnier
Curacao
Blue curacao
Midori
Chambord
Cassis
Raspberry liqueur
Peach schnapps
Apple schnapps
Butterscotch schnapps
Drambuie
Glayva
Atholl Brose
Advocaat
Eggnog
""")

add("food-beer", "schooler", """
Lager
Pilsner
Pale ale
India pale ale
IPA
Session IPA
Double IPA
New England IPA
Hazy IPA
West Coast IPA
Bitter
Best bitter
Extra special bitter
Mild
Brown ale
Amber ale
Golden ale
Blonde ale
Cream ale
Wheat beer
Witbier
Hefeweizen
Dunkelweizen
Weissbier
Berliner weisse
Gose
Saison
Farmhouse ale
Belgian blonde
Belgian dubbel
Belgian tripel
Quadrupel
Lambic
Gueuze
Kriek
Flanders red
Flemish brown
Dubbel
Tripel
Stout
Dry stout
Milk stout
Oatmeal stout
Imperial stout
Russian imperial stout
Pastry stout
Porter
Baltic porter
Barley wine
Wee heavy
Scotch ale
Scottish ale
English pale ale
Boddingtons
Bass
London pride
Fuller s
Timothy Taylor
Theakston
Black sheep
Old speckled hen
Newcastle brown
Hobgoblin
Doom bar
Tribute
Proper job
Landlord
Deuchars
80 shilling
Kölsch
Altbier
Marzen
Oktoberfest
Bock
Doppelbock
Eisbock
Maibock
Rauchbier
Schwarzbier
Helles
Dunkel
Zwickl
Kellerbier
Pils
Steam beer
California common
Cream stout
Fruit beer
Cherry beer
Raspberry beer
Peach beer
Pumpkin ale
Pumpkin beer
Ginger beer
Root beer
Shandy
Radler
Panache
Lager shandy
Cider
Perry
Scrumpy
Low alcohol beer
Alcohol free beer
Gluten free beer
Sour beer
Wild ale
Barrel aged
Brett beer
Smoked beer
Spruce beer
Spruce tip ale
Nettle beer
""")

add("food-sauce", "schooler", """
Ketchup
Mayonnaise
Mustard
Brown sauce
HP sauce
Barbecue sauce
Hot sauce
Tabasco
Soy sauce
Vinegar
Malt vinegar
Worcestershire sauce
Gravy
Mint sauce
Cranberry sauce
Apple sauce
Tartare sauce
Horseradish
English mustard
Dijon mustard
Wholegrain mustard
American mustard
Tomato sauce
Sriracha
Chilli sauce
Sweet chilli
Peri peri
Garlic mayo
Aioli
Ranch
Blue cheese dressing
Thousand island
Caesar dressing
French dressing
Vinaigrette
Balsamic glaze
Olive oil
Pesto
Tapenade
Harissa
Gochujang
Sambal
Teriyaki
Hoisin
Oyster sauce
Fish sauce
Sweet and sour
Plum sauce
Black bean sauce
Satay sauce
Peanut sauce
Curry sauce
Chip shop curry sauce
Katsu curry sauce
Mango chutney
Lime pickle
Raita
Mint yoghurt
Tzatziki
Hummus
Baba ganoush
Tahini
Salsa
Guacamole
Pico de gallo
Enchilada sauce
Mole
Chimichurri
Cholula
Franks RedHot
Encona
Nandos sauce
Reggae Reggae
Lea and Perrins
Branston pickle
Piccalilli
Chutney
Onion chutney
Relish
Burger sauce
Big Mac sauce
Fry sauce
Comeback sauce
Marie Rose sauce
Seafood sauce
Cocktail sauce
Bearnaise
Hollandaise
Beurre blanc
Espagnole
Veloute
Demi glace
Beef gravy
Onion gravy
Bisto
Oxo
Ponzu
Yuzu kosho
Ponzu
Goma dare
Ponzu sauce
Nuoc cham
Nam prik
Sambal oelek
Sambal belacan
Ketjap manis
Sate sauce
Xo sauce
Char siu sauce
Hoisin
Plum sauce
Duck sauce
Sweet bean sauce
Chilli oil
Rayu
Laoganma
Zaatar dip
Labneh
Muhammara
Ajvar
Pindjur
Lutenica
Ketchup
Daddies sauce
Yorkshire relish
Henderson s relish
Camp coffee sauce
""")

add("food-potato", "deepcut", """
Chips
Mashed potato
Roast potatoes
Jacket potato
Boiled potatoes
New potatoes
Wedges
Crisps
French fries
Hash browns
Dauphinoise
Gratin dauphinois
Boulangere
Lyonnaise
Sauteed potatoes
Rosti
Latkes
Croquettes
Duchess potatoes
Pomme puree
Pommes frites
Pommes Anna
Pommes soufflees
Pommes dauphine
Pommes noisette
Pommes fondant
Pommes sautees
Pommes macaire
Pommes pont neuf
Pommes allumettes
Pommes gaufrettes
Pommes parisienne
Pommes chateau
Pommes vapeur
Pommes persillees
Sarladaise
Aligot
Tartiflette
Raclette potatoes
Bubble and squeak
Colcannon
Champ
Clapshot
Rumbledethumps
Bangers and mash
Cottage pie topping
Shepherds pie topping
Fish pie topping
Potato salad
German potato salad
Kartoffelsalat
Curly fries
Waffle fries
Skin on fries
Chunky chips
Steak chips
Triple cooked chips
Beef dripping chips
Hand cut chips
Scalloped potatoes
Funeral potatoes
Potato hash
Corned beef hash
Potato gnocchi
Gnocchi
Potato dumplings
Potato scones
Tattie scones
Potato farls
Boxty
Potato pancakes
Potato bread
Potato soup
Vichyssoise
Leek and potato soup
Potato curry
Aloo gobi
Aloo saag
Aloo tikki
Aloo paratha
Bombay potatoes
Patatas bravas
Patatas a la riojana
Tortilla espanola
Papas arrugadas
Chuno
Potato smiley faces
Waffle cut
Mashed potato with spring onion
Champ mash
Truffle mash
Mustard mash
Horseradish mash
Cheddar mash
Garlic mash
Sour cream mash
Instant mash
Smash
Potato waffles
Potato cakes
Potato skins
Loaded potato skins
Twice baked potato
Hasselback potatoes
Smashed potatoes
Crushed potatoes
Confit potatoes
Fondant potatoes
Boulangere potatoes
Potatoes Anna
Potato roulade
Potato rostis
Potato pizza
Potato pie
Potato pasty
Potato croquettes
Cheese and potato pie
Potato cake
Potato fritters
Potato samosa
Potato bhaji
Batata vada
Aloo chop
""")

# ---------------------------------------------------------------- game / myth
add("game-egypt", "deepcut", """
Amun
Ra
Osiris
Isis
Horus
Anubis
Set
Nephthys
Thoth
Bastet
Sekhmet
Hathor
Nut
Geb
Shu
Tefnut
Ptah
Sobek
Khonsu
Khnum
Hapi
Bes
Taweret
Maat
Wepwawet
Khepri
Atum
Aten
Apep
Apophis
Ammit
Seshat
Neith
Menhit
Wadjet
Nekhbet
Heket
Renenutet
Shai
Serket
Selket
Qebehsenuef
Duamutef
Hapy
Imsety
Montu
Mnevis
Buchis
Harsomtus
Horus the Elder
Harpocrates
Ihy
Sopdu
Sepa
Andjety
Banebdjedet
Nefertem
Maahes
Imhotep
Tutu
Mandulis
Dedun
Apis
Serapis
Hermanubis
Nun
Naunet
Amunet
Heh
Kek
Kauket
Petbe
Meretseger
Nehebkau
Anuket
Satet
Khons
Menhit
Renenutet
Shezmu
Shed
Hu
Sia
Menhyt
Nefertum
Nebethetepet
Iusaaset
Kebechet
Ahti
Anti
Ash
Babi
Banebdjedet
Bat
Chenti
Dua
Hemen
Heru
Iah
Iat
Khenti
Mafdet
Mehen
Menhit
Meret
Mnevis
Nebt
Nehmetawy
Nekhbet
Nepit
Pakhet
Pataikos
Qadesh
Renpet
Repit
Reshep
Satis
Sefkhet
Sepes
Shentayet
Shesmetet
Shezmu
Sopdet
Tatenen
Tayt
Tefnut
Weneg
Wepset
Werethekau
Yam
""")

add("sci-constellation", "schooler", """
Andromeda
Antlia
Apus
Aquarius
Aquila
Ara
Aries
Auriga
Bootes
Caelum
Camelopardalis
Cancer
Canes Venatici
Canis Major
Canis Minor
Capricornus
Carina
Cassiopeia
Centaurus
Cepheus
Cetus
Chamaeleon
Circinus
Columba
Coma Berenices
Corona Australis
Corona Borealis
Corvus
Crater
Crux
Cygnus
Delphinus
Dorado
Draco
Equuleus
Eridanus
Fornax
Gemini
Grus
Hercules
Horologium
Hydra
Hydrus
Indus
Lacerta
Leo
Leo Minor
Lepus
Libra
Lupus
Lynx
Lyra
Mensa
Microscopium
Monoceros
Musca
Norma
Octans
Ophiuchus
Orion
Pavo
Pegasus
Perseus
Phoenix
Pictor
Pisces
Piscis Austrinus
Puppis
Pyxis
Reticulum
Sagitta
Sagittarius
Scorpius
Sculptor
Scutum
Serpens
Sextans
Taurus
Telescopium
Triangulum
Triangulum Australe
Tucana
Ursa Major
Ursa Minor
Vela
Virgo
Volans
Vulpecula
""")

add("lang-color", "deepcut", """
Red
Orange
Yellow
Green
Blue
Indigo
Violet
Purple
Pink
Brown
Black
White
Grey
Silver
Gold
Bronze
Copper
Brass
Crimson
Scarlet
Vermilion
Ruby
Cherry
Rose
Fuchsia
Magenta
Amethyst
Lavender
Lilac
Plum
Mauve
Maroon
Burgundy
Claret
Oxblood
Terracotta
Rust
Sienna
Ochre
Mustard
Amber
Tangerine
Apricot
Peach
Coral
Salmon
Beige
Cream
Ivory
Champagne
Vanilla
Lemon
Canary
Chartreuse
Lime
Emerald
Jade
Mint
Sage
Olive
Moss
Fern
Forest green
Kelly green
Sea green
Teal
Turquoise
Aquamarine
Cyan
Azure
Cerulean
Sky blue
Baby blue
Cobalt
Royal blue
Navy
Midnight blue
Prussian blue
Ultramarine
Sapphire
Denim
Steel blue
Slate
Charcoal
Graphite
Pewter
Gunmetal
Ash
Dove grey
Pearl
Opal
Snow
Chalk
Alabaster
Bone
Ecru
Taupe
Taupe grey
Khaki
Sand
Camel
Tan
Mocha
Coffee
Chocolate
Chestnut
Auburn
Ginger
Copper
Rose gold
Blush
Dusty pink
Hot pink
Shocking pink
Flamingo
Bubblegum
Candyfloss
Raspberry
Watermelon
Strawberry
Tangerine
Papaya
Marigold
Saffron
Honey
Butterscotch
Caramel
Toffee
Tawny
Bronze
Russet
Sepia
Umber
Bistre
Vandyke brown
Mahogany
Walnut
Oak
Ebony
Onyx
Jet
Obsidian
Ink
Midnight
Twilight
Periwinkle
Wisteria
Heather
Mauve
Orchid
Fuchsia
Plum
Mulled wine
Eggplant
Aubergine
Manganese
Zaffre
Ultramarine
Viridian
Bottle green
Hunter green
Pine
Myrtle
Verdigris
Celadon
Pistachio
Avocado
Chartreuse
Acid green
Neon green
Lime green
Mint cream
Seafoam
Electric blue
Neon blue
Ice blue
Frost
Glacier
Powder blue
Cornflower
Saxe blue
Nebula
Indigo
Denim
Prussian
Yale blue
Oxford blue
Cambridge blue
Duck egg blue
""")

add("uk-joke", "deepcut", """
Nice to see you to see you nice
Didnt he do well
Good game good game
Higher or lower
Say what you see
Come on down
Deal or no deal
Im out
You are the weakest link goodbye
Survey says
Our survey said
Lovely jubbly
You plonker
Alright Dave
Sweet as a nut
Shut up you tart
I dont believe it
What a plonker
Pardon
Tickety boo
Toodle pip
Mind my bike
Lovely stuff
To me to you
Dont panic
Stupid boy
They dont like it up em
Were doomed
Permission to speak sir
Dont tell him Pike
You stupid boy
Whistle while you work
Get some in
Everybody out
Right away sir
Very good sir
I have a cunning plan
Sod off
Im a lady
Look at the muck on that
Ooh err missus
Mrs Brown
Thats nice
A real bobby dazzler
Suit you sir
Im not being funny
How very dare you
Yeah but no but
Am I bovvered
Face bovvered
Computer says no
Weakest link
Is that your final answer
Cheeky monkey
Oi oi saveloy
Sorted
Get in
Plonker
Wally
Div
Muppet
Numpty
Chav
Pukka
Nang
Funny peculiar
Funny ha ha
Do you know what I mean
Its good but its not right
Nae bother
Ya dancer
Gonnae no dae that
See you Jimmy
Ach away
Pure dead brilliant
Braw
Dwile flonking
Know what I mean
Stone me
Stone the crows
Well I never
Bless my soul
Cor blimey
Blimey
Strewth
Crikey
Gordon Bennett
Blow me down
Blimey O Reilly
Lumme
Lawks
Heavens above
Good grief
Flippin eck
Blooming heck
Bloody hell
Sugar
Fiddlesticks
By jove
Right you are
Righto
Fair dos
Fair enough
Bob s your uncle
Fanny s your aunt
Jobs a good un
Sorted mate
Sound
Sound as a pound
Champion
Grand
Lush
Mint
Bostin
Cushty
Smashing
Top notch
Tickety boo
Spiffing
Absolutely spiffing
Jolly good
Rather
Hows your father
Up the wooden hill
Nighty night
Night night
Sleep tight
Early doors
The full monty
A load of old tosh
Load of cobblers
Load of old cobblers
Codswallop
Twaddle
Nonsense
Rubbish
Tosh
Piffle
Balderdash
Hogwash
""")

add("uk-money", "schooler", """
The weather
Traffic
Queues
Train delays
Potholes
Buses
Council tax
Bills
Rent
House prices
Petrol prices
Inflation
The NHS
The government
Politicians
The Tories
The Labour party
Brexit
Immigration
Parking
Bin collections
Recycling
Rubbish
Dog mess
Neighbours
Noise
Pubs closing
Post Office queues
Royal Mail
Leaflet drops
School runs
Roadworks
Speed cameras
Bus lanes
The economy
The cost of living
The housing market
The mortgage
Interest rates
Energy bills
Water bills
Council services
Road closures
M25 traffic
Rail replacement buses
The weather forecast
The Met Office
Storms
Flooding
Sewage
Water companies
Sunday drivers
Caravans
Motorhomes
Campervans
The new build estate
House builders
Estate agents
Letting agents
Landlords
Tenants
Parking permits
Congestion charge
ULEZ
Clean air zone
Bus fares
Train fares
Season tickets
Rail strikes
Tube strikes
Bin strikes
Postal strikes
School closures
NHS waiting lists
GP appointments
Dentists
Ambulance waits
A and E waits
Care homes
Social care
Childcare costs
Nursery fees
School uniform costs
Back to school
Council cuts
Libraries closing
Sure Start
Youth clubs
Leisure centres
Swimming pools
Gyms
Parking apps
RingGo
Waze
Sat nav
Cyclists
E scooters
E bikes
Delivery drivers
Just Eat riders
Parcel deliveries
Evri
Yodel
DPD
Hermes
Amazon vans
White van man
Tractors
Car boot sales
Skip hire
Fly tipping
Graffiti
Vandalism
Antisocial behaviour
Travellers
Seagulls
Foxes
Rats
Wasps
Midges
Slugs
Japanese knotweed
Hogweed
Dandelions
Brambles
Leaves on the line
Wrong kind of snow
The wrong type of snow
Signal failure
Engineering works
Replacement buses
Ticket inspectors
Revenue protection
The 5 30 to Leeds
Sunday service
Bank holiday service
Christmas timetable
The last train
The first train
""")

add("lang-weather", "deepcut", """
Sunshine
Rain
Snow
Sleet
Hail
Fog
Mist
Mizzle
Drizzle
Downpour
Shower
Squall
Gale
Storm
Thunderstorm
Lightning
Thunder
Frost
Ice
Black ice
Snowflake
Blizzard
Whiteout
Hurricane
Typhoon
Cyclone
Tornado
Waterspout
Funnel cloud
Whirlwind
Dust devil
Fire whirl
Monsoon
Trade wind
Jet stream
Sea breeze
Land breeze
Fohn wind
Chinook
Mistral
Sirocco
Bora
Harmattan
Khamsin
Shamal
Norwester
Santa Ana
Katabatic wind
Anabatic wind
Weather front
Cold front
Warm front
Occluded front
Stationary front
High pressure
Low pressure
Isobar
Rainbow
Double rainbow
Sun dog
Halo
Corona
Glory
Mirage
Fata morgana
Aurora
Aurora borealis
Aurora australis
Ball lightning
St Elmos fire
Cloud
Cirrus
Cumulus
Stratus
Nimbus
Cumulonimbus
Altocumulus
Altostratus
Stratocumulus
Cirrostratus
Cirrocumulus
Lenticular cloud
Mammatus
Anvil cloud
Wall cloud
Fog bank
Sea fog
Radiation fog
Advection fog
Freezing fog
Smog
Haze
Sleet shower
Snow shower
Thundery shower
Hailstorm
Ice storm
Freezing rain
Graupel
Snow grains
Snow pellets
Diamond dust
Virga
Dew
Heavy dew
Hoar frost
Rime
Glaze
Permafrost
Heatwave
Cold snap
Indian summer
Indian summer
Muggy weather
Humidity
Wind chill
Heat index
UV index
Pollen count
Air frost
Ground frost
Killing frost
Thaw
Snowmelt
Runoff
Flash flood
River flood
Storm surge
Tidal surge
Coastal erosion
Landslip
Mudslide
Avalanche
Drought
Wildfire
Dry spell
Wet spell
Unsettled weather
Settled weather
Changeable weather
Four seasons in one day
""")

add("uk-tvcomedy", "deepcut", """
Mr Bean
Basil Fawlty
Sybil Fawlty
Manuel
Polly
Del Boy
Rodney Trotter
Uncle Albert
Grandad
Trigger
Boycie
Marlene
Denzel
Raquel
Cassandra
Vicar of Dibley
Geraldine Granger
Alice Tinker
Hugo Horton
Alan Partridge
Lynn Benfield
Michael
David Brent
Tim Canterbury
Gareth Keenan
Dawn Tinsley
Keith Bishop
Chris Finch
Neil Godwin
Jennifer Taylor Clarke
Ali G
Borat
Stephen
Eddie Hitler
Richie Richard
Patsy Stone
Edina Monsoon
Saffy Monsoon
Bubble
Mrs Slocombe
Captain Mainwaring
Sergeant Wilson
Private Pike
Private Godfrey
Corporal Jones
Private Fraser
Private Walker
Warden Hodges
Hyacinth Bucket
Richard Bucket
Onslow
Daisy
Rose
Margot
Tom Good
Barbara Good
Jerry Leadbetter
Rigsby
Miss Jones
Vyvyan
Neil
Rick
Mike
Teddy
Dougal
Jack
Victor Meldrew
Margaret Meldrew
Nicky
Ronnie
Peggy
Paddy
Marlene
Blackadder
Baldrick
Percy
Melchett
George
Captain Darling
Queenie
Nursie
Flasheart
Prince George
Lord Percy
Mrs Miggins
Bishop of Bath and Wells
Archdeacon
Sir Humphrey Appleby
Jim Hacker
Bernard Woolley
Annie Hacker
Frank Gordon
Desmond Glazebrook
Sir Arnold Robinson
Sir Ian Whitchurch
Rimmer
Lister
Cat
Kryten
Holly
Ace Rimmer
Talkie Toaster
Queeg
Mr Flibble
Duane Dibbley
Malcolm
Big Keith
Daffyd Thomas
Myfanwy
Vicky Pollard
Lou and Andy
Andy Pipkin
Marjorie Dawes
Anne
Emily Howard
Florence
Sebastian
Stacey
Gavin
Nessa
Smithy
Bryn
Mick
Pam
Siobhan
Bev
Doris
Mr Humphries
Mrs Slocombe
Captain Peacock
Miss Brahms
Mr Grainger
Mr Rumbold
Miss Bakewell
Lord Melbury
Patsy
Eddie
Saffy
Mother
Bubble
Mandy
Zoe
Buster
Hodges
Wilson
Jones
Fraser
Walker
Godfrey
Pike
Mainwaring
Stephen Fry
Hugh Laurie
Rowan Atkinson
Rik Mayall
Adrian Edmondson
Dawn French
Jennifer Saunders
Joanna Lumley
John Cleese
Prunella Scales
David Jason
Nicholas Lyndhurst
Ronnie Barker
Patricia Routledge
Steve Coogan
Ricky Gervais
Sacha Baron Cohen
Matt Lucas
David Walliams
Catherine Tate
James Corden
Ruth Jones
Rob Brydon
Paul Whitehouse
Harry Enfield
Kathy Burke
Ali G
Mrs Merton
Caroline Aherne
Craig Cash
Peter Kay
Max and Paddy
Geraldine McQueen
""")

add("fan-eyes", "deepcut", """
Impostor
Crewmate
Emergency meeting
Vent
Sabotage
Task
The Skeld
Polus
Mira HQ
Airship
The Fungle
Red
Blue
Green
Yellow
Pink
Orange
Black
White
Purple
Cyan
Lime
Brown
Reactor
O2
Lights
Comms
Doors
Electrics
Admin
Security
Medbay
Cafeteria
Jester
Sheriff
Engineer
Scientist
Shapeshifter
Guardian Angel
Traitor
Sus
Eject
Ghost
Pet
Mini crewmate
Hat
Skin
Visor
Storage
Engine
Reactor room
Navigation
Shields
Weapons
Upper Engine
Lower Engine
Electrical
Colour
Self report
Fake task
Double kill
Morph
Shapeshift
Charades
Pictionary
Articulate
Taboo
Codenames
Mafia
Werewolf
Secret Hitler
Cards Against Humanity
Uno
Monopoly
Cluedo
Scrabble
Boggle
Pictionary Air
Heads Up
Spyfall
Wink Murder
Murder Mystery
Escape Room
Jackbox
Fibbage
Quiplash
Drawful
Trivia Murder Party
You Dont Know Jack
Mario Party
Pub quiz
Quiz night
Trivial Pursuit
Risk
Settlers of Catan
Catan
Ticket to Ride
Pandemic
Carcassonne
Dominion
7 Wonders
Dixit
Codenames Duet
Exploding Kittens
Taco Cat Goat Cheese Pizza
Dobble
Bananagrams
Articulate Phrases
Cranium
Balderdash
Charades
Twenty questions
I spy
Simon says
Musical chairs
Pass the parcel
Pin the tail on the donkey
Twister
Jenga
Kerplunk
Buckaroo
Operation
Mouse Trap
Guess Who
Hungry Hungry Hippos
Frantic
Tiddlywinks
Snakes and ladders
Ludo
Draughts
Chess
Othello
Connect Four
Battleships
Mastermind
Rummikub
Skip Bo
Phase 10
Beggar my neighbour
Go fish
Old Maid
Snap
Happy Families
Blackjack
Poker
Bingo
Beer pong
Ring of fire
Kings
Truth or dare
Spin the bottle
Never have I ever
Would you rather
Two truths and a lie
Heads up
Codenames
""")

add("sci-bone", "schooler", """
Skull
Cranium
Mandible
Jaw
Maxilla
Nasal bone
Zygomatic
Frontal bone
Parietal bone
Temporal bone
Occipital bone
Sphenoid
Ethmoid
Hyoid
Vertebra
Cervical vertebra
Thoracic vertebra
Lumbar vertebra
Sacrum
Coccyx
Rib
Sternum
Clavicle
Collarbone
Scapula
Shoulder blade
Humerus
Radius
Ulna
Carpal
Metacarpal
Phalanges
Finger bone
Thumb bone
Pelvis
Ilium
Ischium
Pubis
Femur
Patella
Kneecap
Tibia
Shin bone
Fibula
Talus
Calcaneus
Heel bone
Navicular
Cuboid
Cuneiform
Metatarsal
Toe bone
Sesamoid
Malleus
Incus
Stapes
Ear bone
Rib cage
Sternum
Manubrium
Xiphoid process
Scapula
Acromion
Coracoid
Iliac crest
Sacroiliac
Atlas
Axis
C1
C2
C3
C4
C5
C6
C7
T1
T2
T3
T4
T5
T6
T7
T8
T9
T10
T11
T12
L1
L2
L3
L4
L5
Floating rib
True rib
False rib
Sternabrae
""")

add("fan-hunger", "deepcut", """
Katniss Everdeen
Peeta Mellark
Gale Hawthorne
Haymitch Abernathy
Effie Trinket
Primrose Everdeen
Prim
Mrs Everdeen
Rue
Thresh
Clove
Cato
Marvel
Glimmer
Foxface
President Snow
Coriolanus Snow
Cinna
Portia
Octavia
Flavius
Venetia
Caesar Flickerman
Claudius Templesmith
Seneca Crane
Plutarch Heavensbee
Beetee
Wiress
Mags
Finnick Odair
Annie Cresta
Johanna Mason
Enobaria
Brutus
Gloss
Cashmere
Seeder
District 12
District 11
District 13
The Capitol
The Hob
The Seam
The Meadow
The Hunger Games
The Quarter Quell
Mockingjay
Tracker jacker
Nightlock
Katniss
Peeta
Gale
Prim
Rue
Snow
Coin
Boggs
Messalla
Cressida
Pollux
Castor
Tigris
Coriolanus
Lucy Gray
Lucy Gray Baird
Sejanus Plinth
Dr Gaul
Volumnia Gaul
Clemensia Dovecote
Arachne Crane
Coryo
Festus Creed
Lysistrata Vickers
Jessup Diggs
Wovey
Bobbin
Treech
Lamina
Mizzen
Coral
Tanner
Brandy
Marcus
Sabyn
Ginnee
Otto
Sol
Iphigenia
Persephone
Tigris Snow
Grandma am
Mrs Plinth
Strabo Plinth
Ma Plinth
Peacekeepers
Avox
Avoxes
Gamemaker
Gamemakers
Stylist
Prep team
Tribute
Victors
Victors Village
The reaping
Reaping day
Hunger Games
Catching Fire
Mockingjay
Ballad of Songbirds and Snakes
Sunrise on the Reaping
Panem
Mellark bakery
Hob
Greasy Sae
Riordan
Delly Cartwright
Madge Undersee
Commander Thread
Darius
Romulus Thread
Gale s brothers
Hazelle
Rory
Vick
Posy
Lady
Buttercup
""")

add("sport-olympic", "schooler", """
Athletics
Swimming
Cycling
Gymnastics
Rowing
Canoeing
Sailing
Equestrian
Fencing
Judo
Taekwondo
Boxing
Wrestling
Weightlifting
Archery
Shooting
Triathlon
Modern pentathlon
Rugby sevens
Football
Basketball
Volleyball
Handball
Hockey
Badminton
Table tennis
Tennis
Golf
Diving
Water polo
Artistic swimming
Marathon swimming
Beach volleyball
3x3 basketball
Skateboarding
Surfing
Sport climbing
Breaking
BMX
Mountain biking
Track cycling
Road cycling
Steeplechase
Hurdles
Sprint
Relay
Long jump
High jump
Triple jump
Pole vault
Shot put
Discus
Javelin
Hammer
Decathlon
Heptathlon
Race walking
Trampolining
Rhythmic gymnastics
Ski jumping
Alpine skiing
Cross country skiing
Snowboarding
Figure skating
Speed skating
Ice hockey
Curling
Bobsleigh
Skeleton
Luge
Biathlon
Nordic combined
Freestyle skiing
Ski mountaineering
""")

add("hist-ukpm", "deepcut", """
Robert Walpole
Spencer Compton
Henry Pelham
Thomas Pelham Holles
William Cavendish
John Stuart
George Grenville
Charles Watson Wentworth
William Pitt the Elder
Augustus FitzRoy
Frederick North
William Petty
William Cavendish Bentinck
William Pitt the Younger
Henry Addington
William Grenville
Spencer Perceval
Robert Jenkinson
George Canning
Frederick John Robinson
Arthur Wellesley
Charles Grey
William Lamb
Robert Peel
John Russell
Edward Smith Stanley
George Hamilton Gordon
Henry John Temple
Benjamin Disraeli
William Ewart Gladstone
Robert Cecil
Archibald Primrose
Lord Salisbury
Lord Rosebery
Arthur Balfour
Henry Campbell Bannerman
H H Asquith
David Lloyd George
Andrew Bonar Law
Stanley Baldwin
Ramsay MacDonald
Neville Chamberlain
Winston Churchill
Clement Attlee
Anthony Eden
Harold Macmillan
Alec Douglas Home
Harold Wilson
Edward Heath
James Callaghan
Margaret Thatcher
John Major
Tony Blair
Gordon Brown
David Cameron
Theresa May
Boris Johnson
Liz Truss
Rishi Sunak
Keir Starmer
Lord John Russell
Duke of Wellington
Duke of Newcastle
Duke of Devonshire
Duke of Portland
Duke of Grafton
Duke of Richmond
Marquess of Rockingham
Earl of Shelburne
Earl of Bute
Earl of Liverpool
Earl of Aberdeen
Earl of Derby
Earl of Rosebery
Viscount Melbourne
Viscount Goderich
Viscount Palmerston
Viscount Sidmouth
Baron Grenville
Lord North
Lord Hawkesbury
Lord Castlereagh
Lord Liverpool
Lord Goderich
Lord Melbourne
Lord Russell
Lord Stanley
Lord John
Pitt
Addington
Perceval
Liverpool
Canning
Goderich
Wellington
Grey
Melbourne
Peel
Russell
Derby
Aberdeen
Palmerston
Disraeli
Gladstone
Salisbury
Rosebery
Balfour
Campbell Bannerman
Asquith
Lloyd George
Bonar Law
Baldwin
MacDonald
Chamberlain
Churchill
Attlee
Eden
Macmillan
Douglas Home
Wilson
Heath
Callaghan
Thatcher
Major
Blair
Brown
Cameron
May
Johnson
Truss
Sunak
Starmer
""")

add("lang-palindrome", "deepcut", """
Racecar
Level
Civic
Kayak
Radar
Refer
Madam
Rotator
Redder
Repaper
Reviver
Deed
Deified
Deleveled
Detartrated
Evitative
Gig
Gog
Tot
Pop
Dad
Mum
Mom
Nan
Bob
Anna
Hannah
Eve
Elle
Otto
Aviva
Ada
Alula
Aha
Ama
Ara
Asa
Atsa
Ava
Camaraderie
Dud
Dudud
Eke
Ewe
Eye
Gag
Gigas
Giraffarig
Hah
Halalah
Huh
Kaiak
Kook
Maam
Minim
Mim
Malam
Murdrum
Nen
Non
Nun
Ono
Peep
Peer
Pip
Poop
Redivider
Refer
Reviled
Rotor
Sagas
Sagas
Satan
Sees
Selles
Semmes
Seres
Solos
Stets
Succus
Tenet
Toot
Toot
Wow
Yay
Yo
Zez
Ziz
A man a plan a canal panama
Never odd or even
Madam Im Adam
Able was I ere I saw Elba
Was it a car or a cat I saw
Do geese see God
Murder for a jar of red rum
Step on no pets
Top spot
No lemon no melon
Rats live on no evil star
Sit on a potato pan Otis
Taco cat
Go hang a salami Im a lasagna hog
Yo banana boy
Lonely tylenol
Senile felines
May a moody baby doom a yam
Dammit Im mad
Borrow or rob
Stella won no wallets
Eva can I stab bats in a cave
Never a foot too far even
Now I see bees I won
Sun at noon tarantulas
Evil olive
Live evil
Live on time emit no evil
""")

add("uk-charity", "schooler", """
British Heart Foundation
Cancer Research UK
Macmillan
Marie Curie
RNLI
RSPCA
RSPB
Woodland Trust
National Trust
Oxfam
Save the Children
Christian Aid
Cafod
Islamic Relief
Muslim Aid
Age UK
Help the Aged
Shelter
Crisis
Centrepoint
Mind
Samaritans
Papyrus
Childline
NSPCC
Barnardos
Action for Children
Save the Children
Unicef
WaterAid
Amnesty International
Human Rights Watch
Red Cross
British Red Cross
St John Ambulance
St Johns
Guide Dogs
Hearing Dogs
Dogs Trust
Battersea
Cats Protection
Blue Cross
PDSA
Brooke
Donkey Sanctuary
Whale and Dolphin Conservation
Greenpeace
Friends of the Earth
WWF
Wildlife Trusts
Butterfly Conservation
Bumblebee Conservation
Bat Conservation Trust
Hedgehog Preservation
Badger Trust
Born Free
Compassion in World Farming
Royal British Legion
Help for Heroes
Sightsavers
RNIB
RNID
Scope
Mencap
Leonard Cheshire
MIND
Rethink
Beat
Refuge
Womens Aid
Women s Refuge
Rape Crisis
Victim Support
Prison Reform Trust
Nacro
Shelter
Housing Justice
Trussell Trust
FareShare
Food Cycle
Olio
Magic Breakfast
School Food Matters
Beacon of Hope
Teenage Cancer Trust
CLIC Sargent
Children with Cancer UK
Anthony Nolan
Bloodwise
Leukaemia Care
Myeloma UK
Prostate Cancer UK
Breast Cancer Now
Coppafeel
Jo s Cervical Cancer Trust
Ovarian Cancer Action
Bowel Cancer UK
Pancreatic Cancer UK
Brain Tumour Research
Motor Neurone Disease Association
Parkinsons UK
Alzheimers Society
Dementia UK
MS Society
Epilepsy Action
Diabetes UK
Asthma UK
British Lung Foundation
Cystic Fibrosis Trust
Muscular Dystrophy UK
Arthritis Research
Versus Arthritis
Crohns and Colitis UK
Coeliac UK
Mencap
Sense
Deafblind UK
""")

add("lang-holiday", "schooler", """
Christmas
New Year
New Year s Eve
Hogmanay
Valentines Day
St Patricks Day
Easter
Good Friday
Easter Monday
Palm Sunday
Maundy Thursday
Ascension Day
Whitsun
Pentecost
Corpus Christi
May Day
Bank Holiday
Spring bank holiday
Summer bank holiday
August bank holiday
Bonfire Night
Guy Fawkes Night
Halloween
All Saints Day
All Souls Day
Remembrance Day
Armistice Day
Veterans Day
Thanksgiving
Black Friday
Cyber Monday
Boxing Day
Epiphany
Twelfth Night
Candlemas
Shrove Tuesday
Pancake Day
Ash Wednesday
Lent
Mothering Sunday
Mothers Day
Fathers Day
Diwali
Hanukkah
Rosh Hashanah
Yom Kippur
Passover
Purim
Sukkot
Eid al Fitr
Eid al Adha
Ramadan
Mawlid
Ashura
Nowruz
Vaisakhi
Baisakhi
Guru Nanak Gurpurab
Holi
Navratri
Dussehra
Raksha Bandhan
Janmashtami
Ganesh Chaturthi
Onam
Pongal
Lunar New Year
Chinese New Year
Tet
Songkran
Cherry blossom
Obon
Tanabata
Mid Autumn Festival
Dragon Boat Festival
Qingming
Day of the Dead
Carnival
Mardi Gras
Rio Carnival
Notting Hill Carnival
Oktoberfest
St Lucia
Midsummer
Sankt Hans
Walpurgis Night
Lughnasadh
Imbolc
Beltane
Samhain
Yule
Winter solstice
Summer solstice
Equinox
Earth Day
Pride
International Womens Day
World Book Day
Red Nose Day
Comic Relief
Children in Need
Sport Relief
Movember
Dry January
Veganuary
Stoptober
Sober October
""")

add("fan-stardew", "deepcut", """
Abigail
Alex
Elliott
Emily
Haley
Harvey
Leah
Maru
Penny
Sam
Sebastian
Shane
Caroline
Clint
Demetrius
Dwarf
Evelyn
George
Gil
Gunther
Gus
Jas
Jodi
Kent
Krobus
Leah
Lewis
Linus
Marnie
Pam
Pierre
Robin
Sandy
Vincent
Willy
Wizard
Krobus
Dwarf
Sewer
Marlon
Gil
Bouncer
Mr Qi
Qi
Grandpa
Birdie
Leo
Fector
Scarlet
Nori
Natsuki
Fumi
Suki
Vincent
Jas
Mayor Lewis
Marnie
Shane
Jas
Kent
Jodi
Sam
Vincent
Abigail
Pierre
Caroline
Robin
Demetrius
Maru
Sebastian
Elliott
Haley
Emily
Alex
Evelyn
George
Harvey
Shane
Marnie
Pam
Penny
Leah
Gus
Willy
Clint
Lewis
Linus
Krobus
Wizard
Dwarf
Sandy
Maru
Sebastian
Robin
Pam
Penny
Gus
Clint
Willy
Wizard
Krobus
Dwarf
Qi
Grandpa
""")

add("fan-cookie", "deepcut", """
Chocolate chip
Chocolate digestives
Digestives
Hobnobs
Rich Tea
Bourbon
Custard cream
Jammy Dodger
Jammie Dodger
Fox s
Party rings
Malted Milk
Shortbread
Garibaldi
Fig roll
Ginger nut
Gingerbread
Nice biscuit
Aberffraw
Bath Oliver
Custard cream
Bourbon
Oreo
Chip cookies
Triple chocolate
Double chocolate
White chocolate chip
Oat and raisin
Oatmeal raisin
Peanut butter
Macadamia
Snickerdoodle
Sugar cookie
Shortbread
Butter shortbread
Millionaires shortbread
Caramel shortbread
Viennese whirl
Melting moments
Empire biscuit
Jammie Dodger
Battenberg
Florentine
Langues de chat
Tuile
Macaron
Macaroon
Amaretti
Biscotti
Cantuccini
Pizzelle
Anzac
Afghan
Anzac biscuit
Yo yo
Caramel wafer
Pink wafer
Wagon Wheel
Tunnocks
Tunnock s teacake
Tunnock s caramel wafer
Snowball
Coconut macaroon
Coconut ring
Raspberry ripple
Chocolate finger
Club
Penguin
Breakaway
Blue Riband
Taxi
Triple
Time Out
Twix
Kit Kat
Lion
Yorkie
Wagon Wheel
Gold
Bourbon
Custard cream
Oat crunch
Honeycomb
Rocky road
Flapjack
Fruit shortcake
Sultana
Butterfly
Bakewell
Almond finger
Parisienne
Sable
Sablé
Pain d amandes
Krumiri
Baci
Baci di dama
Bruttiboni
Ricciarelli
Cavallucci
Panforte
Speculoos
Pepernoten
Kruidnoten
Stroopwafel
Pfeffernusse
Springerle
Lebkuchen
Aachener printen
Zimtsterne
Vanillekipferl
Linzer
Kolachky
Rugelach
Hamantaschen
Alfajores
Polvorones
Mantecados
Bizcochos
Ghoriba
Kahk
Maamoul
Barfi
Nankhatai
Kaju katli
Besan barfi
Chocolate biscuit
Bourbon
""")

add("uk-building", "deepcut", """
Big Ben
Houses of Parliament
Westminster Abbey
Buckingham Palace
Tower of London
Tower Bridge
London Bridge
St Pauls Cathedral
The Shard
The Gherkin
The Cheesegrater
The Walkie Talkie
The Shard
30 St Mary Axe
Canary Wharf
One Canada Square
Lloyd s Building
Sainsbury Wing
Willis Faber
Bracken House
New Scotland Yard
CCTV
De La Warr Pavilion
Saltdean Lido
Royal Albert Hall
Royal Festival Hall
National Theatre
Barbican
Tate Modern
Tate Britain
British Museum
Natural History Museum
Science Museum
V and A
Victoria and Albert Museum
Royal Academy
Somerset House
Hampton Court
Kew Gardens
Windsor Castle
Edinburgh Castle
Balmoral
Holyrood
Stirling Castle
Caernarfon Castle
Conwy Castle
Harlech Castle
Alnwick Castle
Bamburgh
Lindisfarne
Hadrians Wall
Stonehenge
Avebury
Silbury Hill
York Minster
Canterbury Cathedral
Durham Cathedral
Salisbury Cathedral
Winchester Cathedral
Liverpool Cathedral
Cologne
Ely Cathedral
Peterborough Cathedral
Norwich Cathedral
Gloucester Cathedral
Wells Cathedral
Bath Abbey
Westminster Cathedral
St Martins in the Fields
St Brides
St Mary le Bow
St Paul s
St Pancras
Kings Cross
Paddington
Waterloo
Victoria Station
Birmingham New Street
Piccadilly
Grand Central
Selfridges
Harrods
Liberty
Fortnum and Mason
The Ritz
The Savoy
Claridges
The Dorchester
The Shard
The Walkie Talkie
20 Fenchurch Street
Heron Tower
The Leadenhall
22 Bishopsgate
One Blackfriars
Strata
Electric Razor
Strata SE1
The Razor
MI6 Building
Battersea Power Station
Bankside
Tate Modern
Oxo Tower
Sea Containers
Millbank Tower
Vauxhall Tower
Battersea
Crystal Palace
Albert Memorial
Wellington Arch
Marble Arch
Admiralty Arch
Trafalgar Square
Nelson s Column
Eros
""")

add("uk-toy", "schooler", """
Lego
Duplo
Meccano
Airfix
Hornby
Scalextric
Action Man
Barbie
Sindy
Cindy
Tracy Island
Thunderbirds
Matchbox cars
Corgi cars
Hot Wheels
Playmobil
Polly Pocket
My Little Pony
Care Bears
Cabbage Patch Kids
Teddy bear
Raggedy Ann
Sylvanian Families
Brio
Playmobil
Stickle Bricks
Mobilo
K nex
Knex
Lego Technic
Lego Friends
Lego City
Lego Star Wars
Lego Harry Potter
Lego Ninjago
Bionicle
Meccano
Erector
Spirograph
Etch A Sketch
Spirograph
Fuzzy Felt
Colouring book
Crayola
Play Doh
Silly Putty
Slime
Gak
Yo yo
Diabolo
Skipping rope
Hula hoop
Space hopper
Pogo stick
Roller skates
Skateboard
Scooter
Tricycle
Balance bike
Swingball
Clackers
Jack in the box
Rocking horse
Teddy
Doll
Baby doll
Action figure
Funko Pop
Beanie Baby
Tamagotchi
Furby
Giga Pet
Nano Pet
Rubiks cube
Rubiks
Puzzle
Jigsaw
Snakes and ladders
Ludo
Frantic
Kerplunk
Buckaroo
Operation
Mouse Trap
Guess Who
Hungry Hungry Hippos
Twister
Jenga
Connect Four
Bop It
Simon
Merlin
Speak and Spell
Etch a Sketch
View Master
Magnadoodle
Spirograph
Lite Brite
Spirograph
Stretch Armstrong
Slinky
Marbles
Conkers
Top trumps
Pogs
Pokemon cards
Yu Gi Oh cards
Match Attax
Panini stickers
FIFA stickers
""")

add("uk-radio", "deepcut", """
BBC Radio 1
BBC Radio 2
BBC Radio 3
BBC Radio 4
BBC Radio 5 Live
BBC Radio 5 Sports Extra
BBC Radio 6 Music
BBC Asian Network
BBC World Service
BBC Radio Scotland
BBC Radio Wales
BBC Radio Cymru
BBC Radio Ulster
BBC Radio Foyle
BBC Radio nan Gaidheal
BBC Radio London
Absolute Radio
Absolute 80s
Absolute 90s
Absolute Classic Rock
Capital FM
Capital Xtra
Heart
Heart 80s
Heart 90s
Heart Dance
Smooth Radio
Magic Radio
Magic Chilled
Greatest Hits Radio
Scala Radio
Classic FM
Radio X
Radio X Classic Rock
talkSPORT
talkSPORT 2
Times Radio
LBC
LBC News
GB News Radio
Talk Radio
Virgin Radio
Virgin Radio Anthems
Virgin Radio Chilled
Kiss
Kiss Fresh
Kisstory
Kerrang Radio
Planet Rock
Jazz FM
Jazz24
Soul Music
Mi Soul
Solar Radio
Starpoint Radio
Centreforce
Rinse FM
NTS Radio
Resonance FM
Soho Radio
Foundation FM
Reprezent
Riverside Radio
BBC 1Xtra
1Xtra
Asian Sound
Sunrise Radio
Sabras Radio
Lyca Radio
Sunrise
Kismat
BBC Arabic
BBC Persian
BBC Hindi
BBC Urdu
BBC Somali
BBC Hausa
BBC Mundo
Monocle 24
NPR
WNYC
Radio Caroline
Radio Luxembourg
Radio 1 Dance
Radio 1 Anthems
Radio 1 Relax
Radio 4 Extra
Radio 4 Long Wave
Today programme
Desert Island Discs
The Archers
Woman s Hour
Just a Minute
I m Sorry I Havent a Clue
The News Quiz
Dead Ringers
Chris Moyles
Zoe Ball
Greg James
Scott Mills
Nick Grimshaw
Clara Amfo
Annie Mac
Danny Baker
Ken Bruce
Terry Wogan
Steve Wright
Simon Mayo
Chris Evans
Graham Norton
Jonathan Ross
Russell Brand
Nick Ferrari
James O Brien
Eddie Mair
Jeremy Vine
Nihal Arthanayake
Iain Lee
Pete Tong
Annie Nightingale
John Peel
""")

add("anime-manga", "deepcut", """
Naruto
One Piece
Bleach
Dragon Ball
Dragon Ball Z
Dragon Ball Super
Attack on Titan
Death Note
Fullmetal Alchemist
Fullmetal Alchemist Brotherhood
My Hero Academia
Demon Slayer
Jujutsu Kaisen
One Punch Man
Tokyo Ghoul
Sword Art Online
Neon Genesis Evangelion
Cowboy Bebop
Spirited Away
My Neighbour Totoro
Princess Mononoke
Howls Moving Castle
Kikis Delivery Service
Your Name
A Silent Voice
Weathering with You
Grave of the Fireflies
Akira
Ghost in the Shell
Vampire Hunter D
Sailor Moon
Cardcaptor Sakura
Pokemon
Digimon
Yu Gi Oh
Beyblade
Gundam
Mobile Suit Gundam
Macross
Robotech
Gurren Lagann
Kill la Kill
Code Geass
Steins Gate
Re Zero
Konosuba
Overlord
Sword Art Online
Fairy Tail
Black Clover
Hunter x Hunter
Yu Yu Hakusho
Rurouni Kenshin
Samurai Champloo
Trigun
Hellsing
Berserk
Chainsaw Man
Spy x Family
Dandadan
Kaiju No 8
Solo Leveling
Blue Lock
Haikyuu
Kuroko s Basketball
Slam Dunk
Hajime no Ippo
Food Wars
Yakitate Japan
Initial D
Wangan Midnight
MF Ghost
Dr Stone
Made in Abyss
The Promised Neverland
Erased
Parasyte
Psycho Pass
Monster
Mushishi
Natsume s Book of Friends
Fruits Basket
Ouran High School Host Club
Toradora
Clannad
Anohana
Your Lie in April
Horimiya
Kaguya Sama
Oshi no Ko
Love is War
Bocchi the Rock
K On
Sound Euphonium
Violet Evergarden
March Comes in Like a Lion
Mob Psycho 100
Gintama
Nichijou
Azumanga Daioh
Lucky Star
Haruhi Suzumiya
Angel Beats
Elfen Lied
Another
Higurashi
Future Diary
Danganronpa
Persona 5
Cyberpunk Edgerunners
Arcane
Avatar the Last Airbender
Legend of Korra
RWBY
Castlevania
Blood of Zeus
Aggretsuko
Beastars
Baki
Grappler Baki
JoJo s Bizarre Adventure
Fist of the North Star
Saint Seiya
Captain Tsubasa
Inuyasha
Ranma
Urusei Yatsura
Lupin III
Detective Conan
Case Closed
Crayon Shin Chan
Doraemon
Sazae san
Chibi Maruko chan
Anpanman
""")

add("uk-sport", "schooler", """
Football
Cricket
Rugby union
Rugby league
Tennis
Golf
Snooker
Darts
Boxing
Athletics
Swimming
Cycling
Rowing
Hockey
Badminton
Squash
Table tennis
Netball
Rounders
Bowls
Lawn bowls
Crown green bowls
Croquet
Polo
Equestrian
Show jumping
Eventing
Horse racing
Point to point
Greyhound racing
Motor racing
Formula 1
Rallying
Motocross
Speedway
Karting
Sailing
Windsurfing
Kayaking
Canoeing
Surfing
Climbing
Bouldering
Mountaineering
Fell running
Cross country
Orienteering
Rambling
Hiking
Potholing
Caving
Archery
Shooting
Clay pigeon shooting
Fishing
Angling
Fly fishing
Sea fishing
Game shooting
Hunting
Beagling
Falconry
Skateboarding
BMX
Roller derby
Ice hockey
Curling
Figure skating
Speed skating
Skiing
Snowboarding
Bobsleigh
Luge
Skeleton
Ultimate frisbee
Korfball
Handball
Volleyball
Beach volleyball
Basketball
Wheelchair basketball
Goalball
Boccia
Para athletics
Para swimming
Petanque
Boules
Aunt Sally
Skittles
Bar billiards
Snooker
Billiards
Pool
English pool
Chess boxing
Tug of war
Welly wanging
Egg and spoon
Three legged race
Sack race
Conkers
Marbles
""")

add("sci-element", "schooler", """
Hydrogen
Helium
Lithium
Beryllium
Boron
Carbon
Nitrogen
Oxygen
Fluorine
Neon
Sodium
Magnesium
Aluminium
Aluminum
Silicon
Phosphorus
Sulfur
Sulphur
Chlorine
Argon
Potassium
Calcium
Scandium
Titanium
Vanadium
Chromium
Manganese
Iron
Cobalt
Nickel
Copper
Zinc
Gallium
Germanium
Arsenic
Selenium
Bromine
Krypton
Rubidium
Strontium
Yttrium
Zirconium
Niobium
Molybdenum
Technetium
Ruthenium
Rhodium
Palladium
Silver
Cadmium
Indium
Tin
Antimony
Tellurium
Iodine
Xenon
Caesium
Cesium
Barium
Lanthanum
Cerium
Praseodymium
Neodymium
Promethium
Samarium
Europium
Gadolinium
Terbium
Dysprosium
Holmium
Erbium
Thulium
Ytterbium
Lutetium
Hafnium
Tantalum
Tungsten
Wolfram
Rhenium
Osmium
Iridium
Platinum
Gold
Mercury
Thallium
Lead
Bismuth
Polonium
Astatine
Radon
Francium
Radium
Actinium
Thorium
Protactinium
Uranium
Neptunium
Plutonium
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
Tennessine
Oganesson
""")

add("film-horror", "schooler", """
The Exorcist
The Shining
Psycho
Halloween
A Nightmare on Elm Street
Friday the 13th
Hellraiser
The Texas Chain Saw Massacre
The Omen
Rosemary s Baby
The Wicker Man
The Birds
Jaws
Alien
The Thing
The Fly
The Blob
The Fog
Christine
Carrie
Poltergeist
The Amityville Horror
The Conjuring
Annabelle
Insidious
Sinister
Paranormal Activity
The Ring
Ringu
The Grudge
Ju On
Dark Water
Audition
Martyrs
Inside
Frontiere s
Rec
The Orphanage
Pan s Labyrinth
The Devil s Backbone
Let the Right One In
Nosferatu
Dracula
Frankenstein
The Mummy
The Wolf Man
Creature from the Black Lagoon
The Invisible Man
Night of the Living Dead
Dawn of the Dead
Day of the Dead
Return of the Living Dead
28 Days Later
28 Weeks Later
Shaun of the Dead
Hot Fuzz
World War Z
Train to Busan
The Evil Dead
Evil Dead 2
Army of Darkness
The Cabin in the Woods
Scary Movie
Scream
I Know What You Did Last Summer
Urban Legend
The Blair Witch Project
Cannibal Holocaust
The Hills Have Eyes
The Last House on the Left
Hostel
Saw
Final Destination
The Strangers
Funny Games
The Babadook
Hereditary
Midsommar
Get Out
Us
Nope
The Witch
It Follows
The Lighthouse
A Quiet Place
Bird Box
Don t Breathe
Hush
The Invisible Man
Freaky
Happy Death Day
Ready or Not
Crawl
The Hunt
Malignant
Barbarian
Smile
Talk to Me
The Substance
""")

add("uk-food-brand", "schooler", """
Heinz
Kelloggs
Kellogg s
Birds Eye
Findus
Youngs
Cadburys
Cadbury
Nestle
Rowntree
Mars
Galaxy
Sainsburys
Tesco
Asda
Morrisons
Waitrose
Aldi
Lidl
Iceland
Co op
Marks and Spencer
Walkers
Pipers
Kettle Chips
Tyrrells
Golden Wonder
Smiths
Monster Munch
Quavers
Wotsits
Skips
Hula Hoops
Nik Naks
Frazzles
Bacon Frazzles
Space Raiders
Discos
Chipsticks
Mccoys
Sensations
Doritos
Pringles
Hoola Hoops
Bovril
Marmite
Oxo
Bisto
Colmans
HP
Daddies
Branston
Baxter s
Baxters
Campbells
Batchelors
Bachelors
Ambrosia
Bird s
Angel Delight
Soreen
Hovis
Kingsmill
Warburtons
Allinson
Robertson s
Hartley s
Rowse
Tate and Lyle
Silver Spoon
McVitie s
McVities
Jacob s
Huntley and Palmers
Carr s
Fox s
Burton s
Penguin
Club
Crawfords
Tunnock s
Wagon Wheels
Lyons
Mr Kipling
Cadbury
Terry s
Chocolate Orange
Yorkie
Aero
Wispa
Flake
Twirl
Crunchie
Buttons
Dairy Milk
Bournville
Whole Nut
Fruit and Nut
Galaxy
Maltesers
Mars Bar
Bounty
Milky Way
Topic
Snickers
Yorkie
Kinder
Ferrero
Lindt
Thorntons
Hotel Chocolat
Green and Blacks
Montezuma
Divine
Ben and Jerrys
Hagen Dazs
Wall s
Breyers
Kelly s
Rossi
R Whites
Schweppes
Irn Bru
Ribena
Robinsons
Kia Ora
Um Bongo
Vimto
Lucozade
Tizer
Dandelion and Burdock
Barrs
Barr
""")

add("fan-sonic", "deepcut", """
Sonic the Hedgehog
Miles Tails Prower
Knuckles the Echidna
Amy Rose
Shadow the Hedgehog
Rouge the Bat
Big the Cat
E 102 Gamma
E 123 Omega
Cream the Rabbit
Cheese the Chao
Silver the Hedgehog
Blaze the Cat
Vector the Crocodile
Espio the Chameleon
Charmy Bee
Mighty the Armadillo
Ray the Flying Squirrel
Metal Sonic
Metal Knuckles
Tails Doll
Dr Eggman
Eggman
Robotnik
Doctor Robotnik
Chaos
Chaos 0
Chaos 1
Chaos 2
Chaos 4
Chaos 6
Perfect Chaos
Tikal
Pachacamac
Chaos Chao
Chao
Omochao
Zavok
Zazz
Master Zik
Zeena
Zomom
Infinite
Shadow
Maria Robotnik
Gerald Robotnik
Professor Gerald
Commander Abraham
GUN
Guardian Units of Nations
SA 55
E 101 Beta
E 101
E 102
E 103
E 104
E 105
Froggy
Tikal
Black Doom
Devil Doom
Hedgehog
Tails
Knuckles
Amy
Cream
Big
Rouge
Shadow
Omega
Blaze
Silver
Marine
Tikal
Chip
Yacker
Wisps
White Wisp
Cyan Wisp
Laser Wisp
Drill Wisp
Burst Wisp
Lightning Wisp
Green Hill Zone
Chemical Plant Zone
Casino Night Zone
Starlight Zone
Labyrinth Zone
Marble Zone
Spring Yard Zone
Scrap Brain Zone
Final Zone
Emerald Hill Zone
Metropolis Zone
Mystic Cave Zone
Oil Ocean Zone
Ice Cap Zone
Launch Base Zone
Flying Battery Zone
Death Egg Zone
Angel Island Zone
Hydrocity Zone
Carnival Night Zone
Mushroom Hill Zone
Sandopolis Zone
Lava Reef Zone
Sky Sanctuary Zone
City Escape
Radical Highway
Green Forest
Pumpkin Hill
Space Colony ARK
Planet Wisp
Seaside Hill
Spagonia
Chun nan
Station Square
Soleanna
Empire City
""")

add("uk-history", "schooler", """
Boudicca
Julius Caesar
Hadrian
Alfred the Great
Canute
Edward the Confessor
William the Conqueror
Harold Godwinson
Harold Hardrada
Henry II
Thomas Becket
Richard the Lionheart
King John
Henry VIII
Anne Boleyn
Catherine of Aragon
Jane Seymour
Catherine Parr
Thomas Cromwell
Thomas More
Elizabeth I
Mary Queen of Scots
Guy Fawkes
James I
Charles I
Oliver Cromwell
Charles II
William of Orange
Queen Anne
Horatio Nelson
Duke of Wellington
Robert Clive
William Wilberforce
Isambard Kingdom Brunel
George Stephenson
Robert Stephenson
Richard Arkwright
James Watt
Charles Dickens
Florence Nightingale
Mary Seacole
Edith Cavell
Emmeline Pankhurst
Suffragettes
Winston Churchill
Clement Attlee
Margaret Thatcher
Neville Chamberlain
Lord Kitchener
Douglas Haig
Bernard Montgomery
Alan Turing
Tim Berners Lee
Alexander Fleming
Isaac Newton
Charles Darwin
Ada Lovelace
Michael Faraday
Ernest Rutherford
Rosalind Franklin
Francis Crick
James Watson
Stephen Hawking
John Lennon
Paul McCartney
Queen Victoria
Prince Albert
Edward VIII
George VI
Elizabeth II
George III
George IV
William IV
Mary I
Edward VI
Lady Jane Grey
Henry VII
Richard III
Edward IV
Henry V
Henry VI
Edward III
Edward II
Edward I
William Rufus
Stephen
Matilda
Henry I
Ethelred
Offa
Rædwald
Athelstan
Edmund Ironside
Edward the Martyr
""")

add("fan-twd", "deepcut", """
Rick Grimes
Daryl Dixon
Merle Dixon
Glenn Rhee
Maggie Greene
Maggie Rhee
Hershel Greene
Beth Greene
Carl Grimes
Lori Grimes
Judith Grimes
RJ Grimes
Shane Walsh
Andrea
Amy
Dale Horvath
T Dog
Theodore Douglas
Carol Peletier
Sophia Peletier
Ed Peletier
Michonne
Sasha Williams
Tyrese Williams
Bob Stookey
Abraham Ford
Rosita Espinosa
Eugene Porter
Gabriel Stokes
Aaron
Eric
Jesus
Paul Rovia
Ezekiel
Shiva
Negan
Dwight
Sherry
Simon
Gavin
Gregory
Alpha
Beta
Lydia
Connie
Kelly
Yumiko
Magna
Luke
Magna s group
Siddiq
Enid
Tara Chambler
Denise Cloyd
Morgan Jones
Duane Jones
Jenny Jones
Eastman
Olivia
Spencer Monroe
Deanna Monroe
Reg Monroe
Aiden Monroe
Nicholas
Pete Anderson
Jessie Anderson
Ron Anderson
Sam Anderson
Jessie
Father Gabriel
Dr Jenner
Jacqui
 Morales
Vatos
Hershel
Milton Mamet
The Governor
Philip Blake
Martinez
Caesar Martinez
Karen
David
Lizzie Samuels
Mika Samuels
Ryan Samuels
Bob
Sasha
Tyreese
Noah
Tobin
Francine
Eric Raleigh
Scott
Barbara
Kal
 Eduardo
Harlan Carson
Dante
Brandon
Regina
Ozzy
DJ
Tammy Rose
Earl Sutton
Frankie
Alden
Adam Sutton
Earl
Tammy
Adeline
Magna
Yumiko
Kelly
Connie
Luke
Bernie
Rachel
Jules
Mercer
Michael Mercer
Maxxine
Princess
Magna
Commonwealth
Alexandria
Hilltop
Kingdom
Oceanside
Sanctuary
Terminus
Woodbury
Hershel s farm
The Prison
CDC
Fort Benning
""")

add("game-villain", "schooler", """
The Joker
Thanos
Darth Vader
Lex Luthor
Loki
Magneto
Doctor Doom
Green Goblin
Venom
Carnage
Kingpin
Red Skull
Ultron
Kang
Apocalypse
Galactus
Darkseid
Brainiac
Sinestro
Bane
Two Face
Scarecrow
Penguin
Riddler
Poison Ivy
Catwoman
Harley Quinn
Killer Croc
Clayface
Mr Freeze
Ra s al Ghul
Talia al Ghul
Deathstroke
Black Manta
Captain Cold
Reverse Flash
Zoom
Gorilla Grodd
Solomon Grundy
Anti Monitor
Mongul
Lobo
Hela
Malekith
Ronan
Nebula
Killmonger
Mysterio
Vulture
Sandman
Electro
Lizard
Rhino
Kraven
Chameleon
Morbius
Mephisto
Abomination
Baron Zemo
Zemo
Crossbones
Taskmaster
Mandarin
Whiplash
Justin Hammer
Red Hulk
Leader
MODOK
Galactus
Silver Surfer
Annihilus
Super Skrull
Skrull
Dormammu
Baron Mordo
Klaw
Ronan
Ego
Yondu
Grandmaster
Klaue
Surtur
Sauron
Saruman
Wormtongue
Gollum
Nazgul
Witch King
Balrog
Shelob
Ungoliant
Morgoth
Voldemort
Bellatrix
Lucius Malfoy
Draco Malfoy
Dolores Umbridge
Peter Pettigrew
Barty Crouch
Quirrell
Snape
Ursula
Maleficent
Cruella de Vil
Captain Hook
Scar
Jafar
Hades
Gaston
Shan Yu
Ratigan
Frollo
Mother Gothel
Prince Hans
Lotso
Syndrome
Ursula
Palpatine
Emperor Palpatine
Darth Maul
Count Dooku
General Grievous
Kylo Ren
Snoke
Grand Moff Tarkin
Boba Fett
Jabba the Hutt
""")

add("sci-planet", "schooler", """
Mercury
Venus
Earth
Mars
Jupiter
Saturn
Uranus
Neptune
Pluto
Ceres
Eris
Haumea
Makemake
Sedna
Quaoar
Orcus
Gonggong
Charon
The Moon
Luna
Phobos
Deimos
Io
Europa
Ganymede
Callisto
Amalthea
Himalia
Elara
Pasiphae
Sinope
Lysithea
Carme
Ananke
Leda
Thebe
Metis
Adrastea
Titan
Rhea
Iapetus
Dione
Tethys
Enceladus
Mimas
Hyperion
Phoebe
Janus
Epimetheus
Prometheus
Pandora
Pan
Atlas
Calypso
Helene
Telesto
Daphnis
Aegaeon
Methone
Anthe
Pallene
Polydeuces
Titania
Oberon
Umbriel
Ariel
Miranda
Puck
Portia
Juliet
Cressida
Rosalind
Belinda
Desdemona
Bianca
Ophelia
Cordelia
Caliban
Sycorax
Prospero
Setebos
Stephano
Trinculo
Francisco
Ferdinand
Perdita
Mab
Cupid
Triton
Nereid
Proteus
Larissa
Galatea
Despina
Thalassa
Naiad
Halimede
Sao
Laomedeia
Psamathe
Neso
Nix
Hydra
Kerberos
Styx
""")

add("fan-wheel", "deepcut", """
Rand al Thor
Perrin Aybara
Mat Cauthon
Egwene al Vere
Nynaeve al Meara
Moiraine Damodred
Lan Mandragoran
Thom Merrilin
Loial
Min Farshaw
Aviendha
Elayne Trakand
Gawyn Trakand
Galad Damodred
Morgase Trakand
Elaida
Siuan Sanche
Leane Sharif
Verin Mathwin
Alanna Mosvani
Cadsuane
Sorilea
Bair
Amys
Rhuarc
Aiel
Wise Ones
Tinkers
Tuatha an
Perrin
Faile
Berelain
Alliandre
Masema
Dumai s Wells
Shaido
Couladin
Sevanna
Therava
Suroth
Tuon
Selucia
Suroth Sabelle
Furyk Karede
Bakel
Egeanin
Bayle Domon
Dom
Juilin Sandar
Zarine
Birgitte
Birgitte Silverbow
Gaidal Cain
Hopper
Elyas Machera
Noam
Boundless
Slayer
Isam
Luc
Lanfear
Mierin
Ishamael
Ba alzamon
Elan Morin Tedronai
Demandred
Semirhage
Graendal
Sammael
Rahvin
Be lal
Mesaana
Aginor
Balthamel
Aran gar
Osan gar
Moghedien
Asmodean
Moridin
Shadar Logoth
Mashadar
Padan Fain
Ordeith
Mordeth
Dark One
The Creator
The Dragon
Dragon Reborn
Aes Sedai
Asha man
Warder
Gaidin
White Tower
Black Tower
Tar Valon
Caemlyn
Andor
Cairhien
Tear
Illian
Ebou Dar
Altara
Arad Doman
Saldaea
Kandor
Shienar
Malkier
Ghealdan
Amadicia
Murandy
Tar Valon
Emond s Field
Two Rivers
Baerlon
Shadar Logoth
Fal Dara
Toman Head
Falme
Rhuidean
Alcair Dal
Cold Rocks Hold
Chaendaer
Dumai s Wells
Cairhien
Rhuidean
""")

add("uk-monarch", "deepcut", """
Alfred the Great
Edward the Elder
Athelstan
Edmund I
Eadred
Edwy
Edgar the Peaceful
Edward the Martyr
Ethelred the Unready
Sweyn Forkbeard
Edmund Ironside
Canute
Harold Harefoot
Harthacnut
Edward the Confessor
Harold Godwinson
Edgar the Aetheling
William the Conqueror
William Rufus
Henry I
Stephen
Matilda
Henry II
Richard the Lionheart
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
Henry VII
Henry VIII
Edward VI
Lady Jane Grey
Mary I
Elizabeth I
James I
Charles I
Charles II
James II
William III
Mary II
Anne
George I
George II
George III
George IV
William IV
Victoria
Edward VII
George V
Edward VIII
George VI
Elizabeth II
Charles III
Offa
Egbert
Aethelwulf
Aethelbald
Aethelbert
Aethelred I
Aelfred
Cnut
Harold I
Harthacanute
Edgar
Edward
Swein
Ethelred
Edmund
""")

add("uk-chocolate", "schooler", """
Dairy Milk
Cadbury Dairy Milk
Wispa
Wispa Gold
Twirl
Flake
Crunchie
Buttons
Chomp
Fudge
Curly Wurly
Freddo
Dairy Milk Fruit and Nut
Whole Nut
Bournville
Marvellous Creations
Oreo Dairy Milk
Daim Dairy Milk
Caramilk
Twirl Orange
Flake Dipped
Picnic
Double Decker
Creme Egg
Mini Eggs
Creme Egg Twisted
Heroes
Roses
Quality Street
Celebrations
Maltesers
Galaxy
Galaxy Caramel
Galaxy Ripple
Galaxy Minstrels
Galaxy Cookie Crumble
Mars Bar
Snickers
Bounty
Milky Way
Topic
Maltesers
Yorkie
Yorkie Raisin and Biscuit
KitKat
Kit Kat Chunky
Aero
Aero Mint
Aero Caramel
Rolo
Toffee Crisp
Lion Bar
Blue Riband
Breakaway
Wagon Wheel
Penguin
Club
Taxi
Trio
Gold Bar
Star Bar
Tunnock s Teacake
Tunnock s Caramel Wafer
Snowball
Walnut Whip
Chocolate Orange
Terry s Chocolate Orange
Terrys All Gold
Black Magic
Milk Tray
Ferrero Rocher
Kinder Bueno
Kinder Surprise
Kinder Chocolate
Kinder Country
Lindt Lindor
Lindt Excellence
Thorntons Continental
Hotel Chocolat
Green and Blacks
Montezuma
Divine
Cadbury World
Buttons
Dairy Milk Caramel
Oreo
Milka
Ritter Sport
Toblerone
Gullivers
Kinder Pingui
Maltesers
Dairy Milk Buttons
""")

# ---------------------------------------------------------------- written end
with open(os.path.join(HERE, "booster.json"), "w", encoding="utf-8") as fh:
    json.dump(B, fh, indent=1, ensure_ascii=False)

print(len(B), "prompts boosted,", sum(len(v["answers"]) for v in B.values()), "answers")
