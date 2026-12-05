from .util import Q, R

BANKS = [
    R("food-fruit", "Name a fruit", """
Apple
Banana
Orange
Strawberry
Grapes
Watermelon
Pineapple
Mango
Pear
Peach
Cherry
Lemon
Lime
Raspberry
Blueberry
Blackberry
Plum
Apricot
Kiwi
Melon
Coconut
Pomegranate
Fig
Date
Nectarine
Clementine
Satsuma
Tangerine
Mandarin
Grapefruit
Cranberry
Gooseberry
Redcurrant
Blackcurrant
Whitecurrant
Elderberry
Mulberry
Boysenberry
Loganberry
Tayberry
Damson
Greengage
Quince
Medlar
Sloe
Bullace
Crab apple
Rhubarb
Physalis
Cape gooseberry
Passion fruit
Papaya
Guava
Lychee
Longan
Rambutan
Mangosteen
Durian
Jackfruit
Breadfruit
Star fruit
Dragon fruit
Custard apple
Cherimoya
Soursop
Sugar apple
Persimmon
Sharon fruit
Kumquat
Yuzu
Bergamot
Pomelo
Ugli fruit
Citron
Buddha's hand
Tamarind
Plantain
Banana passionfruit
Feijoa
Guava
Prickly pear
Dragon fruit
Snake fruit
Sapodilla
Jujube
Ackee
Breadnut
Mamey
Sapote
Cupuacu
Acerola
Camu camu
Sea buckthorn
Cloudberry
Lingonberry
Bilberry
Whortleberry
Huckleberry
Serviceberry
Chokeberry
Jabuticaba
Riberry
Lilly pilly
Quandong
Kakadu plum
Muntries
Illawarra plum
Miracle fruit
Tamarillo
Pepino
Lucuma
Cherimoya
Cherry plum
Mirabelle
Sour cherry
Morello cherry
Duke cherry
Rainier cherry
Bing cherry
"""),

    R("food-veg", "Name a vegetable", """
Potato
Carrot
Onion
Peas
Broccoli
Cabbage
Cauliflower
Tomato
Cucumber
Lettuce
Sweetcorn
Pumpkin
Mushroom
Pepper
Spinach
Parsnip
Swede
Turnip
Beetroot
Leek
Celery
Asparagus
Sprouts|Brussels sprouts
Kale
Courgette
Aubergine
Butternut squash
Sweet potato
Runner beans
Broad beans
French beans
Garden peas
Mangetout
Sugar snap peas
Spring onion
Garlic
Shallot
Red onion
Sweetcorn
Artichoke
Globe artichoke
Jerusalem artichoke
Fennel
Celeriac
Kohlrabi
Radish
Watercress
Rocket
Lamb's lettuce
Chicory
Endive
Radicchio
Pak choi
Bok choy
Chinese cabbage
Savoy cabbage
Red cabbage
White cabbage
Spring greens
Cavolo nero
Swiss chard
Beet
Silverbeet
Okra
Plantain
Yam
Cassava
Manioc
Taro
Eddoe
Jicama
Lotus root
Bamboo shoot
Water chestnut
Bean sprouts
Alfalfa sprouts
Mung beans
Soy beans
Edamame
Chickpeas
Lentils
Haricot beans
Kidney beans
Black beans
Borlotti beans
Cannellini beans
Butter beans
Fava beans
Pinto beans
Navy beans
Soya beans
Snake beans
Dwarf beans
Bobby beans
Yellow beans
Purple sprouting broccoli
Calabrese
Romanesco
Broccolini
Tenderstem
Kohlrabi
Turnip tops
Beet greens
Mustard greens
Collard greens
Dandelion greens
Nettles
Samphire
Sea kale
Sea beet
Borage
Purslane
Sorrel
Chives
Horseradish
Wasabi
Ginger
Turmeric
Galangal
Lemongrass
"""),

    R("food-cheese", "Name a cheese", """
Cheddar
Mozzarella
Brie
Camembert
Parmesan
Stilton
Edam
Gouda
Feta
Halloumi
Blue cheese
Goat's cheese
Cream cheese
Cottage cheese
Swiss cheese
Wensleydale
Red Leicester
Double Gloucester
Cheshire
Lancashire
Caerphilly
Derby
Sage Derby
Shropshire Blue
Stinking Bishop
Cropwell Bishop
Colston Bassett
Stichelton
Cote Hill Blue
Cornish Blue
Barkham Blue
Wigmore
Wineham
Waterloo
Tunworth
Baron Bigod
St Jude
Rosary Ash
Golden Cross
Perl Las
Beenleigh Blue
Harbourne Blue
Roquefort
Comte
Gruyere
Emmental
Raclette
Reblochon
Munster
Livarot
Pont l'Eveque
Neufchatel
Morbier
Tomme de Savoie
Abondance
Beaufort
Bleu d'Auvergne
Bleu de Gex
Fourme d'Ambert
Bresse Bleu
Chaource
Sainte-Maure
Valencay
Selles-sur-Cher
Picodon
Banon
Crottin de Chavignol
Ossau-Iraty
Etorki
Istara
""",
      (12, 22, 45, 80, 190)),

    R("food-bread", "Name a type of bread", """
White bread
Brown bread
Wholemeal
Sourdough
Baguette
Ciabatta
Focaccia
Pitta
Naan
Tortilla
Bagel
Brioche
Rye bread
Multigrain
Granary
Soda bread
Cornbread
Bread roll
Bap
Barm cake
Cob
Stottie
Barmbrack
Bloomer
Cottage loaf
Tin loaf
Batch loaf
Milk loaf
Hovis
Warburtons
Kingsmill
Mother's Pride
Malted loaf
Seeded loaf
Cinnamon swirl
Chelsea bun dough
Croissant
Pain au chocolat
Panettone
Challah
Brioche bun
Hot cross bun
Teacake
Crumpet
Pikelet
Muffin
English muffin
Waffle
Pancake
Drop scone
Staffordshire oatcake
Derbyshire oatcake
Tortilla wrap
Flatbread
Pide
Lavash
Chapati
Roti
Paratha
Puri
Bhatura
Kulcha
Dosa
Papadum
Pumpernickel
Pretzel
Rye crispbread
Crispbread
Knackebrod
Ryebread
Dark rye
Bauernbrot
Landbrot
Vollkornbrot
Dinkelbrot
""",
      (12, 20, 44, 76, 150)),

    R("food-potato", "Name a way to prepare potatoes", """
Chips
Mashed potato|Mash
Roast potatoes
Jacket potato|Baked potato
Boiled potatoes
New potatoes
Wedges
Crisps
French fries
Fries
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
Pommes de terre a la sarladaise
Sarladaise
Aligot
Tartiflette
Raclette potatoes
Bubble and squeak
Colcannon
Champ
Clapshot
Rumbledethumps
Stamp and go
Bangers and mash
Cottage pie topping
Shepherd's pie topping
Fish pie topping
Potato salad
German potato salad
Potato rosti
Kartoffelsalat
Potato wedges
Curly fries
Waffle fries
Skin-on fries
Chunky chips
Steak chips
Triple cooked chips
Beef dripping chips
Hand cut chips
Scalloped potatoes
Funeral potatoes
Potato dauphinoise
Potato gratin
Potato hash
Corned beef hash
Potato croquettes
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
Chuño
Pommes paillasson
Potato smiley faces
Waffle cut
""",
      (12, 22, 50, 88, 250)),

    R("food-sauce", "Name a sauce or condiment", """
Ketchup
Mayonnaise
Mustard
Brown sauce
HP Sauce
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
Piri piri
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
Frank's RedHot
Encona
Nando's sauce
Reggae Reggae
Lea and Perrins
Heinz tomato ketchup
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
""",
      (12, 24, 55, 95, 250)),

    R("food-dessert", "Name a dessert", """
Ice cream
Chocolate cake
Cheesecake
Apple crumble
Sticky toffee pudding
Trifle
Tiramisu
Brownie
Victoria sponge
Carrot cake
Lemon meringue pie
Bakewell tart
Eton mess
Pavlova
Profiteroles
Creme brulee
Chocolate mousse
Rice pudding
Bread and butter pudding
Spotted dick
Treacle tart
Banoffee pie
Key lime pie
Pecan pie
Pumpkin pie
Apple pie
Cherry pie
Lemon tart
Chocolate fudge cake
Red velvet cake
Black forest gateau
Gateau
Coffee cake
Bathtub
Fairy cakes
Cupcakes
Doughnuts
Doughnut
Waffles
Pancakes
Crepes
Churros
Choux
Eclairs
Chocolate eclairs
Cream puffs
Macarons
Macaroons
Meringue
Meringue nest
Fruit salad
Knickerbocker glory
Banana split
Sundae
Ice cream sundae
Gelato
Sorbet
Semifreddo
Affogato
Tart au citron
Tarte tatin
Clafoutis
Creme caramel
Flan
Panna cotta
Custard tart
Pastel de nata
Egg tart
Portuguese custard tart
Yorkshire curd tart
Treacle sponge
Jam roly poly
Sponge pudding
Queen of puddings
Cabinet pudding
Sussex pond pudding
Christmas pudding
Plum pudding
Figgy pudding
Summer pudding
Cranachan
Atholl brose
Tipsy laird
Dundee cake
Simnel cake
Battenberg
Chocolate log
Yule log
Swiss roll
Arctic roll
Viennetta
Angel delight
Blancmange
Jelly
Trifle
Sherry trifle
Raspberry ripple
Lemon posset
Syllabub
Fools
Gooseberry fool
Eton mess
Millies cookies
""",
      (12, 24, 58, 100, 260)),

    R("food-soup", "Name a soup", """
Tomato soup
Chicken soup
Leek and potato soup
Mushroom soup
French onion soup
Minestrone
Broth
Chicken noodle soup
Vegetable soup
Pea soup
Split pea soup
Lentil soup
Scotch broth
Cock-a-leekie
Cullen skink
Oxtail soup
Beef broth
Bone broth
Consomme
Bouillon
Chowder
Clam chowder
Corn chowder
Fish soup
Bouillabaisse
Bisque
Lobster bisque
Gazpacho
Vichyssoise
Potato soup
Cauliflower cheese soup
Broccoli and stilton
Carrot and coriander
Butternut squash soup
Pumpkin soup
Parsnip soup
Sweet potato soup
Beetroot soup
Borscht
Cabbage soup
Wonton soup
Hot and sour soup
Egg drop soup
Miso soup
Ramen
Pho
Tom yum
Tom kha
Laksa
Wonton noodle
Congee
Kimchi soup
Sundubu jjigae
Borscht
Schav
Sorrel soup
Okroshka
Bouillon
Goulash soup
Kielbasa soup
Zurek
Solyanka
Shchi
Rassolnik
Uha
Minestrone
Pasta e fagioli
Ribollita
Acqua cotta
Zuppa toscana
Stracciatella
Wedding soup
Ajo blanco
Salmorejo
Cocido
Caldo verde
Sopa de ajo
Fabada
Pozole
Tortilla soup
Black bean soup
Menudo
Sancocho
Chipotle soup
""",
      (12, 20, 44, 76, 160)),

    R("food-nut", "Name a nut or seed", """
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
Pomegranate seed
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
Coconut
Peanut
Groundnut
Monkey nut
Goober
Pili nut
Nangai
Okari
Canarium
""",
      (12, 20, 40, 62, 120)),

    R("food-spirit", "Name a spirit or liqueur", """
Whisky
Vodka
Gin
Rum
Brandy
Tequila
Bourbon
Scotch
Irish whiskey
Cognac
Armagnac
Calvados
Grappa
Ouzo
Raki
Sambuca
Absinthe
Aquavit
Schnapps
Pimm's
Limoncello
Baileys
Kahlua
Tia Maria
Amaretto
Cointreau
Grand Marnier
Triple sec
Cointreau
Drambuie
Glayva
Sloe gin
Aperol
Campari
Fernet Branca
Chartreuse
Benedictine
Pastis
Anis
Pernod
Ricard
Ouzo
Tsipouro
Rakia
Palinka
Slivovitz
Tuica
Poitin
Moonshine
Everclear
Vodka
Zubrowka
Belvedere
Stolichnaya
Smirnoff
Absolut
Grey Goose
Havana Club
Bacardi
Captain Morgan
Mount Gay
Appleton
Wray and Nephew
Pusser's
Dark rum
White rum
Spiced rum
Rhum agricole
Cachaca
Mezcal
Pulque
Sotol
Bacanora
Raicilla
Gin
Sipsmith
Bombay Sapphire
Tanqueray
Hendrick's
Beefeater
Plymouth Gin
Gordon's
Whisky
Glenfiddich
Glenlivet
Macallan
Laphroaig
Lagavulin
Ardbeg
Talisker
Oban
Highland Park
Balvenie
Jameson
Bushmills
Redbreast
Paddy
Tullamore Dew
Jack Daniel's
Jim Beam
Wild Turkey
Maker's Mark
Bulleit
Woodford Reserve
Michter's
""",
      (12, 22, 50, 90, 200)),

    R("food-breakfast", "Name a breakfast food", """
Cereal
Toast
Porridge
Bacon
Eggs
Sausages
Beans
Hash browns
Fried bread
Black pudding
Mushrooms
Tomatoes
Full English
Full Scottish
Full Welsh
Full Irish
Ulster fry
Croissant
Pain au chocolat
Bagel
Crumpets
Waffles
Pancakes
French toast
Yoghurt
Granola
Muesli
Cornflakes
Weetabix
Shredded Wheat
Bran flakes
Rice Krispies
Coco Pops
Frosties
Lucky Charms
Cheerios
Special K
All Bran
Fruit and fibre
Shreddies
Oatibix
Ready Brek
Scrambled eggs
Poached eggs
Boiled eggs
Fried eggs
Egg and soldiers
Eggs Benedict
Eggs Florentine
Eggs Royale
Omelette
Kippers
Smoked salmon
Bagels and cream cheese
Avocado toast
Banana on toast
Beans on toast
Cheese on toast
Sardines on toast
Marmite on toast
Jam on toast
Butter and jam
Marmalade
Peanut butter
Nutella
Honey
Lemon curd
Croissant
Danish pastry
Pain aux raisins
Cinnamon roll
Brioche
English muffin
Breakfast muffin
Breakfast burrito
Breakfast wrap
Breakfast bap
Bacon butty
Sausage butty
Bacon sandwich
Sausage sandwich
Fried egg sandwich
""",
      (12, 22, 52, 92, 200)),

    R("food-drink", "Name a hot drink", """
Tea
Coffee
Hot chocolate
Espresso
Cappuccino
Latte
Green tea
Chai
Herbal tea
Mocha
Americano
Macchiato
Flat white
Cortado
Ristretto
Lungo
Doppio
Affogato
Irish coffee
Turkish coffee
Vietnamese coffee
Cold brew
Pour over
French press
Aeropress
Chemex
Hot toddy
Hot buttered rum
Grog
Bouillon
Apple cider
Wassail
Champurrado
Masala chai
Karak chai
Sulaimani
Kahwa
Noon chai
Butter tea
Po cha
Suutei tsai
Mate
Terere
Guayusa
Yaupon
Cascara
Qishr
Kopi luwak
Kopi tubruk
Kopi joss
Cafe de olla
Cafe con leche
Cafe au lait
Cafe creme
Cafe noisette
Cafe liegeois
Bicerin
Marocchino
Caffe corretto
Caffee crema
Salep
Atole
Earl Grey
English breakfast
Assam
Darjeeling
Ceylon
Lapsang souchong
Oolong
Pu-erh
Matcha
Sencha
Hojicha
Gyokuro
Chamomile
Peppermint
Rooibos
Lemon and ginger
Fennel
Nettle
Dandelion
Burdock
Hibiscus
Rosehip
Elderflower
Slippery elm
Bovril
Oxo
Horlicks
Ovaltine
Bournvita
Cocoa
Drinking chocolate
White hot chocolate
Mocha latte
Spiced apple
Mulled wine
Gluhwein
""",
      (12, 22, 50, 88, 180)),

    R("food-world", "Name a national dish or world food", """
Pizza
Sushi
Curry
Kebab
Burger
Tacos
Burrito
Pad thai
Noodles
Fried rice
Jollof rice
Couscous
Falafel
Hummus
Shawarma
Biryani
Borscht
Sauerkraut
Paella
Risotto
Lasagne
Spaghetti bolognese
Carbonara
Pesto pasta
Ramen
Pho
Dim sum
Dumplings
Spring rolls
Samosas
Pakora
Naan
Tandoori chicken
Butter chicken
Tikka masala
Vindaloo
Korma
Rogan josh
Saag aloo
Dal
Chana masala
Dosa
Idli
Bhelpuri
Pani puri
Tteokbokki
Bibimbap
Kimchi
Bulgogi
Sundubu
Okonomiyaki
Takoyaki
Yakitori
Sashimi
Tempura
Udon
Soba
Onigiri
Bento
Bao buns
Char siu
Peking duck
Kung pao chicken
Mapo tofu
Sweet and sour pork
Chow mein
Hoisin duck
Nasi goreng
Satay
Laksa
Char kway teow
Hainanese chicken rice
Rendang
Pho bo
Banh mi
Goi cuon
Som tam
Massaman curry
Green curry
Red curry
Pad see ew
Tom yum
Mango sticky rice
Kottu roti
Hoppers
Dhal
Fish curry
Rice and peas
Jerk chicken
Ackee and saltfish
Ground provisions
Callaloo
Rotis
Doubles
Bake and shark
Cou cou
Pelau
Feijoada
Empanada
Arepa
Pupusa
Tamale
Ceviche
Anticucho
Asado
Chimichurri
Matambre
Milanesa
Picanha
""",
      (12, 24, 56, 96, 260)),

    R("food-cake", "Name a type of cake", """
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
Devil's food cake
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
Dough cake
Saffron cake
Thar cake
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
Zucchini bread
Muffin
Cupcake
Fairy cake
Butterfly cake
Bundt cake
Upside down cake
Pineapple upside down
Lava cake
Molten chocolate
Flourless chocolate
Torte
Linzer torte
Stollen
Panettone
Kulich
Babka
Rugelach
Cannoli cake
Tiramisu cake
Ice cream cake
Arctic roll
Viennetta
Gateau
Charlotte russe
Tres leches
Tres leches cake
Chiffon
Mooncake
Castella
Baumkuchen
Frankfurter kranz
""",
      (12, 24, 50, 88, 160)),
]

BANKS += [
    R("food-world", "Name a national dish or world food", """
Pizza
Sushi
Paella
Curry
Kebab
Burger
Tacos
Burrito
Pad thai
Noodles
Fried rice
Jollof rice
Couscous
Falafel
Hummus
Shawarma
Biryani
Borscht
Sauerkraut
Risotto
Lasagne
Spaghetti bolognese
Carbonara
Ramen
Pho
Dim sum
Dumplings
Spring rolls
Samosas
Pakora
Naan
Tandoori chicken
Butter chicken
Tikka masala
Vindaloo
Korma
Rogan josh
Saag aloo
Dal
Chana masala
Dosa
Idli
Bhelpuri
Pani puri
Tteokbokki
Bibimbap
Kimchi
Bulgogi
Sundubu jjigae
Okonomiyaki
Takoyaki
Yakitori
Sashimi
Tempura
Udon
Soba
Onigiri
Bento
Bao buns
Char siu
Peking duck
Kung pao chicken
Mapo tofu
Sweet and sour pork
Chow mein
Nasi goreng
Satay
Laksa
Char kway teow
Hainanese chicken rice
Rendang
Pho bo
Banh mi
Goi cuon
Som tam
Massaman curry
Green curry
Red curry
Pad see ew
Tom yum
Mango sticky rice
Kottu roti
Hoppers
Fish curry
Rice and peas
Jerk chicken
Ackee and saltfish
Callaloo
Rotis
Doubles
Bake and shark
Cou cou
Pelau
Feijoada
Empanada
Arepa
Pupusa
Tamale
Ceviche
Anticucho
Asado
Chimichurri
Matambre
Milanesa
Picanha
Mole
Pozole
Chiles en nogada
Tostada
Quesadilla
Nachos
Guacamole
Churros
Flan
Tres leches
Poutine
Bagel
Montreal smoked meat
Butter tart
Nanaimo bar
Gumbo
Jambalaya
Po boy
Cornbread
Buffalo wings
Clam chowder
Mac and cheese
Meatloaf
Key lime pie
Pecan pie
Brownie
Cheeseburger
Hot dog
Sloppy joe
Barbecue ribs
Pulled pork
Fried chicken
Biscuits and gravy
Shrimp and grits
Collard greens
Hush puppies
Grits
Muffuletta
Cuban sandwich
Bandeja paisa
Empanada
Humita
Locro
Asado
Chivito
Milanesa
Choripan
Kuchen
Pastel de choclo
Causa
Anticucho
Lomo saltado
Rocoto relleno
Sopa paraguaya
Mbaipy
Vori vori
Yerba mate
Chivito
Chorizo
Tortilla de patatas
Paella
Gazpacho
Jamón ibérico
Croquetas
Pintxos
Tapas
Fabada
Pulpo a la gallega
Bacalao
Cocido madrileño
Salmorejo
Huevos rotos
Patatas bravas
Churros
Lechazo
Cochinillo
Migas
Pisto
Escalivada
Calçots
Fideuà
Arroz negro
Zarzuela
Escudella
Botifarra
Pan con tomate
""",
      (12, 24, 56, 96, 210)),

    Q("food-cook", "Name a cooking method",
      p="""Bake
Boil
Fry
Grill
Roast
Steam
Sauté
Simmer
Broil
Poach
Toast
Microwave
Braise
Blanch
Sear
Stir fry
Deep fry
Pan fry
Smoke
Cure
Pickle
Ferment
Marinate
Brine
Confit
Sous vide
Pressure cook
Slow cook
Bain marie
Reduce
Caramelize
""",
      t="""Flambé
Deglaze
Emulsify
Whip
Fold
Knead
Proof
Rest
Temper
Render
Clarify
Skim
Strain
Spherify
Gelify
Dehydrate
Freeze dry
Tandoor
Hangi
Pachamanca
Curanto
Barbacoa
Basting
Broasting
Browning
Coddle
Concasse
Creaming
Curdle
Degrease
Glaze
Gratinate
Infuse
Julienne
Macerate
Mandoline
Parboil
Pilaf
Refresh
Roux
Scald
Score
Shallow fry
Sieve
Sift
Steep
Sweat
Truss
Zest
Butterfly
Spatchcock
""",
      s="""Air fry
Sous vide
Reverse sear
Cold smoke
Hot smoke
Dry cure
Wet cure
Dry rub
Wet rub
Brine injection
Spatchcock
Beer can
Low and slow
Sear and braise
Pot roast
Oven bake
Steam bake
Par bake
Blind bake
Bain marie
Double boiler
Water bath
Salamander
Plancha
Tandoor
Tandoori
Karahi
Wok hei
Stir fry
Flash fry
Tempura
Katsu
Escalope
Escabeche
Ceviche
Carpaccio
Tartare
Crudo
Poke
Sashimi
Raw
""",
      r="""Hay box cooking
Thermos cooking
Wonderbag
Fire pit
Earth oven
Imu
Hāngi
Umu
Pachamanca
Curanto
Kalua
Barbacoa
Asado
Braai
Tandoor
Tabun
Saj
Tava
Sač
Pebble bed
Hot stone
Salt bake
Salt crust
Clay bake
Parchment
En papillote
Cartouche
Bain marie
""",
      d="""Spherification
Reverse spherification
Gelification
Foam
Espuma
Siphon
Cryo frying
Liquid nitrogen
Freeze drying
Lyophilisation
Dehydration
Rotovap
Centrifuge
Sous vide
Combi oven
Induction
Halogen
Microwave
Infrared
Conduction
Convection
Radiation
Maillard reaction
Caramelisation
Dextrinisation
Gelatinisation
Emulsification
""",
      k="""Rotovap
Cryo frying
En papillote
Sač
Tabun
Pebble bed
Umu
Kalua
Hay box cooking"""),

    Q("ani-raptor", "Name a bird of prey",
      p="""Eagle
Hawk
Falcon
Owl
Kestrel
Buzzard
Red kite
Sparrowhawk
Osprey
Harrier
Vulture
Condor
Golden eagle
Bald eagle
Peregrine falcon
Barn owl
Tawny owl
Snowy owl
Hobby
Merlin
Goshawk
White-tailed eagle
Marsh harrier
Hen harrier
Little owl
Short-eared owl
Long-eared owl
Eagle owl
Griffon vulture
King vulture
Turkey vulture
Black vulture
California condor
Andean condor
Secretary bird
""",
      t="""Kite
Black kite
Honey buzzard
Rough-legged buzzard
Long-legged buzzard
Red-tailed hawk
Cooper's hawk
Sharp-shinned hawk
Prairie falcon
Gyrfalcon
Saker falcon
Lanner falcon
Barbary falcon
Eleonora's falcon
Red-footed falcon
Amur falcon
Aplomado falcon
Brown falcon
Nankeen kestrel
American kestrel
Lesser kestrel
Common buzzard
Montagu's harrier
Pallid harrier
Northern harrier
Western marsh harrier
Swamp harrier
Cinereous harrier
Long-winged harrier
Spotted harrier
Black harrier
African marsh harrier
Reunion harrier
Madagascar harrier
Papuan harrier
""",
      s="""Red goshawk
Brown goshawk
Collared sparrowhawk
Chestnut-flanked sparrowhawk
Levant sparrowhawk
Besra
Shikra
Eurasian sparrowhawk
Northern goshawk
Black sparrowhawk
Gabar goshawk
Dark chanting goshawk
Pale chanting goshawk
Bicolored hawk
Tiny hawk
Grey-bellied hawk
Rufous-thighed hawk
Bearded vulture
Egyptian vulture
Himalayan griffon
White-rumped vulture
Slender-billed vulture
Long-billed vulture
Cape vulture
Rüppell's vulture
White-backed vulture
Hooded vulture
Lappet-faced vulture
Cinereous vulture
Red-headed vulture
Palm-nut vulture
White-headed vulture
Lesser yellow-headed vulture
Greater yellow-headed vulture
""",
      r="""Great grey owl
Northern hawk-owl
Pygmy owl
Tengmalm's owl
Ural owl
Boreal owl
Scops owl
Sokoke scops owl
Flammulated owl
Elf owl
Burrowing owl
Bateleur
Long-crested eagle
Wahlberg's eagle
Ayres's hawk-eagle
Booted eagle
Bonelli's eagle
Little eagle
Rufous-bellied eagle
Changeable hawk-eagle
Wallace's hawk-eagle
Black hawk-eagle
Ornate hawk-eagle
Black-and-white hawk-eagle
Harpy eagle
Crested eagle
Papuan eagle
Philippine eagle
Crowned eagle
Martial eagle
Pallas's fish eagle
Grey-headed fish eagle
White-bellied sea eagle
Steller's sea eagle
""",
      d="""Mountain caracara
Crested caracara
Southern caracara
Yellow-headed caracara
Chimango caracara
Black caracara
Red-throated caracara
Striated caracara
Laughing falcon
Barred forest falcon
Collared forest falcon
Slaty-backed forest falcon
Buckley's forest falcon
Cryptic forest falcon
Black-thighed falconet
White-fronted falconet
Collared falconet
Pygmy falcon
Sooty falcon
Taita falcon
African hobby
Oriental hobby
Australian hobby
""",
      k="""Haast's eagle
Wood harrier
Eyles's harrier
Forbes's harrier
Réunion harrier
Chatham Island falcon
Chatham Island sea eagle
Cryptic forest falcon
Slaty-backed forest falcon"""),

    R("hist-empire", "Name an ancient civilisation or empire", """
Ancient Egypt
Ancient Greece
Ancient Rome
Roman Empire
Byzantine Empire
Ottoman Empire
Mongol Empire
Persian Empire
Babylonian Empire
Assyrian Empire
Sumerians
Akkadians
Hittites
Phoenicians
Carthage
Minoans
Mycenaeans
Sparta
Athens
Macedonia
Seleucid Empire
Ptolemaic Kingdom
Inca Empire
Aztec Empire
Maya civilisation
Olmec
Toltec
Zapotec
Moche
Nazca
Tiwanaku
Wari
Muisca
Tairona
Mississippian culture
Anasazi
Pueblo
Iroquois
Mound Builders
Kingdom of Kush
Aksum
Nubia
Carthaginian Empire
Numidia
Mauretania
Ghana Empire
Mali Empire
Songhai Empire
Benin Empire
Oyo Empire
Kanem Bornu
Ethiopian Empire
Great Zimbabwe
Mutapa
Kongo Kingdom
Ndongo
Lunda
Buganda
Rwanda
Kilwa
Swahili city states
Zanzibar
Oman
Kingdom of Kush
Shang dynasty
Zhou dynasty
Qin dynasty
Han dynasty
Three Kingdoms
Jin dynasty
Sui dynasty
Tang dynasty
Song dynasty
Yuan dynasty
Ming dynasty
Qing dynasty
Xia dynasty
Maurya Empire
Gupta Empire
Chola Empire
Pallava
Pandya
Chera
Vijayanagara
Sultanate of Delhi
Mughal Empire
Maratha Empire
Sikh Empire
Nanda
Kalinga
Magadha
Anga
Kosala
Vatsa
Avanti
Mahajanapadas
Kamboja
Gandhara
Kushan Empire
Parthian Empire
Sassanian Empire
Achaemenid Empire
Scythians
Sarmatians
Huns
Goths
Vandals
Franks
Lombards
Ostrogoths
Visigoths
Burgundians
Saxons
Angles
Jutes
Vikings
Norse
Kievan Rus
Novgorod
Muscovy
Golden Horde
Timurid Empire
Safavid Empire
Qajar
Umayyad Caliphate
Abbasid Caliphate
Rashidun Caliphate
Fatimid Caliphate
Almoravid
Almohad
Seljuk Empire
Mamluk Sultanate
Ayyubid
Sultanate of Rum
Khwarazmian
Ghaznavid
Ghurid
Buyid
Samanid
Saffarid
Tahirid
Ziyarid
Bactria
Sogdia
Chorasmia
Media
Elam
Elamites
Lydia
Ionia
Phrygia
Thrace
Illyria
Dacia
Thracia
Epirus
Pergamon
Pontus
Bithynia
Cappadocia
Commagene
Nabataea
Palmyra
Qedar
Sheba
Dilmun
Magan
Magan
Melia
""",
      (12, 24, 54, 100, 200)),

    Q("lang-emotion", "Name an emotion or feeling",
      p="""Happy
Sad
Angry
Excited
Scared
Nervous
Bored
Tired
Surprised
Confused
Jealous
Proud
Guilty
Embarrassed
Lonely
Loved
Hopeful
Anxious
Calm
Relaxed
Content
Grateful
Curious
Disgusted
""",
      t="""Frustrated
Overwhelmed
Relieved
Disappointed
Excited
Enthusiastic
Nostalgic
Bittersweet
Homesick
Envious
Resentful
Admiring
Affectionate
Amused
Awkward
Ashamed
Defensive
Determined
Eager
Fearful
Gloomy
Grumpy
Hostile
Hurt
Insecure
Irritated
Melancholy
Miserable
Optimistic
Paranoid
Pessimistic
Restless
Smug
Spiteful
Stressed
Sympathetic
Tense
Triumphant
Uneasy
Vulnerable
""",
      s="""Anhedonia
Apathy
Awe
Bliss
Chagrin
Compassion
Contempt
Dejection
Delight
Despair
Dread
Elation
Empathy
Ennui
Euphoria
Foreboding
Glee
Gratitude
Grief
Humiliation
Indifference
Indignation
Infatuation
Ire
Jeopardy
Jubilation
Longing
Loathing
Melancholia
Misery
Optimism
Panic
Pensiveness
Pity
Rapture
Regret
Remorse
Resignation
Reverence
Schadenfreude
Serenity
Sorrow
Suspicion
Tenderness
Trepidation
Wistfulness
Woe
Wonder
Zeal
""",
      r="""Anemoia
Chrysalism
Euneirophrenia
Fago
Kenopsia
Kuebiko
Liberosis
Lachesism
Morii
Mauerbauertraurigkeit
Nodus tollens
Onism
Opia
Rubatosis
Sonder
Vellichor
Vemodalen
Adronitis
Altschmerz
Amae
Awumbuk
Dès vu
Énouement
Éthéreal
Flashover
Grief
Jouska
Klexos
Midding
Occhiolism
Pâro
Rückkehrunruhe
Semaphorism
Sonder
Torschlusspanik
Trumspringa
Vellichor
Vemödalen
Wytai
""",
      d="""Schadenfreude
Freudenfreude
Weltschmerz
Fernweh
Heimweh
Gemütlichkeit
Kummerspeck
Fremdschämen
Sehnsucht
Zweisamkeit
Wanderlust
Zeitgeist
Angst
Glückschmerz
Saudade
Fado
Toska
Dusha
Pochemuchka
Razbliuto
Boketto
Kuidaore
Tsundoku
Koi no yokan
Natsukashii
Mottainai
Oime
Itadakimasu
Ganbaru
Shouganai
Yūgen
Wabi-sabi
Mono no aware
Aware
Ikigai
""",
      k="""Anemoia
Chrysalism
Kenopsia
Kuebiko
Liberosis
Mauerbauertraurigkeit
Nodus tollens
Rubatosis
Vellichor
Vemodalen
Adronitis
Altschmerz
Awumbuk
Jouska
Klexos
Midding
Occhiolism
Rückkehrunruhe
Trumspringa
Wytai
Euneirophrenia"""),

    Q("food-drink", "Name a hot drink",
      p="""Tea
Coffee
Hot chocolate
Espresso
Cappuccino
Latte
Green tea
Chai
Herbal tea
Mocha
Americano
Macchiato
Flat white
Cortado
Ristretto
Lungo
Doppio
Affogato
Irish coffee
Turkish coffee
Vietnamese coffee
Cold brew
Pour over
French press
Aeropress
""",
      t="""Hot toddy
Mulled wine
Glühwein
Wassail
Apple cider
Masala chai
Karak chai
Sulaimani
Kahwa
Noon chai
Butter tea
Po cha
Suutei tsai
Mate
Tereré
Guayusa
Yaupon
Cascara
Kopi luwak
Kopi tubruk
Kopi joss
Café de olla
Café con leche
Café au lait
Café crème
Café noisette
Café liégeois
Bicerin
Marocchino
Caffè corretto
Salep
Atole
""",
      s="""Earl Grey
English breakfast
Assam
Darjeeling
Ceylon
Lapsang souchong
Oolong
Pu-erh
Matcha
Sencha
Hojicha
Gyokuro
Chamomile
Peppermint
Rooibos
Lemon and ginger
Fennel
Nettle
Dandelion
Hibiscus
Rosehip
Elderflower
Bovril
Oxo
Horlicks
Ovaltine
Cocoa
Drinking chocolate
White hot chocolate
Champurrado
Ponche
Rompope
""",
      r="""Kashmiri chai
Kashmiri pink tea
Kumaon chai
Irani chai
Bombay cutting chai
Kadak chai
Adrak chai
Elaichi chai
Saunf chai
Tulsi tea
Jasmine tea
Chrysanthemum tea
Osmanthus tea
Gyokuro
Kabusecha
Tamaryokucha
Bancha
Genmaicha
Kukicha
Konbucha
Amazake
""",
      d="""Cascara
Yaupon
Guayusa
Yerba mate
Ilex guayusa
Kuding
Bitter tea
Sage tea
Thyme tea
Oregano tea
Bay leaf tea
Rosemary tea
Mugwort tea
Wormwood tea
Valerian tea
Passionflower tea
Lemon balm tea
Catnip tea
""",
      k="""Kuding
Konbucha
Tamaryokucha
Kabusecha
Kukicha
Rompope
Ponche
Bicerin"""),

    Q("game-egypt", "Name an Egyptian god",
      p="""Ra
Osiris
Isis
Anubis
Horus
Set
Thoth
Bastet
Sekhmet
Hathor
Nut
Geb
Shu
Tefnut
Ptah
Amun
Amun-Ra
Anubis
Sobek
Khonsu
Khnum
Hapi
Bes
Taweret
Ma'at
Nephthys
""",
      t="""Wepwawet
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
Mesktet
Mehen
Serket
Selket
Qebehsenuef
Duamutef
Hapy
Imsety
""",
      s="""Montu
Menthu
Mnevis
Buchis
Khonsu
Harsomtus
Horus the Elder
Harpocrates
Ihy
Horus the Child
Sopdu
Sepa
Khentyamentiu
Andjety
Banebdjedet
""",
      r="""Nefertem
Maahes
Imhotep
Amenhotep
Petesuchos
Tutu
Mandulis
Arensnuphis
Dedun
Apis
Mnevis
Serapis
Hermanubis
Harpocrates
""",
      d="""Nun
Naunet
Atum
Nut
Geb
Shu
Tefnut
Amun
Amunet
Heh
Kek
Kauket
Petbe
Meretseger
Renenutet
Nehebkau
""",
      k="""Kauket
Heh
Kek
Naunet
Meretseger
Nehebkau
Petbe"""),

    Q("lang-collective", "Name a collective noun for animals",
      p="""Herd
Flock
Pack
School
Swarm
Murmuration
Colony
Pod
Pride
Gaggle
Troop
Fleet
Litter
Nest
Hive
Drove
Station
Roost
Kettle
""",
      t="""Parliament
Murder
Unkindness
Exaltation
Cast
Charm
Gaze
Crash
Bask
Tower
Bloat
Smack
Knot
Sounder
Bale
Dazzle
Zeal
Crossing
Muster
Wisp
Aerie
Bevy
Bouquet
Clutch
Cluster
Covey
Cowardice
Deceit
Descent
Dule
Fall
Field
Flamboyance
Gang
Host
Hover
Huddle
Kaleidoscope
Labor
Lamentation
Leap
Mob
Mute
Obstinacy
Ostentation
Pace
Parcel
Peep
Pity
Plump
Prickle
Quiver
Rafter
Scold
Sedger
Siege
Sord
Sounder
Sprunt
Stand
Suint
Swat
Tiding
Trembling
""",
      r="""A clowder of cats
A skulk of foxes
A peep of chickens
A brood of hens
A wedge of geese
A skein of geese
A gaggle of geese
A gaggle on the ground
A waddling of ducks
A paddling of ducks
A plump of ducks
A dover of deer
A parcel of deer
A bevy of deer
A mob of kangaroos
A troop of kangaroos
A mob of emus
A mob of meerkats
A coalition of cheetahs
A streak of tigers
A sloth of bears
A sleuth of bears
A clan of hyenas
A cackle of hyenas
A pack of dogs
A kennel of dogs
A clowder of cats
A glaring of cats
A kindle of kittens
A litter of puppies
""",
      d="""A parliament of owls
A stare of owls
A colony of ants
An army of caterpillars
A plague of locusts
A plague of rats
A mischief of rats
A mischief of mice
A scurry of squirrels
A dray of squirrels
A husk of hares
A down of hares
A drove of pigs
A sounder of swine
A drift of pigs
A trip of goats
A tribe of goats
A flock of sheep
A mob of sheep
A band of gorillas
A congress of baboons
A shrewdness of apes
A barrel of monkeys
A cartload of monkeys
A fling of oxen
A team of oxen
A wisp of snipe
A walk of snipe
A descent of woodpeckers
A charm of finches
A bouquet of pheasants
A nye of pheasants
A gaggle of geese
""",
      k="""A dule of doves
A pity of doves
A wisp of snipe
A walk of snipe
A fling of oxen
A shrewdness of apes
A cartload of monkeys
A spart of llamas
A barren of mules
A pace of donkeys
A coffle of donkeys
A route of wolves
A wrack of rabbits
A trace of rabbits
A coming of kittens
A kindle of kittens
A nursery of raccoons
A smack of jellyfish
A fluther of jellyfish
A bale of turtles
A turn of turtles
A generation of vipers
A knot of toads
A army of frogs
A army of caterpillars
A swarm of eels
A bed of clams
A bed of oysters
A cast of hawks
A cast of worms"""),
]
