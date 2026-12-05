from .util import Q, R

# Fandom prompts. Everything here is name-a-thing, so the answer lists are big.
BANKS = [
    Q("fan-harrypotter", "Name a Harry Potter character",
      p="""Harry Potter|Harry
Ron Weasley|Ron
Hermione Granger|Hermione
Dumbledore|Albus Dumbledore
Voldemort|Tom Riddle|Lord Voldemort
Snape|Severus Snape
Hagrid|Rubeus Hagrid
Draco Malfoy|Draco
Dobby
Sirius Black|Sirius
McGonagall|Minerva McGonagall
Fred Weasley
George Weasley
Ginny Weasley|Ginny
Neville Longbottom|Neville
Luna Lovegood|Luna
Bellatrix Lestrange|Bellatrix
Dudley Dursley|Dudley
Vernon Dursley|Vernon
Petunia Dursley|Petunia
Molly Weasley|Molly
Arthur Weasley|Arthur
Percy Weasley|Percy
Bill Weasley|Bill
Charlie Weasley|Charlie
Lucius Malfoy|Lucius
Narcissa Malfoy|Narcissa
Cho Chang|Cho
Cedric Diggory|Cedric
Mad-Eye Moody|Alastor Moody
Professor Sprout|Pomona Sprout
Flitwick|Filius Flitwick
Professor Trelawney|Sybill Trelawney
Professor Lupin|Remus Lupin|Lupin
Wormtail|Peter Pettigrew|Pettigrew
Dolores Umbridge|Umbridge
Cornelius Fudge|Fudge
Kingsley Shacklebolt|Kingsley
Tonks|Nymphadora Tonks
Madam Pomfrey|Poppy Pomfrey
Argus Filch|Filch
Mrs Norris|Norris
Griphook
Ollivander|Garrick Ollivander
Moaning Myrtle|Myrtle
Nearly Headless Nick|Nick
Fat Friar
Bloody Baron
Peeves
Crookshanks
Scabbers
Hedwig
Errol
Pigwidgeon
Fawkes
Buckbeak
Aragog
Norbert
Trevor
Nagini
Fluffy
""",
      t="""Professor Quirrell|Quirinus Quirrell
Gilderoy Lockhart|Lockhart
Horace Slughorn|Slughorn
Madam Hooch|Rolanda Hooch
Madam Pince
Professor Binns
Professor Vector
Professor Sinistra
Professor Grubbly-Plank
Firenze
Bane
Ronan
Magorian
Firenze
Sanguini
Winky
Kreacher
Hokey
Dobby
Griphook
Ragnok
Bill Weasley
Fleur Delacour|Fleur
Gabrielle Delacour
Viktor Krum|Krum
Igor Karkaroff|Karkaroff
Olympe Maxime|Madame Maxime
Barty Crouch Sr|Bartemius Crouch
Barty Crouch Jr|Barty Crouch
Bertha Jorkins
Frank Bryce
Rita Skeeter|Skeeter
Xenophilius Lovegood
Luna Lovegood
Dean Thomas
Seamus Finnigan|Seamus
Neville Longbottom
Parvati Patil
Padma Patil
Lavender Brown
Katie Bell
Angelina Johnson
Alicia Spinnet
Oliver Wood
Marcus Flint
Terry Boot
Michael Corner
Anthony Goldstein
Ernie Macmillan
Hannah Abbott
Susan Bones
Zacharias Smith
Justin Finch-Fletchley
Colin Creevey
Dennis Creevey
Lee Jordan
Cormac McLaggen
Romilda Vane
""",
      s="""Ted Tonks
Andromeda Tonks
Nymphadora Tonks
Regulus Black
Alphard Black
Walburga Black
Orion Black
Cygnus Black
Druella Black
Pollux Black
Irma Crabbe
Abraxas Malfoy
Aunt Marge|Marjorie Dursley
Ripper
Piers Polkiss
Dedalus Diggle
Hestia Jones
Sturgis Podmore
Emmeline Vance
Elphias Doge
Arabella Figg|Mrs Figg
Mundungus Fletcher
Bathilda Bagshot
Gellert Grindelwald|Grindelwald
Ariana Dumbledore
Aberforth Dumbledore
Kendra Dumbledore
Percival Dumbledore
Honoria
Ariana
Gellert
Bathilda
Godric Gryffindor|Godric
Salazar Slytherin|Salazar
Rowena Ravenclaw|Rowena
Helga Hufflepuff|Helga
Peeves
The Grey Lady|Helena Ravenclaw
The Bloody Baron
The Fat Friar
The Fat Lady
Sir Cadogan
Everard
Dilys Derwent
Phineas Nigellus
Armando Dippet
Dexter Fortescue
Edgar Bones
Caradoc Dearborn
Benjy Fenwick
Marlene McKinnon
Dorcas Meadowes
Fabian Prewett
Gideon Prewett
""",
      r="""Dirk Cresswell
Reg Cattermole
Mary Cattermole
Mary Macdonald
Mafalda Hopkirk
Albert Runcorn
Pius Thicknesse
Yaxley
Corban Yaxley|Yaxley
Alecto Carrow
Amycus Carrow
Antonin Dolohov
Thorfinn Rowle
Lestrange
Rabastan Lestrange
Rodolphus Lestrange
Augustus Rookwood
Walden Macnair
Avery
Nott
Mulciber
Evan Rosier
Evan
Wilkes
Rosier
Travers
Selwyn
Jugson
Gibbon
Amycus
Alecto
Fenrir Greyback|Greyback
Scabior
Stanley Shunpike|Stan Shunpike
Ernie Prang
Tom the barman
Madam Rosmerta
Aberforth
Borgin
Borkin
Hepzibah Smith
Hokey
Morfin Gaunt
Marvolo Gaunt
Merope Gaunt
Tom Riddle Sr
Hepzibah
""",
      d="""Slytherin's locket
Ravenclaw's diadem
Hufflepuff's cup
Gryffindor's sword
Marvolo's ring
Nagini
Tom Riddle's diary
Harry Potter
Helga
Godric
Salazar
Rowena
Cadmus Peverell
Ignotus Peverell
Antioch Peverell
Peverell
Emeric the Evil
Egbert the Egregious
Uric the Oddball
Herpo the Foul
Merlin
Morgana
Hesper Starkey
Golpalott
Gamp
Hippocrates Smethwyck
Oswald Beamish
Burdock Muldoon
Grogan Stump
Albus
Elfrida Clagg
Gulliver Pokeby
Cyprian Youdle
""",
      k="""Cadmus Peverell
Ignotus Peverell
Antioch Peverell
Herpo the Foul
Emeric the Evil
Egbert the Egregious
Uric the Oddball
Oswald Beamish
Burdock Muldoon
Grogan Stump
Elfrida Clagg
Gulliver Pokeby
Cyprian Youdle
Hesper Starkey
Golpalott
Hippocrates Smethwyck
Armando Dippet
Dexter Fortescue
Phineas Nigellus
Everard
Dilys Derwent
Sir Cadogan"""),

    Q("fan-lotr", "Name a Lord of the Rings or Hobbit character",
      p="""Frodo
Samwise Gamgee|Sam
Gandalf
Aragorn
Legolas
Gimli
Gollum
Sauron
Bilbo Baggins|Bilbo
Merry|Meriadoc Brandybuck
Pippin|Peregrin Took
Boromir
Galadriel
Elrond
Saruman
Theoden
Eowyn
Eomer
Faramir
Denethor
Treebeard
Glorfindel
Arwen
Radagast
Thranduil
Bard
Smaug
Thorin Oakenshield|Thorin
Balin
Dwalin
Fili
Kili
Bofur
Bombur
Bifur
Oin
Gloin
Dori
Nori
Ori
Beorn
Tom Bombadil
Shelob
Wormtongue|Grima Wormtongue
Nazgul|Ringwraith
Witch-king of Angmar|Witch King
Isildur
Elendil
""",
      t="""Haldir
Celeborn
Elladan
Elrohir
Erestor
Lindir
Gildor
Glorfindel
Cirdan
Gil-galad
Feanor
Fingolfin
Finarfin
Turgon
Tuor
Beren
Luthien
Hurin
Turin
Morgoth|Melkor
Ungoliant
Earendil
Elwing
Eol
Maeglin
Idril
Thingol
Melian
Aredhel
Fingon
Finrod
""",
      s="""Beregond
Bergil
Hirluin
Imrahil
Forlong
Duinhir
Angbor
Golasgil
Dervorin
Ioreth
Gamling
Hama
Eothain
Eomer
Elfhelm
Dunhere
Grimbold
Fastred
Erkenbrand
Theodred
Eowyn
Theoden
Grima
Wormtongue
Saruman
Radagast
Alatar
Pallando
Blue Wizards
""",
      r="""Fatty Bolger
Folco Boffin
Lobelia Sackville-Baggins
Otho Sackville-Baggins
Lotho Sackville-Baggins
Peregrin Took
Meriadoc Brandybuck
Fredegar Bolger
Farmer Maggot
Barliman Butterbur
Bill the Pony
Tom Bombadil
Goldberry
Old Man Willow
Barrow-wight
Gildor Inglorion
Glorfindel
Nob
Bob
Harry Goatleaf
Ted Sandyman
Rosie Cotton
Farmer Cotton
Samwise Gamgee
Elanor Gardner
Pippin
Merry
Bilbo
Frodo""",
      d="""Shagrat
Gorbag
Ugluk
Grishnakh
Lugburz
Muzgash
Radbug
Mauhur
Snaga
Gothmog
Khamul
Dwar of Waw
Ji Indur Dawndeath
Akhorahil
Hoarmurath
Ren the Unclean
Uvatha
Adunaphel
Murazor
Er-Murazor
Witch-king
Nazgul
Mouth of Sauron
Sauron
Saruman
Wormtongue
Ungoliant
Shelob
Morgoth
Glaurung
Ancalagon
Smaug
Scatha
Draugluin
Carcharoth
Wolf
Huan
""",
      k="""Ugluk
Gorbag
Shagrat
Grishnakh
Gothmog
Khamul
Murazor
Er-Murazor
Dwar of Waw
Ji Indur Dawndeath
Hoarmurath
Adunaphel
Akhorahil
Ren the Unclean
Uvatha
Mouth of Sauron
Carcharoth
Draugluin
Glaurung
Ancalagon
Scatha
Huan
Bill the Pony
Fatty Bolger"""),

    Q("fan-starwars", "Name a Star Wars character",
      p="""Luke Skywalker|Luke
Darth Vader|Vader
Princess Leia|Leia
Han Solo|Han
Yoda
Obi-Wan Kenobi|Obi Wan|Ben Kenobi
Chewbacca|Chewie
C-3PO|C3PO
R2-D2|R2D2
Darth Maul|Maul
Emperor Palpatine|Palpatine|Darth Sidious
Anakin Skywalker|Anakin
Padme Amidala|Padme
Count Dooku|Dooku
Mace Windu|Mace
Jar Jar Binks|Jar Jar
Boba Fett
Jango Fett
Rey
Finn
Poe Dameron|Poe
Kylo Ren|Ben Solo
BB-8
Lando Calrissian|Lando
Admiral Ackbar|Ackbar
Grand Moff Tarkin|Tarkin
General Grievous|Grievous
Qui-Gon Jinn|Qui Gon
Ahsoka Tano|Ahsoka
Din Djarin|The Mandalorian|Mando
Grogu|Baby Yoda
Wedge Antilles
Mon Mothma
Jabba the Hutt|Jabba
Salacious Crumb
Wicket
Bib Fortuna
""",
      t="""Aayla Secura
Kit Fisto
Plo Koon
Saesee Tiin
Yaddle
Yarael Poof
Depa Billaba
Adi Gallia
Stass Allie
Even Piell
Oppo Rancisis
Eeth Koth
Agen Kolar
Shaak Ti
Luminara Unduli
Barriss Offee
Ki-Adi-Mundi
Jocasta Nu
Cin Drallig
Sifo-Dyas
Syfo-Dyas
Dexter Jettster
Zam Wesell
Nute Gunray
Rune Haako
Daultay Dofine
Wat Tambor
Passel Argente
Shu Mai
Po Nudo
San Hill
Poggle the Lesser
Orn Free Taa
Bail Organa
Breha Organa
""",
      s="""Biggs Darklighter
Wedge Antilles
Dak Ralter
Hobbie Klivian
Jek Porkins
Garven Dreis
Dutch Vander
Red Leader
Gold Leader
Admiral Piett
Captain Needa
Admiral Ozzel
General Veers
Maximilian Veers
Admiral Motti
General Tagge
Chief Bast
Daine Jir
Moff Jerjerrod
Sim Aloo
Sate Pestage
Mas Amedda
Sly Moore
Janus Greejatus
Yupe Tashu
""",
      r="""Cad Bane
Aurra Sing
Embo
Bossk
Dengar
IG-88
Zuckuss
4-LOM
Asajj Ventress|Ventress
Savage Opress
Mother Talzin
Nightsister
Pre Vizsla
Bo-Katan Kryze|Bo Katan
Satine Kryze
Duchess Satine
Ursa Wren
Sabine Wren
Hera Syndulla
Kanan Jarrus
Ezra Bridger
Zeb Orrelios
Chopper
AP-5
Hondo Ohnaka
Maz Kanata
Snoke|Supreme Leader Snoke
Captain Phasma|Phasma
General Hux|Hux
Armitage Hux
Unkar Plutt
Lor San Tekka
Bodhi Rook
Cassian Andor
Jyn Erso
K-2SO
Chirrut Imwe
Baze Malbus
Saw Gerrera
Galen Erso
Director Krennic|Krennic
""",
      d="""Darth Bane
Darth Plagueis
Darth Tenebrous
Darth Zannah
Darth Revan
Darth Malak
Darth Nihilus
Darth Sion
Darth Traya
Kreia
Exar Kun
Ulic Qel-Droma
Nomi Sunrider
Bastila Shan
Carth Onasi
Mission Vao
Zaalbar
Jolee Bindo
Juhani
Canderous Ordo
Darth Malgus
Satele Shan
Vitiate
Valkorion
Arcann
Thexan
Vaylin
Senya Tirall
Koth Vortena
Lana Beniko
Theron Shan
Darth Marr
Darth Thanaton
Grand Master Satele
""",
      k="""Darth Plagueis
Darth Tenebrous
Darth Zannah
Darth Bane
Exar Kun
Ulic Qel-Droma
Nomi Sunrider
Darth Nihilus
Darth Sion
Darth Traya
Kreia
Darth Malgus
Satele Shan
Vitiate
Valkorion
Arcann
Vaylin
Senya Tirall
Koth Vortena
Lana Beniko
Theron Shan
Darth Marr
Darth Thanaton"""),

    Q("fan-marvel", "Name a Marvel character",
      p="""Spider-Man|Spiderman|Peter Parker
Iron Man|Tony Stark
Captain America|Steve Rogers
Thor
Hulk|Bruce Banner
Black Widow|Natasha Romanoff
Hawkeye|Clint Barton
Loki
Doctor Strange|Stephen Strange
Black Panther|T'Challa
Star-Lord|Peter Quill
Gamora
Drax
Rocket Raccoon|Rocket
Groot
Thanos
Ultron
Wolverine|Logan
Deadpool|Wade Wilson
Magneto
Professor X|Charles Xavier
Storm|Ororo Munroe
Jean Grey
Cyclops|Scott Summers
Venom
Green Goblin|Norman Osborn
Doctor Octopus|Doc Ock
Sandman
Electro
Mysterio
Kingpin|Wilson Fisk
Daredevil|Matt Murdock
Punisher|Frank Castle
Nick Fury
Phil Coulson
Pepper Potts
Happy Hogan
Vision
Scarlet Witch|Wanda Maximoff
Quicksilver|Pietro Maximoff
Ant-Man|Scott Lang
Wasp|Hope van Dyne
Falcon|Sam Wilson
Winter Soldier|Bucky Barnes
War Machine|James Rhodes
""",
      t="""Ms Marvel|Kamala Khan
She-Hulk|Jennifer Walters
Moon Knight|Marc Spector
Shang-Chi
Eternals|Ikaris
Sersi
Thena
Gilgamesh
Kingo
Phastos
Makkari
Druig
Sprite
Ajak
Black Knight|Dane Whitman
Blade
Ghost Rider|Johnny Blaze
Silver Surfer
Nova|Richard Rider
Adam Warlock
Captain Marvel|Carol Danvers
Photon|Monica Rambeau
Blue Marvel
Spectrum
America Chavez
Kate Bishop
Echo|Maya Lopez
Yelena Belova
Red Guardian
Taskmaster
Abomination
Justin Hammer
Whiplash
Red Skull|Johann Schmidt
Crossbones|Brock Rumlow
Baron Zemo|Helmut Zemo
""",
      s="""Jubilee
Rogue
Gambit
Beast|Hank McCoy
Iceman|Bobby Drake
Angel|Warren Worthington
Colossus
Nightcrawler|Kurt Wagner
Psylocke
Emma Frost
Magik
Polaris
Banshee
Sunspot
Cannonball
Wolfsbane
Multiple Man
Strong Guy
Dazzler
Forge
Bishop
Sage
Domino
X-23|Laura Kinney
Hope Summers
Rachel Summers
Cable
Mister Sinister|Nathaniel Essex
Apocalypse
Sabretooth
Juggernaut
Sentinel
Mystique
Toad
Blob
Pyro
Avalanche
""",
      r="""Squirrel Girl
Howard the Duck
Man-Thing
Werewolf by Night
Elsa Bloodstone
Daimon Hellstrom
Satana
Brother Voodoo
Doctor Voodoo
Clea
Wong
Ancient One
Agatha Harkness
Mordo|Baron Mordo
Kaecilius
Dormammu
Mephisto
Nightmare
Shuma-Gorath
Cthon
Cyttorak
Wiccan
Hulkling
Speed
Stature
Patriot
Iron Lad
Kate Bishop
Cassie Lang
America Chavez
Nico Minoru
Karolina Dean
Chase Stein
Gert Yorkes
Molly Hayes
Old Lace
""",
      d="""Forbush Man
Slapstick
Madcap
Deadpool
Squirrel Girl
Tippy Toe
Throg
Lockjaw
Crystal
Medusa
Black Bolt
Gorgon
Karnak
Triton
Maximus
Krang
Devil Dinosaur
Moon Girl
Moon Boy
Hit-Monkey
Dead Girl
Doop
X-Statix
Multiple Man
Strong Guy
Wolfsbane
Siryn
Shatterstar
Rictor
Boom-Boom
Cannonball
Sunspot
Magma
Cypher
Warlock
Karma
Dani Moonstar
""",
      k="""Forbush Man
Slapstick
Madcap
Hit-Monkey
Dead Girl
Doop
Throg
Tippy Toe
Lockjaw
Devil Dinosaur
Moon Girl
Moon Boy
X-Statix
Boom-Boom
Cypher
Warlock
Karma
Dani Moonstar
Magma
Rictor
Shatterstar
Siryn"""),

    Q("fan-dc", "Name a DC character",
      p="""Superman|Clark Kent
Batman|Bruce Wayne
Wonder Woman|Diana Prince
The Flash|Barry Allen
Green Lantern|Hal Jordan
Aquaman|Arthur Curry
Cyborg|Victor Stone
Joker
Harley Quinn
Catwoman|Selina Kyle
Robin|Dick Grayson
Nightwing
Batgirl|Barbara Gordon
Supergirl|Kara Danvers
Superboy
Green Arrow|Oliver Queen
Black Canary
Martian Manhunter
Hawkman
Hawkgirl
Shazam|Captain Marvel
Lex Luthor
Lois Lane
Alfred Pennyworth|Alfred
Commissioner Gordon|Jim Gordon
Riddler|Edward Nygma
Penguin|Oswald Cobblepot
Two-Face|Harvey Dent
Poison Ivy|Pamela Isley
Bane
Scarecrow|Jonathan Crane
Ra's al Ghul|Ras al Ghul
Talia al Ghul
Deadshot|Floyd Lawton
Deathstroke|Slade Wilson
Ra's
Darkseid
Brainiac
Doomsday
General Zod|Zod
Sinestro
Reverse-Flash|Eobard Thawne
Captain Cold
Gorilla Grodd
""",
      t="""Batwoman|Kate Kane
Batwing
Oracle
Huntress
Black Bat
Spoiler|Stephanie Brown
Red Hood|Jason Todd
Red Robin|Tim Drake
Damian Wayne
Carrie Kelley
Terry McGinnis
Batman Beyond
Ace the Bat-Hound
Bat-Mite
Krypto
Streaky
Comet
Beppo
Detective Chimp
Animal Man
Swamp Thing
John Constantine|Constantine
Zatanna
Doctor Fate
Deadman
Etrigan
Spectre
Phantom Stranger
Madame Xanadu
Raven
Starfire
Beast Boy|Garfield Logan
Cyborg
Nightwing
Donna Troy
Kid Flash|Wally West
Aqualad
Speedy
Miss Martian
Superboy
""",
      s="""Green Lantern|John Stewart
Guy Gardner
Kyle Rayner
Kilowog
Tomar-Re
Salaak
Mogo
Ch'p
Arisia
Hal Jordan
Alan Scott
Jessica Cruz
Simon Baz
Saint Walker
Atrocitus
Larfleeze
Indigo-1
Star Sapphire
Black Hand
Parallax
Ion
Nekron
Anti-Monitor
Monitor
""",
      r="""Wildcat
Doctor Mid-Nite
Hourman
Sandman
Atom|Ray Palmer
Hawkman
Hawkgirl
Hawkwoman
Green Arrow
Speedy
Black Canary
Zatara
Sargon the Sorcerer
Slam Bradley
Crimson Avenger
Shining Knight
Vigilante
Johnny Thunder
Thunderbolt
Red Tornado
Ma Hunkel
""",
      d="""Ambush Bug
Matter-Eater Lad
Bouncing Boy
Color Kid
Arm-Fall-Off-Boy
Composite Superman
Kite Man
Calendar Man
Condiment King
Crazy Quilt
Polka-Dot Man
Killer Moth
Ten-Eyed Man
Rainbow Raider
The Eraser
Penny Plunderer
Catman
Film Freak
Magpie
Humpty Dumpty
Mad Hatter
Tweedledum
Tweedledee
Zsasz
Ventriloquist
Scarface
Great White Shark
Black Mask
""",
      k="""Arm-Fall-Off-Boy
Color Kid
Matter-Eater Lad
Bouncing Boy
Composite Superman
Kite Man
Condiment King
Polka-Dot Man
Ten-Eyed Man
Penny Plunderer
Rainbow Raider
Crazy Quilt
The Eraser
Film Freak
Humpty Dumpty
Tweedledum
Tweedledee
Magpie"""),

    Q("fan-pokemon", "Name a Pokémon",
      p="""Pikachu
Charizard
Bulbasaur
Squirtle
Charmander
Eevee
Mewtwo
Mew
Jigglypuff
Gengar
Snorlax
Gyarados
Lucario
Greninja
Umbreon
Sylveon
Vaporeon
Jolteon
Flareon
Leafeon
Glaceon
Espeon
Psyduck
Psyduck
Meowth
Onix
Machamp
Alakazam
Arcanine
Dragonite
Lapras
Blastoise
Venusaur
Raichu
Pidgeot
Butterfree
Beedrill
Nidoking
Nidoqueen
Vulpix
Ninetales
Growlithe
Poliwag
Abra
Kadabra
Geodude
Rapidash
Slowpoke
Magnemite
Farfetch'd
Doduo
Seel
Grimer
Shellder
Gastly
Haunter
Drowzee
Kingler
Voltorb
Cubone
Hitmonlee
Hitmonchan
Lickitung
Koffing
Rhyhorn
Chansey
Tangela
Kangaskhan
Horsea
Goldeen
Staryu
Mr Mime
Scyther
Jynx
Electabuzz
Magmar
Pinsir
Tauros
Magikarp
Ditto
Aerodactyl
Zapdos
Articuno
Moltres
Dratini
Dragonair
""",
      t="""Chikorita
Cyndaquil
Totodile
Meganium
Typhlosion
Feraligatr
Sentret
Furret
Hoothoot
Noctowl
Ledyba
Ledian
Spinarak
Ariados
Crobat
Chinchou
Lanturn
Togepi
Togetic
Natu
Xatu
Mareep
Flaaffy
Ampharos
Bellossom
Marill
Azumarill
Sudowoodo
Politoed
Hoppip
Skiploom
Jumpluff
Aipom
Sunkern
Sunflora
Yanma
Wooper
Quagsire
Murkrow
Slowking
Misdreavus
Wobbuffet
Girafarig
Pineco
Forretress
Dunsparce
Gligar
Steelix
Snubbull
Granbull
Qwilfish
Scizor
Shuckle
Heracross
Sneasel
Teddiursa
Ursaring
Slugma
Magcargo
Swinub
Piloswine
Corsola
Remoraid
Octillery
Delibird
Mantine
Skarmory
Houndour
Houndoom
Kingdra
Phanpy
Donphan
Porygon2
Stantler
Smeargle
Tyrogue
Hitmontop
Smoochum
Elekid
Magby
Miltank
Blissey
Raikou
Entei
Suicune
Larvitar
Pupitar
Tyranitar
Lugia
Ho-Oh
Celebi
""",
      s="""Treecko
Grovyle
Sceptile
Torchic
Combusken
Blaziken
Mudkip
Marshtomp
Swampert
Poochyena
Mightyena
Zigzagoon
Linoone
Wurmple
Silcoon
Beautifly
Cascoon
Dustox
Lotad
Lombre
Ludicolo
Seedot
Nuzleaf
Shiftry
Taillow
Swellow
Wingull
Pelipper
Ralts
Kirlia
Gardevoir
Surskit
Masquerain
Shroomish
Breloom
Slakoth
Vigoroth
Slaking
Nincada
Ninjask
Shedinja
Whismur
Loudred
Exploud
Makuhita
Hariyama
Azurill
Nosepass
Skitty
Delcatty
Sableye
Mawile
Aron
Lairon
Aggron
Meditite
Medicham
Electrike
Manectric
Plusle
Minun
Volbeat
Illumise
Roselia
Gulpin
Swalot
Carvanha
Sharpedo
Wailmer
Wailord
Numel
Camerupt
Torkoal
Spoink
Grumpig
Spinda
Trapinch
Vibrava
Flygon
Cacnea
Cacturne
Swablu
Altaria
Zangoose
Seviper
Lunatone
Solrock
Barboach
Whiscash
Corphish
Crawdaunt
Baltoy
Claydol
Lileep
Cradily
Anorith
Armaldo
Feebas
Milotic
Castform
Kecleon
Shuppet
Banette
Duskull
Dusclops
Tropius
Chimecho
Absol
Wynaut
Snorunt
Glalie
Spheal
Sealeo
Walrein
Clamperl
Huntail
Gorebyss
Relicanth
Luvdisc
Bagon
Shelgon
Salamence
Beldum
Metang
Metagross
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
""",
      r="""Turtwig
Chimchar
Piplup
Starly
Bidoof
Kricketot
Shinx
Budew
Cranidos
Shieldon
Burmy
Combee
Pachirisu
Buizel
Cherubi
Shellos
Drifloon
Buneary
Glameow
Chingling
Stunky
Bronzor
Bonsly
Mime Jr
Happiny
Chatot
Spiritomb
Gible
Munchlax
Riolu
Hippopotas
Skorupi
Croagunk
Carnivine
Finneon
Mantyke
Snover
Weavile
Magnezone
Lickilicky
Rhyperior
Tangrowth
Electivire
Magmortar
Togekiss
Yanmega
Leafeon
Glaceon
Gliscor
Mamoswine
Porygon-Z
Gallade
Probopass
Dusknoir
Froslass
Rotom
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
""",
      d="""Victini
Snivy
Tepig
Oshawott
Zorua
Zoroark
Klink
Tynamo
Axew
Cubchoo
Rufflet
Vullaby
Deino
Larvesta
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
Chespin
Fennekin
Froakie
Fletchling
Scatterbug
Litleo
Flabebe
Skiddo
Pancham
Furfrou
Espurr
Honedge
Spritzee
Swirlix
Inkay
Binacle
Skrelp
Clauncher
Helioptile
Tyrunt
Amaura
Hawlucha
Dedenne
Carbink
Goomy
Klefki
Phantump
Pumpkaboo
Bergmite
Noibat
Xerneas
Yveltal
Zygarde
Diancie
Hoopa
Volcanion
""",
      k="""MissingNo
Mew under the truck
Victini
Keldeo
Meloetta
Genesect
Diancie
Hoopa
Volcanion
Zygarde
Xerneas
Yveltal
Noibat
Klefki
Carbink
Dedenne
Hawlucha
Amaura
Tyrunt
Helioptile
Clauncher
Skrelp
Binacle
Inkay
Swirlix
Spritzee
Honedge
Espurr
Furfrou
Pancham
Skiddo
Flabebe
Litleo
Scatterbug
Fletchling
Froakie
Fennekin
Chespin"""),

    Q("fan-furry", "Name a furry character or species",
      p="""Fox
Wolf
Cat
Dog
Rabbit
Raccoon
Tiger
Lion
Dragon
Husky
Fennec fox
Arctic fox
Red fox
Snow leopard
Otter
Badger
Deer
Bear
Panda
Red panda
Squirrel
Hedgehog
Skunk
Coyote
Jackal
Hyena
Cheetah
Leopard
Jaguar
Cougar
Puma
Lynx
Bobcat
Serval
Caracal
Panther
Drake
Kobold
Gryphon
Griffin
Hippogriff
Kitsune
Naga
Werewolf
Anthropomorphic wolf
Sergal
Protogen
Avali
Dutch Angel Dragon
DutchAD
Sparkledog
Fursona
Sona
""",
      t="""Mickey Mouse
Bugs Bunny
Tom Cat
Jerry Mouse
Scooby-Doo|Scooby Doo
Donald Duck
Goofy
Pluto
Simba
Timon
Pumbaa
Zazu
Baloo
Bagheera
Mowgli
Shere Khan
Kaa
Rikki-Tikki-Tavi
Robin Hood
Little John
Maid Marian
Judy Hopps
Nick Wilde
Flash the sloth
Chief Bogo
Gazelle
Basil of Baker Street
Fievel
Rex the police dog
Rocket Raccoon
Pikachu
Eevee
Lucario
Greninja
Nine-tailed fox
Kurama
Naruto
Sonic the Hedgehog
Tails
Knuckles
Amy Rose
Shadow the Hedgehog
Crash Bandicoot
Spyro
Ratchet
Clank
Sly Cooper
Conker
Banjo
Kazooie
""",
      s="""Zootopia|Zootropolis
Robin Hood
Balto
Togo
Bolt
Krypto
Underdog
Snoopy
Garfield
Marmaduke
Odie
Heathcliff
Sylvester
Tweety
Daffy Duck
Porky Pig
Foghorn Leghorn
Road Runner
Wile E Coyote
Tasmanian Devil
Marvin the Martian
Pepe Le Pew
Speedy Gonzales
Chip and Dale
Scrooge McDuck
Huey Dewey and Louie
Daisy Duck
Minnie Mouse
Clarabelle Cow
Horace Horsecollar
Pete
Brer Rabbit
Brer Fox
Brer Bear
""",
      r="""Aggretsuko
Retsuko
Nicolas Brown
Worick Arcangelo
Legoshi
Haru
Louis
Jack
Juno
Gosha
Rouis
Pina
Bill
Shishigumi
Melon
Yafya
Zootopia
Blacksad
Lackadaisy
Rocky Rickaby
Freckle McMurray
Mordecai Heller
Ivy Pepper
Viktor Vasko
Mordecai
Rigby
Benson
Pops
Skips
Muscle Man
Hi Five Ghost
Thomas
Margaret
Eileen
CJ
""",
      d="""Telephone
Furry
Fursuit
Fursuiting
Furry convention
Anthrocon
Eurofurence
Confuzzled
Mephit Furmeet
Furry Weekend Atlanta
Biggest Little Fur Con
Furnal Equinox
Furry Fiesta
TFF
Texas Furry Fiesta
Rainfurrest
Further Confusion
Megaplex
Furry Migration
Anthro New England
Fur the More
Furry Siesta
Furry Down Under
FurDU
Fursona
Yiff
Yiffing
Kemonomimi
Kemono
Kigurumi
Otherkin
Therian
Therianthrope
Pup play
Pet play
Quadrobics
""",
      k="""Sergal
Protogen
Avali
Dutch Angel Dragon
Primagen
Kobold
Raptor
Vex
Rexouium
Manokit
Yinglet
Crux
Cervine
Aardwolf
Binturong
Fossa
Kinkajou
Tayra
Grison
Olingo
Coatimundi
"""),

    Q("fan-videogame", "Name a video game character",
      p="""Mario
Luigi
Sonic
Link
Zelda
Pikachu
Kratos
Master Chief
Cloud Strife
Sephiroth
Lara Croft
Niko Bellic
Trevor Philips
Michael De Santa
Franklin Clinton
Arthur Morgan
John Marston
Geralt of Rivia
Aloy
Ellie
Joel
Nathan Drake
Marcus Fenix
Gordon Freeman
Chell
GLaDOS
Samus Aran
Kirby
Donkey Kong
Pac-Man
Crash Bandicoot
Spyro
Sackboy
Ratchet
Nathan Hale
Cole MacGrath
Delsin Rowe
Solid Snake
Big Boss
Raiden
Vivi
Squall Leonhart
Tidus
Yuna
Aerith
Tifa
Barret
Red XIII
Waluigi
Peach
Bowser
Yoshi
Toad
Rosalina
Captan Falcon
Ness
""",
      t="""Ezio Auditore
Altair
Connor Kenway
Edward Kenway
Bayek
Kassandra
Eivor
Desmond Miles
Layla Hassan
Haytham Kenway
Charles Lee
Vaas Montenegro
Pagan Min
Joseph Seed
Handsome Jack
Claptrap
Lilith
Roland
Mordecai
Brick
Tiny Tina
Moxxi
Dr Zed
Scooter
Ellie
Abigail Marston
Sadie Adler
Dutch van der Linde
Bill Williamson
Javier Escuella
Micah Bell
Hosea Matthews
Lenny Summers
Charles Smith
Sean MacGuire
Kieran Duffy
""",
      s="""Shepard
Commander Shepard
Garrus Vakarian
Tali Zorah
Liara T Soni
Wrex
Ashley Williams
Kaidan Alenko
Miranda Lawson
Jack
Mordin Solus
Thane Krios
Legion
EDI
Joker
Anderson
Saren
Illusive Man
Reaper
Collector
Harbinger
Dragonborn
Dovahkiin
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
""",
      r="""Guybrush Threepwood
LeChuck
Elaine Marley
Manny Calavera
Glottis
Bernard Bernoulli
Hoagie
Laverne
Purple Tentacle
Rex Nebular
Sam and Max
Max
Sam
Strong Bad
Tycho
Heavy Weapons Guy
Scout
Spy
Pyro
Sniper
Engineer
Medic
Demoman
Soldier
Chell
Wheatley
Cave Johnson
Companion Cube
Turret
""",
      d="""Segata Sanshiro
Boogerman
Earthworm Jim
Zool
Cool Spot
Bubsy
Awesome Possum
Gex
Croc
Gubble
Cadaver
James Pond
Superfrog
Ruff n Tumble
Alien Breed
Chuck Rock
Nitro
Rise of the Triad
Duke Nukem
Lo Wang
Caleb
Postal Dude
Serious Sam
Bulletstorm
Iggy
Blinx
Voodoo Vince
Grabbed by the Ghoulies
Ty the Tasmanian Tiger
Kao the Kangaroo
Scaler
Vexx
Dr Muto
Whiplash
""",
      k="""Segata Sanshiro
Boogerman
Zool
Cool Spot
Bubsy
Awesome Possum
Gex
Gubble
James Pond
Superfrog
Chuck Rock
Ty the Tasmanian Tiger
Kao the Kangaroo
Scaler
Vexx
Dr Muto
Blinx
Voodoo Vince
Grabbed by the Ghoulies
Lo Wang
Postal Dude"""),

    Q("fan-anime", "Name an anime character",
      p="""Naruto Uzumaki|Naruto
Sasuke Uchiha|Sasuke
Sakura Haruno|Sakura
Kakashi Hatake|Kakashi
Itachi Uchiha|Itachi
Goku|Son Goku
Vegeta
Gohan
Piccolo
Frieza
Bulma
Luffy|Monkey D Luffy
Zoro|Roronoa Zoro
Nami
Sanji
Chopper
Ichigo Kurosaki|Ichigo
Light Yagami|Light
L
Ryuk
Misa Amane
Levi Ackerman|Levi
Eren Yeager|Eren
Mikasa Ackerman|Mikasa
Armin Arlert|Armin
Asuna
Kirito
Tanjiro Kamado|Tanjiro
Nezuko Kamado|Nezuko
Zenitsu
Inosuke
Gon Freecss|Gon
Killua
Hisoka
Edward Elric|Ed
Alphonse Elric|Al
Roy Mustang
Saitama
Genos
Spike Spiegel
Faye Valentine
Ein
Sailor Moon|Usagi
Pikachu
Ash Ketchum|Ash
Misty
Brock
Team Rocket
Jessie
James
Meowth
Yugi Muto
Kaiba
""",
      t="""Rimuru Tempest
Anya Forger
Yor Forger
Loid Forger
Power
Denji
Makima
Aki Hayakawa
Gojo Satoru|Gojo
Yuji Itadori|Yuji
Megumi Fushiguro
Nobara Kugisaki
Sukuna
Zenitsu Agatsuma
Inosuke Hashibira
Muzan Kibutsuji
Rengoku
Shinobu Kocho
Giyu Tomioka
Nezuko
Hinata Hyuga|Hinata
Rock Lee
Gaara
Jiraiya
Tsunade
Orochimaru
Shikamaru Nara
Choji Akimichi
Ino Yamanaka
Kiba Inuzuka
Shino Aburame
Neji Hyuga
Might Guy
Tenten
Kurenai Yuhi
Asuma Sarutobi
Hiruzen Sarutobi
Minato Namikaze
Kushina Uzumaki
Madara Uchiha
Obito Uchiha
Pain
Nagato
Konan
""",
      s="""Saber
Rin Tohsaka
Archer
Shirou Emiya
Sakura Matou
Illyasviel
Rider
Lancer
Gilgamesh
Assassin
Caster
Berserker
Avenger
Jeanne d'Arc
Astolfo
Mash Kyrielight
Romani Archaman
Leonardo da Vinci
Olga Marie
Kiritsugu Emiya
Irisviel
Kirei Kotomine
Satsuki Kiryuin
Ryuko Matoi
Mako Mankanshoku
Senketsu
Gamagori
Nonon Jakuzure
Inumuta
Sanageyama
Uzu
""",
      r="""Spike Spiegel
Vicious
Jet Black
Ed
Ein
Faye Valentine
Julia
Revy
Rock
Dutch
Benny
Balalaika
Mugen
Jin
Fuu
Vash the Stampede
Nicholas D Wolfwood
Meryl Stryfe
Millie Thompson
Kenshin Himura
Sanosuke
Kaoru Kamiya
Yahiko
Shishio Makoto
Inuyasha
Kagome
Miroku
Sango
Shippo
Naraku
Sesshomaru
""",
      d="""Lum Invader
Ataru Moroboshi
Ranma Saotome
Akane Tendo
Shampoo
Ukyo Kuonji
Ryoga Hibiki
Happosai
Tsubasa
Kuno
Nabiki Tendo
Kasumi Tendo
Tenchi Masaki
Ryoko
Ayeka
Sasami
Washu
Mihoshi
Kiyone
Kagato
Motoko Kusanagi
Batou
Togusa
Ishikawa
Saito
Pazu
Borma
Aramaki
Tachikoma
Project 2501
""",
      k="""Lum Invader
Ataru Moroboshi
Ranma Saotome
Akane Tendo
Shampoo
Ukyo Kuonji
Ryoga Hibiki
Happosai
Tenchi Masaki
Ryoko
Ayeka
Sasami
Washu
Mihoshi
Kiyone
Borma
Pazu
Tachikoma
Project 2501
Kagato"""),

    Q("fan-got", "Name a Game of Thrones character",
      p="""Jon Snow
Daenerys Targaryen|Daenerys|Dany
Tyrion Lannister|Tyrion
Cersei Lannister|Cersei
Jaime Lannister|Jaime
Arya Stark
Sansa Stark
Bran Stark
Ned Stark|Eddard Stark
Robb Stark
Catelyn Stark
Theon Greyjoy
Joffrey Baratheon|Joffrey
Robert Baratheon
Stannis Baratheon
Renly Baratheon
Tywin Lannister
Jorah Mormont
Varys
Petyr Baelish|Littlefinger
Sandor Clegane|The Hound
Gregor Clegane|The Mountain
Brienne of Tarth|Brienne
Samwell Tarly|Sam
Gilly
Margaery Tyrell
Olenna Tyrell
Loras Tyrell
Mace Tyrell
Melisandre
Davos Seaworth
Shae
Bronn
Podrick Payne
Gendry
Tormund Giantsbane|Tormund
Ygritte
Mance Rayder
Hodor
Osha
Rickon Stark
Khal Drogo
Missandei
Grey Worm
""",
      t="""Viserys Targaryen
Aemon Targaryen
Maester Aemon
Rhaegar Targaryen
Lyanna Stark
Rhaegar
Elia Martell
Oberyn Martell
Doran Martell
Trystane Martell
Ellaria Sand
Obara Sand
Nymeria Sand
Tyene Sand
Olenna Redwyne
Kevan Lannister
Lancel Lannister
Genna Lannister
Daven Lannister
Martyn Lannister
Willem Lannister
Alton Lannister
Stafford Lannister
Emmon Frey
Walder Frey
Lothar Frey
Black Wal
Roslin Frey
Roose Bolton
Ramsay Bolton
Domeric Bolton
Walda Bolton
""",
      s="""Euron Greyjoy
Balon Greyjoy
Yara Greyjoy
Aeron Damphair
Victarion Greyjoy
Rodrik Greyjoy
Maron Greyjoy
Asha Greyjoy
Dagmer
Damon
Andrik the Unsmiling
Harras Harlaw
Baelor Blacktyde
""",
      r="""Barristan Selmy
Jeor Mormont
Qhorin Halfhand
Benjen Stark
Yoren
Grenn
Pyp
Edd Tollett|Dolorous Edd
Alliser Thorne
Maester Luwin
Maester Pycelle
Grand Maester Pycelle
Qyburn
Pycelle
Littlefinger
Varys
Illyrio Mopatis
Syrio Forel
Jaqen H'ghar
The Waif
Septa Unella
High Sparrow
Septons
""",
      d="""Hot Pie
Lommy Greenhands
Amory Lorch
Tickler
Polliver
Rorge
Biter
Vargo Hoat
Chiswyck
Dunsen
Shitmouth
Raff
Rorge
Weese
Arya
Wenda
Bobono
Izembaro
Brusco
Mercy
Cat of the Canals
Blind Beth
Blind Bethany
""",
      k="""Tickler
Polliver
Rorge
Biter
Vargo Hoat
Chiswyck
Dunsen
Shitmouth
Raff
Weese
Lommy Greenhands
Hot Pie
Wenda
Bobono
Izembaro
Brusco
Blind Beth
Cat of the Canals
Dolorous Edd
Qhorin Halfhand"""),

    Q("fan-whoniverse", "Name a Doctor Who character",
      p="""The Doctor
Sarah Jane Smith|Sarah Jane
Rose Tyler|Rose
Martha Jones|Martha
Donna Noble|Donna
Amy Pond|Amy
Rory Williams|Rory
River Song
Clara Oswald|Clara
Bill Potts
Nardole
Yaz Khan
Ryan Sinclair
Graham O'Brien
Dan Lewis
Ruby Sunday
Captain Jack Harkness|Captain Jack
The Master
Missy
Dalek
Cybermen
Weeping Angel
The Tardis|Tardis
K-9|K9
Companion
Time Lord
Gallifrey
Sonic screwdriver
Torchwood
UNIT
Sontaran
Silurian
Sea Devil
Auton
Judoon
Ood
Slitheen
Zygon
Ice Warrior
Yeti
Daleks
""",
      t="""Susan Foreman
Ian Chesterton
Barbara Wright
Vicki
Steven Taylor
Katarina
Sara Kingdom
Dodo Chaplet
Polly Wright
Ben Jackson
Jamie McCrimmon
Victoria Waterfield
Zoe Heriot
Liz Shaw
Jo Grant
Brigadier Lethbridge-Stewart|The Brigadier
Sergeant Benton
Captain Yates
Leela
Romana
Adric
Nyssa
Tegan Jovanka
Vislor Turlough
Kamelion
Peri Brown
Mel Bush
Ace
Grace Holloway
Adam Mitchell
Mickey Smith
Jackie Tyler
Pete Tyler
Wilfred Mott
Sylvia Noble
""",
      s="""Kate Stewart
Osgood
Petronella Osgood
Martha Jones
Jack Harkness
Gwen Cooper
Ianto Jones
Owen Harper
Toshiko Sato
Rhys Williams
Andy Davidson
Rex Matheson
Esther Drummond
Canton Delaware
Jenny
Vastra
Strax
Dorium Maldovar
Madam Vastra
Jenny Flint
""",
      r="""First Doctor|William Hartnell
Second Doctor|Patrick Troughton
Third Doctor|Jon Pertwee
Fourth Doctor|Tom Baker
Fifth Doctor|Peter Davison
Sixth Doctor|Colin Baker
Seventh Doctor|Sylvester McCoy
Eighth Doctor|Paul McGann
Ninth Doctor|Christopher Eccleston
Tenth Doctor|David Tennant
Eleventh Doctor|Matt Smith
Twelfth Doctor|Peter Capaldi
Thirteenth Doctor|Jodie Whittaker
Fourteenth Doctor
Fifteenth Doctor
War Doctor|John Hurt
Fugitive Doctor
Valeyard
Rani
Omega
Borusa
Romana
Kamelion
""",
      d="""Alpha Centauri
Drax
Kroll
Kraal
Gell Guard
Magnus Greel
Morbius
Kandy Man
Bertie Bassett
Fenric
Rassilon
Sutekh
Graske
Tractator
Vashta Nerada
Midnight entity
Boneless
Whisper Men
Solomon
Skaldak
Kahler
Teller
Fisher King
Skovox Blitzer
Kantrofarri
Tzim-Sha
Tim Shaw
Sniperbot
Pting
Mufti
Rodrigo
""",
      k="""Kandy Man
Bertie Bassett
Magnus Greel
Morbius
Drax
Kroll
Kraal
Gell Guard
Vashta Nerada
Midnight entity
Boneless
Whisper Men
Solomon
Skaldak
Kahler
Teller
Fisher King
Skovox Blitzer
Kantrofarri
Tzim-Sha
Tim Shaw
Pting"""),
]
