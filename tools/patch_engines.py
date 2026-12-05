"""Rewrite selected prompt ids, texts and answer lists in data/puzzles.json."""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
from curated.util import L

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'puzzles.json')
puzzles = json.load(open(DATA))
by = {p['id']: p for p in puzzles}

def set_all(pid, text, block, tier='deepcut'):
    p = by[pid]
    p['text'] = text
    existing = {a['answer'].lower() for a in p['answers']}
    extra = [x for x in L(block) if x.lower() not in existing]
    p['answers'] += [{'answer': x, 'tier': tier} for x in extra]
    print(pid, len(p['answers']))

set_all('lang-shape', 'Name a shape or polygon', """
Aquiline
Arrow
Asterisk
Astroid
Blob
Boomerang
Bow
Brace
Bracket
Butterfly
Cardioid
Catacaustic
Caustic
Chevron
Chord
Circle
Circular segment
Circular sector
Cone
Crescent
Cross
Cuboid
Curve
Cusp
Cycloid
Decagon
Deltiode
Deltoid
Diagonal
Diamond
Dodecagon
Dodecahedron
Dome
Dot
Double helix
Drop
Ellipse
Ellipsoid
Enneacontagon
Enneadecagon
Enneagon
Equilateral
Figure eight
Fractal
Frustum
Gear
Globe
Gomboc
Half circle
Heart
Heptagon
Heptakaidecagon
Heptagram
Hexadecagon
Hexagon
Hexagram
Hexahedron
Horseshoe
Hourglass
Hyperbola
Hyperboloid
Icosahedron
Icosidodecahedron
Isosceles
Kite
Lemniscate
Lens
Line
Lozenges
Mandala
Mobius strip
Monogon
Moon
Nephroid
Nonagon
Nub
Oblong
Obtuse
Octadecagon
Octagon
Octagram
Octahedron
Ogee
Ogive
Oval
Parabola
Paraboloid
Parallelepiped
Parallelogram
Pentadecagon
Pentagon
Pentagram
Perpendicular
Pie
Platonic solid
Point
Polygon
Polyhedron
Prism
Pyramid
Quadrant
Quadrilateral
Quatrefoil
Rectangle
Reuleaux triangle
Rhomboid
Rhombus
Rings
Rotor
Saddle
Sector
Segment
Septahedron
Sextant
Shield
Sided polygon
Sphere
Spiral
Square
Star
Star polygon
Stereogram
Superellipse
Swastika
Tartan
Tessellation
Tetrahedron
Torus
Trapezium
Trapezoid
Tredecagon
Trefoil
Triangle
Tridecagon
Trigon
Triquetra
Triskelion
Truncated cube
Venn diagram
Vesica piscis
Wedge
Wheel
Yin yang
Zigzag
""", tier='deepcut')

set_all('hist-ukpm', 'Name a British prime minister', """
Boris Johnson
Liz Truss
Rishi Sunak
Keir Starmer
Theresa May
David Cameron
Gordon Brown
Tony Blair
John Major
Margaret Thatcher
James Callaghan
Harold Wilson
Edward Heath
Alec Douglas-Home
Harold Macmillan
Anthony Eden
Winston Churchill
Clement Attlee
Neville Chamberlain
Ramsay MacDonald
Stanley Baldwin
Andrew Bonar Law
David Lloyd George
H. H. Asquith
Henry Campbell-Bannerman
Arthur Balfour
Robert Gascoyne-Cecil
Archibald Primrose
William Ewart Gladstone
Robert Cecil
Lord Salisbury
William Gladstone
Benjamin Disraeli
John Russell
Edward Smith-Stanley
Lord Derby
Henry John Temple
Lord Palmerston
George Hamilton-Gordon
Lord Aberdeen
Edward Geoffrey Smith-Stanley
George Canning
Robert Jenkinson
Lord Liverpool
Spencer Perceval
William Cavendish-Bentinck
Duke of Portland
William Grenville
Henry Addington
William Pitt the Younger
William Pitt the Elder
John Stuart
Lord Bute
Thomas Pelham-Holles
Duke of Newcastle
Henry Pelham
Spencer Compton
Wilmington
William Pulteney
Bath
Henry Pelham
John Carteret
Granville
Charles Watson-Wentworth
Rockingham
Augustus FitzRoy
Grafton
Frederick North
Lord North
William Petty
Shelburne
William Pitt
Duke of Devonshire
Earl of Bute
Viscount Goderich
Frederick John Robinson
George Grenville
Lord Grenville
Lord John Russell
Earl Russell
Viscount Melbourne
William Lamb
Earl of Derby
Lord Aberdeen
Earl of Rosebery
Marquess of Salisbury
Earl of Chatham
Duke of Newcastle
Lord Rockingham
Duke of Grafton
Lord Shelburne
Lord Liverpool
Baron Grenville
Lord Goderich
Viscount Palmerston
Lord Goderich
Viscount Sidmouth
Lord Grenville
Lord Hawkesbury
Lord Hawke
Lord Bute
Lord North
Lord Chatham
Lord Rockingham
Lord Shelburne
""", tier='schooler')

set_all('tech-app', 'Name an app or website', """
YouTube
Instagram
TikTok
Facebook
Twitter
Snapchat
WhatsApp
Reddit
Pinterest
LinkedIn
Spotify
Netflix
Discord
Twitch
Zoom
Slack
Notion
Figma
Canva
Dropbox
Google Drive
OneDrive
iCloud
Evernote
Trello
Asana
Monday
Airtable
ClickUp
Basecamp
Todoist
Things
Photoshop
Wikipedia
Amazon
Yahoo
DuckDuckGo
GitHub
Messenger
Telegram
Signal
WeChat
Line
KakaoTalk
Viber
Skype
Teams
Google Meet
Facetime
FaceTime
Google Maps
Apple Maps
Waze
Citymapper
Uber
Bolt
Lyft
Airbnb
Booking
Expedia
Trainline
Skyscanner
Monzo
Revolut
Starling
Wise
PayPal
Klarna
Amazon Prime
Disney Plus
Now TV
BritBox
iPlayer
All 4
ITVX
My5
Channel 4
Spotify
Apple Music
SoundCloud
Deezer
Tidal
Audible
Kindle
Goodreads
Pocket
Instapaper
Medium
Substack
WordPress
Blogger
Tumblr
Wix
Squarespace
Shopify
Etsy
eBay
Vinted
Depop
Gumtree
Facebook Marketplace
Rightmove
Zoopla
OnTheMarket
AutoTrader
Compare the Market
Go Compare
Confused
MoneySupermarket
ClearScore
Experian
Candy Crush
Angry Birds
Roblox
Fortnite
Minecraft
Among Us
Wordle
Duolingo
Strava
MyFitnessPal
Headspace
Calm
Medito
Forest
Beeminder
Habitica
Obsidian
Roam
Logseq
Bear
Craft
Ulysses
iA Writer
Drafts
Day One
Journey
Grid Diary
Diaro
Penzu
Monkkee
Workflowy
Dynalist
Checkvist
Legend
Nirvana
TickTick
OmniFocus
2Do
Remember The Milk
Any.do
Wunderlist
Microsoft To Do
Google Tasks
Loop Habit Tracker
Habitica
Beeminder
""", tier='schooler')

call = by['game-nintendo']
call['answers'] = [a for a in call['answers'] if a['tier'] != 'deepcut']
set_all('game-nintendo', 'Name a Nintendo character', """
Mario
Luigi
Peach
Bowser
Yoshi
Toad
Wario
Waluigi
Donkey Kong
Link
Zelda
Ganondorf
Kirby
Pikachu
Samus
Fox
Captain Falcon
Ness
Daisy
Rosalina
Toadette
Diddy Kong
Dixie Kong
Cranky Kong
Funky Kong
King K Rool
Kritter
Klump
Krusha
Zinger
Rambi
Enguarde
Squawks
Expresso
Winky
Very Gnawty
Really Gnawty
Master Necky
Queen B
Dumb Drum
Klaptrap
Klobber
Kaboom
Kannon
Kleever
Kudgel
King Zing
Kremling
Krockhead
Krunch
Kutlass
Slippa
Gnawty
Necky
Bristles
Click Clack
Flitter
Mincer
Mini Necky
Puftup
Squitter
Shuri
Snapjaw
Lockjaw
Glimmer
Lanky Kong
Tiny Kong
Chunky Kong
Candy Kong
Wrinkly Kong
Swanky Kong
Bluster Kong
Kiddy Kong
Dixie Kong
Danky Kang
Manky Kong
Mario
Luigi
Wart
Birdo
Shy Guy
Koopa Troopa
Koopa Paratroopa
Hammer Bro
Lakitu
Spiny
Boo
Dry Bones
Bowser Jr
Baby Bowser
Kamek
Iggy Koopa
Larry Koopa
Lemmy Koopa
Ludwig von Koopa
Morton Koopa Jr
Roy Koopa
Wendy O Koopa
Pom Pom
Boom Boom
Petey Piranha
Goomba
Monty Mole
Piranha Plant
Cheep Cheep
Blooper
Bullet Bill
Thwomp
Whomp
Chain Chomp
Bob-omb
Magikoopa
Toadsworth
Pianta
Noki
Plessie
Cappy
Tiara
Pauline
Donkey Kong Jr
Stanley the Bugman
Mario
Link
Toon Link
Young Link
Zelda
Sheik
Darunia
Ruto
Nabooru
Saria
Impa
Midna
Tingle
Fi
Groose
Ghirahim
Demise
Vaati
Agahnim
Zant
Majora
Skull Kid
Epona
Talon
Malon
Ingo
Anju
Kafei
Postman
Deku Tree
Great Deku Tree
Makar
Medli
King of Red Lions
Daphnes Nohansen Hyrule
Tetra
Linebeck
Byrne
Cole
Malladus
Hilda
Ravio
Yuga
Hestu
Sidon
Yunobo
Riju
Paya
Purah
Robbie
Impa
Kass
Beedle
Kiloton
Kirby
Meta Knight
King Dedede
Waddle Dee
Bandana Waddle Dee
Rick
Kine
Coo
Gooey
Marx
Dark Matter
Zero
Nightmare
Drawcia
Magolor
Taranza
Susie
Haltmann
Dark Meta Knight
Galacta Knight
Morpho Knight
Whispy Woods
Kracko
Lololo
Lalala
Samus
Zero Suit Samus
Ridley
Kraid
Mother Brain
Metroid
Dark Samus
SA-X
Adam Malkovich
Chozo
Space Pirate
Fox McCloud
Falco Lombardi
Peppy Hare
Slippy Toad
Wolf O'Donnell
Andross
General Pepper
Krystal
Panther Caroso
Leon Powalski
Pigma Dengar
Captain Falcon
Blood Falcon
Black Shadow
Samurai Goroh
Dr Stewart
Jody Summer
Pico
Ness
Lucas
Paula
Jeff
Poo
Porky
Giygas
Masked Man
Mr Saturn
Duster
Kumatora
Boney
Shulk
Reyn
Fiora
Dunban
Melia
Riki
Zanza
Mumkhar
Metal Face
Inkling
Callie
Marie
Pearl
Marina
Shiver
Frye
Big Man
DJ Octavio
Judd
Lil Judd
Mr Grizz
Pit
Palutena
Dark Pit
Medusa
Hades
Viridi
Phosphora
Arlon
Magnus
Marth
Chrom
Lucina
Robin
Ike
Roy
Corrin
Byleth
Edelgard
Dimitri
Claude
Lyn
Hector
Eliwood
Ephraim
Eirika
Soren
Micaiah
Black Knight
Anna
Villager
Isabelle
Tom Nook
Timmy
Tommy
KK Slider
Reese
Cyrus
Mabel
Sable
Label
Brewster
Redd
Gulliver
Blathers
Celeste
Kicks
Harvey
Rover
Resetti
Don Resetti
Saharah
Leif
Lottie
Digby
Orville
Wilbur
Zipper
Jack
Franklin
Jingle
Pavé
""", tier='schooler')

json.dump(puzzles, open(DATA, 'w'), indent=1, ensure_ascii=False)
open(DATA, 'a').write('\n')
print('saved')
