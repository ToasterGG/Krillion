"""Second wave of curated prompts: everyday UK life, extra categories, more fandoms."""
from .util import Q, R

BANKS = [
    Q("uk-band", "Name a British music artist or band",
      p="""The Beatles
The Rolling Stones
Queen
Oasis
Led Zeppelin
Pink Floyd
Coldplay
Adele
Ed Sheeran
Elton John
David Bowie
The Who
Arctic Monkeys
Blur
Spice Girls
Take That
Robbie Williams
Dua Lipa
Sam Smith
Harry Styles
One Direction
Radiohead
The Clash
The Smiths
Stone Roses
Pulp
Suede
Iron Maiden
Def Leppard
Black Sabbath
Deep Purple
The Police
Dire Straits
Fleetwood Mac
Eric Clapton
Rod Stewart
Phil Collins
Genesis
George Michael
Wham
Boy George
Culture Club
Eurythmics
Annie Lennox
Pet Shop Boys
Depeche Mode
New Order
Joy Division
The Cure
Morrissey
Paul Weller
The Jam
Madness
The Specials
Duran Duran
Spandau Ballet
Frankie Goes to Hollywood
Erasure
Soft Cell
Human League
Simple Minds
Texas
Wet Wet Wet
Deacon Blue
Travis
Keane
Snow Patrol
Muse
Kasabian
The Libertines
Franz Ferdinand
Bloc Party
Kaiser Chiefs
Razorlight
The Kooks
Scouting for Girls
McFly
Busted
JLS
Little Mix
Girls Aloud
Sugababes
All Saints
Eternal
Mis-Teeq
Steps
S Club 7
Blue
Westlife
Boyzone
Ronan Keating
Cliff Richard
Tom Jones
Shirley Bassey
Dusty Springfield
Amy Winehouse
Lily Allen
Kate Bush
Tori Amos
Joss Stone
Emeli Sande
Jessie J
Rita Ora
Ellie Goulding
Florence and the Machine
Bastille
Stormzy
Skepta
Giggs
Tinie Tempah
Dizzee Rascal
Wiley
Kano
Dave
J Hus
Central Cee
AJ Tracey
Headie One
Little Simz
Slowthai
IDLES
Fontaines D C
Wolf Alice
Alt-J
Everything Everything
Foals
The 1975
Catfish and the Bottlemen
""",
      t="""The Kinks
The Animals
The Yardbirds
The Zombies
Small Faces
The Faces
Free
Bad Company
Humble Pie
Status Quo
Thin Lizzy
Motorhead
Judas Priest
Saxon
Venom
Napalm Death
Carcass
Bolt Thrower
Paradise Lost
My Dying Bride
Anathema
Porcupine Tree
Opeth
Riverside
Marillion
Fish
Pendulum
The Prodigy
Chemical Brothers
Basement Jaxx
Faithless
Leftfield
Orbital
Underworld
Groove Armada
Massive Attack
Portishead
Tricky
Goldfrapp
Sneaker Pimps
Lamb
Morcheeba
Zero 7
Air
Moloko
Roisin Murphy
Everything But The Girl
Simply Red
Level 42
Spandau Ballet
Talk Talk
Japan
Ultravox
Visage
Gary Numan
Tubeway Army
Heaven 17
Cabaret Voltaire
The Human League
OMD|Orchestral Manoeuvres in the Dark
A Flock of Seagulls
Echo and the Bunnymen
Teardrop Explodes
The La's
Cast
The Coral
The Zutons
Pigeon Detectives
Reverend and the Makers
The Enemy
Reverend
Klaxons
The Automatic
The Futureheads
Maximo Park
The Fratellis
Glasvegas
Twisted Wheel
Reverend
""",
      s="""Black Grape
Happy Mondays
Inspiral Carpets
The Charlatans
James
The Mock Turtles
Northside
The Farm
Flowered Up
Saint Etienne
Dubstar
Republica
Sleeper
Echobelly
Elastica
Kenickie
Shampoo
Lush
Ride
Slowdive
Chapterhouse
Catherine Wheel
Swervedriver
My Bloody Valentine
Cocteau Twins
Dead Can Dance
This Mortal Coil
Bauhaus
Siouxsie and the Banshees
The Damned
The Stranglers
Buzzcocks
Magazine
Wire
Gang of Four
Delta 5
The Pop Group
Public Image Ltd
PIL
The Fall
Half Man Half Biscuit
The Wedding Present
Cinerama
Boyracer
Hefner
Belle and Sebastian
Camera Obscura
The Delgados
Mogwai
Boards of Canada
Biffy Clyro
Idlewild
Frightened Rabbit
Admiral Fallow
We Were Promised Jetpacks
""",
      r="""Cardiacs
The Monks
Pere Ubu
Devo
The Residents
Nurse With Wound
Coil
Current 93
Death in June
Sol Invictus
The Legendary Pink Dots
Can
Neu
Faust
Cluster
Harmonia
Amon Duul II
Popol Vuh
Tangerine Dream
Klaus Schulze
Manuel Gottsching
Ash Ra Tempel
Gong
Soft Machine
Caravan
Hatfield and the North
National Health
Henry Cow
This Heat
Alternative TV
The Homosexuals
The Desperate Bicycles
Scritti Politti
The Raincoats
The Slits
The Au Pairs
""",
      d="""Fugazi
Shellac
Big Black
Rapeman
Jesus Lizard
Scratch Acid
Butthole Surfers
Minutemen
Husker Du
Meat Puppets
Dinosaur Jr
Sonic Youth
Pixies
Throwing Muses
Breeders
Belly
Pavement
Sebadoh
Guided by Voices
Superchunk
Archers of Loaf
Polvo
Unwound
Modest Mouse
Built to Spill
Death Cab for Cutie
Sun Kil Moon
Red House Painters
Low
Bedhead
Codeine
Slint
Rodan
June of 44
Rachels
Tortoise
Trans Am
Labradford
Godspeed You Black Emperor
""",
      k="""Cardiacs
The Monks
Pere Ubu
Nurse With Wound
Coil
Current 93
Sol Invictus
Legendary Pink Dots
This Heat
The Homosexuals
The Desperate Bicycles
Scritti Politti
Boyracer
Hefner
Cinerama
Half Man Half Biscuit
The Wedding Present"""),

    Q("uk-album", "Name a British album",
      p="""Abbey Road
Sgt Pepper's Lonely Hearts Club Band
The Dark Side of the Moon
Nevermind
Rumours
Thriller
Back in Black
The Wall
Definitely Maybe
What's the Story Morning Glory
Ok Computer
The Bends
Parachutes
A Rush of Blood to the Head
Viva la Vida
21
Back to Black
The Fame
Hot Fuzz
Hopes and Fears
Only by the Night
Whatever People Say I Am That's What I'm Not
AM
The Stone Roses
The Queen Is Dead
London Calling
Parklife
Different Class
Dog Man Star
Screamadelica
Blue Lines
Dummy
Mezzanine
Violator
Songs of Faith and Devotion
The Joshua Tree
Bat Out of Hell
Born in the USA
Hotel California
Let It Be
Revolver
Rubber Soul
Help
Please Please Me
White Album
Let It Bleed
Sticky Fingers
Exile on Main Street
Physical Graffiti
Led Zeppelin IV
Who's Next
Tommy
Quadrophenia
Wish You Were Here
Animals
Meddle
The Division Bell
In Rainbows
Kid A
A Moon Shaped Pool
""",
      t="""The Fat of the Land
Music for the Jilted Generation
Dubnium
Endtroducing
Maxinquaye
Dummy
Protection
Blue Lines
Mezzanine
100th Window
Heligoland
Ritual
Homogenic
Post
Debut
Vespertine
Medulla
Volta
Biophilia
Vulnicura
Utopia
Fossora
Aerial
Hounds of Love
The Dreaming
Never for Ever
Lionheart
The Kick Inside
The Sensual World
The Red Shoes
50 Words for Snow
Blackstar
Low
Heroes
Hunky Dory
Ziggy Stardust
Aladdin Sane
Diamond Dogs
Young Americans
Station to Station
Scary Monsters
Let's Dance
Tonight
Never Let Me Down
Tin Machine
Earthling
Hours
Heathen
Reality
The Next Day
""",
      s="""A Grand Don't Come for Free
Original Pirate Material
Everything Must Go
This Is My Truth Tell Me Yours
The Holy Bible
Gold Against the Soul
Generation Terrorists
Know Your Enemy
Lifeblood
Send Away the Tigers
Journal for Plague Lovers
Postcards from a Young Man
Rewind the Film
Futurology
Resistance Is Futile
The Ultra Vivid Lament
Ocean Rain
Porcupine
Heaven Up Here
Crocodiles
Songs to Learn and Sing
What Does Anything Mean Basically
Rattlesnakes
Easy Pieces
Mainstream
The Big Chair
Songs from the Big Chair
The Seeds of Love
Elemental
Raoul and the Kings of Spain
Everybody Loves a Happy Ending
""",
      r="""Selected Ambient Works 85-92
Selected Ambient Works Volume II
Richard D James Album
Drukqs
Syro
Collapse
Cheetah
The Campfire Headphase
Music Has the Right to Children
Geogaddi
Tomorrow's Harvest
Ultravisitor
Feed Me Weird Things
Hard Normal Daddy
Go Plastic
Do You Know Squarepusher
Just a Souvenir
Ufabulum
Damogen Furies
Be Up a Hello
Lunatic Harness
Burningn'n Tree
Tango n Vectif
Soup
Hello Everything
""",
      d="""Space Ritual
Warrior on the Edge of Time
Hall of the Mountain Grill
Quark Strangeness and Charm
PXR5
Levitation
Chronicle of the Black Sword
Palace Springs
Electric Tepee
It Is the Business of the Future to Be Dangerous
Alien 4
Distant Horizons
In Search of Space
Doremi Fasol Latido
X In Search of Space
Astounding Sounds Amazing Music
Hawklords
25 Years On
Levitation
Brides of Globus
""",
      k="""Selected Ambient Works Volume II
Drukqs
Geogaddi
Tomorrow's Harvest
Go Plastic
Do You Know Squarepusher
Ufabulum
Lunatic Harness
Space Ritual
Hawklords
25 Years On"""),

    Q("uk-footballer", "Name a footballer who has played in the Premier League",
      p="""Wayne Rooney
Cristiano Ronaldo
Thierry Henry
Alan Shearer
David Beckham
Steven Gerrard
Frank Lampard
Paul Scholes
Ryan Giggs
Roy Keane
Eric Cantona
Mohamed Salah
Harry Kane
Sergio Aguero
Didier Drogba
Petr Cech
John Terry
Rio Ferdinand
Nemanja Vidic
Patrick Vieira
Dennis Bergkamp
Ian Wright
Gary Lineker
Michael Owen
Peter Crouch
Jamie Vardy
Raheem Sterling
Kevin De Bruyne
Virgil van Dijk
Sadio Mane
Roberto Firmino
Son Heung-min
Dele Alli
Gareth Bale
Luka Modric
Eden Hazard
Cesc Fabregas
Robin van Persie
Ruud van Nistelrooy
Andrew Cole
Teddy Sheringham
Les Ferdinand
Robbie Fowler
Michael Carrick
Joe Cole
Ashley Cole
Sol Campbell
Tony Adams
David Seaman
Peter Schmeichel
Edwin van der Sar
David de Gea
Alisson
Ederson
""",
      t="""Gianfranco Zola
Gianluca Vialli
Jurgen Klinsmann
Paolo Di Canio
Dwight Yorke
Andy Cole
Emile Heskey
Dion Dublin
Chris Sutton
Alan Smith
Kevin Phillips
James Beattie
Matt Le Tissier
Le Tissier
Stan Collymore
Robbie Keane
Nicolas Anelka
Jimmy Floyd Hasselbaink
Hernan Crespo
Adrian Mutu
Mateja Kezman
Andriy Shevchenko
Fernando Torres
Luis Suarez
Philippe Coutinho
Daniel Sturridge
Rickie Lambert
Adam Lallana
Jordan Henderson
James Milner
Georginio Wijnaldum
Xherdan Shaqiri
Divock Origi
Roberto Martinez
""",
      s="""Peter Odemwingie
Romelu Lukaku
Christian Benteke
Michy Batshuayi
Olivier Giroud
Alexandre Lacazette
Pierre-Emerick Aubameyang
Mesut Ozil
Santi Cazorla
Aaron Ramsey
Jack Wilshere
Theo Walcott
Alex Oxlade-Chamberlain
Kieran Gibbs
Nacho Monreal
Laurent Koscielny
Per Mertesacker
Bacary Sagna
Gael Clichy
Samir Nasri
David Silva
Bernardo Silva
Riyad Mahrez
Leroy Sane
Gabriel Jesus
Sergio Aguero
Raheem Sterling
Phil Foden
Ilkay Gundogan
Fernandinho
Yaya Toure
Vincent Kompany
Joe Hart
Kyle Walker
""",
      r="""Jussi Jaaskelainen
Ali Al-Habsi
Tim Howard
Shay Given
Brad Friedel
Mark Schwarzer
Thomas Sorensen
Asmir Begovic
Hugo Lloris
Michel Vorm
Fraser Forster
Jack Butland
Ben Foster
Robert Green
Joe Hart
Alex McCarthy
Wayne Hennessey
Bernd Leno
Kepa Arrizabalaga
Willy Caballero
Emiliano Martinez
""",
      d="""Nwankwo Kanu
Jay-Jay Okocha
El Hadji Diouf
Salif Diao
Djibril Cisse
Titi Camara
Rigobert Song
Geremi
Celestine Babayaro
Finidi George
Yakubu
Joseph Yobo
Victor Moses
John Obi Mikel
Ademola Lookman
Wilfred Zaha
Yannick Bolasie
Michail Antonio
Cheikhou Kouyate
Mohamed Diame
Sadio Mane
Papiss Cisse
Demba Ba
Habib Beye
Cheik Tiote
Nile Ranger
""",
      k="""Nii Lamptey
Titi Camara
Salif Diao
Habib Beye
Nile Ranger
Mido
Hossam Ghaly
Amr Zaki
Ali Dia
Ibrahim Ba
Marco Boogers
Massimo Taibi
Bebe
Eric Djemba-Djemba
Kleberson
Anderson
"""),

    Q("uk-invention", "Name a British invention or discovery",
      p="""Telephone
Television
World Wide Web
Steam engine
Light bulb
Penicillin
Train
Bicycle
Aeroplane
Radar
Jet engine
Telescope
Computer
Refrigerator
Toilet
Vacuum cleaner
Lawnmower
Postage stamp
Chocolate bar
Sandwich
Crisps
Biscuit
Tea bag
Beer
Whisky
Gin
Golf
Football
Rugby
Cricket
Tennis
Snooker
Darts
Bungee jumping
Roller coaster
Punch and Judy
Pantomime
Christmas card
Christmas cracker
Valentine's card
Uniform Penny Post
Cat's eye
Traffic light
Zebra crossing
Roundabout
Speed camera
Mini
Land Rover
Range Rover
Jaguar
Rolls Royce
Bentley
Aston Martin
Morgan
Lotus
McLaren
""",
      t="""Spinning Jenny
Spinning mule
Water frame
Power loom
Flying shuttle
Steam locomotive
Rocket
Puffing Billy
Locomotion No 1
Penny Black
Post Office
Savoy Theatre
Cavendish Laboratory
X-ray crystallography
DNA fingerprinting
MRI scanner
CAT scanner
Kidney dialysis
Hip replacement
Pacemaker
Glucometer
Insulin
Penicillin
Vaccination
Smallpox vaccine
Antiseptic
Chloroform
Aspirin
Beta blocker
Salbutamol
Cimetidine
Sildenafil
""",
      s="""Churchill tank
Matilda tank
Centurion tank
Conqueror tank
Challenger
Chieftain
Vickers
Lee Enfield
Sten gun
Bren gun
Vickers machine gun
Spitfire
Hurricane
Lancaster
Mosquito
Wellington
Sunderland
Harrier
Tornado
Typhoon
Lightning
Vulcan
Sea Harrier
Concorde
Comet
VC10
Tristar
""",
      r="""Bessemer process
Open hearth furnace
Crucible steel
Sheffield steel
Puddling
Cort process
Coke smelting
Newcomen engine
Atmospheric engine
Watt engine
Sun and planet gear
Centrifugal governor
Steam hammer
Rocket locomotive
Sans Pareil
Novelty
Catch Me Who Can
Stockton and Darlington
Liverpool and Manchester
Rocket
""",
      d="""Crompton's mule
Hargreaves jenny
Arkwright frame
Cartwright loom
Kay flying shuttle
Harrison clock
Harrison H4
Kendall chronometer
Quadrant
Sextant
Octant
Hadley quadrant
Forbes
Cooke and Wheatstone telegraph
Needle telegraph
Transatlantic cable
Penny Black
Mulready envelope
Hill's penny post
Rowland Hill
Uniform Penny Post
""",
      k="""Sun and planet gear
Centrifugal governor
Catch Me Who Can
Sans Pareil
Novelty
Puffing Billy
Locomotion No 1
Rocking furnace
Puddling
Cort process
Coke smelting
Mulready envelope
Kendall chronometer"""),

    Q("uk-telly", "Name a British TV presenter",
      p="""Ant and Dec
Davina McCall
Graham Norton
Jonathan Ross
Alan Carr
Claudia Winkleman
Tess Daly
Holly Willoughby
Phillip Schofield
Stacey Dooley
Rylan Clark
Alison Hammond
Dermot O'Leary
Sara Cox
Chris Evans
Richard Osman
Alexander Armstrong
Bradley Walsh
Vernon Kay
Tess Daly
Rochelle Humes
Fearne Cotton
Clara Amfo
Laura Whitmore
Maya Jama
Emma Willis
Brian Dowling
Davina McCall
Stephen Mulhern
Joel Dommett
Michael McIntyre
Paddy McGuinness
Freddie Flintoff
Chris Harris
Jeremy Clarkson
Richard Hammond
James May
Simon Cowell
Amanda Holden
Alesha Dixon
Bruno Tonioli
Craig Revel Horwood
Shirley Ballas
Motsi Mabuse
Len Goodman
Darcey Bussell
Nicole Scherzinger
will i am|Will.i.am
Tom Jones
Olly Murs
Danny O'Donoghue
Jessie J
Kylie Minogue
Rita Ora
Anne-Marie
Tom Allen
""",
      t="""Sandi Toksvig
Sue Perkins
Mel Giedroyc
Noel Fielding
Matt Lucas
Prue Leith
Paul Hollywood
Mary Berry
Paul O'Grady
Cilla Black
Bruce Forsyth
Tess Daly
Vernon Kay
Claudia Winkleman
Graham Norton
Wogan
Terry Wogan
Jimmy Savile
Noel Edmonds
Michael Barrymore
Les Dennis
Bruce Forsyth
Ronnie Corbett
Ronnie Barker
Dale Winton
Roy Walker
Bob Monkhouse
Ted Rogers
Jeremy Beadle
Chris Tarrant
Anne Robinson
Alexander Armstrong
Richard Osman
Bradley Walsh
""",
      s="""Sonali Shah
Anita Rani
Dan Walker
Louise Minchin
Bill Turnbull
Charlie Stayt
Naga Munchetty
Jon Kay
Sally Nugent
Ben Brown
Huw Edwards
Fiona Bruce
Sophie Raworth
George Alagiah
Clive Myrie
Reeta Chakrabarti
Jane Hill
Lucy Hockings
Matthew Amroliwala
Christian Fraser
Kirsty Wark
Emily Maitlis
Andrew Marr
Jon Sopel
Laura Kuenssberg
Robert Peston
""",
      r="""Richard Whiteley
Carol Vorderman
Des Lynam
Des O'Connor
Melanie Sykes
Vernon Kay
Cat Deeley
Ant and Dec
Declan Donnelly
Anthony McPartlin
Holly Willoughby
Phillip Schofield
Fern Britton
Eamonn Holmes
Ruth Langsford
Lorraine Kelly
Piers Morgan
Susanna Reid
Ben Shephard
Kate Garraway
Charlotte Hawkins
Richard Madeley
Judy Finnigan
 Richard and Judy
""",
      d="""Bob Holness
Kenneth Kendall
Richard Stilgoe
Ted Rogers
Bob Monkhouse
Les Dennis
Dale Winton
Jim Bowen
Roy Walker
Bruce Forsyth
Larry Grayson
Isla St Clair
Henry Kelly
Duncan Norvelle
John Inman
Barrymore
Richard Whiteley
William G Stewart
David Vine
Keith Chegwin
Maggie Philbin
Chris Tarrant
""",
      k="""Kenneth Kendall
Richard Stilgoe
Duncan Norvelle
Bob Holness
Isla St Clair
David Vine
Larry Grayson
Henry Kelly
William G Stewart
Ted Rogers"""),

    Q("uk-childhood", "Name a children's TV programme",
      p="""Peppa Pig
Postman Pat
Fireman Sam
Bob the Builder
Thomas the Tank Engine
Teletubbies
Blue Peter
Tweenies
Balamory
Sarah and Duck
Ben and Holly's Little Kingdom
Paw Patrol
Octonauts
Numberblocks
Alphablocks
Bing
Hey Duggee
Nanny Plum
Bluey
Cbeebies
Play School
Rainbow
Sooty
Basil Brush
The Wombles
Bagpuss
The Clangers
Paddington
Mr Benn
Trumpton
Camberwick Green
Chigley
Andy Pandy
Bill and Ben
Muffin the Mule
Pipkins
Playdays
Fingerbobs
Ivor the Engine
Danger Mouse
Count Duckula
SuperTed
Bananaman
He-Man
She-Ra
Thundercats
Transformers
Teenage Mutant Ninja Turtles
Power Rangers
Pokemon
Digimon
Sonic
Mario
""",
      t="""Grange Hill
Byker Grove
Press Gang
Grange Hill
Demon Headmaster
Aquila
Jossy's Giants
Children's Ward
The Queen's Nose
The Worst Witch
Maid Marian and Her Merry Men
Dick Turpin
The Chronicles of Narnia
The Box of Delights
Moondial
Tom's Midnight Garden
The Borrowers
Five Children and It
The Railway Children
Worzel Gummidge
Catweazle
The Famous Five
The Secret Seven
Swallows and Amazons
Just William
""",
      s="""Rentaghost
The Goodies
The Ghosts of Motley Hall
Chocky
Timeslip
The Tomorrow People
Sapphire and Steel
Ace of Wands
The Changes
The Jensen Code
The Flaxton Boys
Follyfoot
Black Beauty
White Horses
Belle and Sebastian
Robinson Crusoe
The Adventures of Black Beauty
Follyfoot
Catweazle
""",
      r="""Pipkins
Hartley Hare
Pigeon Street
Portland Bill
Charlie Chalk
Bertha
Henry's Cat
Jimbo and the Jet Set
The Family Ness
Penny Crayon
Joshua Jones
Tots TV
Rosie and Jim
Brill
Raggydolls
Playbox
""",
      d="""Picture Box
The Ratties
The Herbs
The Pogles
Pogle's Wood
The Woodentops
Andy Pandy
Flower Pot Men
Muffin the Mule
Princess Nasturtium
Pinky and Perky
Torchy the Battery Boy
Four Feather Falls
Supercar
Fireball XL5
Stingray
Thunderbirds
Captain Scarlet
Joe 90
UFO
Space 1999
""",
      k="""Pipkins
Hartley Hare
The Ratties
Pinky and Perky
Torchy the Battery Boy
Four Feather Falls
The Pogles
Pogle's Wood
Princess Nasturtium
Picture Box
Raggydolls"""),

    Q("uk-snack", "Name a British snack food",
      p="""Crisps
Chocolate bar
Biscuit
Sausage roll
Pork pie
Pastie
Sandwich
Toastie
Samosa
Bacon butty
Chip butty
Toast
Crumpet
Teacake
Scotch egg
Pasty
Pie
Sausage
Chip
Nuts
Peanuts
Popcorn
Sweets
Biscuits
Wagon Wheel
Jaffa Cake
Penguin
Club
Breakaway
Viscount
Yorkie
Dairy Milk
Galaxy
Mars Bar
Snickers
Twix
Kit Kat
Wispa
Flake
Crunchie
Bounty
Milky Way
Aero
Buttons
Freddo
Maltesers
Minstrels
Smarties
Rolo
Munchies
""",
      t="""Twiglets
Mini Cheddars
Cheddars
Jacob's Cream Crackers
Ritz
TUC
Hula Hoops
Quavers
Wotsits
Skips
Monster Munch
Discos
Frazzles
Nik Naks
Bombay mix
Bhujia
Sev
Papadum
Poppadom
Pork scratchings
Crackling
Scampi fries
Bacon fries
Seafood sticks
Pickled onion
Onion rings
Bombay mix
Dry roasted peanuts
Salted peanuts
Kp nuts
Golden Wonder
""",
      s="""Eccles cake
Chorley cake
Bakewell tart
Gypsy tart
Chelsea bun
Bath bun
Teacake
Welsh cake
Flapjack
Tiffin
Millionaire shortbread
Caramel shortcake
Coconut ice
Tablet
Fudge
Scottish tablet
Viennese whirl
Empire biscuit
Fly cemetery
Dead fly pie
Bedfordshire clanger
""",
      r="""Angel delight
Butterscotch Angel Delight
Arctic roll
Viennetta
Choc ice
Fab
Feast
Magnum
Cornetto
Twister
Calippo
Mini Milk
Mini Twister
Solero
Rocket lolly
Orange lolly
Strawberry split
Zoom
Ice pop
Ice cream van
99 flake
Oyster
""",
      d="""Fry's Turkish Delight
Fry's Chocolate Cream
Pontefract cake
Liquorice allsorts
Aniseed ball
Rhubarb and custard
Pear drop
Kola cube
Chocolate lime
Winter mixture
Yorkshire mixture
Bon bon
Toffee bon bon
Mint imperial
Everton mint
Uncle Joe's mint balls
Black bullet
Bulls eye
Gobstopper
Sherbet fountain
Sherbet dip
Space dust
Flying saucer
Dib dab
Parma violet
Love hearts
Refresher
Drumstick
Wham bar
Black jack
Fruit salad
""",
      k="""Uncle Joe's mint balls
Everton mint
Pontefract cake
Turkish delight
Winter mixture
Yorkshire mixture
Kola cube
Chocolate lime
Black bullet
Bulls eye
Dib dab
Space dust
Fly cemetery
Dead fly pie
Bombay mix
Sev
Bhujia"""),

    Q("uk-shop", "Name a UK high street shop",
      p="""Marks and Spencer|M&S
Tesco
Boots
Argos
Primark
Next
River Island
Topshop
H&M
Zara
Sports Direct
JD Sports
Currys
Smyths
Waterstones
WH Smith
Poundland
Home Bargains
Superdrug
Clintons
Card Factory
Greggs
Costa
Starbucks
McDonald's
Burger King
KFC
Subway
Pizza Hut
Domino's
Nando's
Wagamama
Pret
Iceland
Waitrose
Sainsbury's
Asda
Morrisons
Aldi
Lidl
John Lewis
Debenhams
House of Fraser
Harrods
Selfridges
Lush
Body Shop
The Works
Poundstretcher
Sports World
o2
EE
Vodafone
Three
Carphone Warehouse
""",
      t="""French Connection
Monsoon
Accessorize
Fat Face
White Stuff
Joules
Crew Clothing
Barbour
Mulberry
Radley
Osprey
Ted Baker
Austin Reed
Country Casuals
Jaeger
Hobbs
Jaeger
Hammonds
Dorothy Perkins
Wallis
Warehouse
Oasis
Miss Selfridge
Burton
Evans
Marks and Spencer
British Home Stores|BHS
Woolworths
C&A
Littlewoods
Freemans
Kays
Gratton
Index
Argos
""",
      s="""Beales
Bournes
Bobby's
Browns of Chester
Browns
Cavendish House
Dingles
Fenwick
Goldbergs
Hoopers
Jollys
Kendalls
Leak and Sons
Lewis's
Mackays
McEwens
McIlroys
Morleys
Owen Owen
Players
Rackhams
Ranelagh
Ricemans
Robbs
Tyrers
Vokins
Walsh's
Weals
Whitakers
""",
      r="""Argos
Index
Littlewoods
Woolworths
WHSmith
John Menzies
Martins
Forbuoys
R.S. McColl
Dillons
Books Etc
Ottakars
Waterstones
Hatchards
Blackwells
Foyles
Borders
Booksale
""",
      d="""C&A
BHS
Woolworths
Dixons
Currys
PC World
Comet
Maplin
Tandy
Radio Shack
Rumbelows
Powerhouse
Visionhire
Granada
Rediffusion
Radio Rentals
DER
Multibroadcast
Wigfalls
""",
      k="""Bobby's
Browns of Chester
Cavendish House
Dingles
Goldbergs
Hoopers
Jollys
Kendalls
Leak and Sons
Lewis's
Mackays
McEwens
McIlroys
Morleys
Owen Owen
Players
Rackhams
Ranelagh
Ricemans
Robbs
Tyrers
Vokins
Walsh's
Weals
Whitakers"""),

    Q("uk-city2", "Name a city in England",
      p="""London
Birmingham
Manchester
Liverpool
Leeds
Bristol
Sheffield
Newcastle
Nottingham
Leicester
Coventry
Bradford
Southampton
Portsmouth
Brighton
Plymouth
Hull
Stoke-on-Trent
Wolverhampton
Derby
Preston
Sunderland
Norwich
York
Oxford
Cambridge
Exeter
Bath
Chester
Durham
Lincoln
Worcester
Gloucester
Salisbury
Winchester
Canterbury
Chichester
Ely
Truro
Ripon
Wells
Lichfield
""",
      t="""Wakefield
Salford
Lancaster
Carlisle
Hereford
Peterborough
Milton Keynes
Southend
Chelmsford
Colchester
Basildon
Reading
Slough
Luton
Watford
St Albans
Hemel Hempstead
Stevenage
Harlow
Basingstoke
Woking
Guildford
Epsom
Croydon
Kingston upon Thames
Sutton
Romford
Ilford
Dagenham
Barking
Enfield
Barnet
Harrow
Uxbridge
Wembley
Hounslow
Twickenham
Wimbledon
""",
      s="""Doncaster
Barnsley
Rotherham
Chesterfield
Mansfield
Newark
Grantham
Boston
Scunthorpe
Grimsby
Cleethorpes
Goole
Beverley
Scarborough
Whitby
Bridlington
Harrogate
Ripon
Selby
Skipton
Keighley
Halifax
Huddersfield
Dewsbury
Batley
Wakefield
Brighouse
Todmorden
Hebden Bridge
""",
      r="""Bedford
Cambridge
Ely
Norwich
Great Yarmouth
Lowestoft
Ipswich
Colchester
Chelmsford
Southend
Basildon
Watford
St Albans
Cheltenham
Cirencester
Bath
Wells
Salisbury
Winchester
Chichester
Portsmouth
Southampton
Bournemouth
Poole
Weymouth
""",
      d="""Ripon
Wells
Ely
Truro
Lichfield
Hereford
Canterbury
Chichester
Salisbury
Winchester
St Davids
Bangor
Armagh
Sodor
St Asaph
Westminster
City of London
Derry
Londonderry
Lisburn
Newry
Armagh
""",
      k="""St Davids
St Asaph
Sodor
Wells
Ripon
Ely
Truro
Lichfield
Westminster
City of London"""),

    Q("uk-festival", "Name a UK festival or event",
      p="""Glastonbury
Reading Festival
Leeds Festival
Download
Latitude
Bestival
Victorious
Parklife
Wireless
Creamfields
T in the Park
V Festival
Isle of Wight Festival
Download Festival
Bloodstock
Reading
Leeds
Boomtown Fair
Camp Bestival
Wilderness
Green Man
End of the Road
Truck Festival
Y Not
Kendal Calling
Boardmasters
Lovebox
Field Day
All Points East
British Summer Time
Wireless
Manchester Pride
Notting Hill Carnival
Pride
Edinburgh Fringe
Edinburgh Festival
Brighton Fringe
Glastonbury
Cheltenham Festival
Grand National
Royal Ascot
Epsom Derby
Henley Royal Regatta
Cowes Week
Farnborough Airshow
Lord's Test
Wimbledon
Open Championship
""",
      t="""Aldeburgh Festival
Glyndebourne
BBC Proms
The Proms
Last Night of the Proms
Snape Proms
Three Choirs
Buxton Festival
Harrogate International
Cheltenham Literature
Hay Festival
Edinburgh Book Festival
Aye Write
Bristol Harbour Festival
Bath Festival
Spirit of Speyside
Cider Festival
Beer Festival
Great British Beer Festival
Oktoberfest
Hogmanay
Up Helly Aa
Beltane
Samhuinn
Apple Day
May Day
Morris dancing
Well dressing
""",
      s="""Whitby Goth Weekend
Sidmouth Folk Week
Sidmouth Folk Festival
Cambridge Folk Festival
Shrewsbury Folk Festival
Cropredy
Fairport Convention
Towersey
Warwick Folk
Bridgnorth Folk
Beverley Folk
Shepley Spring
Cleethorpes Folk
Moor and Coast
Saltburn Folk
Durham Brass
Brass Band Contest
National Brass Band
Minehead Hobby Horse
Padstow Obby Oss
Obby Oss
Beltane Fire
Clavie
Burning the Clocks
Tar Barrel
Ottery Tar Barrels
""",
      r="""Meltdown
All Tomorrow's Parties
Supersonic
Unsound
Bloc
Bang Face
Norwich Sound and Vision
Latitude
Suffolk
Aldeburgh
Spill
Cafe Oto
Huddersfield Contemporary
HCMF
Tectonics
Sound Scotland
Sonica
Buzzcut
Counterflows
Tusk
Squeaky
Freedom of the City
""",
      d="""Womad
Womadelaide
Sidmouth
Solfest
Towersey
Croissant Neuf
Small World
Lakefest
Valley Fest
Farmfest
Nozstock
Shambala
Beat-Herder
Beautiful Days
Larmer Tree
Chilled in a Field
Deer Shed
Just So
Timber
Curious Arts
Eden Sessions
Party at the Palace
""",
      k="""Obby Oss
Tar Barrels
Well dressing
Up Helly Aa
Clavie
Burning the Clocks
Cornish Ordinalia
Minehead Hobby Horse
Padstow
Beltane Fire"""),

    Q("uk-weather", "Name a type of British weather",
      p="""Rain
Drizzle
Showers
Sun
Cloud
Wind
Storm
Thunder
Lightning
Fog
Mist
Hail
Sleet
Snow
Heatwave
Cold snap
Gale
Flood
Windy
Overcast
Humid
Muggy
Frost
Ice
Black ice
Blizzard
Squall
Downpour
Sunshine
Damp
Chilly
Freezing
Baltic
Breezy
""",
      t="""Freak storm
Indian summer
Indian summer
Bermuda triangle
Beast from the East
Mini beast
Albany
Storm Eunice
Storm Dennis
Storm Ciara
Storm Arwen
Storm Malik
Storm Franklin
Storm Eunice
Storm Ciarán
Storm Isha
Storm Jocelyn
Storm Babet
Storm Henk
Storm Gerrit
Storm Debi
Storm Agnes
Storm Otto
Storm Noa
""",
      s="""Anti-cyclone
Azores high
Atlantic low
Icelandic low
Jet stream
Gulf Stream
North Atlantic Drift
El Nino
La Nina
Polar vortex
Sudden stratospheric warming
Rossby wave
Blocking high
Frontal system
Occluded front
Warm front
Cold front
Trough
Ridge
Isobar
""",
      r="""Mackerel sky
Red sky at night
Shepherd's warning
Halo
Sun dog
Crepuscular ray
Brocken spectre
Glory
Corona
Iridescence
Noctilucent cloud
Nacreous cloud
Mother of pearl
Mammatus
Lenticular
Anvil
Funnel cloud
Waterspout
Tornado
Dust devil
""",
      d="""Graupel
Virga
Diamond dust
Ice pellets
Snow grains
Snow rollers
Pancake ice
Frazil ice
Rime
Hoar frost
Glaze
Sleet
Hailstone
Hailstorm
Thundersnow
Derecho
Microburst
Downburst
Haboob
Sirocco
Mistral
Fohn
Chinook
Bora
Levant
""",
      k="""Thundersnow
Brocken spectre
Nacreous cloud
Noctilucent cloud
Diamond dust
Snow rollers
Pancake ice
Frazil ice
Graupel
Virga
Haboob
Derecho"""),

    Q("uk-hobby", "Name a British hobby",
      p="""Football
Cricket
Rugby
Golf
Tennis
Darts
Snooker
Bowls
Gardening
Baking
Knitting
Reading
Gaming
Fishing
Walking
Hiking
Cycling
Swimming
Running
Yoga
Pilates
Poker
Chess
Painting
Drawing
Photography
Birdwatching
Trainspotting
Plane spotting
Metal detecting
Stamp collecting
Coin collecting
Model railways
Model making
Radio controlled cars
Drone flying
Sewing
Crochet
Quilting
Embroidery
Cross stitch
Pottery
Woodwork
DIY
Car boot sales
Antiques
""",
      t="""Tatting
Macrame
Felting
Weaving
Spinning
Dyeing
Basket weaving
Lacemaking
Blacksmithing
Leatherwork
Calligraphy
Bookbinding
Origami
Scrapbooking
Journaling
Cartomancy
Tarot
Astronomy
Astrophotography
Amateur radio
Ham radio
Geocaching
Letterboxing
Mushroom foraging
Beachcombing
Fossil hunting
Rock pooling
Sea glass hunting
Wild swimming
Cold water swimming
Open water swimming
""",
      s="""Pigeon racing
Whippet racing
Greyhound racing
Horse racing
Point to point
Fox hunting
Beagling
Falconry
Ferret racing
Morris dancing
Clog dancing
Bhangra
Ceilidh
Barn dancing
Contra dancing
Salsa
Ballroom
Strictly
Tango
""",
      r="""Croquet
Lawn bowls
Petanque
Boules
Crown green bowls
Short mat bowls
Dominoes
Cribbage
Whist
Bridge
Rummy
Canasta
Boggle
Scrabble
Monopoly
Cluedo
Risk
Chess
Draughts
Backgammon
""",
      d="""Bat watching
Moth trapping
Pond dipping
Hedgerow foraging
Nettle eating
Worm charming
Toe wrestling
Gurning
Cheese rolling
Conker fighting
Egg throwing
Welly wanging
Barrow racing
Bed racing
Boat racing
Gravy wrestling
Ferret legging
Wellie wanging
""",
      k="""Gurning
Toe wrestling
Worm charming
Nettle eating
Conker fighting
Welly wanging
Ferret legging
Gravy wrestling
Barrow racing
Bed racing
Moth trapping"""),

    Q("uk-food-brand", "Name a British food brand",
      p="""Tesco
Heinz
Kellogg's
Cadbury
Walkers
McVitie's
Birds Eye
Hovis
Warburtons
Kingsmill
Marmite
Bovril
Oxo
Bisto
Colman's
Hellmann's
Ambrosia
Robertson's
Baxter's
Baxters
Tunnock's
Muller
Ski
Petits Filous
Yeo Valley
Cathedral City
Philadelphia
Dairylea
Babybel
Cheestrings
Quorn
Linda McCartney
Bird's
Homepride
Sharwood's
Patak's
Tilda
Uncle Ben's
Batchelors
Crosse and Blackwell
Branston
Haywards
Sarson's
HP
Daddies
Lea and Perrins
""",
      t="""Marmite
Bovril
Oxo
Bisto
Colman's
Branston
Piccalilli
Haywards
Sarson's
Daddies
HP Sauce
Lea and Perrins
Hendersons Relish
Yorkshire Relish
Camp Coffee
Nescafe
Kenco
Douwe Egberts
Typhoo
PG Tips
Tetley
Yorkshire Tea
Twinings
Lyons
Brooke Bond
Rington's
Clipper
Pukka
""",
      s="""Fox's
Border
Carr's
Jacob's
Huntley and Palmers
Peek Frean
Crawford's
Paterson's
Simmers
Nairn's
Stoats
Walker's Shortbread
Tunnock's
Lees
Bells
Cottage Delight
Baxters
Bramwells
Mrs Bridges
Wilkin and Sons
Tiptree
Hartley's
Robertson's
Duerr's
Baxters
""",
      r="""Ambrosia
Carnation
Nestle
Libby's
Princes
John West
Sainsbury's
Tesco
Asda
Morrisons
Waitrose
Co-op
Iceland
Farmfoods
Heron Foods
Home Bargains
""",
      d="""Fray Bentos
Princes
Shippam's
Smedley's
Batchelors
Crosse and Blackwell
Mazola
Spry
Cookeen
Trex
Stork
Echo
Milk of Magnesia
Andrews Liver Salt
Beecham's
Harpic
Vim
Oxo
""",
      k="""Henderson's Relish
Yorkshire Relish
Camp Coffee
Mrs Bridges
Wilkin and Sons
Tiptree
Shippam's
Fray Bentos
Smedley's
Cookeen"""),

    Q("uk-radio", "Name a UK radio station or DJ",
      p="""Radio 1
Radio 2
Radio 3
Radio 4
Radio 5 Live
Classic FM
Absolute Radio
Capital FM
Heart
Magic
Kiss
Smooth
TalkSport
BBC Local Radio
BBC World Service
BBC 6 Music
BBC Asian Network
BBC Radio Scotland
BBC Radio Wales
Terry Wogan
Chris Moyles
Nick Grimshaw
Zoe Ball
Sara Cox
Greg James
Scott Mills
Chris Evans
Ken Bruce
Jeremy Vine
Nicky Campbell
Tony Blackburn
Steve Wright
Simon Mayo
Jo Whiley
Lauren Laverne
Claudia Winkleman
""",
      t="""John Peel
Tommy Vance
Andy Kershaw
Kid Jensen
Mike Read
Dave Lee Travis
Tony Blackburn
Ed Stewart
Noel Edmonds
Emperor Rosko
Rosko
Paul Gambaccini
Richard Skinner
Janice Long
Annie Nightingale
Johnnie Walker
Bob Harris
Whispering Bob Harris
Mark Radcliffe
Marc Riley
Steve Lamacq
Jo Whiley
Zane Lowe
Huw Stephens
Annie Mac
Pete Tong
Danny Howard
""",
      s="""Radio Caroline
Radio Luxembourg
Radio Atlanta
Radio London
Radio Veronica
Radio Northsea
Radio Scotland
Radio 270
Radio 390
Radio City
Swinging Radio England
Britain Radio
Radio England
Laser 558
Radio Nova
Sunshine 101
Mersey Radio
""",
      r="""Talksport
LBC
LBC News
Times Radio
GB News Radio
Talk Radio
Virgin Radio
Absolute 80s
Absolute 90s
Absolute Radio 00s
Planet Rock
Jazz FM
Scala Radio
Boom Radio
Boom Light
Serenade Radio
""",
      d="""Radio 1Xtra
Radio 4 Extra
Radio 4 Long Wave
Radio 5 Sports Extra
BBC Radio Cymru
BBC Radio nan Gaidheal
BBC Radio Ulster
BBC Radio Foyle
BBC Radio Orkney
BBC Radio Shetland
BBC Radio Guernsey
BBC Radio Jersey
BBC Radio Suffolk
BBC Radio Norfolk
BBC Radio Devon
BBC Radio Cornwall
""",
      k="""Radio Caroline
Radio Veronica
Radio Atlanta
Swinging Radio England
Radio 270
Radio 390
Radio City
Laser 558
Radio Nova
Britain Radio"""),

    Q("uk-novel", "Name a British novel",
      p="""Harry Potter
Pride and Prejudice
Jane Eyre
Wuthering Heights
Great Expectations
Oliver Twist
A Christmas Carol
1984
Animal Farm
Lord of the Flies
The Hobbit
The Lord of the Rings
Frankenstein
Dracula
Sherlock Holmes
Treasure Island
The Jungle Book
Alice in Wonderland
The Wind in the Willows
Winnie the Pooh
Peter Pan
Mary Poppins
Charlie and the Chocolate Factory
Matilda
The BFG
The Twits
Fantastic Mr Fox
James and the Giant Peach
The Witches
The Chronicles of Narnia
The Lion the Witch and the Wardrobe
The Railway Children
Black Beauty
The Secret Garden
Watership Down
The Animals of Farthing Wood
The Famous Five
The Secret Seven
Fifty Shades of Grey
Bridget Jones's Diary
The Beach
Trainspotting
High Fidelity
About a Boy
Atonement
Never Let Me Go
The Remains of the Day
Brideshead Revisited
""",
      t="""Middlemarch
Vanity Fair
Bleak House
David Copperfield
Nicholas Nickleby
The Pickwick Papers
Hard Times
Little Dorrit
Our Mutual Friend
Martin Chuzzlewit
The Old Curiosity Shop
Barnaby Rudge
Dombey and Son
Persuasion
Emma
Mansfield Park
Northanger Abbey
Sense and Sensibility
Shirley
Villette
The Tenant of Wildfell Hall
Agnes Grey
The Professor
""",
      s="""Mrs Dalloway
To the Lighthouse
The Waves
Orlando
Between the Acts
Jacob's Room
Night and Day
The Years
The Voyage Out
Ulysses
Finnegans Wake
A Portrait of the Artist
Dubliners
Lady Chatterley's Lover
Sons and Lovers
Women in Love
The Rainbow
The Plumed Serpent
""",
      r="""The Forsyte Saga
The Man of Property
Middlemarch
Daniel Deronda
The Mill on the Floss
Adam Bede
Silas Marner
Scenes of Clerical Life
Romola
Felix Holt
The Hand of Ethelberta
The Trumpet Major
Far from the Madding Crowd
The Return of the Native
The Woodlanders
Tess of the d'Urbervilles
Jude the Obscure
The Mayor of Casterbridge
""",
      d="""Riddley Walker
Lanark
The Book of the New Sun
Gormenghast
Titus Groan
Titus Alone
Mervyn Peake
The Worm Ouroboros
The Once and Future King
The Sword in the Stone
The Dark Is Rising
Earthsea
A Wizard of Earthsea
The Tombs of Atuan
The Farthest Shore
Tehanu
""",
      k="""Riddley Walker
Lanark
Gormenghast
Titus Alone
The Worm Ouroboros
The Dark Is Rising
The Once and Future King
The Book of the New Sun"""),

    Q("uk-phrase", "Name a British phrase or expression",
      p="""Bob's your uncle
It's raining cats and dogs
Chuffed to bits
Over the moon
Sick as a parrot
Piece of cake
Brass monkeys
It's a doddle
Not my cup of tea
Spill the beans
Let the cat out of the bag
Hit the sack
Pull your socks up
Keep your chin up
Fingers crossed
Touch wood
Knock on wood
Bless you
Cheers
Mind the gap
You alright
Alright
Ta
Fancy a brew
Fancy a cuppa
Weather's grim
Chucking it down
Lashing it down
Belt up
Toodle pip
Cheerio
Bye for now
See you later
Ta ra
Ta-ta
""",
      t="""A stitch in time saves nine
Too many cooks spoil the broth
The early bird catches the worm
Don't count your chickens
Don't put all your eggs in one basket
Every cloud has a silver lining
Look before you leap
Make hay while the sun shines
Necessity is the mother of invention
Birds of a feather flock together
All that glitters is not gold
Actions speak louder than words
The pen is mightier than the sword
Absence makes the heart grow fonder
Charity begins at home
Cleanliness is next to godliness
Curiosity killed the cat
Don't judge a book by its cover
Let sleeping dogs lie
Many hands make light work
No news is good news
Practice makes perfect
Prevention is better than cure
The grass is always greener
There's no place like home
Two heads are better than one
Waste not want not
You can't have your cake and eat it
""",
      s="""Cost a bomb
Cost an arm and a leg
Skint
Minted
Loaded
Rolling in it
On the dole
On the breadline
Chuck a sickie
Skive off
Throw a spanner in the works
Bits and bobs
Odds and sods
Mishmash
Full of beans
Down in the dumps
Under the weather
Off colour
Poorly
Knackered
Shattered
Write-off
Rough as a badger
""",
      r="""Bodge
Botch job
Carry on
Faff
Faffing about
Gubbins
Doofer
Thingummy
Whatsit
Oojamaflip
Bobs your uncle
Shonky
Manky
Bogging
Minging
Reeking
Rancid
Lairy
Common
Chavvy
Cheeky
Mardy
Nesh
Faffy
""",
      d="""Daft as a brush
Thick as two short planks
Mad as a box of frogs
Mad as a hatter
Cool as a cucumber
Right as rain
Safe as houses
Snug as a bug in a rug
Sick as a dog
Fit as a fiddle
Blind as a bat
Deaf as a post
Drunk as a lord
Poor as a church mouse
Sly as a fox
Bald as a coot
Brown as a berry
Crazy as a loon
Dim as a Toc H lamp
""",
      k="""Dim as a Toc H lamp
Mad as a box of frogs
Brown as a berry
Bald as a coot
Oojamaflip
Doofer
Gubbins
Thingummy
Nesh
Faffy"""),

    Q("uk-charity", "Name a British charity or good cause",
      p="""Cancer Research UK
British Heart Foundation
Mind
Shelter
Oxfam
RSPCA
RSPB
Guide Dogs
Macmillan
NSPCC
Save the Children
Barnardo's
Age UK
Scope
Mencap
RNLI
Air Ambulance
St John Ambulance
Red Cross
British Legion
Help for Heroes
Comic Relief
Children in Need
Sport Relief
Macmillan
Cancer Research
Marie Curie
Sue Ryder
Hospice UK
Crisis
Samaritans
Papyrus
CALM
Place2Be
Young Minds
Refuge
Women's Aid
Dogs Trust
Blue Cross
PDSA
Battersea
Cats Protection
WWF
Greenpeace
Friends of the Earth
National Trust
English Heritage
Woodland Trust
RSPB
""",
      t="""Arthritis Research
Alzheimer's Society
Parkinson's UK
MS Society
Epilepsy Action
Diabetes UK
Asthma UK
British Lung Foundation
Cystic Fibrosis Trust
Muscular Dystrophy UK
Sense
RNIB
Royal National Institute of Blind People
Action on Hearing Loss
Deafblind UK
Mencap
Learning Disability England
Scope
Thera
Leonard Cheshire
Mencap
""",
      s="""Trussell Trust
FareShare
FoodCycle
City Harvest
Felix Project
Magic Breakfast
School Food Matters
Feeding Britain
Big Issue Foundation
Shelter
Crisis
Centrepoint
Depaul
St Mungo's
Booth Centre
Framework
""",
      r="""Sue Ryder
Marie Curie
Hospice UK
Macmillan
Cancer Research
Breast Cancer Now
Prostate Cancer UK
Bowel Cancer UK
Pancreatic Cancer UK
Blood Cancer UK
Teenage Cancer Trust
Sarcoma UK
Brain Tumour Research
Brain Research UK
""",
      d="""Acorns Children's Hospice
Helen and Douglas House
Ty Hafan
Hope House
Richard House
Rainbow Trust
Shooting Star
Chase Hospice
Naomi House
Julia's House
Chestnut Tree House
Martin House
Bluebell Wood
Keech Hospice
Demelza
""",
      k="""Acorns
Ty Hafan
Hope House
Richard House
Rainbow Trust
Chestnut Tree House
Martin House
Bluebell Wood
Keech Hospice
Demelza
Naomi House
Chase Hospice"""),

    Q("uk-building", "Name a famous building",
      p="""The Shard
Empire State Building
Eiffel Tower
Burj Khalifa
Sydney Opera House
Taj Mahal
Colosseum
Leaning Tower of Pisa
Big Ben
Tower Bridge
Buckingham Palace
St Paul's Cathedral
Westminster Abbey
The Gherkin
The Walkie Talkie
The Cheesegrater
One World Trade Center
Petronas Towers
Taipei 101
Sears Tower
Transamerica Pyramid
Chrysler Building
Notre Dame
Sagrada Familia
Parthenon
Acropolis
Pantheon
Hagia Sophia
Blue Mosque
Alhambra
Neuschwanstein
Versailles
Louvre
Pyramids of Giza
Great Wall of China
Forbidden City
Kremlin
St Basil's Cathedral
White House
Capitol Building
Hollywood sign
Space Needle
CN Tower
""",
      t="""Lloyd's Building
Centre Point
Trellick Tower
Barbican
National Theatre
Royal Festival Hall
Battersea Power Station
Bankside Power Station
Tate Modern
Tower 42
30 St Mary Axe
Heron Tower
Broadgate Tower
Walkie Talkie
Cheesegrater
Scalpel
Newfoundland
One Canada Square
Canary Wharf
Citigroup Centre
HSBC Tower
8 Canada Square
25 Canada Square
40 Bank Street
""",
      s="""Sainsbury Centre
Willis Building
Ipswich
Sizewell
Snape Maltings
Bexhill Pavilion
De La Warr Pavilion
Saltdean Lido
Bexhill
Labworth
Brighton Pavilion
Royal Pavilion
Eastbourne Pier
Brighton Pier
Palace Pier
Clacton Pier
Southend Pier
Walton Pier
""",
      r="""Woolworth Building
Flatiron Building
Chrysler Building
Seagram Building
Lever House
Farnsworth House
Fallingwater
Guggenheim
Robie House
Taliesin
Johnson Wax
Price Tower
Marin County Civic Center
""",
      d="""Thirty St Mary Axe
One Canada Square
Tower 42
Barbican
Trellick Tower
Lloyd's
Sainsbury Wing
Willis Faber
Bracken House
New Scotland Yard
CCTV
Bexhill
De La Warr
Labworth
Saltdean
""",
      k="""Sainsbury Centre
Willis Faber
Bracken House
Labworth
Saltdean Lido
Trellick Tower
Bracken House
Marin County Civic Center
Price Tower"""),

    Q("uk-beach2", "Name a British seaside resort",
      p="""Blackpool
Brighton
Bournemouth
Skegness
Great Yarmouth
Scarborough
Whitby
Torquay
St Ives
Newquay
Weymouth
Swanage
Margate
Ramsgate
Clacton
Southend
Eastbourne
Worthing
Bognor Regis
Hastings
Folkestone
Dover
Deal
Whitstable
Cromer
Sheringham
Hunstanton
Lowestoft
Southwold
Aldeburgh
Felixstowe
Frinton
Bridlington
Filey
Cleethorpes
Mablethorpe
Bridport
Lyme Regis
Exmouth
Paignton
Brixham
Dawlish
Teignmouth
Penzance
Falmouth
Bude
Padstow
Ilfracombe
Weston-super-Mare
Minehead
Portishead
Barry Island
Tenby
Aberystwyth
Llandudno
Rhyl
Porthcawl
Swansea
Hunstanton
""",
      t="""St Leonards
Bexhill
Camber
Winchelsea
Rye Harbour
Pett Level
Fairlight
Cuckmere
Seaford
Peacehaven
Saltdean
Rottingdean
Ovingdean
Black Rock
Brighton Marina
Shoreham
Lancing
Ferring
Littlehampton
Felpham
Middleton
Elmer
Climping
""",
      s="""Frinton
Walton
Holland on Sea
Jaywick
Mersea
Brightlingsea
Wivenhoe
Heybridge
Burnham on Crouch
Southend
Shoebury
Thorpe Bay
Canvey
Benfleet
Hadleigh
Leigh on Sea
Westcliff
""",
      r="""Portmeirion
Aberdovey
Barmouth
Harlech
Criccieth
Pwllheli
Abersoch
Aberdaron
Porthmadog
Fairbourne
Tywyn
Borth
New Quay
Aberaeron
Llangrannog
Mwnt
""",
      d="""Runswick Bay
Sandsend
Staithes
Skinningrove
Saltburn
Marske
Redcar
Seaton Carew
Hartlepool
Crimdon
Easington
Seaham
Roker
Whitburn
South Shields
""",
      k="""Mwnt
Abersoch
Aberdaron
Fairbourne
Llangrannog
Sandsend
Skinningrove
Crimdon
Pett Level
Fairlight"""),

    Q("uk-toy", "Name a toy or children's toy",
      p="""Lego
Barbie
Action Man
Transformers
Teddy bear
Doll
Train set
Scalextric
Hot Wheels
Matchbox cars
Rubik's Cube
Yo-yo
Slinky
Etch-a-Sketch
Spirograph
Mr Potato Head
Play-Doh
Fuzzy Felt
Stickle Bricks
Meccano
Playmobil
Sylvanian Families
My Little Pony
Care Bears
Pound Puppies
Teenage Mutant Ninja Turtles
Power Rangers
Pokemon
Beyblade
Yu-Gi-Oh
Pogs
Tamagotchi
Furby
Tickle Me Elmo
Buzz Lightyear
Woody
Mr Frosty
Easy-Bake Oven
Girl's World
Sindy
Tracy Island
Thunderbirds
Thomas the Tank Engine
Brio
Duplo
""",
      t="""Subbuteo
Striker
Super Striker
Table football
Foosball
Airfix
Hornby
Scalextric
Matchbox
Corgi
Dinky
Britains
Timpo
Lone Star
Charbens
""",
      s="""Alphabugs
A La Carte Kitchen
Big Trak
Merlin
Simon
Speak and Spell
Speak and Maths
Tomy Tutor
Tomy Pocket 7
Tomy Waterful
Pocket Fisherman
Superfection
Rebound
KerPlunk
Buckaroo
Operation
Frustration
Mouse Trap
Hungry Hippos
Guess Who
Connect 4
Battleship
Monopoly
Cluedo
""",
      r="""Pocketeers
Astro Wars
Galaxian
Scramble
Donkey Kong
Pac Man
Space Invaders
Q Bert
Frogger
Handheld
Game and Watch
Merlin
Compendium
""",
      d="""Cress
Spirograph
Spirotot
Shrinky Dinks
Sea Monkeys
Bath bombs
Incredible Edibles
Creepy Crawlers
Vac-u-form
Thingmaker
Easy Bake
Mighty Mo
Big Trak
""",
      k="""Tomy Tutor
Tomy Pocket 7
Tomy Waterful
Pocketeers
Astro Wars
Galaxian
Superfection
Thingmaker
Vac-u-form"""),

    Q("uk-sport", "Name a sport people play in Britain",
      p="""Football
Cricket
Rugby
Rugby union
Rugby league
Golf
Tennis
Badminton
Squash
Table tennis
Bowls
Netball
Hockey
Darts
Snooker
Pool
Billiards
Boxing
Wrestling
Athletics
Swimming
Cycling
Rowing
Sailing
Canoeing
Kayaking
Climbing
Hiking
Running
Marathon
Triathlon
Horse racing
Show jumping
Eventing
Polo
Fencing
Archery
Shooting
Fishing
Angling
Fly fishing
Sea fishing
Hunting
Shooting
Ice skating
Figure skating
Speed skating
Skiing
Snowboarding
""",
      t="""Rounders
Stoolball
Polo
Croquet
Petanque
Kubb
Korfball
Tchoukball
Ultimate frisbee
Frisbee
Gaelic football
Hurling
Shinty
Camanachd
Bando
Polo
Fives
Eton fives
Rugby fives
Real tennis
Rackets
Squash rackets
Court tennis
Pall mall
""",
      s="""Kabaddi
Kho kho
Gilli danda
Carrom
Kite flying
Kabaddi
Buzkashi
Boat racing
Dragon boat
Outrigger canoe
Voguing
Welly wanging
Egg and spoon
Sack race
Three-legged race
Tug of war
""",
      r="""Pigeon racing
Ferret racing
Whippet racing
Greyhound racing
Harness racing
Point to point
Trotting
Scurry racing
Terrier racing
Sheepdog trials
Clipping
Cumberland wrestling
Cornish wrestling
Devon wrestling
""",
      d="""Real tennis
Eton fives
Winchester fives
Stoolball
Knurr and spell
Nine men's morris
Aunt Sally
Dwile flonking
Shove ha'penny
Skittles
Bar billiards
Table skittles
Devil among the tailors
Bat and trap
""",
      k="""Dwile flonking
Knurr and spell
Aunt Sally
Bat and trap
Devil among the tailors
Stoolball
Bar billiards
Shove ha'penny
Eton fives
Shinty"""),

    Q("uk-tvcomedy", "Name a British comedy character",
      p="""Mr Bean
Basil Fawlty
Del Boy
Rodney Trotter
Uncle Albert
Derek Trotter
Vicar of Dibley
Geraldine Granger
Alan Partridge
David Brent
Ali G
Borat
Stephen
Eddie Hitler
Richie Richard
Eddie Hitler
Patsy Stone
Edina Monsoon
Mrs Slocombe
Captain Mainwaring
Sergeant Wilson
Private Pike
Private Godfrey
Corporal Jones
Private Fraser
Private Walker
Hyacinth Bucket
Richard Bucket
Onslow
Daisy
Rose
Margot
Tom Good
Barbara Good
Rigsby
Miss Jones
Vyvyan
Neil
Rick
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
Boycie
Trigger
""",
      t="""Blackadder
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
Captain Redbeard
""",
      s="""Sir Humphrey Appleby
Jim Hacker
Bernard Woolley
Annie Hacker
Frank Gordon
Desmond Glazebrook
Sir Arnold Robinson
Sir Ian Whitchurch
Humphrey
Hacker
""",
      r="""Rimmer
Lister
Cat
Kryten
Holly
Ace Rimmer
Talkie Toaster
Queeg
Mr Flibble
Duane Dibbley
""",
      d="""Tim Canterbury
Gareth Keenan
Dawn Tinsley
Keith Bishop
Chris Finch
Neil Godwin
Jennifer Taylor-Clarke
Malcolm
Big Keith
""",
      k="""Queeg
Mr Flibble
Duane Dibbley
Talkie Toaster
Sir Arnold Robinson
Desmond Glazebrook
Archdeacon
Captain Redbeard
Mrs Miggins"""),

    Q("uk-history", "Name a British historical figure",
      p="""Winston Churchill
Queen Victoria
Henry VIII
Elizabeth I
Shakespeare
Charles Dickens
Isaac Newton
Charles Darwin
Nelson
Duke of Wellington
Florence Nightingale
Queen Elizabeth II
Princess Diana
Margaret Thatcher
Oliver Cromwell
William the Conqueror
Boudicca
King Arthur
Robin Hood
Guy Fawkes
Dick Turpin
Captain Cook
Francis Drake
Walter Raleigh
Samuel Pepys
Isambard Kingdom Brunel
Robert Burns
Robert the Bruce
William Wallace
Mary Queen of Scots
Anne Boleyn
Jane Austen
Charles II
George III
Admiral Nelson
Lord Nelson
Emmeline Pankhurst
Emily Davison
Alan Turing
Alexander Fleming
Tim Berners Lee
John Lennon
Paul McCartney
David Bowie
""",
      t="""William Blake
William Wordsworth
Samuel Taylor Coleridge
Lord Byron
Percy Bysshe Shelley
John Keats
William Caxton
Thomas More
Francis Bacon
Christopher Wren
Inigo Jones
Capability Brown
Josiah Wedgwood
James Watt
George Stephenson
Richard Trevithick
Michael Faraday
James Clerk Maxwell
Ernest Rutherford
J J Thomson
Francis Crick
Rosalind Franklin
Maurice Wilkins
Dorothy Hodgkin
""",
      s="""Hengist
Horsa
Vortigern
Offa
Egbert
Alfred the Great
Athelstan
Canute
Harold Godwinson
St Edward
Thomas Becket
Simon de Montfort
Wat Tyler
John Wycliffe
William Tyndale
Thomas Cranmer
Cardinal Wolsey
Thomas Cromwell
Mary Tudor
Lady Jane Grey
""",
      r="""Ada Lovelace
Charles Babbage
George Boole
Alan Turing
Tommy Flowers
Tim Berners Lee
Donald Davies
Clive Sinclair
John Logie Baird
Alexander Graham Bell
Michael Faraday
Humphry Davy
Joseph Swan
""",
      d="""Gerrard Winstanley
Digger
Leveller
Titus Oates
Titus Salt
Robert Owen
William Wilberforce
Thomas Clarkson
Granville Sharp
Olaudah Equiano
Ignatius Sancho
Ottobah Cugoano
Mary Seacole
Mary Anning
Caroline Herschel
""",
      k="""Gerrard Winstanley
Ottobah Cugoano
Ignatius Sancho
Titus Oates
Tommy Flowers
Donald Davies
Hengist
Horsa
Caroline Herschel"""),

    Q("uk-joke", "Name a British comedian's catchphrase",
      p="""Nice to see you to see you nice
Didn't he do well
Good game good game
Higher or lower
Say what you see
Come on down
Deal or no deal
I'm out
You are the weakest link goodbye
Survey says
Our survey said
The price is right
Catchphrase
Lovely jubbly
You plonker
Alright Dave
Sweet as a nut
Shut up you tart
I don't believe it
What a plonker
Marginally
Pardon
Take my wife
Ba dum tss
Tickety boo
Toodle pip
Mind my bike
Lovely stuff
To me to you
Don't panic
""",
      t="""Stupid boy
They don't like it up em
We're doomed
Permission to speak sir
Don't tell him Pike
You stupid boy
Whistle while you work
Who do you think you are kidding
Get some in
Everybody out
Right away sir
Very good sir
I have a cunning plan
Sod off
Pish off
I'm a lady
Hen night
The gravy train
""",
      s="""Look at the muck on that
Ooh err missus
Mrs Brown
That's nice
A real bobby dazzler
Suit you sir
I'm not being funny
How very dare you
Yeah but no but
Am I bovvered
Face bovvered
Computer says no
Weakest link
Is that your final answer
Cheeky monkey
""",
      r="""Oi oi saveloy
Sorted
Get in
Lovely jubbly
Plonker
Wally
Div
Muppet
Numpty
Chav
Pukka
Nang
Ain't no thang
""",
      d="""Funny peculiar
Funny ha ha
Do you know what I mean
It's good but it's not right
Nae bother
Weegie
Ya dancer
Gonnae no dae that
See you Jimmy
Ach away
Pure dead brilliant
Braw
""",
      k="""Nae bother
Gonnae no dae that
See you Jimmy
Pure dead brilliant
Ya dancer
Dwile flonking
Oi oi saveloy"""),

    Q("uk-money", "Name something British people moan about",
      p="""The weather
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
""",
      t="""The economy
The cost of living
The housing market
The mortgage
Interest rates
Energy bills
Water bills
Council services
Potholes
Road closures
The A1
M25 traffic
Rail replacement buses
Southern Rail
Avanti West Coast
TransPennine Express
Northern Rail
CrossCountry
South Western Railway
LNER
GWR
""",
      s="""The weather forecast
The Met Office
Storms
Flooding
Sewage
Water companies
Thames Water
Southern Water
United Utilities
Severn Trent
Anglian Water
Affinity Water
Yorkshire Water
""",
      r="""Cyclists
Scooters
E-bikes
Delivery drivers
Sunday drivers
Caravans
Motorhomes
Campervans
Leeks
Huddersfield
Heckmondwike
Pontefract
Barnsley
""",
      d="""The new build estate
Bellway
Persimmon
Barratt
Taylor Wimpey
Redrow
Bovis
Miller
Countryside
Keepmoat
Crest Nicholson
Galliford Try
McCarthy Stone
""",
      k="""Pontefract
Heckmondwike
Yorkshire Water
Northern Rail
Avanti West Coast"""),

    Q("anime-manga", "Name a manga or anime series",
      p="""Naruto
One Piece
Dragon Ball
Dragon Ball Z
Attack on Titan
Death Note
My Hero Academia
Demon Slayer
Jujutsu Kaisen
One Punch Man
Fullmetal Alchemist
Bleach
Sailor Moon
Pokemon
Sword Art Online
Neon Genesis Evangelion
Spirited Away
Totoro
Princess Mononoke
Akira
Ghost in the Shell
Cowboy Bebop
Studio Ghibli
Doraemon
Astro Boy
Gundam
JoJo's Bizarre Adventure
Hunter x Hunter
Tokyo Ghoul
Sword Art
Magical Girl
Pokemon
Digimon
Tokyo Revengers
Chainsaw Man
Spy x Family
Haikyuu
Black Butler
Violet Evergarden
Your Name
Weathering with You
""",
      t="""Fairy Tail
Seven Deadly Sins
Blue Exorcist
Soul Eater
Fire Force
Dr Stone
Re Zero
Overlord
That Time I Got Reincarnated as a Slime
Konosuba
Mushoku Tensei
Shield Hero
Goblin Slayer
Made in Abyss
Vinland Saga
Berserk
Monster
Pluto
21st Century Boys
Gantz
Parasyte
""",
      s="""Nana
Fruits Basket
Ouran High School Host Club
Kimi ni Todoke
Toradora
Clannad
Anohana
Your Lie in April
K-On
Love Live
BanG Dream
Sound Euphonium
Hibike Euphonium
Haikyu
Yowamushi Pedal
Kuroko's Basketball
Slam Dunk
Hajime no Ippo
Me-gumi
""",
      r="""Serial Experiments Lain
Texhnolyze
Ergo Proxy
Paranoia Agent
Perfect Blue
Millennium Actress
Paprika
Tekkonkinkreet
Mind Game
Redline
Genius Party
Memories
Animatrix
Canaan
Darker than Black
""",
      d="""Legend of the Galactic Heroes
Crest of the Stars
Banner of the Stars
Infinite Ryvius
Planetes
Space Brothers
Nodame Cantabile
Honey and Clover
Mushishi
Kino's Journey
Kaiba
Kemonozume
Ping Pong the Animation
Tatami Galaxy
Kaiba
""",
      k="""Legend of the Galactic Heroes
Kemonozume
Kaiba
Tatami Galaxy
Texhnolyze
Infinite Ryvius
Planetes"""),

    Q("fan-tolkien2", "Name a place in Middle-earth",
      p="""The Shire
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
""",
      t="""Khazad-dum
Lorien
Lothlorien
Caras Galadhon
Cerin Amroth
Galadriel
Celeborn
Nenya
Mirrormere
Durin's Stone
Moria
Mines of Moria
Black Pit
Waters of Nimrodel
Silverlode
Anduin
Celebrant
Dimrill Dale
Azanulbizar
Zirakzigil
Celebdil
Fanuidhol
""",
      s="""Tharbad
Dunland
Enedwaith
Eregion
Hollin
Eregion
Imladris
Rivendell
Trollshaws
Eregion
Swanfleet
Eryn Vorn
Druwaith Iaur
""",
      r="""Pelargir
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
Erech
""",
      d="""Nindalf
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
""",
      k="""Nindalf
Wetwang
Amon Lhaw
Tol Brandir
Eryn Vorn
Druwaith Iaur
Zirakzigil
Azanulbizar
Tharbad"""),

    Q("fan-pokemon2", "Name a legendary or mythical Pokémon",
      p="""Mewtwo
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
""",
      t="""Tapu Koko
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
Great Tusk
Walking Wake
Iron Leaves
Ogerpon
Terapagos
Pecharunt
""",
      s="""Arceus
Mesprit
Azelf
Uxie
Manaphy
Phione
Darkrai
Shaymin
Cresselia
Heatran
Regigigas
Giratina
Palkia
Dialga
""",
      r="""Mew
Mewtwo
Deoxys
Jirachi
Celebi
Latias
Latios
Rayquaza
Groudon
Kyogre
Registeel
Regice
Regirock
""",
      d="""Azurill
Marill
Azumarill
Smeargle
Ditto
Missingno
Mew under truck
Togepi
Pichu
Cleffa
Igglybuff
Smoochum
Elekid
Magby
Tyrogue
""",
      k="""Missingno
Mew under the truck
Pecharunt
Terapagos
Enamorus
Regidrago
Regieleki
Zarude"""),

    Q("fan-wheel", "Name something from The Wheel of Time",
      p="""Rand al'Thor
Perrin Aybara
Matrim Cauthon
Egwene al'Vere
Nynaeve al'Meara
Moiraine
Lan Mandragoran
Aes Sedai
Dark One
Ba'alzamon
Padan Fain
Thom Merrilin
Loial
Min Farshaw
Elayne Trakand
Aviendha
Siuan Sanche
Verin
Cadsuane
Logain
Mazrim Taim
Asha'man
White Tower
Tar Valon
Trollocs
Myrddraal
Draghkar
Mashadar
Shadar Logoth
""",
      t="""Ishamael
Lanfear
Demandred
Semirhage
Graendal
Mesaana
Be'lal
Rahvin
Sammael
Asmodean
Aginor
Balthamel
Moghedien
Aran'gar
Osan'gar
Moridin
Cyndane
Moghedien
""",
      s="""Tuatha'an
Tinkers
Aiel
Wise Ones
Sea Folk
Atha'an Miere
Windfinders
Illianers
Tairens
Cairhienin
Andorans
Altarans
Ghealdanin
Amadician
Murandian
""",
      r="""Choedan Kal
Callandor
sa'angreal
angreal
ter'angreal
Portal Stone
Waygate
Blight
Great Blight
Blasted Lands
Shayol Ghul
Mount Dhoom
Three-fold Land
Aiel Waste
""",
      d="""Ogier
Stedding
Treesinger
Nym
Green Man
Wolfbrother
Sniffer
Dreamwalker
Tel'aran'rhiod
Wolf Dream
Portal stone
Finn
Aelfinn
Eelfinn
Snake and Foxes
""",
      k="""Tel'aran'rhiod
Aelfinn
Eelfinn
Snake and Foxes
Stedding
Treesinger
Nym
Shayol Ghul"""),

    Q("fan-minecraft", "Name something in Minecraft",
      p="""Creeper
Zombie
Skeleton
Spider
Enderman
Witch
Slime
Ghast
Piglin
Wither Skeleton
Blaze
Guardian
Elder Guardian
Shulker
Phantom
Drowned
Vindicator
Evoker
Ravager
Villager
Wandering Trader
Iron Golem
Snow Golem
Wolf
Cat
Horse
Donkey
Mule
Llama
Panda
Fox
Bee
Axolotl
Goat
Frog
Allay
Chicken
Cow
Sheep
Pig
Rabbit
Squid
Glow Squid
Bat
Parrot
""",
      t="""Diamond
Gold
Iron
Coal
Redstone
Lapis Lazuli
Emerald
Netherite
Ancient Debris
Quartz
Amethyst
Copper
Raw Iron
Raw Gold
Raw Copper
Deepslate
Tuff
Calcite
Basalt
Blackstone
Soul Soil
Magma Block
Obsidian
Crying Obsidian
Bedrock
End Stone
Purpur
""",
      s="""Overworld
Nether
End
Stronghold
Nether Fortress
Bastion
End City
Woodland Mansion
Ocean Monument
Ancient City
Village
Pillager Outpost
Desert Temple
Jungle Temple
Witch Hut
Igloo
Mineshaft
Dungeon
Amethyst Geode
""",
      r="""Beacon
Conduit
Enchanting Table
Anvil
Brewing Stand
Cauldron
Grindstone
Loom
Cartography Table
Smithing Table
Fletching Table
Stonecutter
Composter
Barrel
Smoker
Blast Furnace
Hopper
Dropper
Dispenser
Observer
""",
      d="""Redstone Repeater
Redstone Comparator
Piston
Sticky Piston
Daylight Sensor
Tripwire Hook
Target Block
Sculk Sensor
Sculk Catalyst
Sculk Shrieker
Calibrated Sculk Sensor
Note Block
Jukebox
Lever
Button
Pressure Plate
""",
      k="""Sculk Shrieker
Calibrated Sculk Sensor
Sculk Catalyst
Ancient City
Allay
Glow Squid
Amethyst Geode"""),

    Q("fan-bleach", "Name a Bleach character",
      p="""Ichigo Kurosaki
Rukia Kuchiki
Orihime Inoue
Uryu Ishida
Yasutora Sado|Chad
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
Momо Hinamori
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
""",
      t="""Shunsui Kyoraku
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
Chad
Isshin Kurosaki
Masaki Kurosaki
Karin Kurosaki
Yuzu Kurosaki
Kugo Ginjo
Shukuro Tsukishima
""",
      s="""Bazz-B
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
Uryu Ishida
Jugram Haschwalth
""",
      r="""Kaien Shiba
Miyako Shiba
Ganju Shiba
Kukaku Shiba
Isshin Shiba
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
""",
      d="""Hollow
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
""",
      k="""Segunda Etapa
Bount
Fullbringer
Mod Soul
Wonderweiss
Dondochakka
Pesche
Aaroniero"""),

    Q("fan-taylor", "Name a Taylor Swift era or song",
      p="""Love Story
Shake It Off
Blank Space
Bad Blood
Look What You Made Me Do
Cruel Summer
Anti-Hero
cardigan
All Too Well
You Belong With Me
22
I Knew You Were Trouble
We Are Never Ever Getting Back Together
Style
Wildest Dreams
Delicate
Lover
ME!
You Need to Calm Down
The Man
willow
champagne problems
Enchanted
Fifteen
Teardrops on My Guitar
Our Song
Tim McGraw
Mean
Back to December
Dear John
Red
Everything Has Changed
Welcome to New York
Out of the Woods
Getaway Car
Exile
The 1
mirrorball
august
betty
Marjorie
Fortnight
Karma
Bejeweled
Lavender Haze
Midnights
Reputation
1989
Red
Fearless
Speak Now
Folklore
Evermore
""",
      t="""Picture to Burn
Should've Said No
Cold As You
The Outside
Tied Together with a Smile
Stay Beautiful
Mary's Song
Invisible
A Place in This World
I'm Only Me When I'm with You
Forever and Always
The Way I Loved You
Breathe
Tell Me Why
You're Not Sorry
The Best Day
Change
Long Live
Haunted
Innocent
Never Grow Up
Ours
Superman
State of Grace
Treacherous
I Almost Do
Stay Stay Stay
The Last Time
Holy Ground
Sad Beautiful Tragic
The Lucky One
Starlight
Begin Again
Girl at Home
""",
      s="""Welcome to New York
Blank Space
Style
Out of the Woods
All You Had to Do Was Stay
Shake It Off
I Wish You Would
Bad Blood
Wildest Dreams
How You Get the Girl
This Love
I Know Places
Clean
Wonderland
You Are in Love
New Romantics
""",
      r="""Ready for It
End Game
I Did Something Bad
Don't Blame Me
Delicate
Look What You Made Me Do
So It Goes
Gorgeous
Getaway Car
King of My Heart
Dancing with Our Hands Tied
Dress
This Is Why We Can't Have Nice Things
Call It What You Want
New Year's Day
""",
      d="""the 1
cardigan
the last great american dynasty
exile
my tears ricochet
mirrorball
seven
august
this is me trying
illicit affairs
invisible string
mad woman
epiphany
betty
peace
hoax
the lakes
""",
      k="""the last great american dynasty
illicit affairs
this is me trying
hoax
the lakes
Coney Island
closure
evermore"""),

    Q("fan-genshin", "Name a Genshin Impact character",
      p="""Paimon
Lumine
Aether
Amber
Kaeya
Lisa
Barbara
Diluc
Jean
Venti
Klee
Bennett
Noelle
Fischl
Razor
Sucrose
Mona
Keqing
Qiqi
Xingqiu
Beidou
Ningguang
Xiangling
Chongyun
Ganyu
Xiao
Hu Tao
Zhongli
Tartaglia
Childe
Rosaria
Yanfei
Eula
Kazuha
Ayaka
Yoimiya
Sayu
Kokomi
Raiden Shogun
Sara
Aloy
Thoma
Gorou
Itto
Shenhe
Yae Miko
Yelan
Kuki Shinobu
""",
      t="""Kamisato Ayato
Collei
Dori
Tighnari
Cyno
Nilou
Candace
Nahida
Wanderer
Faruzan
Layla
Alhaitham
Dehya
Mika
Kaveh
Baizhu
Kirara
Lynette
Lyney
Freminet
Neuvillette
Wriothesley
Charlotte
Furina
Chevreuse
Navia
Gaming
Xianyun
Chiori
Arlecchino
Clorinde
Sigewinne
Sethos
Emilie
Kachina
Kinich
Mualani
Xilonen
Chasca
Citlali
Ororon
""",
      s="""Akitsu Kimodameshi
Aranara
Melusine
Hilichurl
Abyss Mage
Ruin Guard
Ruin Hunter
Lawachurl
Whopperflower
Slime
Fatui
Harbinger
Treasure Hoarder
Samurai
Nobushi
Specter
Mirror Maiden
Agent
Cicin Mage
""",
      r="""Signora
Scaramouche
Dottore
Columbina
Sandrone
Pantalone
Capitano
Pulcinella
Pierro
Marionette
Regrator
Damselette
""",
      d="""Guizhong
Streetward Rambler
Madame Ping
Moon Carver
Mountain Shaper
Cloud Retainer
Skybracer
Rex Lapis
Marchosius
Osial
Beisht
Azhdaha
Durin
Ursa
Andrius
Bosacius
Indarias
Bonanus
Menogias
""",
      k="""Bosacius
Indarias
Bonanus
Menogias
Skybracer
Marchosius
Beisht
Durin
Guizhong"""),

    Q("fan-hollowknight", "Name a Hollow Knight character",
      p="""The Knight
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
Sly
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
""",
      t="""Mantis Lords
Mantis Village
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
Radiance
Pure Vessel
Sisters of Battle
Paintmaster Sheo
Nailsmith
""",
      s="""Vengefly King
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
""",
      r="""Longnail
Mark of Pride
Quick Slash
Fragile Strength
Unbreakable Strength
Fragile Heart
Unbreakable Heart
Fragile Greed
Unbreakable Greed
Soul Catcher
Soul Eater
Shaman Stone
Spell Twister
Nailmaster's Glory
Dream Wielder
""",
      d="""Dirtmouth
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
""",
      k="""Paintmaster Sheo
Grey Prince Zote
Nightmare King Grimm
Sisters of Battle
Pure Vessel
Lost Kin"""),

    Q("fan-darksouls", "Name a Dark Souls or Elden Ring character",
      p="""Solaire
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
""",
      t="""Malenia
Radahn
Ranni
Melina
Malenia Blade of Miquella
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
D
Rogier
Boc
Nepheli Loux
Alexander
""",
      s="""Yhorm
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
Slave Knight Gael
""",
      r="""Vendrick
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
""",
      d="""DeS
Old King Allant
False King Allant
Dragon God
Tower Knight
Penetrator
Old Monk
Storm King
Flame Lurker
Fool's Idol
Adjudicator
""",
      k="""Burnt Ivory King
Sir Alonne
Fume Knight
False King Allant
Old Monk
Penetrator
Adjudicator"""),

    Q("fan-animalcrossing", "Name an Animal Crossing character",
      p="""Tom Nook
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
""",
      t="""Apollo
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
""",
      s="""Apple
Flurry
Hamlet
Clay
Mint
Poppy
Marshal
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
""",
      r="""Kapp'n
Grams
Leilani
Leila
Tortimer
Phineas
Katrina
Shrunk
Frillard
Dr Shrunk
Harriet
Luna
Wisp
Serena
Farley
Franklin
""",
      d="""Blanca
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
""",
      k="""Blanca
Rilla
Chelsea
Marty
Toby
Inkwell
Felyne
Cece
Viche
Medli"""),

    Q("fan-league", "Name a League of Legends champion",
      p="""Yasuo
Riven
Lux
Ahri
Jinx
Teemo
Garen
Darius
Ezreal
Katarina
Zed
Akali
Lee Sin
Thresh
Blitzcrank
Vayne
Caitlyn
Ashe
Annie
Master Yi
Sett
Yone
Viego
Samira
Kai'Sa
Katarina
Morgana
Karma
Soraka
Sona
Janna
Nami
Leona
Braum
Taric
Rakan
Xayah
Lulu
Zyra
""",
      t="""Aatrox
Akali
Alistar
Amumu
Anivia
Asol
Aurelion Sol
Bard
Brand
Camille
Cassiopeia
Cho'Gath
Corki
Dr Mundo
Draven
Ekko
Elise
Evelynn
Fiddlesticks
Fiora
Fizz
Galio
Gangplank
Gnar
Gragas
Graves
Hecarim
Heimerdinger
Illaoi
Irelia
Ivern
Jarvan IV
Jax
Jayce
Karthus
Kassadin
Kayn
Kennen
Kha'Zix
Kled
Kog'Maw
LeBlanc
""",
      s="""Lillia
Lissandra
Lucian
Lulu
Malphite
Malzahar
Maokai
Miss Fortune
Mordekaiser
Nautilus
Neeko
Nidalee
Nocturne
Olaf
Orianna
Ornn
Pantheon
Poppy
Pyke
Qiyana
Quinn
Rammus
Rek'Sai
Rell
Renata Glasc
Renekton
Rengar
Riven
Rumble
Ryze
Sejuani
Senna
Seraphine
Shaco
Shen
Shyvana
Singed
Sion
Sivir
Skarner
""",
      r="""Smolder
Sylas
Syndra
Tahm Kench
Taliyah
Talon
Trundle
Tryndamere
Twisted Fate
Twitch
Udyr
Urgot
Varus
Vex
Vi
Viktor
Vladimir
Volibear
Warwick
Wukong
Xerath
Xin Zhao
Yorick
Yuumi
Zac
Ziggs
Zilean
Zoe
Zyra
""",
      d="""Briar
Hwei
Milio
Naafiri
Bel'Veth
Nilah
KSante
Zeri
Renata
Vex
""",
      k="""Hwei
Milio
Naafiri
Nilah
KSante
Bel'Veth
Briar
Smolder"""),

    Q("fan-40k", "Name something from Warhammer",
      p="""Space Marine
Ork
Eldar
Tyranid
Necron
Tau
Chaos
Imperial Guard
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
Mechanicus
Hive World
Space Hulk
Waaagh
Khorne
Nurgle
Tzeentch
Slaanesh
""",
      t="""Ultramarines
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
""",
      r="""Marneus Calgar
Roboute Guilliman
Dante
Mephiston
Azrael
Logan Grimnar
Ragnar Blackmane
Lukas the Trickster
Bjorn
High Marshal Helbrecht
Grey Knight
Kaldor Draigo
Castellan Crowe
""",
      d="""Ghazghkull
Makari
Old One Eye
Swarmlord
Hive Tyrant
Valedor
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
""",
      k="""Makari
Old One Eye
Lukas the Trickster
Valedor
Yvraine
Lelith Hesperax
Kaldor Draigo
Castellan Crowe"""),

    Q("fan-twd", "Name a Walking Dead character",
      p="""Rick Grimes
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
""",
      t="""Alpha
Beta
Lydia
The Governor
Merle Dixon
Dwight
Sherry
Simon
Gareth
Terminus
Gregory
Deanna Monroe
Reg Monroe
Spencer Monroe
Aiden Monroe
Jessie Anderson
Ron Anderson
Sam Anderson
Pete Anderson
""",
      s="""Otis
Patricia
Jimmy
Jacqui
Sophia Peletier
Ed Peletier
Amy
Jim
Morales
Hershel
Annette
Shawn Greene
Oscar
Axel
Andrew
Tomas
Big Tiny
""",
      r="""Connie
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
""",
      d="""Beta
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
Mercer
""",
      k="""Tomichi Okumura
Pamela Milton
Lance Hornsby
Sebastian Milton
Big Tiny
Tomas
Annette"""),

    Q("fan-fallout", "Name something from Fallout",
      p="""Vault Boy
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
""",
      t="""Vault 101
Vault 111
Vault 76
Vault 111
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
""",
      s="""Nick Valentine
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
""",
      r="""Three Dog
Moira Brown
Boyd
Jericho
Amata
Lucas Simms
Colin Moriarty
Silver
Gob
Nova
""",
      d="""Mr House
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
""",
      k="""Vulpes Inculta
ED-E
Lily Bowen
Arcade Gannon
Raul
Yes Man
Joshua Graham"""),

    Q("fan-skyrim", "Name a Skyrim character or place",
      p="""Dragonborn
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
""",
      t="""Jarl Balgruuf
Jarl Elisif
Ulfric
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
""",
      s="""Esbern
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
""",
      r="""Blackreach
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
""",
      d="""Forsworn
Falmer
Dwemer
Chaurus
Dragur
Snow Elf
Snow Prince
Knight Paladin Gelebor
Arch-Curate Vyrthur
Serana's mother
Valerica
Harkon
Miraak
""",
      k="""Arch-Curate Vyrthur
Knight Paladin Gelebor
Valerica
Snow Prince
Skuldafn
Sovngarde"""),

    Q("fan-stardew", "Name a Stardew Valley character",
      p="""Abigail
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
""",
      t="""Krobus
Dwarf
Junimo
Mr Qi
Sandy
Leo
Birdie
Kent
Vincent
Jas
Vincent
Gunther
Marlon
Gil
Morris
""",
      s="""Pierre's
Joja Mart
Stardrop Saloon
Carpenter's Shop
Blacksmith
Mines
Skull Cavern
Secret Woods
Witch's Hut
Desert
Island
""",
      r="""Strawberry
Blueberry
Cranberry
Melon
Pumpkin
Cauliflower
Parsnip
Potato
Green Bean
Corn
Wheat
Hops
Grape
Ancient Fruit
Starfruit
""",
      d="""Prismatic Shard
Iridium
Gold ore
Iron ore
Copper ore
Coal
Geode
Omni Geode
Artifact
Dinosaur Egg
Ancient Seed
Rarecrow
""",
      k="""Prismatic Shard
Dinosaur Egg
Birdie
Marlon
Gil
Mr Qi"""),

    Q("fan-terraria", "Name something from Terraria",
      p="""Guide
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
""",
      t="""Eye of Cthulhu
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
""",
      s="""Copper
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
""",
      r="""Zenith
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
""",
      d="""Jungle
Corruption
Crimson
Hallow
Dungeon
Underworld
Floating Island
Jungle Temple
Lihzahrd Temple
Snow
Desert
""",
      k="""Zenith
SDMG
Lunatic Cultist
Duke Fishron
Tax Collector"""),

    Q("fan-mario", "Name a Super Mario character",
      p="""Mario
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
Kamek
Goomba
Koopa Troopa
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
""",
      t="""Diddy Kong
Dixie Kong
Cranky Kong
Funky Kong
Donkey Kong Jr
King K Rool
Kritter
Klump
Kreepy
""",
      s="""Cappy
Tiara
Pauline
Plessie
Broodals
Topper
Hariet
Spewart
Rango
Madame Broode
""",
      r="""Fawful
Cackletta
Elder Princess Shroob
Princess Shroob
Antasma
Dimentio
Count Bleck
Tippi
Bleck
Nastasia
O'Chunks
Mimi
Mr L
""",
      d="""Geno
Mallow
Smithy
Booster
Johnny Jones
Yaridovich
Croco
Belome
Culex
""",
      k="""Geno
Mallow
Smithy
Booster
Culex
Tippi
Nastasia
Antasma"""),

    Q("fan-sonic", "Name a Sonic the Hedgehog character",
      p="""Sonic
Tails
Knuckles
Amy Rose
Dr Eggman
Robotnik
Shadow
Rouge
Big the Cat
Cream
Cheese
Silver
Blaze
Espio
Vector
Charmy
Metal Sonic
Eggman
""",
      t="""Jet the Hawk
Wave the Swallow
Storm the Albatross
Marine the Raccoon
Omega
Gamma
Chaos
Tikal
Cosmo
Sticks
Orbot
Cubot
Sage
""",
      s="""Mighty the Armadillo
Ray the Flying Squirrel
Bean the Dynamite
Bark the Polar Bear
Fang the Sniper
Nack the Weasel
Honey the Cat
Tiara Boobowski
""",
      r="""Emerl
Gemerl
Shade
Knuckles Clan
Echidna
Nocturnus Clan
Ix
Pachacamac
""",
      d="""Mephiles
Iblis
Solaris
Black Doom
Biolizard
Devil Doom
Infinite
Zavok
Zazz
Zomom
Zeena
Master Zik
""",
      k="""Pachacamac
Ix
Shade
Honey the Cat
Tiara Boobowski
Biolizard"""),

    Q("fan-zelda", "Name a Legend of Zelda character",
      p="""Link
Zelda
Ganon
Ganondorf
Epona
Navi
Tatl
Midna
Fi
Impa
Tingle
Saria
Malon
Darunia
Ruto
Nabooru
Sheik
Skull Kid
Vaati
Zant
Ghirahim
Demise
""",
      t="""Groose
Hilda
Ravio
Yuga
Linebeck
Tetra
Daphnes
King of Red Lions
Medli
Makar
Beedle
""",
      s="""Sidon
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
""",
      r="""Anju
Kafei
Cremia
Romani
Talon
Ingo
Grog
Mutoh
Postman
Happy Mask Salesman
""",
      d="""Fi
Ghirahim
Levias
Hylia
Faron
Eldin
Lanayru
Ordona
Din
Nayru
Farore
""",
      k="""Levias
Hylia
Faron
Lanayru
Ordona
Cremia
Romani
Mutoh"""),

    Q("fan-doctorwho2", "Name a Doctor Who monster or villain",
      p="""Dalek
Cyberman
Weeping Angel
The Master
Sontaran
Auton
Silurian
Sea Devil
Judoon
Ood
Slitheen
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
""",
      t="""Vashta Nerada
Midnight entity
Boneless
Whisper Men
The Silence
Teller
Fisher King
Skovox Blitzer
Kantrofarri
Pting
Solomon
Skaldak
Kahler
""",
      s="""Daleks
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
""",
      r="""Nestene
Nestene Consciousness
Axon
Axonite
Bok
Morbius
Sutekh
Osiran
Fendahl
Rani
Omega
Valeyard
""",
      d="""Morbius
Kroton
Kroton
K9
K-9
K Aston
Tracer
Voc
D84
Dugeen
""",
      k="""Morbius
Sutekh
Fendahl
Axonite
Kroton
D84
Valeyard"""),

    Q("fan-hunger", "Name a Hunger Games character",
      p="""Katniss Everdeen
Peeta Mellark
Gale Hawthorne
Haymitch Abernathy
Effie Trinket
President Snow
Primrose Everdeen
Cinna
Rue
Thresh
Clove
Cato
Foxface
Seneca Crane
Caesar Flickerman
Plutarch Heavensbee
Johanna Mason
Finnick Odair
Mags
Beetee
Wiress
Annie Cresta
Rory Hawthorne
Gale
""",
      t="""Snow
Coin
Boggs
Messalla
Cressida
Pollux
Castor
Lavinia
Tigris
Tigris Snow
Coriolanus Snow
Lucy Gray
Lucy Gray Baird
Sejanus Plinth
""",
      s="""Glimmer
Marvel
Rue's mother
Haymitch
Hazelle
Mrs Everdeen
Gale's mother
Vick Hawthorne
Posy Hawthorne
Buttercup
Lady
""",
      r="""Beetee
Wiress
Mags
Finnick
Johanna
Peeta
Katniss
Prim
""",
      d="""Coriolanus Snow
Lucy Gray Baird
Sejanus Plinth
Tigris
Volumnia Gaul
Dr Gaul
Clemensia Dovecote
Lysistrata Vickers
""",
      k="""Volumnia Gaul
Clemensia Dovecote
Lysistrata Vickers
Sejanus Plinth
Lucy Gray Baird"""),

    Q("fan-marvel2", "Name a Marvel villain",
      p="""Thanos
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
Mysterio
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
""",
      t="""Baron Zemo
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
Vulture
Kraven
""",
      s="""Ghost
Taskmaster
Killmonger
Black Order
Black Dwarf
Supergiant
Thane
Annihilus
Blastaar
Korvac
Kang the Conqueror
Immortus
Rama Tut
""",
      r="""Molecule Man
Beyonder
Living Tribunal
Eternity
Infinity
Death
Oblivion
Master Order
Lord Chaos
In-Betweener
""",
      d="""Mad Thinker
Puppet Master
Wizard
Trapster
Paste Pot Pete
Diablo
Mole Man
Grey Gargoyle
Living Laser
Whirlwind
Radioactive Man
""",
      k="""In-Betweener
Master Order
Lord Chaos
Paste Pot Pete
Blaastar
Supergiant"""),

    Q("fan-dc2", "Name a DC villain",
      p="""Joker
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
Deathstroke
Doomsday
Darkseid
Brainiac
General Zod
Sinestro
Reverse-Flash
Captain Cold
Gorilla Grodd
""",
      t="""Black Manta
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
""",
      s="""Parasite
Metallo
Toyman
Bizarro
Livewire
Volcana
Titano
Kryptonite Man
Atomic Skull
Riot
""",
      r="""Zoom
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
""",
      d="""Kite Man
Condiment King
Calendar Man
Crazy Quilt
Polka-Dot Man
Ten-Eyed Man
Penny Plunderer
Rainbow Raider
The Eraser
Film Freak
Humpty Dumpty
Magpie
""",
      k="""Ten-Eyed Man
Penny Plunderer
Rainbow Raider
Humpty Dumpty
Polka-Dot Man
Film Freak"""),

    Q("fan-got2", "Name a Game of Thrones house",
      p="""Stark
Lannister
Targaryen
Baratheon
Greyjoy
Tyrell
Martell
Arryn
Tully
Bolton
Frey
Mormont
Tarly
Clegane
Hound
""",
      t="""Umber
Karstark
Glover
Manderly
Reed
Dustin
Ryswell
Hornwood
Cerwyn
Tallhart
Maege
""",
      s="""Hightower
Redwyne
Tarly
Florent
Fossoway
Crane
Oakheart
Rowan
Tarly
""",
      r="""Blackwood
Bracken
Vance
Mooton
Darry
Frey
Whent
Lothston
Strong
""",
      d="""Dayne
Yronwood
Fowler
Blackmont
Manwoody
Qorgyle
Uller
Wyl
Jordayne
""",
      k="""Jordayne
Manwoody
Qorgyle
Wyl
Uller
Blackmont"""),

    Q("fan-cookie", "Name a type of biscuit or cookie",
      p="""Chocolate chip
Oatmeal raisin
Shortbread
Gingerbread
Macadamia
Peanut butter
Sugar cookie
Snickerdoodle
Fortune cookie
Macaron
Macaroon
Wafer
Sandwich cookie
Oreo
Bourbon
Custard cream
Digestive
Hobnob
Rich tea
Ginger nut
Jammie dodger
Fig roll
Garibaldi
""",
      t="""Florentine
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
""",
      s="""Speculoos
Stroopwafel
Pfeffernusse
Springerle
Lebkuchen
Alfajor
Polvoron
Mantecado
Bizcocho
Teja
""",
      r="""Berger
Boudoir
Savoy
Bath Oliver
Aberffraw
Bosworth Jumbles
Pitcaithly Bannock
Petticoat Tail
""",
      d="""Melting moment
Yo-yo
Melting moments
Anzac
Afghan
Hedgehog
Pikelet
Drop scone
""",
      k="""Bosworth Jumbles
Aberffraw
Pitcaithly Bannock
Petticoat Tail
Yo-yo"""),

    Q("fan-eyes", "Name something in Among Us or party games",
      p="""Impostor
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
""",
      t="""Red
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
""",
      s="""Reactor
O2
Lights
Comms
Doors
Electrics
Admin
Security
Medbay
Cafeteria
""",
      r="""Jester
Sheriff
Engineer
Scientist
Shapeshifter
Guardian Angel
Traitor
""",
      d="""Sus
Eject
Ghost
Pet
Mini crewmate
Hat
Skin
Visor
""",
      k="""Jester
Shapeshifter
Guardian Angel
Fungle
Polus"""),
    Q("fan-jamesbond", "Name a James Bond film or villain",
      p="""Goldfinger
Dr No
Skyfall
Spectre
Casino Royale
Thunderball
You Only Live Twice
Diamonds Are Forever
Live and Let Die
The Man with the Golden Gun
The Spy Who Loved Me
Moonraker
For Your Eyes Only
Octopussy
A View to a Kill
The Living Daylights
Licence to Kill
GoldenEye
Tomorrow Never Dies
The World Is Not Enough
Die Another Day
Quantum of Solace
No Time to Die
On Her Majesty's Secret Service
From Russia with Love
Blofeld
Ernst Stavro Blofeld
Auric Goldfinger
Dr No
Jaws
Oddjob
Scaramanga
Hugo Drax
Max Zorin
Karl Stromberg
Elliot Carver
Alec Trevelyan
Gustav Graves
Le Chiffre
Raoul Silva
Dominic Greene
Franz Oberhauser
Lyutsifer Safin
Emilio Largo
Rosa Klebb
Red Grant
Vargas
Mr Big
Kananga
Baron Samedi
Nick Nack
May Day
Xenia Onatopp
Boris Grishenko
Necros
General Orlov
General Pushkin
Kamal Khan
Aristotle Kristatos
Sanchez
Shatterhand
Elektra King
Renard
Zao
Colonel Moon
Dario
Wint and Kidd
Mr White
Mr Hinx
Valentin Zukovsky
Jack Wade
Felix Leiter
Q
M
Moneypenny
Tanner
Judi Dench
Desmond Llewelyn
Ben Whishaw
Naomie Harris
Ralph Fiennes
""",
      t="""Bond
James Bond
007
Sean Connery
Roger Moore
Pierce Brosnan
Daniel Craig
George Lazenby
Timothy Dalton
Aston Martin
DB5
Walther PPK
Vesper
Vesper Martini
Shaken not stirred
Martini
MI6
Spectre
Quantum
SMERSH
SPECTRE island
Crab Key
Fort Knox
Piz Gloria
Stromberg
Atlantis
Draco
Golden Gate
Cuba
Jamaica
Istanbul
Venice
Monaco
Bahamas
""",
      s="""The Living Daylights
Licence to Kill
GoldenEye
Tomorrow Never Dies
The World Is Not Enough
Die Another Day
Casino Royale
Quantum of Solace
Skyfall
Spectre
No Time to Die
Never Say Never Again
Casino Royale 1967
Octopussy
A View to a Kill
Dr Christmas Jones
Jinx
Wai Lin
Paris Carver
Camille
Solange
Strawberry Fields
Madeleine Swann
Paloma
Nomi
Felix Leiter
Moneypenny
Q Branch
Universal Exports
Ministry of Defence
Royal Navy
Commander Bond
""",
      d="""The Hildebrand Rarity
The Property of a Lady
007 in New York
Octopussy and the Living Daylights
Quantum of Solace short story
Colonel Sun
The Authorised Biography
Trigger Mortis
Forever and a Day
Devil May Care
Solo
Carte Blanche
Icebreaker
Role of Honour
Nobody Lives Forever
No Deals Mr Bond
Scorpius
Win Lose or Die
Brokenclaw
The Man from Barbarossa
Death Is Forever
Never Send Flowers
Seafire
GoldenEye novel
Zero Minus Ten
The Facts of Death
High Time to Kill
Doubleshot
Never Dream of Dying
The Man with the Red Tattoo
Young Bond
SilverFin
Blood Fever
Double or Die
Hurricane Gold
By Royal Command
Shoot to Kill
Heads You Die
Strike Lightning
Red Nemesis
""",
      k="""Bond Street
Eon Productions
Albert R Broccoli
Harry Saltzman
Cubby Broccoli
Barbara Broccoli
Michael G Wilson
John Barry
Monty Norman
David Arnold
Thomas Newman
Hans Zimmer
Billie Eilish
Adele
Sam Smith
Shirley Bassey
Nancy Sinatra
Tom Jones
Matt Monro
Duran Duran
A ha
Sheryl Crow
Madonna
Chris Cornell
Jack White
Alicia Keys
Garbage
Tina Turner
Rita Coolidge
Lulu
Paul McCartney
Wings
Carly Simon
Sheena Easton
Gladys Knight
""",
      merge=True),

    Q("fan-tarantino", "Name a Quentin Tarantino film or character",
      p="""Pulp Fiction
Kill Bill
Reservoir Dogs
Django Unchained
Inglourious Basterds
Once Upon a Time in Hollywood
Jackie Brown
Death Proof
The Hateful Eight
Jules Winnfield
Vincent Vega
Mia Wallace
Marsellus Wallace
Butch Coolidge
Mr Blonde
Mr White
Mr Orange
Mr Pink
Mr Brown
Mr Blue
Mr Buff
Nice Guy Eddie
Joe Cabot
The Bride
Beatrix Kiddo
O Ren Ishii
Bill
Elle Driver
Vernita Green
Budd
Hattori Hanzo
Pai Mei
GoGo Yubari
Johnny Mo
Django
Dr King Schultz
Calvin Candie
Stephen
Broomhilda
Aldo Raine
Hans Landa
Shosanna
Fredrick Zoller
Bridget von Hammersmark
Hugo Stiglitz
Marcel
Jackie Brown
Ordell Robbie
Max Cherry
Louis Gara
Melanie Ralston
Stuntman Mike
Abernathy
Jody
Pam
Zoë Bell
The Hateful Eight
Marquis Warren
Daisy Domergue
John Ruth
Manuel Dominguez
Oswaldo Mobray
Joe Gage
Bob
General Sandy Smithers
Cliff Booth
Rick Dalton
Sharon Tate
Jay Sebring
Tex Watson
Squeaky Fromme
Bruce Lee
Steve McQueen
Mama Wallace
Winston Wolfe
The Gimp
Zed
Maynard
Fabienne
Lance
Jody
Trudi
Kiddo
Hattori Hanzo
""",
      t="""Pulp Fiction
Reservoir Dogs
Kill Bill Vol 1
Kill Bill Vol 2
Jackie Brown
Death Proof
Inglourious Basterds
Django Unchained
The Hateful Eight
Once Upon a Time in Hollywood
True Romance
Natural Born Killers
From Dusk Till Dawn
Four Rooms
Sin City
Planet Terror
My Best Friend's Birthday
QT
Quentin
Uma Thurman
Samuel L Jackson
John Travolta
Bruce Willis
Harvey Keitel
Tim Roth
Steve Buscemi
Michael Madsen
Brad Pitt
Leonardo DiCaprio
Christoph Waltz
Jamie Foxx
Diane Kruger
Mélanie Laurent
Eli Roth
Kurt Russell
Jennifer Jason Leigh
Margot Robbie
""",
      s="""Surf music
Dick Dale
Misirlou
Strawberry Letter 23
Jungle Boogie
Let's Stay Together
Across 110th Street
Bobby Womack
The Delfonics
Urge Overkill
Chuck Berry
Johnny Cash
Nancy Sinatra
Ennio Morricone
Luis Bacalov
Isaac Hayes
RZA
Morricone
Spaghetti western
Grindhouse
Kung fu
Blaxploitation
Trunk shot
Mexican standoff
Red Apple cigarettes
Big Kahuna Burger
Five dollar shake
Royale with cheese
Bad Motherfucker
Ezekiel 25 17
Zed's dead
I shot Marvin
Bring out the gimp
Girl you'll be a woman soon
Stuck in the middle with you
""",
      d="""Lawrence Bender
Stacey Sher
Richard N Gladstein
Sally Menke
Robert Richardson
Wynn Thomas
David Wasco
Koko Maeda
Sandy Reynolds Wasco
Victoria Thomas
Julie Dreyfus
Sonny Chiba
Gordon Liu
David Carradine
Michael Parks
Esteban Vihaio
Rufus
Pam Grier
Robert Forster
Samuel L Jackson
Michael Keaton
Chris Tucker
Sid Haig
Tom Savini
Salma Hayek
Antonio Banderas
Jimmy
Jimmie
Esmeralda Villalobos
The Wolf
Captain Koons
Roger Avary
Elmore Leonard
Rum Punch
""",
      k="""Rolling Thunder
The Switch
My Oh My
Pulp Fiction soundtrack
Kill Bill soundtrack
Once Upon a Time in Hollywood soundtrack
The Hateful Eight score
Ennio Morricone Oscar
Robert Richardson Oscar
Sally Menke editing
Cannes Palme d'Or
Golden Globe
BAFTA
Academy Award
Best Original Screenplay
Best Supporting Actor
Christoph Waltz Oscar
Cannes 1994
Miramax
A Band Apart
New Beverly Cinema
Video Archives
Manhattan Beach
""",
      merge=True),

    Q("fan-ghibli", "Name a Studio Ghibli film or character",
      p="""Spirited Away
My Neighbour Totoro
Princess Mononoke
Howl's Moving Castle
Kiki's Delivery Service
Castle in the Sky
Nausicaä of the Valley of the Wind
Ponyo
The Cat Returns
Whisper of the Heart
The Secret World of Arrietty
From Up on Poppy Hill
The Wind Rises
The Tale of the Princess Kaguya
When Marnie Was There
Earwig and the Witch
The Boy and the Heron
Grave of the Fireflies
Only Yesterday
Porco Rosso
Pom Poko
My Neighbors the Yamadas
The Red Turtle
Chihiro
Haku
Yubaba
Kamaji
Lin
Boh
No Face
Zeniba
Totoro
Mei
Satsuki
Catbus
Granny
Kanta
Ashitaka
San
Lady Eboshi
Jigo
Yakul
Moro
Okuto
Howl
Sophie
Calcifer
Markl
Turnip Head
Witch of the Waste
Suliman
Kiki
Jiji
Tombo
Osono
Ursula
Sheeta
Pazu
Muska
Dola
Nausicaä
Asbel
Kushana
Yupa
Lord Yupa
Ponyo
Sosuke
Lisa
Fujimoto
Granmamare
Haru
Baron
Muta
Shizuku
Seiji
The Baron
Arrietty
Sho
Pod
Homily
Spiller
Umi
Shun
Jiro
Naoko
Kaguya
Sutemaru
Marnie
Anna
Earwig
Bella Yaga
Mahito
Kiriko
Himi
Lady Himi
Natsuko
Nausicaa
Kaguya
""",
      t="""Hayao Miyazaki
Isao Takahata
Joe Hisaishi
Toshio Suzuki
Studio Ghibli
Ghibli
Totoro
Calcifer
No Face
Catbus
Baron
Jiji
Tatara
Museum
Ghibli Park
Nausicaa
Laputa
Marnie
Ponyo
Spirited Away
Oscar
Golden Bear
Annecy
""",
      s="""Ghibli Museum
Mitaka
Ghibli Park
Nagoya
Aichi
Satsuki and Mei's House
Totoro statue
Giant robot soldier
Kiki's bakery
Catbus room
Porco Rosso's plane
The Wind Rises
Kaze Tachinu
The Kingdom of Dreams and Madness
Never Ending Man
NHK
Nippon Television
Tokuma Shoten
Disney distribution
Optimum Releasing
Elysian
Wild Bunch
Bacon and eggs
Ramen
Bento
Onigiri
Kiki's fish pie
Howl's breakfast
Spirited Away feast
""",
      d="""On Your Mark
Mei and the Kittenbus
The Day I Bought a Star
Monmon the Water Spider
House-hunting
The Night of Taneyamagahara
Imaginary Flying Machines
Ghibli shorts
Ghibli anthology
Nausicaa manga
Baron's story
Shuna's Journey
The Journey of Shuna
Hayao Miyazaki manga
Starting Point
Turning Point
Isao Takahata's Grave of the Fireflies
Omoide Poro Poro
Pom Poko
Yamadas
My Neighbours the Yamadas
Iblard Jikan
Ghibli background art
Kazuo Oga
Yoji Takeshige
Nizo Yamamoto
Naoya Tanaka
""",
      k="""Studio Kajino
Studio Ghibli Records
Tokuma Japan
Animage
Ghibli ga Ippai
Ghibli Blu ray
Ghibli Laserdisc
Festival Ghibli
Ghibli and Pixar
John Lasseter
Pete Docter
The Boy and the Heron Oscar
The Wind Rises Oscar nomination
Spirited Away Oscar win
Golden Bear 2002
Yubaba's bathhouse
Bathhouse
Boiler room
Spirit world
""",
      merge=True),
]
