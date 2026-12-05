"""Extra answers for the fandom prompts (merged on top of the first pass)."""
from .util import Q

BANKS = [
    Q("fan-got2", "Name a Game of Thrones house", merge=True, d="""
Arryn
Baratheon
Bolton
Cerwyn
Clegane
Dustin
Florent
Fossoway
Frey
Glover
Greyjoy
Hightower
Hornwood
Karstark
Lannister
Manderly
Martell
Mormont
Oakheart
Reed
Rowan
Ryswell
Stark
Targaryen
Tarly
Tully
Tyrell
Umber
Whent
Blackwood
Bracken
Darry
Mooton
Strong
Vance
Dayne
Fowler
Manwoody
Qorgyle
Uller
Wyl
Yronwood
Blackmont
Jordayne
Tollett
Seaworth
Hollard
Sparr
Farwynd
Goodbrother
Hammerhorn
Botley
Codd
Drumm
Hummel
Kenning
Myre
Orkwood
Shepherd
Stonehouse
Sunderly
Tawney
Volmark
Wynch
Blacktyde
Merlyn
Saltcliffe
Beesbury
Blount
Bracken
Broom
Buckwell
Byrch
Bywater
Celtigar
Cressey
Darke
Dondarrion
Edgerton
Egen
Erenford
Follard
Gaunt
Gower
Harte
Hayford
Hollard
Horpe
Jast
Kettleblack
Lannister of Darry
Langward
Lannett
Lefford
Leygood
Liddle
Lothston
Lychester
Mallery
Massey
Mudd
Mute
Norcross
Nutt
Paege
Payne
Penrose
Redfort
Reyne
Rogers
Rollingford
Rosby
Ruthermont
Rykker
Sarsfield
Selmy
Staunton
Stokeworth
Strickland
Swan
Swann
Thorne
Tudbury
Vypren
Wagstaff
Wendwater
Westerling
Wylde
Wynch
Yarwyck
""", k="""
Codd
Farwynd
Goodbrother
Sunderly
Volmark
Hummel
Kenning
Orkwood
Shepherd
Stonehouse
Tawney
Wynch
Mudd
Nutt
Mute
Liddle
Reyne
Rogers
Rollingford
Wagstaff
Wendwater
Yarwyck
Ruthermont
Stokeworth
"""),

    Q("fan-hunger", "Name a Hunger Games character", merge=True, d="""
Gale Hawthorne
Primrose Everdeen
Haymitch Abernathy
Effie Trinket
Cinna
Rue
Thresh
Clove
Cato
Foxface
Glimmer
Marvel
Seneca Crane
Caesar Flickerman
Plutarch Heavensbee
Johanna Mason
Finnick Odair
Mags
Beetee
Wiress
Annie Cresta
Boggs
Messalla
Cressida
Pollux
Castor
Tigris
Coriolanus Snow
Lucy Gray Baird
Sejanus Plinth
Volumnia Gaul
Clemensia Dovecote
Lysistrata Vickers
Festus Creed
Persephone Price
Coryo
Dean Highbottom
Dr Gaul
Ma Plinth
Strabo Plinth
Mayfair Lipp
Billy Taupe
Clerk Carmine
Spruce
Lil
Jesser
Tam Amber
Barb Azure
Clark Carmine
Arlo Chance
Bobbin
Wovey
Reaper
Lamina
Treech
Brandy
Mizzen
Coral
Mizzen
Teslee
Otto
Ginnee
Hy
Sol
Dill
Circ
Marcus
Sabyn
Panlo
Sheaf
Velvereen
Facet
Ginnee
Iris
""", k="""
Festus Creed
Persephone Price
Dean Highbottom
Mayfair Lipp
Billy Taupe
Clerk Carmine
Barb Azure
Clark Carmine
Arlo Chance
Bobbin
Wovey
Reaper
Lamina
Treech
Brandy
Mizzen
Coral
Teslee
Otto
Ginnee
Facet
Iris
Sol
Dill
Circ
Sabyn
Panlo
Sheaf
Velvereen
"""),

    Q("fan-sonic", "Name a Sonic the Hedgehog character", merge=True, d="""
Miles Prower
Amy Rose
Knuckles the Echidna
Shadow the Hedgehog
Rouge the Bat
Omega
Big the Cat
Cream the Rabbit
Cheese the Chao
Silver the Hedgehog
Blaze the Cat
Espio the Chameleon
Vector the Crocodile
Charmy Bee
Metal Sonic
Dr Robotnik
Orbot
Cubot
Sage
Jet the Hawk
Wave the Swallow
Storm the Albatross
Marine the Raccoon
Tikal the Echidna
Chaos
Gamma
Emerl
Gemerl
Mighty the Armadillo
Ray the Flying Squirrel
Fang the Sniper
Bean the Dynamite
Bark the Polar Bear
Honey the Cat
Tiara Boobowski
Sticks the Badger
Cosmo the Seedrian
Mephiles
Iblis
Black Doom
Infinite
Zavok
Zazz
Zomom
Zeena
Zik
Pachacamac
Knuckles Clan
Nocturnus Clan
Shade
Ix
Darkspine Sonic
Excalibur Sonic
Werehog
Super Sonic
Hyper Sonic
Darkspine
Solaris
Biolizard
Devil Doom
Perfect Chaos
Eggman Nega
Eggman Robo
Egg Dragoon
Death Egg Robot
Metal Knuckles
Tails Doll
Mecha Sonic
Silver Sonic
Rocket Metal
Red Metal
Captain Whisker
Johnny
Mini
Pirates of the Setting Dawn
Marine
Professor Pickle
Chip
Dark Gaia
Light Gaia
Ariem
Merlina
Caliburn
Gawain
Percival
Lancelot
Galahad
Black Knight
King Arthur
Shahra
Erazor Djinn
""", k="""
Darkspine Sonic
Solaris
Biolizard
Perfect Chaos
Eggman Nega
Egg Dragoon
Death Egg Robot
Mecha Sonic
Silver Sonic
Tails Doll
Captain Whisker
Professor Pickle
Dark Gaia
Light Gaia
Ariem
Merlina
Caliburn
Erazor Djinn
Shahra
Knuckles Clan
"""),

    Q("fan-cookie", "Name a type of biscuit or cookie", merge=True, d="""
Chocolate chip
Chocolate chunk
Double chocolate
Triple chocolate
Oatmeal raisin
Oat and raisin
Shortbread
Shortcake
Gingerbread
Ginger nut
Ginger snap
Ginger thins
Gingerbread man
Macadamia
Peanut butter
Sugar cookie
Snickerdoodle
Fortune cookie
Macaron
Macaroon
Wafer
Ice cream wafer
Pink wafer
Sandwich cookie
Oreo
Bourbon
Custard cream
Digestive
Hobnob
Rich tea
Jammie dodger
Fig roll
Garibaldi
Malted milk
Nice
Morning coffee
Osborne
Marie
Aberffraw
Petticoat tails
Pitcaithly bannock
Shortbread finger
Empire biscuit
Jam sandwich
Melting moment
Viennese whirl
Coconut ring
Coconut macaroon
Florentine
Brandy snap
Tuile
Langue de chat
Cigarette
Palmier
Elephant ear
Pinwheel
Rugelach
Hamantash
Biscotti
Cantucci
Amaretti
Speculoos
Biscoff
Stroopwafel
Pfeffernusse
Springerle
Lebkuchen
Alfajor
Polvoron
Mantecado
Bizcocho
Teja
Berger
Boudoir
Savoy
Bath Oliver
Bosworth jumbles
Anzac
Afghan
Hedgehog
Pikelet
Drop scone
Cracker
Water biscuit
Cream cracker
Cheese biscuit
Cheddar biscuit
Ritz
TUC
Cheddars
Mini cheddars
Twiglets
Tortilla chip
Nacho
Pretzel
Rice cake
Corn cake
Oatcake
Ryvita
Crispbread
Matzo
Pumpernickel
""", k="""
Bosworth jumbles
Aberffraw
Pitcaithly bannock
Petticoat tails
Melting moment
Florentine
Langue de chat
Springerle
Alfajor
Polvoron
Mantecado
Teja
Hedgehog
Anzac
Afghan
Yo-yo
Savoy
Berger
Boudoir
"""),

    Q("fan-doctorwho2", "Name a Doctor Who monster or villain", merge=True, d="""
Dalek
Davros
Emperor Dalek
Supreme Dalek
Special Weapons Dalek
Reconnaissance Dalek
Cult of Skaro
Dalek Sec
Dalek Jast
Dalek Thay
Dalek Caan
Cyberman
Cyberleader
Cybermat
Cybercontroller
Cyberking
Weeping Angel
The Silence
Sontaran
Strax
Auton
Nestene Consciousness
Silurian
Sea Devil
Judoon
Ood
Ood Sigma
Slitheen
Blon Fel Fotch
Zygon
Ice Warrior
Yeti
Krynoid
Macra
Wirrn
Rutan
Vervoid
Haemovore
Kandyman
Vashta Nerada
Midnight entity
Boneless
Whisper Men
Teller
Fisher King
Skovox Blitzer
Kantrofarri
Pting
Solomon
Skaldak
Kahler
Tzim-Sha
Tim Shaw
Pting
Morbius
Sutekh
Osiran
Fendahl
Axon
Axonite
Bok
Kroton
Omega
Rani
Valeyard
Black Guardian
White Guardian
Mentor
Shadow
Drax
Kroll
Kraal
Gell Guard
Magnus Greel
Megabyte
Mawdryn
Tereleptil
Sea Devil
Exillon
Drashig
Alpha Centauri
Dodo
Morbius
Styre
Vervoid
Bannermen
Buford
Bubble Shock
Cassandra
Cat Nun
Cheem
Clockwork Robot
Creature from the Pit
Crooked Man
Dream Crabs
Empty Child
Eternity Weave
Family of Blood
Gas Mask Zombie
Gelth
Hitler
Hoix
Holo Doctor
House
Hydroflax
Impossible Planet
Jagrafess
Kantrofarri
Kaston
Lazarus
Lilith
Lorna Bucket
Mantrid
Mara
Mestor
Minotaur
Mire
Moon
Nimon
Nitro 9
Odds
Prisoner Zero
Reapers
Ribbons
Roboform
Saturnyn
Scarecrow
Shansheeth
Silents
Skinwalker
Snowmen
Solomon
Sontaran
Spiridon
Star Whale
Teller
Tenza
The Beast
The Wire
Thomas Thomas
Toclafane
Tooth
Tritovore
Units of the Doctor
Vashta Nerada
Vespiform
Voord
Winder
Worm
Zarbi
Zygons
""", k="""
Kroton
Mestor
Tritovore
Voord
Zarbi
Winder
Bandril
Drashig
Exillon
Megabyte
Tereleptil
Buford
Holo Doctor
Jagrafess
Kaston
Mantrid
Nimon
Reapers
Ribbons
Shansheeth
Spiridon
"""),

    Q("fan-zelda", "Name a Legend of Zelda character", merge=True, d="""
Link
Zelda
Ganon
Ganondorf
Epona
Navi
Tatl
Tael
Midna
Fi
Impa
Tingle
Saria
Malon
Talon
Ingo
Darunia
Ruto
Nabooru
Sheik
Skull Kid
Vaati
Zant
Ghirahim
Demise
Groose
Hilda
Ravio
Yuga
Linebeck
Tetra
Daphnes Nohansen Hyrule
King of Red Lions
Medli
Makar
Beedle
Sidon
Yunobo
Riju
Paya
Purah
Robbie
Kass
Hestu
Kilton
Bokoblin
Moblin
Lizalfos
Lynel
Guardian
Chuchu
Keese
Octorok
Deku Baba
Peahat
Stalfos
Wizzrobe
Darknut
Iron Knuckle
Poe
Wolfos
Tektite
Leever
Guay
Deku Scrub
Business Scrub
Anju
Kafei
Cremia
Romani
Grog
Mutoh
Postman
Happy Mask Salesman
Dampé
Dampe
Mido
Fado
Rauru
Raru
Sahasrahla
Aginah
Flute Boy
Blind
Bomb Shop Guy
Cucco
Cucco Lady
Malon
Talon
Ingo
Carpenters
Guru-Guru
Gorons
Zoras
Rito
Koroks
Deku
Gerudo
Sheikah
Twili
Minish
Picori
Anouki
Yook
Yeti
Oocca
Sky Whale
Levias
Hylia
Faron
Eldin
Lanayru
Ordona
Din
Nayru
Farore
Great Deku Tree
Jabu-Jabu
Lord Jabu-Jabu
Queen Gohma
King Dodongo
Barinade
Phantom Ganon
Volvagia
Morpha
Bongo Bongo
Twinrova
Kotake
Koume
Odolwa
Goht
Gyorg
Twinmold
Ghirahim
The Imprisoned
Malladus
Cole
Byrne
Chancellor Cole
Stagnox
Fraaz
Phytops
Cragma
Skeldritch
Malladus
Demon Train
Bellum
Oshus
Ciela
Linebeck
Jolene
Zauz
Nyeve
Astrid
Baito
Beedle
Salvatore
Squid
Zunari
Mila
Maggie
Linda
Anton
Kamo
Minenko
Gummy
Kane
Gillian
Joel
Zill
Martha
Dampa
Doc Bandam
Fairy Queen
Great Fairies
""", k="""
Stagnox
Fraaz
Phytops
Cragma
Skeldritch
Bellum
Oshus
Ciela
Jolene
Zauz
Nyeve
Astrid
Baito
Minenko
Gummy
Kane
Gillian
Joel
Zill
Martha
Dampa
Doc Bandam
Anouki
Yook
Oocca
"""),

    Q("fan-dc2", "Name a DC villain", merge=True, d="""
Joker
Lex Luthor
Bane
Catwoman
Harley Quinn
Riddler
Penguin
Two-Face
Poison Ivy
Scarecrow
Ra's al Ghul
Talia al Ghul
Deathstroke
Doomsday
Darkseid
Brainiac
General Zod
Sinestro
Reverse-Flash
Captain Cold
Gorilla Grodd
Black Manta
Ocean Master
Cheetah
Ares
Circe
Giganta
Solomon Grundy
Killer Croc
Man-Bat
Clayface
Mr Freeze
Mad Hatter
Ventriloquist
Black Mask
Hush
Parasite
Metallo
Toyman
Bizarro
Livewire
Volcana
Titano
Atomic Skull
Riot
Zoom
Professor Zoom
Savitar
Godspeed
Black Flash
Golden Glider
Mirror Master
Weather Wizard
Heat Wave
Trickster
Pied Piper
Captain Boomerang
Deadshot
Killer Frost
Plastique
Multiplex
Mongul
Lobo
Despero
Starro
Kanjar Ro
Mister Mxyzptlk
Amazo
T O Morrow
Ivo
Professor Ivo
Felix Faust
Klarion
Wotan
Morgaine le Fey
Eclipso
Obsidian
Shadow Thief
Gentleman Ghost
Cavalier
Ten-Eyed Man
Penny Plunderer
Rainbow Raider
Humpty Dumpty
Polka-Dot Man
Film Freak
Kite Man
Condiment King
Calendar Man
Crazy Quilt
The Eraser
Magpie
Zsasz
Firefly
Killer Moth
Catman
Blockbuster
Tarantula
Lady Shiva
Bronze Tiger
Merlyn
Constantine Drakon
Prometheus
Owlman
Deathstorm
Power Ring
Johnny Quick
Superwoman
Grid
Mazahs
Anti-Monitor
Monitor
Nekron
Black Hand
Atrocitus
Larfleeze
Saint Walker
Indigo-1
Star Sapphire
Parallax
Ion
Sinestro Corps
Red Lantern
Orange Lantern
Blue Lantern
Indigo Tribe
Star Sapphires
Black Lantern
White Lantern
""", k="""
Ten-Eyed Man
Penny Plunderer
Rainbow Raider
Humpty Dumpty
Kite Man
Condiment King
The Eraser
Crazy Quilt
Film Freak
Grid
Mazahs
Johnny Quick
Power Ring
Professor Ivo
Kanjar Ro
Multiplex
"""),

    Q("fan-mario", "Name a Super Mario character", merge=True, d="""
Mario
Luigi
Peach
Bowser
Yoshi
Toad
Wario
Waluigi
Donkey Kong
Daisy
Rosalina
Toadette
Bowser Jr
Baby Mario
Baby Luigi
Baby Peach
Baby Daisy
Baby Rosalina
Kamek
Goomba
Koopa Troopa
Koopa Paratroopa
Shy Guy
Boo
Piranha Plant
Lakitu
Hammer Bro
Dry Bones
Birdo
Wart
Petey Piranha
King Boo
Diddy Kong
Dixie Kong
Cranky Kong
Funky Kong
Donkey Kong Jr
King K Rool
Kritter
Klump
Cappy
Tiara
Pauline
Plessie
Broodals
Topper
Hariet
Spewart
Rango
Madame Broode
Fawful
Cackletta
Elder Princess Shroob
Princess Shroob
Antasma
Dimentio
Count Bleck
Tippi
Nastasia
O'Chunks
Mimi
Mr L
Geno
Mallow
Smithy
Booster
Johnny Jones
Yaridovich
Croco
Belome
Culex
Monty Mole
Rocky Wrench
Spike
Buzzy Beetle
Spiny
Lakitu
Magikoopa
Koopa Kid
Boom Boom
Pom Pom
Reznor
Blargg
Chargin Chuck
Swoop
Thwomp
Whomp
Bob-omb
Bullet Bill
Chain Chomp
Cheep Cheep
Blooper
Urchin
Porcupuffer
Dragoneel
Fuzzy
Swooper
Boo Buddy
Big Boo
Dry Bowser
Metal Mario
Shadow Mario
Cosmic Mario
Bee Mario
Cat Mario
Tanooki Mario
Raccoon Mario
Fire Mario
Ice Mario
Propeller Mario
Cloud Mario
Boomerang Mario
Gold Mario
Silver Luigi
Platinum
Wario Man
Vampire Wario
Ashley
Red
Yellow
Blue
Green
Dribble
Spitz
Dr Crygor
Penny
Jimmy T
Mona
9-Volt
18-Volt
Kat
Ana
Orbulon
Mike
Fronk
Young Cricket
Master Mantis
Lulu
Cractus
Rudy
Captain Syrup
Golden Diva
Princess Shokora
Queen Merelda
Wario
""", k="""
Geno
Mallow
Smithy
Culex
Tippi
Nastasia
Antasma
Dimentio
Count Bleck
Princess Shroob
Elder Princess Shroob
Captain Syrup
Golden Diva
Princess Shokora
Queen Merelda
Lulu
Cractus
Rudy
Fronk
Orbulon
9-Volt
18-Volt
"""),

    Q("fan-40k", "Name something from Warhammer", merge=True, d="""
Space Marine
Ork
Eldar
Tyranid
Necron
Tau
Chaos
Imperial Guard
Astra Militarum
Inquisition
Emperor
Warboss
Dreadnought
Terminator
Thunderhawk
Bolter
Chainsword
Power armour
Servo skull
Adeptus Mechanicus
Hive World
Space Hulk
Waaagh
Khorne
Nurgle
Tzeentch
Slaanesh
Ultramarines
Blood Angels
Dark Angels
Space Wolves
Imperial Fists
White Scars
Raven Guard
Salamanders
Iron Hands
Black Templars
Grey Knights
Deathwatch
Crimson Fists
Blood Ravens
Marneus Calgar
Roboute Guilliman
Dante
Mephiston
Azrael
Logan Grimnar
Ragnar Blackmane
Bjorn
High Marshal Helbrecht
Kaldor Draigo
Castellan Crowe
Ghazghkull
Makari
Old One Eye
Swarmlord
Hive Tyrant
Eldrad
Yvraine
Lelith Hesperax
Abaddon
Horus
Fulgrim
Magnus
Mortarion
Angron
Lorgar
Perturabo
Alpharius
Konrad Curze
Sanguinius
Ferrus Manus
Jaghatai Khan
Rogal Dorn
Vulkan
Corax
Lion El Johnson
Leman Russ
Hive Fleet Behemoth
Hive Fleet Kraken
Hive Fleet Leviathan
Hormagaunt
Termagant
Genestealer
Carnifex
Trygon
Mawloc
Hive Crone
Ripper
Zoanthrope
Lictor
Tyranid Warrior
Broodlord
Necron Warrior
Immortal
Lychguard
Canoptek Scarab
Doom Scythe
Monolith
Nightbringer
Void Dragon
Deceiver
Szarekh
Trazyn
Orikan
Imotekh
Ork Boy
Nob
Gretchin
Squig
Deff Dread
Stompa
Trukk
Battlewagon
Lootas
Burnas
Stormboyz
Kommando
Meganob
Weirdboy
Painboy
Big Mek
Eldar Guardian
Wraithguard
Wraithlord
Avatar of Khaine
Farseer
Warlock
Howling Banshee
Dark Reaper
Fire Dragon
Swooping Hawk
Striking Scorpion
Harlequin
Solitaire
Ynnari
Drukhari
Archon
Incubi
Wyches
Haemonculus
Succubus
Tau Fire Warrior
Crisis Suit
Riptide
Stealth Suit
Kroot
Vespid
Ethereal
Commander Farsight
Shadowsun
Aun'Va
Dark Eldar
Chaos Space Marine
Noise Marine
Plague Marine
Berzerker
Rubric Marine
Thousand Sons
Death Guard
World Eaters
Emperor's Children
Word Bearers
Iron Warriors
Night Lords
Alpha Legion
Stormtrooper
Scout
Assault Marine
Devastator
Apothecary
Chaplain
Librarian
Techmarine
Sergeant
Captain
Chapter Master
Primarch
Custodes
Sisters of Battle
Adepta Sororitas
Acolyte
Inquisitor
Grey Knight
""", k="""
Makari
Old One Eye
Lukas the Trickster
Yvraine
Lelith Hesperax
Kaldor Draigo
Castellan Crowe
Szarekh
Trazyn
Orikan
Imotekh
Canoptek Scarab
Doom Scythe
Hive Crone
Mawloc
Broodlord
Solitaire
Ynnari
Aun'Va
Commander Farsight
"""),

    Q("fan-fallout", "Name something from Fallout", merge=True, d="""
Vault Boy
Brotherhood of Steel
NCR
Super Mutant
Ghoul
Deathclaw
Radscorpion
Power armour
Pip-Boy
Vault
Nuka-Cola
Bottle caps
RadAway
Stimpak
Laser rifle
Plasma rifle
Fat Man
Gatling laser
Settler
Raider
Enclave
Legion
Liberty Prime
Vault 101
Vault 111
Vault 76
Megaton
Diamond City
New Vegas
Goodsprings
Sanctuary Hills
Red Rocket
Concord
Capital Wasteland
Commonwealth
Mojave
Nick Valentine
Piper Wright
Preston Garvey
Codsworth
Dogmeat
Cait
MacCready
Curie
Hancock
Danse
Strong
Deacon
X6-88
Three Dog
Moira Brown
Jericho
Amata
Lucas Simms
Colin Moriarty
Mr House
Yes Man
Benny
Caesar
Vulpes Inculta
Joshua Graham
Ulysses
ED-E
Veronica Santangelo
Cass
Raul
Lily Bowen
Arcade Gannon
Boone
Rex
Marcus
Harold
The Master
Frank Horrigan
Killian Darkwater
Tandi
Aradesh
Seth
Ian
Duc
Tycho
Gizmo
Junktown
Hub
Necropolis
Boneyard
Shady Sands
Mariposa
Cathedral
Enclave Oil Rig
President Richardson
Colonel Autumn
Elder Lyons
Scribe Rothchild
Star Paladin Cross
Fawkes
Clover
Charon
Butch
Gob
Nova
Mister Burke
Tenpenny
Allistair Tenpenny
Eulogy Jones
Paradise Falls
Little Lamplight
Big Town
Arefu
Canterbury Commons
Oasis
Rivet City
Megaton
Girdershade
Andale
Grayditch
Agatha
Bryan Wilks
Nathan
Many-as-One
Mama Murphy
Sturges
Jun Long
Marcy Long
Preston
Piper
Nick
Cait
Curie
Hancock
Danse
Deacon
MacCready
X6-88
Strong
Dogmeat
Shaun
Father
Kellogg
Nora
Nate
Nick Valentine
Ellie Perkins
Vadim Bobrov
Yefim Bobrov
Scarlett
Daisy
Kent Connolly
Irma
DiMA
Kasumi Nakano
Kenji Nakano
Rei Nakano
Old Longfellow
Porter Gage
Mason
Shank
Dixie
Savoy
William Black
Nisha
Mags Black
Mason
Red Death
""", k="""
Nathan
Many-as-One
Girdershade
Andale
Grayditch
Agatha
Bryan Wilks
Ellie Perkins
Vadim Bobrov
Yefim Bobrov
Scarlett
Kent Connolly
Irma
DiMA
Kasumi Nakano
Kenji Nakano
Rei Nakano
Old Longfellow
Porter Gage
Mason
Shank
Dixie
Savoy
William Black
Nisha
Mags Black
Red Death
"""),

    Q("fan-terraria", "Name something from Terraria", merge=True, d="""
Guide
Merchant
Nurse
Demolitionist
Dryad
Arms Dealer
Tavernkeep
Zoologist
Goblin Tinkerer
Mechanic
Clothier
Wizard
Steampunker
Cyborg
Painter
Party Girl
Santa
Truffle
Pirate
Angler
Tax Collector
Dye Trader
Stylist
Witch Doctor
Princess
Traveling Merchant
Skeleton Merchant
Golfer
Bestiary
Eye of Cthulhu
Eater of Worlds
Brain of Cthulhu
Skeletron
Queen Bee
Wall of Flesh
The Twins
The Destroyer
Skeletron Prime
Plantera
Golem
Duke Fishron
Lunatic Cultist
Moon Lord
King Slime
Empress of Light
Queen Slime
Deerclops
Torch God
Copper
Iron
Silver
Gold
Demonite
Crimtane
Meteorite
Hellstone
Cobalt
Mythril
Adamantite
Hallowed
Chlorophyte
Shroomite
Spectre
Luminite
Fossil
Tin
Lead
Tungsten
Platinum
Crimstone
Ebonstone
Zenith
Terra Blade
Meowmere
Star Wrath
Last Prism
SDMG
Nebula Blaze
Vortex Beater
Phantasm
Daybreak
Solar Eruption
Terrarian
Star Cannon
Water Bolt
Demon Scythe
Magic Missile
Vilethorn
Space Gun
Minishark
Megashark
Sniper Rifle
Golden Shower
Rainbow Rod
Shadowbeam Staff
Inferno Fork
Magnet Sphere
Razorblade Typhoon
Bubble Gun
Flairon
Scourge of the Corruptor
Vampire Knives
Razorpine
Blizzard Staff
North Pole
Chain Gun
Jack o Lantern Launcher
Celebration
S.D.M.G.
Jungle
Corruption
Crimson
Hallow
Dungeon
Underworld
Floating Island
Jungle Temple
Snow
Desert
Mushroom Biome
Ocean
Space
Underground
Caverns
Sky
Aether
Shimmer
Meteor
Bee Hive
Living Tree
Pyramid
Oasis
Granite
Marble
Graveyard
Bedrock
Truffle Worm
Golden Carp
Cursed Man
Nymph
Tim
Rune Wizard
Doctor Bones
Mothron
Everscream
Santa-NK1
Pumpking
Ice Queen
Mourning Wood
Frost Queen
Goblin Army
Pirate Invasion
Solar Eclipse
Blood Moon
Slime Rain
Pumpkin Moon
Frost Moon
Martian Madness
Old One's Army
Lunar Events
Solar Pillar
Vortex Pillar
Nebula Pillar
Stardust Pillar
""", k="""
Torch God
Deerclops
Aether
Shimmer
Mothron
Everscream
Santa-NK1
Pumpking
Ice Queen
Mourning Wood
Truffle Worm
Golden Carp
Rune Wizard
Doctor Bones
Nymph
Blood Moon
Shimmer
"""),

    Q("fan-stardew", "Name a Stardew Valley character", merge=True, d="""
Abigail
Emily
Haley
Leah
Maru
Penny
Caroline
Jodi
Robin
Evelyn
Marnie
Pam
Clint
Demetrius
Wizard
Linus
Pierre
Willy
Shane
Harvey
Elliott
Sam
Sebastian
Alex
Gus
Krobus
Dwarf
Junimo
Mr Qi
Sandy
Leo
Birdie
Kent
Vincent
Jas
Gunther
Marlon
Gil
Morris
Mayor Lewis
Lewis
George
Evelyn
Elliot
Emily
Haley
Abigail
Leah
Maru
Penny
Sam
Sebastian
Alex
Shane
Harvey
Krobus
Dwarf
Linus
Wizard
Rasmodius
Marnie
Shane
Jas
Vincent
Kent
Jodi
Sam
Pam
Penny
Clint
Emily
Robin
Demetrius
Maru
Sebastian
Pierre
Caroline
Abigail
Evelyn
George
Alex
Haley
Leah
Elliott
Willy
Gunther
Marlon
Gil
Morris
Sandy
Emily
Bobbie
Mister Qi
Professor Snail
Birdie
Gourmand
Fector
Gunther
Racoon
Trash Bear
Junimo
Junimos
Krobus
Dwarf
Hat Mouse
Traveling Cart
Pig
Cow
Chicken
Duck
Rabbit
Goat
Sheep
Ostrich
Dinosaur
Slime
Horse
Cat
Dog
""", k="""
Professor Snail
Birdie
Gourmand
Fector
Trash Bear
Hat Mouse
Racoon
Mr Qi
Sandy
Leo
Kent
Jas
Vincent
Gunther
Marlon
Gil
"""),

    Q("fan-marvel2", "Name a Marvel villain", merge=True, d="""
Thanos
Loki
Ultron
Green Goblin
Doctor Octopus
Venom
Magneto
Red Skull
Mysterio
Killmonger
Hela
Ronan
Malekith
Ego
Vulture
Ebony Maw
Proxima Midnight
Cull Obsidian
Corvus Glaive
Kang
Galactus
Doctor Doom
Apocalypse
Sabretooth
Mystique
Juggernaut
Kingpin
Bullseye
Dormammu
Baron Zemo
Crossbones
Whiplash
Abomination
The Leader
Red Hulk
Enchantress
Skurge
Executioner
Agatha Harkness
Nightmare
Mephisto
Sandman
Electro
Rhino
Scorpion
Shocker
Kraven
Chameleon
Hobgoblin
Demogoblin
Carnage
Scream
Toxin
Hybrid
Jackal
Vermin
Swarm
Morbius
Lizard
Stegron
Grizzly
Tarantula
Puma
Prowler
Tombstone
Hammerhead
Owl
Silvermane
Mister Negative
Martin Li
Screwball
Taskmaster
Ghost
Black Ant
Whirlwind
Living Laser
Grey Gargoyle
Mole Man
Puppet Master
Wizard
Trapster
Diablo
Mad Thinker
Red Ghost
Super-Adaptoid
MODOK
AIM
Hydra
Red Skull
Arnim Zola
Baron Strucker
Madame Hydra
Viper
Crossbones
Sin
Zola
Grim Reaper
Graviton
Absorbing Man
Titania
Wrecker
Thunderball
Piledriver
Bulldozer
Klaw
Man-Ape
White Gorilla
Killmonger
N'Jadaka
Ulysses Klaue
Wenwu
Xu Wenwu
Trevor Slattery
Aldrich Killian
Justin Hammer
Ivan Vanko
Obadiah Stane
Sonny Burch
Yellowjacket
Darren Cross
Ghost
Yon-Rogg
Ronan
Korath
Nebula
Proxima
Glaive
Supergiant
Black Dwarf
Thane
Annihilus
Blastaar
Korvac
Immortus
Rama Tut
Molecule Man
Beyonder
Living Tribunal
Oblivion
In-Betweener
Master Order
Lord Chaos
""", k="""
In-Betweener
Master Order
Lord Chaos
Molecule Man
Blaastar
Supergiant
Thunderball
Piledriver
Bulldozer
Wrecker
Screwball
Stegron
Grizzly
Vermin
Demogoblin
Hybrid
Toxin
Mister Negative
"""),

    Q("fan-skyrim", "Name a Skyrim character or place", merge=True, d="""
Dragonborn
Alduin
Lydia
Aela
Farkas
Vilkas
Kodlak
Ulfric Stormcloak
General Tullius
Paarthurnax
Miraak
Serana
Cicero
Astrid
Nazeem
Whiterun
Solitude
Windhelm
Riften
Markarth
Falkreath
Dawnstar
Winterhold
Morthal
Riverwood
Bleak Falls Barrow
High Hrothgar
Throat of the World
Jarl Balgruuf
Jarl Elisif
Galmar Stone-Fist
Legate Rikke
Belethor
Arcadia
Farenga
Aventus Aretino
Grelod the Kind
Brunwulf
Sapphire
Brynjolf
Delvin Mallory
Vex
Maven Black-Briar
Esbern
Delphine
Arngeir
Borri
Wulfgar
Einar
Master Neloth
Hermaeus Mora
Sheogorath
Clavicus Vile
Boethiah
Mehrunes Dagon
Molag Bal
Namira
Nocturnal
Peryite
Azura
Hircine
Malacath
Meridia
Mephala
Jyggalag
Sanguine
Vaermina
Blackreach
Soul Cairn
Apocrypha
Skuldafn
Sovngarde
Dragonsreach
College of Winterhold
Thieves Guild
Dark Brotherhood
Companions
Bards College
Forsworn
Falmer
Dwemer
Chaurus
Draugr
Snow Elf
Snow Prince
Arch-Curate Vyrthur
Valerica
Harkon
Knight-Paladin Gelebor
Isran
Gunmar
Celann
Durak
Florentius
Sorine
Aranea
Erandur
Marcurio
J'zargo
Brelyna
Onmund
Tolfdir
Urag gro-Shub
Savos Aren
Ancano
Colette
Drevis
Faralda
Aicantar
Niruin
Rune
Etienne
Rune
Ravyn
Thrynn
Cynric
Garthar
Sapphire
Shadr
Haelga
Bolli
Hofgrir
Nivenor
Brynjolf
Mercer Frey
Karliah
Gallus
Enthir
Tonilia
Vipir
Dirge
Bersi Honey-Hand
Maul
Brand-Shei
Keerava
Talvur
Athel Newberry
Aerin
Aventus
Fura
Svari
Roggvir
Viola Giordano
Niranye
Torbjorn Shatter-Shield
Nilsine
Tova
Adelaisa
Sofie
Blaise
Lucia
Alesan
""", k="""
Niruin
Ravyn
Thrynn
Cynric
Garthar
Dirge
Vipir
Talvur
Aerin
Fura
Svari
Nilsine
Alesan
Blaise
Sofie
Shadr
"""),

    Q("fan-hollowknight", "Name a Hollow Knight character", merge=True, d="""
The Knight
Hornet
The Hollow Knight
The Radiance
Grimm
Zote
Quirrel
Cornifer
Ismelda
Sly
Salubra
Leg Eater
Divine
Bretta
Myla
Elderbug
Cloth
Tiso
Zote the Mighty
Little Ghost
The Pale King
White Lady
Herrah
Lurien
Monomon
Mantis Lords
Dung Defender
Soul Master
Broken Vessel
Watcher Knights
Nosk
Crystal Guardian
Uumuu
Traitor Lord
Hive Knight
Grey Prince Zote
Nightmare King Grimm
Pure Vessel
Sisters of Battle
Paintmaster Sheo
Nailsmith
Vengefly King
Gruzz Mother
False Knight
Hornet Sentinel
Lost Kin
Soul Tyrant
White Defender
Failed Champion
Enraged Guardian
Grimmkin
Grimmchild
Weaver
Vessel
Sibling
Shade
Dirtmouth
Forgotten Crossroads
Greenpath
Fungal Wastes
City of Tears
Deepnest
Ancient Basin
Kingdom's Edge
Queen's Gardens
Resting Grounds
Crystal Peak
Howling Cliffs
Royal Waterways
Fog Canyon
Hive
Resting Grounds
Godhome
White Palace
Path of Pain
Black Egg Temple
Blue Lake
Mantis Village
Colosseum of Fools
Pleasure House
Teacher's Archives
Soul Sanctum
Beast's Den
Distant Village
Mask Maker
Snail Shaman
Seer
Emilitia
Millibelle
Confessor Jiji
Steel Soul Jinn
Tuk
Willoh
Mister Mushroom
Poggy
Grimmsteed
Brumm
Nymm
Eternal Emilitia
Bardoon
Maskfly
Aluba
Belfly
Crawlid
Vengefly
Husk
Charged Lumafly
Ambloom
Fungling
Fungoon
Shrumal
Spore Zombie
Mossfly
Obble
Moss Knight
Moss Charger
Gulka
Spiny Husk
Elder Hu
Galien
Markoth
Marmu
No Eyes
Xero
Gorb
Oro
Mato
Sheo
Sly
Paintmaster
Nailmaster
Vengefly King
Massive Moss Charger
Hornet Protector
Flukemarm
Dung Defender
Soul Warrior
Brooding Mawlek
Crystal Guardian
Enraged Guardian
Mantis Lords
Nosk
Dung Defender
Hollow Knight
Radiance
Absolute Radiance
Any Radiance
Pure Vessel
Nightmare King Grimm
Troupe Master Grimm
Zote
Grey Prince Zote
Broken Vessel
Soul Master
Watcher Knights
Uumuu
Traitor Lord
Hive Knight
Gruzz Mother
Vengefly King
False Knight
Failed Champion
Hornet
Hornet Sentinel
Sisters of Battle
""", k="""
Maskfly
Aluba
Belfly
Crawlid
Ambloom
Fungling
Fungoon
Shrumal
Spore Zombie
Mossfly
Obble
Moss Charger
Gulka
Spiny Husk
Elder Hu
Galien
Markoth
Marmu
No Eyes
Xero
Gorb
Brumm
Nymm
Bardoon
Willoh
Tuk
Millibelle
Jiji
Steel Soul Jinn
"""),

    Q("fan-twd", "Name a Walking Dead character", merge=True, d="""
Rick Grimes
Daryl Dixon
Michonne
Carol Peletier
Glenn Rhee
Maggie Greene
Hershel Greene
Carl Grimes
Lori Grimes
Shane Walsh
Andrea
Dale
T-Dog
Negan
Ezekiel
Morgan Jones
Abraham Ford
Rosita Espinosa
Eugene Porter
Sasha Williams
Tyreese
Beth Greene
Judith Grimes
Gabriel Stokes
Aaron
Jesus
Alpha
Beta
Lydia
The Governor
Merle Dixon
Dwight
Sherry
Simon
Gareth
Gregory
Deanna Monroe
Reg Monroe
Spencer Monroe
Aiden Monroe
Jessie Anderson
Ron Anderson
Sam Anderson
Pete Anderson
Otis
Patricia
Jimmy
Jacqui
Sophia Peletier
Ed Peletier
Amy
Jim
Morales
Annette
Shawn Greene
Oscar
Axel
Andrew
Tomas
Big Tiny
Connie
Kelly
Magna
Yumiko
Luke
Alden
Siddiq
Enid
Tara Chambler
Denise Cloyd
Noah
Bob Stookey
Zach
Patrick
Lizzie Samuels
Mika Samuels
Dante
Mary
Virginia
Pamela Milton
Sebastian Milton
Lance Hornsby
Mercer
Tomichi Okumura
Princess
Elijah
Hershel Rhee
RJ Grimes
Coral
Oscar
Tobin
Eric
Francine
Anna
Scott
Nicholas
Aiden
Glenn
Hershel
Tyreese
Bob
Beth
Sasha
Abraham
Glenn
Carl
Rick
Michonne
Daryl
Maggie
Carol
Ezekiel
Yumiko
Magna
Connie
Kelly
Luke
Alden
Gabriel
Aaron
Negan
Lydia
Beta
Alpha
Governor
Hershel
Sophia
Lori
Shane
Dale
Andrea
Merle
T-Dog
""", k="""
Tomichi Okumura
Pamela Milton
Lance Hornsby
Sebastian Milton
Big Tiny
Tomas
Annette
Nicholas
Francine
Eric
Tobin
Scott
Anna
Oscar
Siddiq
Denise Cloyd
"""),

    Q("fan-darksouls", "Name a Dark Souls or Elden Ring character", merge=True, d="""
Solaire
Artorias
Ornstein
Smough
Gwyn
Gwyndolin
Seath
Sif
Patches
Siegmeyer
Siegward
Andre
Kaathe
Frampt
Havel
Lautrec
Manus
Nito
Witch of Izalith
Bed of Chaos
Kalameet
Ciaran
Gough
Malenia
Radahn
Ranni
Melina
Godrick
Rennala
Morgott
Mohg
Radagon
Marika
Rykard
Fire Giant
Placidusax
Godfrey
Gideon Ofnir
Blaidd
Roderika
Fia
Rogier
Boc
Nepheli Loux
Alexander
Yhorm
Aldrich
Abyss Watchers
Lothric
Lorian
Soul of Cinder
Nameless King
Pontiff Sulyvahn
Dancer of the Boreal Valley
Vordt
Iudex Gundyr
Champion Gundyr
Oceiros
Filianore
Gael
Sister Friede
Demon Prince
Midir
Vendrick
Nashandra
Ancient Dragon
Fume Knight
Sir Alonne
Ivory King
Burnt Ivory King
Aldia
Lucatiel
Benhart
Creighton
Pate
Old King Allant
False King Allant
Dragon God
Tower Knight
Penetrator
Old Monk
Storm King
Flamelurker
Fool's Idol
Adjudicator
Armored Spider
Leechmonger
Dirty Colossus
Maiden Astraea
Garl Vinland
Maneater
Old Hero
Phalanx
Tower of Latria
Valley of Defilement
Boleteria
Stonefang
Shrine of Storms
Nexus
Maiden in Black
Blacksmith Boldwin
Stockpile Thomas
Dregling
Mephistopheles
Yurt
Satsuki
Biorr
Ostrava
Frampt
Kaathe
Ingward
Laurentius
Quelana
Griggs
Logan
Rickert
Domhnall
Shiva
Crestfallen Warrior
Crestfallen Knight
Oscar of Astora
Anastacia
Petrus
Rhea
Vince
Nico
Oswald
Absolution
Velka
Darkstalker Kaathe
Gwynevere
Frampt
Gwynevere
Nito
Pinwheel
Tomb of Giants
New Londo
Blighttown
Anor Londo
Firelink Shrine
Undead Burg
Undead Parish
Darkroot Garden
Catacombs
Sen's Fortress
Painted World
Oolacile
Ash Lake
Kiln of the First Flame
Ashen One
Chosen Undead
Bearer of the Curse
Tarnished
Finger Maiden
Ranni the Witch
Renna
Iji
Seluvis
Sellen
Miriel
Gurranq
D
Roderika
Hewg
Kale
Merchant
Nomadic Merchant
Melina
Torrent
Miquella
Godwyn
Rykard
Tanith
Diallos
Jar Bairn
Irina
Edgar
Yura
Shabriri
Hyetta
Vargram
Okina
Bernahl
Vyke
Lansseax
Fortissax
Gransax
Greyoll
Borealis
Ekzykes
Theodorix
""", k="""
Mephistopheles
Yurt
Satsuki
Biorr
Ostrava
Griggs
Rickert
Domhnall
Shiva
Crestfallen Warrior
Oscar of Astora
Anastacia
Petrus
Rhea
Vince
Nico
Oswald
Velka
Vargram
Okina
Bernahl
Vyke
Lansseax
Fortissax
Gransax
Greyoll
Borealis
Ekzykes
Theodorix
Jar Bairn
Diallos
"""),

    Q("fan-tolkien2", "Name a place in Middle-earth", merge=True, d="""
The Shire
Mordor
Gondor
Rohan
Rivendell
Minas Tirith
Bag End
Isengard
Helm's Deep
Moria
Lothlorien
Fangorn
Bree
Erebor
Mirkwood
Mount Doom
Edoras
Osgiliath
Cirith Ungol
Barad-dur
Weathertop
Bucklebury
Hobbiton
Bywater
Michel Delving
Tuckborough
Crickhollow
Brandy Hall
Frogmorton
Stock
Woodhall
Willowbottom
Deephallow
Standelf
Rushey
Hardbottle
Needlehole
Oatbarton
Dwaling
Scary
Quarry
Brokenborings
Khazad-dum
Caras Galadhon
Cerin Amroth
Mirrormere
Durin's Stone
Mines of Moria
Waters of Nimrodel
Silverlode
Anduin
Celebrant
Dimrill Dale
Azanulbizar
Zirakzigil
Celebdil
Fanuidhol
Tharbad
Dunland
Enedwaith
Eregion
Hollin
Imladris
Trollshaws
Swanfleet
Eryn Vorn
Druwaith Iaur
Pelargir
Ethir Anduin
Lossarnach
Lebennin
Lamedon
Belfalas
Dol Amroth
Anfalas
Langstrand
Erech
Paths of the Dead
Rath Dinen
Blackroot Vale
Morthond
Nindalf
Wetwang
Dead Marshes
Dagorlad
Brown Lands
Emyn Muil
Argonath
Rauros
Falls of Rauros
Amon Hen
Amon Lhaw
Nen Hithoel
Tol Brandir
Barrow-downs
Old Forest
Tom Bombadil's house
Withywindle
Bamfurlong
Magdalen
Girdley Island
High Hay
Buckland
Brandywine
Sarn Ford
Michel Delving
Tookland
Northfarthing
Southfarthing
Eastfarthing
Westfarthing
Brockenborings
Tuckborough
Hardbottle
Longbottom
Pincup
Willowbottom
Budgeford
Overhill
Hobbiton Hill
Bagshot Row
Number 3 Bagshot Row
Sandyman's Mill
Green Dragon
Ivy Bush
Golden Perch
Floating Log
Prancing Pony
Forsaken Inn
Last Bridge
Weather Hills
Midgewater Marshes
Rushock Bog
Eregion
Glanduin
Swanfleet
Nîn-in-Eilph
Imladris
Rivendell
Ford of Bruinen
Trollshaws
Ettenmoors
Coldfells
Hoarwell
Loudwater
Mitheithel
Bruinen
Gwingloth
Gap of Rohan
Dunharrow
Edoras
Meduseld
Helm's Deep
Hornburg
Deeping Wall
Deeping Coomb
Path of the Forgotten
White Mountains
Ered Nimrais
Firienfeld
Amon Din
Minas Tirith
Pelennor Fields
Rammas Echor
Osgiliath
Minas Morgul
Cirith Ungol
Shelob's Lair
Morgul Vale
Ithilien
Henneth Annun
Emyn Arnen
Ephel Duath
Morannon
Black Gate
Udun
Gorgoroth
Barad-dur
Mount Doom
Orodruin
Sammath Naur
Nurn
Lithlad
Sea of Nurnen
""", k="""
Nurn
Lithlad
Sea of Nurnen
Sammath Naur
Orodruin
Ephel Duath
Emyn Arnen
Henneth Annun
Rammas Echor
Amon Din
Firienfeld
Deeping Coomb
Path of the Forgotten
Gwingloth
Ford of Bruinen
Midgewater Marshes
Rushock Bog
Sandyman's Mill
Golden Perch
Ivy Bush
Floating Log
Brockenborings
Pincup
Budgeford
Northfarthing
Southfarthing
"""),

    Q("fan-bleach", "Name a Bleach character", merge=True, d="""
Ichigo Kurosaki
Rukia Kuchiki
Orihime Inoue
Uryu Ishida
Yasutora Sado
Chad
Renji Abarai
Byakuya Kuchiki
Kenpachi Zaraki
Toshiro Hitsugaya
Sosuke Aizen
Gin Ichimaru
Kaname Tosen
Yoruichi Shihoin
Kisuke Urahara
Yachiru Kusajishi
Rangiku Matsumoto
Momo Hinamori
Izuru Kira
Shuhei Hisagi
Ikkaku Madarame
Yumichika Ayasegawa
Grimmjow
Ulquiorra
Nnoitra
Szayelaporro
Aaroniero
Tier Harribel
Baraggan
Starrk
Yammy
Wonderweiss
Nel
Neliel
Dondochakka
Pesche
Shunsui Kyoraku
Jushiro Ukitake
Genryusai Yamamoto
Sajin Komamura
Mayuri Kurotsuchi
Retsu Unohana
Soifon
Sui-Feng
Tetsuzaemon Iba
Nanao Ise
Nemu Kurotsuchi
Yachiru Unohana
Isshin Kurosaki
Masaki Kurosaki
Karin Kurosaki
Yuzu Kurosaki
Kugo Ginjo
Shukuro Tsukishima
Bazz-B
As Nodt
Bambietta
Cang Du
Mask De Masculine
Quilge Opie
Robert Accutrone
NaNaNa Najahkoop
Candice Catnipp
Gremmy Thoumeaux
Lille Barro
Gerard Valkyrie
Pernida
Askin Nakk Le Vaar
Jugram Haschwalth
Kaien Shiba
Miyako Shiba
Ganju Shiba
Kukaku Shiba
Sora Inoue
Tatsuki Arisawa
Keigo Asano
Mizuiro Kojima
Chizuru Honsho
Mahana Natsui
Ryo Kunieda
Yukio Hans Vorarlberna
Riruka Dokugamine
Moe Shishigawara
Hollow
Arrancar
Shinigami
Soul Reaper
Quincy
Vizard
Bount
Fullbringer
Mod Soul
Zanpakuto
Bankai
Shikai
Hollowfication
Resurreccion
Segunda Etapa
Kurotsuchi
Uryu
Ryuken Ishida
Soken Ishida
Kanae Ishida
Zangetsu
Kenpachi
Nozarashi
Rangiku
Haineko
Byakuya's Senbonzakura
Senbonzakura
Zabimaru
Hyorinmaru
Kazeshini
Wabisuke
Suzumebachi
Ashisogi Jizo
Minazuki
Sode no Shirayuki
Benihime
Kyouka Suigetsu
Shinso
Sakanade
Katen Kyokotsu
Sogyo no Kotowari
Ryujin Jakka
Zanka no Tachi
Tensa Zangetsu
Hollow Ichigo
White
Zangetsu
Old Man Zangetsu
Muramasa
Koga Kuchiki
Ashido Kanō
Ashido Kano
Rurichiyo
Ryusei Kenzaki
Kenryu
Enryu
Lurichiyo
Shusuke Amagai
Makoto Kibune
Hanataro Yamada
Yachiru
Kiyone Kotetsu
Sentaro Kotetsu
Isane Kotetsu
Unohana
Tessai Tsukabishi
Ururu Tsumugiya
Jinta Hanakari
Karin
Yuzu
Don Kanoji
Kagine
Ikumi Unagiya
""", k="""
Ashido Kanō
Rurichiyo
Ryusei Kenzaki
Kenryu
Enryu
Shusuke Amagai
Makoto Kibune
Kiyone Kotetsu
Sentaro Kotetsu
Hanataro Yamada
Kagine
Ikumi Unagiya
Don Kanoji
Muramasa
Koga Kuchiki
Soken Ishida
Kanae Ishida
Zabimaru
Kazeshini
Wabisuke
Suzumebachi
Ashisogi Jizo
Minazuki
Sode no Shirayuki
"""),

    Q("fan-pokemon2", "Name a legendary or mythical Pokémon", merge=True, d="""
Mewtwo
Mew
Articuno
Zapdos
Moltres
Raikou
Entei
Suicune
Lugia
Ho-Oh
Celebi
Regirock
Regice
Registeel
Latias
Latios
Kyogre
Groudon
Rayquaza
Jirachi
Deoxys
Uxie
Mesprit
Azelf
Dialga
Palkia
Heatran
Regigigas
Giratina
Cresselia
Phione
Manaphy
Darkrai
Shaymin
Arceus
Victini
Cobalion
Terrakion
Virizion
Tornadus
Thundurus
Reshiram
Zekrom
Landorus
Kyurem
Keldeo
Meloetta
Genesect
Xerneas
Yveltal
Zygarde
Diancie
Hoopa
Volcanion
Tapu Koko
Tapu Lele
Tapu Bulu
Tapu Fini
Solgaleo
Lunala
Necrozma
Cosmog
Cosmoem
Magearna
Marshadow
Zeraora
Meltan
Melmetal
Zacian
Zamazenta
Eternatus
Kubfu
Urshifu
Zarude
Regieleki
Regidrago
Glastrier
Spectrier
Calyrex
Enamorus
Koraidon
Miraidon
Ogerpon
Terapagos
Pecharunt
Wo-Chien
Chien-Pao
Ting-Lu
Chi-Yu
Walking Wake
Iron Leaves
Gouging Fire
Raging Bolt
Iron Boulder
Iron Crown
Okidogi
Munkidori
Fezandipiti
Great Tusk
Scream Tail
Brute Bonnet
Flutter Mane
Slither Wing
Sandy Shocks
Iron Treads
Iron Bundle
Iron Hands
Iron Jugulis
Iron Moth
Iron Thorns
Roaring Moon
Iron Valiant
Azurill
Marill
Azumarill
Smeargle
Ditto
Togepi
Pichu
Cleffa
Igglybuff
Smoochum
Elekid
Magby
Tyrogue
Mime Jr
Bonsly
Munchlax
Riolu
Mantyke
Wynaut
Happiny
Chingling
Budew
Toxel
Arctozolt
Dracozolt
Dracovish
Arctovish
Type Null
Silvally
Poipole
Naganadel
Stakataka
Blacephalon
Buzzwole
Pheromosa
Xurkitree
Celesteela
Kartana
Guzzlord
Nihilego
Feebas
Milotic
Rotom
Spiritomb
Hippopotas
Shieldon
Cranidos
Aerodactyl
Omanyte
Kabuto
Lileep
Anorith
Tirtouga
Archen
Amaura
Tyrunt
""", k="""
Wo-Chien
Chien-Pao
Ting-Lu
Chi-Yu
Okidogi
Munkidori
Fezandipiti
Gouging Fire
Raging Bolt
Iron Boulder
Iron Crown
Naganadel
Stakataka
Blacephalon
Buzzwole
Pheromosa
Xurkitree
Celesteela
Kartana
Guzzlord
Nihilego
Type Null
Silvally
Arctozolt
Dracozolt
Dracovish
Arctovish
Pecharunt
"""),

    Q("fan-animalcrossing", "Name an Animal Crossing character", merge=True, d="""
Tom Nook
Isabelle
Villager
Timmy
Tommy
K.K. Slider
Mabel
Sable
Label
Blathers
Celeste
Brewster
Redd
Gulliver
Harvey
Kicks
Saharah
Reese
Cyrus
Lottie
Digby
Rover
Resetti
Don Resetti
Zipper
Jack
Jingle
Franklin
Pave
Nat
Chip
Joan
Katrina
Phineas
Pelly
Phyllis
Pete
Copper
Booker
Apollo
Bob
Marshal
Raymond
Stitches
Ankha
Merengue
Judy
Lolly
Ketchup
Zucker
Marina
Octavian
Lucky
Coco
Pietro
Dom
Sherb
Beau
Diana
Fauna
Goldie
Daisy
Cherry
Fang
Whitney
Skye
Chief
Wolfgang
Apple
Flurry
Hamlet
Clay
Mint
Poppy
Static
Rolf
Tybalt
Bangle
Rex
Elvis
Hopper
Cube
Biskit
Portia
Shep
Cookie
Butch
Kapp'n
Grams
Leilani
Leila
Tortimer
Shrunk
Frillard
Harriet
Luna
Wisp
Serena
Farley
Blanca
Penny
Rilla
Chelsea
Marty
Toby
Epona
W. Link
Ganon
Inkwell
Felyne
Cece
Viche
Medli
Wolf Link
Biff
Poncho
Kid Cat
Rudy
Ribbot
Rosie
Felicity
Lolly
Kiki
Mitzi
Tabby
Purrl
Moe
Kabuki
Tom
Punchy
Bob
Rover
Raymond
Marshal
Julian
Colton
Roscoe
Buck
Victoria
Savannah
Annalise
Elmer
Cleo
Peaches
Buck
Bree
Sylvana
Cally
Caroline
Marshal
Sally
Hazel
Poppy
Sheldon
Nibbles
Static
Rodeo
Cobb
Rasher
Truffles
Spork
Chops
Avery
Buzz
Apollo
Amelia
Pierce
Frank
Keaton
Quinn
Celia
Plucky
Egbert
Goose
Broffina
Ken
Chicken
Knox
Sterling
Drift
Tad
Lily
Puddles
Ribbot
Camofrog
Croque
Diva
Frobert
Gigi
Huck
Jambette
Jeremiah
Prince
Raddle
Richmond
Wart Jr
Cousteau
Gaston
Genji
Snake
Sprocket
Tank
Rhonda
Stu
Tia
Margie
Axel
Bertha
Bitty
Ella
Eloise
Margie
Opal
Paolo
Axel
Big Top
Dizzy
Ellie
Rex
Cyd
Tucker
Rex
Drago
Alli
Alfonso
Boots
Del
Gayle
Sly
Tortimer
Franklin
Jingle
Nat
Chip
Pete
Copper
Booker
Harriet
Luna
Katie
Kaitlin
Don
Emil
Chip
Nat
Wendell
Saharah
Redd
Crazy Redd
Gracie
Kicks
Label
Mabel
Sable
Tom Nook
Timmy
Tommy
Reese
Cyrus
Leif
Digby
Isabelle
Lottie
K.K.
""", k="""
Walker
Walt
Wart Jr
Raddle
Richmond
Bitty
Ella
Tia
Margie
Opal
Paolo
Big Top
Cyd
Tucker
Drago
Alfonso
Boots
Del
Gayle
Sly
Kaitlin
Emil
Wendell
Frillard
Serena
Farley
Grams
Leilani
Leila
"""),

    Q("fan-eyes", "Name something in Among Us or party games", merge=True, d="""
Impostor
Crewmate
Emergency meeting
Vent
Sabotage
Task
Skeld
Polus
Mira HQ
Airship
Fungle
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
Storage
Engine
Reactor room
Navigation
Shields
Weapons
Upper Engine
Lower Engine
Electrical
Ghost
Eject
Pet
Mini crewmate
Hat
Skin
Visor
Colour
Sus
Self report
Fake task
Double kill
Morph
Shapeshift
Guardian Angel
Engineer
Scientist
Jester
Sheriff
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
Dumb Ways to Die
Mafia
Spyfall
Wink Murder
Murder Mystery
Escape Room
Jackbox
Fibbage
Quiplash
Drawful
Trivia Murder Party
You Don't Know Jack
Mario Party
Party Quiz
Quiz Night
Pub Quiz
""", k="""
Spyfall
Wink Murder
Fibbage
Quiplash
Drawful
Trivia Murder Party
You Don't Know Jack
Dumb Ways to Die
Heads Up
Secret Hitler
"""),
]
