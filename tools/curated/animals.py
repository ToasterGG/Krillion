from .util import Q

DOGS = """Labrador Retriever|Labrador
Cocker Spaniel
English Springer Spaniel|Springer Spaniel
Staffordshire Bull Terrier|Staffy
Jack Russell Terrier|Jack Russell
Border Collie
German Shepherd|Alsation
Golden Retriever
Poodle
Bulldog|English Bulldog
Pug
Beagle
Chihuahua
Yorkshire Terrier|Yorkie
Shih Tzu
Bichon Frise
Cavalier King Charles Spaniel
Dachshund|Sausage Dog
Boxer
Rottweiler
Dobermann|Doberman
Great Dane
Husky|Siberian Husky
Dalmatian
Whippet
Greyhound
Lurcher
Pomeranian
Maltese
Schnauzer
Corgi|Pembroke Welsh Corgi
Collie|Rough Collie
West Highland Terrier|Westie
Scottish Terrier|Scottie
Bull Terrier
American Bully
French Bulldog|Frenchie
Pekingese
Papillon
Chow Chow
Akita
Shiba Inu
Bernese Mountain Dog
Saint Bernard
Newfoundland
Old English Sheepdog
Shetland Sheepdog|Sheltie
Border Terrier
Cairn Terrier
Fox Terrier
Airedale Terrier
Bedlington Terrier
Irish Setter
English Setter
Gordon Setter
Pointer|English Pointer
Weimaraner
Vizsla
Brittany
Cockerpoo|Cockapoo
Labradoodle
Goldendoodle
Cavapoo
Maltipoo
Sprocker
Springer Spaniel
Sussex Spaniel
Clumber Spaniel
Field Spaniel
Welsh Springer Spaniel
American Cocker Spaniel
King Charles Spaniel
Tibetan Spaniel
Japanese Chin
Havanese
Lowchen
Lhasa Apso
Tibetan Terrier
Kerry Blue Terrier
Soft Coated Wheaten Terrier
Glen of Imaal Terrier
Irish Terrier
Manchester Terrier
Norwich Terrier
Norfolk Terrier
Dandie Dinmont Terrier
Skye Terrier
Sealyham Terrier
Welsh Terrier
Lakeland Terrier
Patterdale Terrier
Jackapoo
Jug
Puggle
Schnoodle
Cockalier
Beaglier
Basset Hound
Bloodhound
Foxhound|English Foxhound
Harrier
Otterhound
Dachshund
Beauceron
Briard
Picardy Shepherd
Belgian Malinois|Malinois
Belgian Tervuren
Groenendael
Laekenois
Dutch Shepherd
White Swiss Shepherd
Berger Blanc Suisse
Maremma Sheepdog
Pyrenean Mountain Dog|Great Pyrenees
Anatolian Shepherd
Kangal
Komondor
Kuvasz
Puli
Pumi
Mudi
Slovak Cuvac
Tatra Shepherd
Sarplaninac
Tornjak
Cao de Castro Laboreiro
Portuguese Sheepdog
Estrela Mountain Dog
Spanish Mastiff
Pyrenean Mastiff
Dogo Argentino
Fila Brasileiro
Cane Corso
Neapolitan Mastiff
Bullmastiff
Mastiff|English Mastiff
Tibetan Mastiff
Leonberger
Landseer
Hovawart
Black Russian Terrier
South Russian Ovcharka
Caucasian Shepherd
Central Asian Shepherd
Aidi
Atlas Mountain Dog
Sloughi
Saluki
Afghan Hound
Borzoi
Deerhound|Scottish Deerhound
Irish Wolfhound
Azawakh
Tazi
Chart Polski
Hungarian Greyhound
Ibizan Hound
Pharaoh Hound
Cirneco dell'Etna
Portuguese Podengo
Basenji
Rhodesian Ridgeback
Thai Ridgeback
Peruvian Hairless
Mexican Hairless|Xoloitzcuintli
Chinese Crested
American Hairless Terrier
Bolonka
Biewer Terrier
Russian Toy
Pražský Krysařík
Chihuahua
Chinese Foo
Schipperke
Eurasier
Keeshond
Finnish Spitz
Norwegian Elkhound
Swedish Vallhund
Lundehund
Icelandic Sheepdog
Buhund
Lapphund
Samoyed
Spitz
Alaskan Malamute
Greenland Dog
Canadian Eskimo Dog
Sakhalin Husky
Chinook
Eurohound
Greyhound
Galgo
Borzoi
Silken Windhound
Whippet
Italian Greyhound
Magyar Agar
Polish Greyhound
Spanish Greyhound
Chart Polski
Kazakh Tazy
Taigan
Bakhmull
Afghan Hound
Tibetan Hound
Bhutanese Mastiff
Lhasa Apso
Shih Tzu
Tibetan Spaniel
Japanese Terrier
Japanese Spitz
Japanese Chin
Japanese Akita
Shiba Inu
Kishu
Shikoku
Kai Ken
Hokkaido
Sakhalin
Korean Jindo
Korean Sapsali
Korean Mastiff
Donggyeongi
Nureongi
Taiwan Dog
Formosan Mountain Dog
Shar Pei
Chongqing Dog
Xiasi Quan
Tibetan Kyi Apso
Tibetan Mastiff
Bhutanese Mastiff
New Guinea Singing Dog
Dingo
Carolina Dog
Village Dog
Indian Pariah Dog
Africanis
Basenji
Azawakh
Sloughi
Saluki
Kangal
Akbash
Anatolian Shepherd
Canaan Dog
Sinai Desert Dog
Saluki
Armant
Baladi
Abaza
Kars
Tarsus Catalburun
Zerdava
Tonya Finosu
Kilis
Rize Kodu Kuyruk
Coban Kopegi
Guregh
Armenian Gampr
Georgian Shepherd
Nagazi
Alabai
Ovtcharka|South Russian Ovcharka
Slovak Cuvac
Romanian Mioritic
Bucovina Shepherd
Carpathian Shepherd
Polish Tatra
Podhalan
Kuvasz
Komondor
Mudi
Puli
Pumi
Ratonero
Maneto
Andalusian Hound
Ibizan Hound
Majorca Shepherd
Catalonian Donkey Dog
Basque Shepherd
Labrit
Chien de Montagne des Pyrénées
Berger Picard
Beauceron
Briard
Berger de Beauce
Bleu de Gascogne
Gascon Saintongeois
Poitevin
Billy
Ariegeois
Basset Bleu de Gascogne
Basset Fauve de Bretagne
Basset Artésien
Grand Bleu de Gascogne
Petit Bleu de Gascogne
Griffon Bleu
Griffon Fauve
Griffon Nivernais
Griffon Vendéen
Briquet
Basset Hound
Bloodhound
Beagle
Harrier
Foxhound
Otterhound
Dachshund|Sausage Dog
Bracke
Alpine Dachsbracke
Drever
Hamiltonstovare
Schillerstovare
Hygenhund
Dunker
Halden Hound
Finnish Hound
Estonian Hound
Lithuanian Hound
Serbian Hound
Posavac Hound
Istrian Hound
Barak
Bosnian Broken-Haired Hound
Montenegrin Mountain Hound
Transylvanian Hound
Hungarian Greyhound
Erdelyi Kopo
Copoi Ardelenesc
Ciobanesc Romanesc
Slovak Kopov
Czechoslovakian Wolfdog
Saarloos Wolfdog
Tamaskan
Utonagan
Northern Inuit
Utah
""".strip().split("\n")


def L(s):
    return [x.strip() for x in s.split("\n") if x.strip()]


BANKS = [
    Q("ani-dog", "Name a dog breed",
      p="""Labrador Retriever|Labrador
Cocker Spaniel
Staffordshire Bull Terrier|Staffy
Jack Russell Terrier|Jack Russell
Border Collie
German Shepherd|Alsatian
Golden Retriever
Poodle
Bulldog|English Bulldog
Pug
Beagle
Chihuahua
Yorkshire Terrier|Yorkie
Shih Tzu
Bichon Frise
Cavalier King Charles Spaniel
Dachshund|Sausage Dog
Boxer
Rottweiler
Dobermann|Doberman
Great Dane
Husky|Siberian Husky
Dalmatian
Whippet
Greyhound
Pomeranian
French Bulldog|Frenchie
Corgi|Pembroke Welsh Corgi
Springer Spaniel|English Springer Spaniel
Bull Terrier
Schnauzer
Maltese
Shetland Sheepdog|Sheltie
Bernese Mountain Dog
Saint Bernard
Newfoundland
Collie|Rough Collie
West Highland Terrier|Westie
Scottish Terrier|Scottie
Chow Chow
Akita
Shiba Inu
Basset Hound
Lurcher
Cockapoo|Cockerpoo
Labradoodle
""",
      t="""Portuguese Water Dog
Weimaraner
Vizsla
Pointer|English Pointer
Irish Setter
English Setter
Gordon Setter
Border Terrier
Cairn Terrier
Fox Terrier|Wire Fox Terrier
Airedale Terrier
Bedlington Terrier
Bullmastiff
Mastiff
Neapolitan Mastiff
Presna Canario
Dogo Argentino
Cane Corso
Leonberger
Old English Sheepdog
Bearded Collie
Belgian Malinois|Malinois
Dutch Shepherd
Bouvier
Kuvasz
Komondor
Puli
Samoyed
Alaskan Malamute
Norwegian Elkhound
Finnish Spitz
Keeshond
Shar Pei
Chinese Crested
Mexican Hairless|Xoloitzcuintli
Peruvian Hairless
Basenji
Rhodesian Ridgeback
Saluki
Afghan Hound
Borzoi
Deerhound|Scottish Deerhound
Irish Wolfhound
Otterhound
Bloodhound
Foxhound|English Foxhound
Beauceron
Briard
Berger Picard
Picardy Shepherd
Pyrenean Mountain Dog
Great Pyrenees
Anatolian Shepherd
Kangal
Tibetan Mastiff
Hovawart
Black Russian Terrier
Caucasian Shepherd
Central Asian Shepherd
Sarplaninac
Estrela Mountain Dog
Portuguese Sheepdog
Maremma Sheepdog
Slovak Cuvac
Tatra Shepherd
Polish Lowland Sheepdog
Pumi
Mudi
Schipperke
Eurasier
Lundehund
Swedish Vallhund
Icelandic Sheepdog
Lapphund
Kishu
Shikoku
Kai Ken
Hokkaido
Korean Jindo
Taiwan Dog
New Guinea Singing Dog
Dingo
Carolina Dog
Catalburun
Armant
Canaan Dog
Saluki
Azawakh
Sloughi
Italian Greyhound
Silken Windhound
Galgo
Magyar Agar
Polish Greyhound
Chart Polski
Taigan
Tazy
Ibizan Hound
Pharaoh Hound
Cirneco dell'Etna
Podengo Portugues
Thai Ridgeback
Bolonka
Russian Toy
Biewer Terrier
Prazsky Krysarik
Japanese Chin
Tibetan Spaniel
Lhasa Apso
Tibetan Terrier
Havanese
Lowchen
Kerry Blue Terrier
Soft Coated Wheaten Terrier
Irish Terrier
Glen of Imaal Terrier
Manchester Terrier
Norwich Terrier
Norfolk Terrier
Dandie Dinmont Terrier
Skye Terrier
Sealyham Terrier
Welsh Terrier
Lakeland Terrier
Patterdale Terrier
Sussex Spaniel
Clumber Spaniel
Field Spaniel
Welsh Springer Spaniel
American Cocker Spaniel
King Charles Spaniel
Cavalier King Charles Spaniel
Papillon
Japanese Spitz
Korean Sapsali
Formosan Mountain Dog
Chongqing Dog
Xiasi Quan
Tibetan Kyi Apso
Coban Kopegi
Abaza
Kars
Zerdava
Tonya Finosu
Kilis
Rize Kodu Kuyruk
Armenian Gampr
Georgian Shepherd
Nagazi
Romanian Mioritic
Bucovina Shepherd
Carpathian Shepherd
Podhalan
Ratonero
Maneto
Andalusian Hound
Majorca Shepherd
Catalonian Donkey Dog
Basque Shepherd
Labrit
Berger de Beauce
Bleu de Gascogne
Gascon Saintongeois
Poitevin
Billy
Ariegeois
Basset Bleu de Gascogne
Basset Fauve de Bretagne
Basset Artesien
Grand Bleu de Gascogne
Petit Bleu de Gascogne
Griffon Bleu
Griffon Fauve
Griffon Nivernais
Griffon Vendeen
Briquet
Alpine Dachsbracke
Drever
Hamiltonstovare
Schillerstovare
Hygenhund
Dunker
Halden Hound
Finnish Hound
Estonian Hound
Lithuanian Hound
Serbian Hound
Posavac Hound
Istrian Hound
Barak
Bosnian Broken-Haired Hound
Montenegrin Mountain Hound
Transylvanian Hound
Erdelyi Kopo
Copoi Ardelenesc
Slovak Kopov
Czechoslovakian Wolfdog
Saarloos Wolfdog
Tamaskan
Utonagan
Northern Inuit
Bullmastiff""",
      s="""Affenpinscher
Afghan Hound
Aidi
Akbash
Alano Espanol
Alaskan Husky
Alpine Spaniel
American Akita
American Bully
American Eskimo Dog
American Leopard Hound
American Pit Bull Terrier
American Staffordshire Terrier
Anglo-Francais de Petite Venerie
Appenzeller Sennenhund
Argentine Dogo
Australian Cattle Dog
Australian Kelpie
Australian Shepherd
Australian Silky Terrier
Australian Stumpy Tail Cattle Dog
Australian Terrier
Austrian Black and Tan Hound
Austrian Pinscher
Azawakh
Barbet
Basenji
Basset Artesien Normand
Bavarian Mountain Hound
Beagle-Harrier
Bearded Collie
Beauceron
Bedlington Terrier
Belgian Shepherd|Groenendael
Bergamasco
Berger Blanc Suisse
Berger des Pyrenees
Berger Picard
Bernese Mountain Dog
Bichon Havanais
Billy
Black and Tan Coonhound
Black Mouth Cur
Black Norwegian Elkhound
Blue Lacy
Bluetick Coonhound
Boerboel
Bolognese
Border Terrier
Borzoi
Bosnian Coarse-haired Hound
Boston Terrier
Bouvier des Flandres
Boykin Spaniel
Bracco Italiano
Braque d'Auvergne
Braque du Bourbonnais
Braque Francais
Brazilian Terrier
Briard
Briquet Griffon Vendeen
Brittany
Broholmer
Brussels Griffon
Bull Arab
Bull Terrier
Bulldog
Bullmastiff
Cairn Terrier
Canaan Dog
Canadian Eskimo Dog
Cane Corso
Cardigan Welsh Corgi
Carlin
Carolina Dog
Catahoula Leopard Dog
Catalan Sheepdog
Caucasian Shepherd Dog
Cavalier King Charles Spaniel
Central Asian Shepherd Dog
Cesky Terrier
Chesapeake Bay Retriever
Chien Francais Blanc et Noir
Chihuahua
Chinook
Chippiparai
Chow Chow
Cierny Sery
Cirneco dell'Etna
Clumber Spaniel
Cocker Spaniel
Collie
Continental Bulldog
Coton de Tulear
Curly Coated Retriever
Dachshund
Dalmatian
Dandie Dinmont Terrier
Danish Swedish Farmdog
Deerhound
Dobermann
Dogo Argentino
Dogue de Bordeaux
Drentse Patrijshond
Drever
Dunker
Dutch Shepherd
Dutch Smoushond
East Siberian Laika
English Cocker Spaniel
English Foxhound
English Mastiff
English Setter
English Shepherd
English Springer Spaniel
English Toy Terrier
Entlebucher
Estrela Mountain Dog
Eurasier
Field Spaniel
Fila Brasileiro
Finnish Lapphund
Finnish Spitz
Flat Coated Retriever
Fox Terrier
French Bulldog
French Spaniel
German Longhaired Pointer
German Pinscher
German Shepherd
German Shorthaired Pointer
German Spitz
German Wirehaired Pointer
Giant Schnauzer
Glen of Imaal Terrier
Golden Retriever
Gordon Setter
Grand Basset Griffon Vendeen
Great Dane
Great Pyrenees
Greater Swiss Mountain Dog
Greenland Dog
Greyhound
Griffon Bruxellois
Hamiltonstovare
Hanover Hound
Harrier
Havanese
Hokkaido
Hovawart
Hungarian Greyhound
Hungarian Puli
Ibizan Hound
Icelandic Sheepdog
Indian Spitz
Irish Red and White Setter
Irish Setter
Irish Terrier
Irish Water Spaniel
Irish Wolfhound
Italian Greyhound
Jack Russell Terrier
Japanese Chin
Japanese Spitz
Japanese Terrier
Jindo
Kai Ken
Kangal
Karelian Bear Dog
Keeshond
Kerry Beagle
Kerry Blue Terrier
King Charles Spaniel
Kishu
Komondor
Kooikerhondje
Kuvasz
Labrador Retriever
Lagotto Romagnolo
Lakeland Terrier
Lancashire Heeler
Landseer
Lapponian Herder
Large Munsterlander
Leonberger
Lhasa Apso
Löwchen
Magyar Agar
Maltese
Manchester Terrier
Maremma Sheepdog
Miniature Pinscher
Miniature Schnauzer
Mountain Cur
Mudi
Neapolitan Mastiff
Newfoundland
Norfolk Terrier
Norwegian Buhund
Norwegian Elkhound
Norwegian Lundehund
Norwich Terrier
Nova Scotia Duck Tolling Retriever
Old English Sheepdog
Old Danish Pointer
Otterhound
Papillon
Parson Russell Terrier
Patterdale Terrier
Pekingese
Peruvian Inca Orchid
Petit Basset Griffon Vendeen
Pharaoh Hound
Podenco Canario
Pointer
Polish Greyhound
Polish Lowland Sheepdog
Pomeranian
Pont-Audemer Spaniel
Poodle
Portuguese Podengo
Portuguese Pointer
Portuguese Sheepdog
Portuguese Water Dog
Pudelpointer
Pug
Puli
Pumi
Pyrenean Mastiff
Pyrenean Shepherd
Rafeiro do Alentejo
Ratonero Bodeguero Andaluz
Redbone Coonhound
Rhodesian Ridgeback
Rottweiler
Russian Black Terrier
Russian Toy
Russian Tsvetnaya Bolonka
Saint Bernard
Saluki
Samoyed
Sapsali
Sarplaninac
Schapendoes
Schipperke
Scottish Terrier
Sealyham Terrier
Segugio Italiano
Shar Pei
Shetland Sheepdog
Shiba Inu
Shih Tzu
Shikoku
Siberian Husky
Silken Windhound
Skye Terrier
Sloughi
Slovak Cuvac
Slovensky Kopov
Small Munsterlander
Smooth Fox Terrier
Soft Coated Wheaten Terrier
South Russian Ovcharka
Spanish Mastiff
Spanish Water Dog
Spinone Italiano
Stabyhoun
Staffordshire Bull Terrier
Standard Schnauzer
Sussex Spaniel
Swedish Vallhund
Swedish Elkhound
Tatra Shepherd Dog
Teddy Roosevelt Terrier
Thai Bangkaew Dog
Thai Ridgeback
Tibetan Mastiff
Tibetan Spaniel
Tibetan Terrier
Tornjak
Tosa
Toy Fox Terrier
Toy Manchester Terrier
Transylvanian Hound
Treeing Walker Coonhound
Vizsla
Volpino Italiano
Weimaraner
Welsh Corgi
Welsh Sheepdog
Welsh Springer Spaniel
Welsh Terrier
West Highland White Terrier
West Siberian Laika
Whippet
Wire Fox Terrier
Wirehaired Pointing Griffon
Wirehaired Vizsla
Yakutian Laika
Yorkshire Terrier
""",
      r="""Alopekis
Alpine Dachsbracke
American Hairless Terrier
American Water Spaniel
Anglo-Francais de Grande Venerie
Ariégeois
Armant
Atlas Mountain Dog
Australian Stumpy Tail Cattle Dog
Austrian Pinscher
Azawakh
Bangkaew Dog
Barbado da Terceira
Barsoi
Basset Bleu de Gascogne
Basset Fauve de Bretagne
Bavarian Mountain Scent Hound
Beagle Harrier
Billy
Black Norwegian Elkhound
Blue Picardy Spaniel
Bosanski Ostrodlaki Gonic
Bouvier des Ardennes
Braque d'Auvergne
Braque Saint-Germain
Brazilian Guard Dog
Briquet Griffon Vendeen
Bulgarian Scenthound
Ca de Bestiar
Ca de Bou
Cao de Castro Laboreiro
Cao de Gado Transmontano
Cao Fila de Sao Miguel
Caravan Hound
Cardigan Corgi
Catahoula
Ceskoslovensky Vlcak
Chart Polski
Chien d'Artois
Chien de Montagne des Pyrenees
Chien Francais Tricolore
Chippiparai
Ciobanesc de Bucovina
Ciobanesc Mioritic
Cirneco
Cimarron Uruguayo
Continental Bulldog
Coonhound|Black and Tan Coonhound
Coton de Tulear
Cretan Hound
Cursinu
Dalmatian
Danish Broholmer
Dogo Sardesco
Dogue de Bordeaux
Drentse Patrijshond
Drever
Dunker
Dutch Smoushond
East European Shepherd
East Siberian Laika
Estonian Hound
Eurasier
Finnish Hound
French Spaniel
Gascon Saintongeois
Grand Griffon Vendeen
Great Anglo-French Tricolour Hound
Greenland Dog
Griffon Belge
Griffon Nivernais
Halden Hound
Hannoverscher Schweisshund
Hokkaido
Hortaya Borzaya
Hygenhund
Istrian Coarse-haired Hound
Istrian Short-haired Hound
Italian Pointing Dog
Jagdterrier
Japanese Akita
Japanese Spitz
Jindo
Kai Ken
Kangal Shepherd Dog
Karelian Bear Dog
Karjalankarhukoira
Kazakh Tazy
Kerry Beagle
Kishu
Kokoni
Komondor
Kooikerhondje
Korean Mastiff
Kraski Ovcar
Kunming Dog
Kyi Apso
Lagotto Romagnolo
Lakeland Terrier
Lancashire Heeler
Landseer
Lapponian Herder
Large Munsterlander
Latvian Hound
Leonberger
Lhasa Apso
Lithuanian Hound
Lucas Terrier
Magyar Agar
Mahratta Hound
Mallorquin Mastiff
Maremma and Abruzzes Sheepdog
Miniature American Shepherd
Miniature Bull Terrier
Montenegrin Mountain Hound
Mountain Cur
Mudi
Mudhol Hound
Nagazi
New Guinea Singing Dog
Norrbottenspets
Norwegian Buhund
Norwegian Lundehund
Nova Scotia Duck Tolling Retriever
Old Croatian Sighthound
Old Danish Pointer
Old English Bulldog
Otterhound
Pachon Navarro
Parson Russell Terrier
Perdiguero de Burgos
Peruvian Hairless Dog
Petit Bleu de Gascogne
Petit Griffon Bleu de Gascogne
Phalene
Picardy Spaniel
Plott Hound
Podenco Canario
Pointer Argentino
Polish Hound
Polish Hunting Dog
Ponte Audemer Spaniel
Porcelaine
Portuguese Pointer
Posavac Hound
Prague Ratter
Pražský Krysařík
Pudelpointer
Pugnaces Britanniae
Pyrenean Mastiff
Rafeiro do Alentejo
Rampur Greyhound
Redbone Coonhound
Romanian Shepherd
Rough Collie
Russian Spaniel
Russkiy Toy
Sabueso Espanol
Sakhalin Husky
Saluki
Sardinian Shepherd Dog
Schapendoes
Schillerstovare
Segugio Maremmano
Serbian Hound
Serbian Tricolour Hound
Shar Pei
Shetland Sheepdog
Shikoku
Silken Windhound
Skye Terrier
Slovakian Hound
Slovensky Cuvac
Smaland Hound
Small Swiss Hound
South Russian Ovcharka
Spanish Greyhound
Spanish Hound
Spinone Italiano
Stabyhoun
Styrian Coarse-haired Hound
Sussex Spaniel
Swedish Lapphund
Swedish Vallhund
Swiss Hound
Tahltan Bear Dog
Taiwan Dog
Teddy Roosevelt Terrier
Thai Bangkaew Dog
Tibetan Kyi Apso
Tiroler Bracke
Tornjak
Tosa Inu
Transylvanian Hound
Treeing Walker Coonhound
Tyrolean Hound
Valencian Terrier
Villano de Las Encartaciones
Villanuco de Las Encartaciones
Volpino Italiano
Welsh Bluetick
Welsh Hound
Welsh Sheepdog
West Siberian Laika
Westphalian Dachsbracke
Wetterhoun
Wirehaired Vizsla
Xoloitzcuintli
Yakutian Laika
Yorkshire Terrier
Zerdava
""",
      d="""Abaza
Abruzzese Mastiff
Africanis
Aidi
Aksaray Malaklisi
Alabai
Alpine Dachsbracke
Altai Sled Dog
American Bully
American Cocker Spaniel
American English Coonhound
American Eskimo Dog
American Leopard Hound
American Pit Bull Terrier
American Water Spaniel
Anatolian Shepherd
Anglo-Francais de Petite Venerie
Appenzeller Sennenhund
Armenian Gampr
Australian Kelpie
Australian Silky Terrier
Austrian Black and Tan Hound
Azerbaijani Shepherd
Bakhmull
Baladi Dog
Bangkaew
Barb
Barbet
Basenji
Basset Artesien Normand
Basset Hound
Bavarian Mountain Hound
Beagle Harrier
Beauceron
Bedlington Terrier
Bergamasco Shepherd
Berger des Pyrenees
Berger Picard
Biewer Terrier
Black Mouth Cur
Blue Lacy
Boerboel
Bolognese
Borzoi
Bouvier des Ardennes
Bouvier des Flandres
Bracco Italiano
Braque du Bourbonnais
Braque Francais
Brazilian Terrier
Broholmer
Brussels Griffon
Bucovina Shepherd
Bull Arab
Bully Kutta
Canaan Dog
Cao de Castro Laboreiro
Cao Fila de Sao Miguel
Carolina Dog
Catahoula Leopard Dog
Catalan Sheepdog
Caucasian Shepherd
Cavalier King Charles Spaniel
Cesky Fousek
Cesky Terrier
Chesapeake Bay Retriever
Chien Francais Blanc et Orange
Chihuahua
Chinese Crested
Chinook
Chippiparai
Chortaj
Cierny Sery
Cimarron Uruguayo
Clumber Spaniel
Coban Kopegi
Collie
Continental Bulldog
Coton de Tulear
Cretan Hound
Curly Coated Retriever
Cursinu
Czechoslovakian Wolfdog
Dachsbracke
Dalmatian
Dandie Dinmont Terrier
Danish Chicken Dog
Danish Swedish Farmdog
Dobermann
Dogo Argentino
Dogo Guatemalteco
Dogo Sardesco
Dogue de Bordeaux
Drentse Patrijshond
Drever
Dunker
Dutch Smoushond
East European Shepherd
English Toy Terrier
Entlebucher Mountain Dog
Estonian Hound
Estrela Mountain Dog
Fila Brasileiro
Finnish Lapphund
Flat Coated Retriever
Fox Terrier
French Spaniel
Gascon Saintongeois
German Longhaired Pointer
German Pinscher
German Spitz
German Wirehaired Pointer
Giant Schnauzer
Glen of Imaal Terrier
Grand Basset Griffon Vendeen
Grand Bleu de Gascogne
Grand Griffon Vendeen
Great Swiss Mountain Dog
Greenland Dog
Griffon Belge
Griffon Bruxellois
Griffon Nivernais
Halden Hound
Hanover Hound
Harrier
Havanese
Hokkaido
Hortaya Borzaya
Hovawart
Hungarian Greyhound
Hygenhund
Icelandic Sheepdog
Istrian Hound
Italian Greyhound
Jack Russell Terrier
Jagdterrier
Japanese Terrier
Kai Ken
Kangal
Karelian Bear Dog
Kars
Kazakh Tazy
Keeshond
Kerry Beagle
Kerry Blue Terrier
Kilis
King Charles Spaniel
Kishu
Komondor
Kooikerhondje
Korean Jindo
Korean Sapsali
Kuvasz
Kyi Apso
Labrit
Lagotto Romagnolo
Lakeland Terrier
Lancashire Heeler
Landseer
Lapphund
Large Munsterlander
Latvian Hound
Leonberger
Lhasa Apso
Lithuanian Hound
Lowchen
Lundehund
Magyar Agar
Majorca Shepherd Dog
Malinois
Manchester Terrier
Maneto
Maremma Sheepdog
Mastiff
Mekong Bobtail
Mexican Hairless
Miniature Pinscher
Miniature Schnauzer
Montenegrin Mountain Hound
Moscow Watchdog
Mudi
Munsterlander
Neapolitan Mastiff
Newfoundland
Norfolk Terrier
Norrbottenspets
Norwegian Buhund
Norwegian Elkhound
Norwich Terrier
Nova Scotia Duck Tolling Retriever
Old English Sheepdog
Old Danish Pointer
Otterhound
Papillon
Parson Russell Terrier
Patterdale Terrier
Pekingese
Peruvian Inca Orchid
Petit Basset Griffon Vendeen
Pharaoh Hound
Podenco Canario
Pointer
Polish Greyhound
Polish Hound
Polish Lowland Sheepdog
Pomeranian
Pont-Audemer Spaniel
Poodle
Portuguese Podengo
Portuguese Pointer
Portuguese Sheepdog
Portuguese Water Dog
Prazsky Krysarik
Pudelpointer
Pug
Puli
Pumi
Pyrenean Mastiff
Pyrenean Shepherd
Rafeiro do Alentejo
Rampur Greyhound
Ratonero
Redbone Coonhound
Rhodesian Ridgeback
Rize Kodu Kuyruk
Romanian Mioritic
Rottweiler
Rough Collie
Russian Black Terrier
Russian Spaniel
Russian Toy
Saint Bernard
Saluki
Samoyed
Sapsali
Sardinian Shepherd Dog
Sarplaninac
Schapendoes
Schipperke
Scottish Deerhound
Scottish Terrier
Sealyham Terrier
Segugio Italiano
Shar Pei
Shetland Sheepdog
Shiba Inu
Shih Tzu
Shikoku
Siberian Husky
Silken Windhound
Skye Terrier
Sloughi
Slovak Cuvac
Slovensky Kopov
Small Munsterlander
Soft Coated Wheaten Terrier
South Russian Ovcharka
Spanish Mastiff
Spanish Water Dog
Spinone Italiano
Stabyhoun
Staffordshire Bull Terrier
Standard Schnauzer
Sussex Spaniel
Swedish Elkhound
Swedish Vallhund
Tatra Shepherd Dog
Taigan
Tazy
Teddy Roosevelt Terrier
Thai Bangkaew Dog
Thai Ridgeback
Tibetan Kyi Apso
Tibetan Mastiff
Tibetan Spaniel
Tibetan Terrier
Tornjak
Tosa Inu
Toy Fox Terrier
Transylvanian Hound
Treeing Walker Coonhound
Vizsla
Volpino Italiano
Weimaraner
Welsh Corgi
Welsh Hound
Welsh Sheepdog
Welsh Springer Spaniel
Welsh Terrier
West Highland White Terrier
West Siberian Laika
Wetterhoun
Whippet
Wire Fox Terrier
Wirehaired Pointing Griffon
Wirehaired Vizsla
Xiasi Quan
Xoloitzcuintli
Yakutian Laika
Yorkshire Terrier
Zerdava""",
      k="""Abdul Rashid
Aidi
Alano Espanol
Alopekis
Alpine Spaniel
Alpine Dachsbracke
Alsakan Malamute
American Hairless Terrier
Argentine Dogo
Blue Paul Terrier
Braque d'Auvergne
Braque Saint-Germain
Bull Arab
Ca de Bestiar
Ca de Bou
Cane Paratore
Catahoula
Cesar Dog
Chien d'Artois
Cierny Sery
Continental Bulldog
Cuatro Ojos
Dogo Mallorquin
Dogue des Pyrénées
Drever
Elkhound
Estrela
Fila de Sao Miguel
German Keen
Grand Gascon Saintongeois
Griffon d'Artois
Happa Dog
Indian Pariah Dog
Istrian Shorthaired Hound
Jindo
Kyi Leo
Labrit
Lapphund
Lucas Terrier
Mahratta Hound
Mekong Bobtail
Miniature Fox Terrier
Moscow Watchdog
Mudhol Hound
Nagazi
Old Croatian Sighthound
Old English Bulldog
Pachon Navarro
Podenco Andaluz
Polish Tatra Sheepdog
Pugnaces Britanniae
Ratonero Bodeguero Andaluz
Rize Kodu Kuyruk
Sabueso Espanol
Sakhalin Husky
Sapsali
Segugio Maremmano
Skye Terrier
Styrian Coarse-haired Hound
Tahltan Bear Dog
Tiroler Bracke
Tyrolean Hound
Villanuco de Las Encartaciones
Welsh Bluetick
Westphalian Dachsbracke
Yakutian Laika"""),

    Q("ani-cat", "Name a cat breed",
      p="""Persian
Siamese
Maine Coon
Ragdoll
Bengal
Sphynx
British Shorthair
Scottish Fold
Abyssinian
Russian Blue
Burmese
Oriental Shorthair
Birman
Norwegian Forest Cat
Savannah
Devon Rex
Cornish Rex
Manx
Himalayan
Tonkinese
Turkish Angora
Turkish Van
Exotic Shorthair
Balinese
Munchkin
Snowshoe
Somali
Ragamuffin
Chartreux
Siberian
Bombay
Egyptian Mau
Korat
Ocicat
Japanese Bobtail
LaPerm
Selkirk Rex
Singapura
Peterbald
American Shorthair
American Bobtail
American Curl
Antipodean
Aphrodite
Arabian Mau
Asian
Australian Mist
Bambino
Bicolor
Brazilian Shorthair
British Longhair
Burmilla
California Spangled
Chantilly Tiffany
Chausie
Colorpoint Shorthair
Cymric
Domestic Longhair
Domestic Shorthair
Donskoy
Dragon Li
European Shorthair
Foldex
German Rex
Havana Brown
Highlander
Khao Manee
Kinkalow
Kurilian Bobtail
Lykoi
Minuet
Minuet
Napoleon
Nebelung
Neva Masquerade
Ojos Azules
Oregon Rex
Persian
Pixie-bob
Raas
Ragamuffin
Russian White
Russian Black
Russian Tabby
Sam Sawet
Serengeti
Skookum
Sokoke
Suphalak
Thai
Tiffany
Tiffanie
Toybob
Toyger
Ukrainian Levkoy
Van Cat
York Chocolate
Australian Mist
Turkish Angora
Turkish Van
""",
      t="""Welsh
Manx
Cymric
Kashmir
Chantilly
Tiffany
Tiffanie
Bombay
Burmilla
Burmese
Tonkinese
Singapura
Korat
Siamese
Balinese
Javanese
Thai
Khao Manee
Sam Sawet
Suphalak
Havana Brown
Oriental
Oriental Longhair
Oriental Shorthair
Colorpoint
Foreign White
Snowshoe
American Curl
American Bobtail
American Wirehair
Pixie-bob
Selkirk Rex
Devon Rex
Cornish Rex
LaPerm
Skookum
Sphynx
Donskoy
Bambino
Minskin
Ukrainian Levkoy
Peterbald
Kinkalow
Dwelf
Munchkin
Napoleon
Minuet
Scottish Fold
Scottish Straight
Highlander
Serengeti
Savannah
Chausie
Toyger
Bengal
Egyptian Mau
Arabian Mau
Ocicat
California Spangled
Australian Mist
Burmilla
Abyssinian
Somali
Ragamuffin
Ragdoll
Birman
Chartreux
Russian Blue
Russian White
Nebelung
British Shorthair
British Longhair
European Shorthair
Exotic Shorthair
Persian
Himalayan
Siberian
Norwegian Forest Cat
Maine Coon
Turkish Angora
Turkish Van
Manx
Cymric
Japanese Bobtail
Kurilian Bobtail
Korean Bobtail
Mekong Bobtail
Japanese Bobtail""",
      s="""Aegean
Aegean Cat
Aphrodite Giant
ArabCat
Bi-colour
Bicolor
Brazilian Shorthair
Bristol Cat
British Semi-longhair
Buckfast
Californian Spangled
Ceylon Cat
China Cat
Chini
Cyprus Cat
Cyprus Aphrodite
Dragon Li
Egean
Euphrates
Felis
German Rex
Grey Tabby
Harmonious
Havana
Indian Billi
Iranian
Javanese
Kellas Cat
Kerry Bog
Konkur
Lambkin
Lykoy
Maine
Mandalay
Manx
Me-kong
Mexican
Miniature
Minuet
Munchkin
Napoleon
New Zealand
Norsk
Ojos Azules
Oregon Rex
Persian
Peterbald
Pixie
Raas
Rex
Russian
Safari
Sakhalin
Serengeti
Seychellois
Siberian
Singapura
Skookum
Sokoke
Spanish
Sphynx
Sterling
Suphalak
Thai
Tibetan
Tiffanie
Tonkinese
Toybob
Toyger
Turkish
Ussuri
Van
Victoria
Viverral
Wila Krungthep
Wiring
Wong Mau
York
Yunnan
Zulu
Abyssinian
Angola
Bali
Bengal
Birman
Bombay
Brazilian
British
Burmese
Burmilla
Californian
Chantilly
Chartreux
Chausie
Colorpoint
Cornish
Cymric
Devon
Donskoy
Egyptian
European
Exotic
Foldex
German
Havana
Highlander
Himalayan
Japanese
Javanese
Khao
Kinkalow
Korat
Kurilian
LaPerm
Lykoi
Maine
Manx
Mekong
Minuet
Munchkin
Nebelung
Neva
Norwegian
Ocicat
Ojos
Oregon
Oriental
Persian
Peterbald
Pixie
Raas
Ragdoll
Ragamuffin
Russian
Scottish
Selkirk
Serengeti
Siamese
Siberian
Singapura
Snowshoe
Sokoke
Somali
Sphynx
Suphalak
Thai
Tiffanie
Tonkinese
Toyger
Turkish
Ukrainian
Van
York
""",
      r="""Aphrodite's Giant
Aegean
Arabian Mau
Asian
Bambino
California Spangled
Chausie
Colorpoint Shorthair
Dragon Li
Dwelf
Foldex
Foreign White
German Rex
Highlander
Khao Manee
Kinkalow
Kurilian Bobtail
Lykoi
Mekong Bobtail
Minskin
Minuet
Napoleon
Nebelung
Neva Masquerade
Ojos Azules
Oregon Rex
Peterbald
Pixie-bob
Raas
Sam Sawet
Serengeti
Skookum
Sokoke
Suphalak
Tennessee Rex
Thai
Tiffanie
Toybob
Toyger
Ukrainian Levkoy
Van Cat
York Chocolate
Kellas Cat
Cyprus Cat
Seychellois
Sakhalin Bobtail
Viverral
Sterling
Wila Krungthep
Wong Mau
Chini
Kellas
Konkur
Korean Bobtail
Japanese Bobtail
Chinese Li Hua
Thai Lilac
British Semi-longhair
Burmilla
Brazilian Shorthair
European Shorthair
Cyprus Aphrodite
Ceylon Cat
Indian Billi
Kashmir
Mandalay
Minuet
Oregon Rex
Rex Cornish
Russian White
Russian Black
Russian Tabby
Siberian
Thai Cat
Tibetan Cat
Turkish Van
Turkish Angora
Ussuri
Viverral""",
      d="""Abyssinian
American Bobtail
American Curl
American Shorthair
American Wirehair
Australian Mist
Balinese
Bengal
Birman
Bombay
British Longhair
British Shorthair
Burmilla
Chantilly-Tiffany
Chartreux
Colorpoint Shorthair
Cornish Rex
Cymric
Devon Rex
Domestic Longhair
Domestic Shorthair
Donskoy
Egyptian Mau
Exotic Shorthair
Havana Brown
Himalayan
Japanese Bobtail
Javanese
Korat
LaPerm
Maine Coon
Manx
Munchkin
Norwegian Forest Cat
Ocicat
Oriental Longhair
Persian
Ragamuffin
Ragdoll
Russian Blue
Scottish Fold
Selkirk Rex
Siamese
Siberian
Singapura
Snowshoe
Somali
Sphynx
Tonkinese
Turkish Angora
Turkish Van
Aegean
American Ringtail
Asian Semi-longhair
Bambino
Brazilian Shorthair
California Spangled
Chausie
Chinese Li Hua
Cyprus
Domestic
Dragon Li
Dwelf
European Shorthair
German Rex
Highlander
Khao Manee
Kinkalow
Korean Bobtail
Kurilian Bobtail
Lykoi
Mekong Bobtail
Minuet
Minskin
Napoleon
Nebelung
Neva Masquerade
Ojos Azules
Oregon Rex
Persian
Peterbald
Pixie-bob
Raas
Sam Sawet
Serengeti
Seychellois
Skookum
Sokoke
Suphalak
Tennessee Rex
Thai
Tiffanie
Toybob
Toyger
Ukrainian Levkoy
Van
York Chocolate
Yorkshire
Cornish
Abyssinian""",
      k="""Kellas Cat
Cyprus Cat
Seychellois
Sakhalin Bobtail
Viverral
Sterling
Wila Krungthep
Wong Mau
Chini
Konkur
Aphrodite's Giant
Dragon Li
Sam Sawet
Suphalak
Raas
Khao Manee
Minskin
Dwelf
Skookum
Kinkalow
Oregon Rex
Tennessee Rex
York Chocolate
Ukrainian Levkoy
Nebelung
Ojos Azules
Chantilly-Tiffany
Highlander
Serengeti
Toyger
Pixie-bob
Sokoke
LaPerm
Selkirk Rex
La Perm
Cornish Rex"""),

    Q("ani-bird", "Name a bird",
      p="""Robin
Sparrow
Blackbird
Pigeon
Seagull|Gull
Crow
Magpie
Blue tit
Great tit
Starling
Duck
Swan
Goose
Owl
Eagle
Hawk
Falcon
Penguin
Parrot
Budgie|Budgerigar
Canary
Chicken
Turkey
Peacock
Ostrich
Emu
Pelican
Flamingo
Heron
Kingfisher
Woodpecker
Cuckoo
Nightingale
Wren
Finch
Goldfinch
Chaffinch
Bullfinch
Greenfinch
Siskin
Linnet
Redpoll
Yellowhammer
Bunting
Skylark
Swift
Swallow
Martin|House Martin
Sand martin
Chiffchaff
Willow warbler
Blackcap
Whitethroat
Garden warbler
Sedge warbler
Reed warbler
Dunnock
Song thrush
Mistle thrush
Redwing
Fieldfare
Ring ouzel
Wheatear
Stonechat
Whinchat
Redstart
Spotted flycatcher
Pied flycatcher
Nuthatch
Treecreeper
Tree sparrow
House sparrow
Dipper
Grey wagtail
Pied wagtail
Yellow wagtail
Meadow pipit
Rock pipit
Tree pipit
Grey heron
Little egret
Great white egret
Cattle egret
Bittern
Cormorant
Shag
Gannet
Puffin
Guillemot
Razorbill
Kittiwake
Fulmar
Manx shearwater
Storm petrel
Petrel
Skua
Arctic skua
Great skua
Tern|Arctic tern
Common tern
Little tern
Sandwich tern
Roseate tern
Oystercatcher
Avocet
Curlew
Whimbrel
Godwit|Black-tailed godwit
Bar-tailed godwit
Redshank
Greenshank
Snipe
Woodcock
Jack snipe
Turnstone
Knot
Dunlin
Sanderling
Ringed plover
Golden plover
Grey plover
Lapwing
Ruff
Spotted redshank
Green sandpiper
Common sandpiper
Wood sandpiper
Purple sandpiper
Phalarope
Stone curlew
Dotterel
""",
      t="""Jackdaw
Rook
Jay
Chough
Raven
Hooded crow
Carrion crow
Coal tit
Long-tailed tit
Bearded tit
Crested tit
Marsh tit
Willow tit
Penduline tit
Waxwing
Redwing
Fieldfare
Ring ouzel
Golden oriole
Hoopoe
Roller
Bee-eater
Kingfisher
Wryneck
Lesser spotted woodpecker
Green woodpecker
Great spotted woodpecker
Three-toed woodpecker
Nuthatch
Treecreeper
Firecrest
Goldcrest
Wren
Dunnock
Corn bunting
Reed bunting
Ortolan bunting
Snow bunting
Lapland bunting
Twite
Serin
Hawfinch
Crossbill
Parrot crossbill
Scottish crossbill
Bullfinch
Rosefinch
Greenfinch
Goldfinch
Siskin
Redpoll
Linnet
Lesser redpoll
Mealy redpoll
Arctic redpoll
Chaffinch
Brambling
Tree sparrow
House sparrow
Yellowhammer
Cirl bunting
Corncrake
Quail
Partridge
Grey partridge
Red-legged partridge
Pheasant
Golden pheasant
Lady Amherst pheasant
Capercaillie
Black grouse
Red grouse
Ptarmigan
""",
      s="""Albatross
Wandering albatross
Black-browed albatross
Grey-headed albatross
Mollymawk
Petrel
Fulmar
Storm petrel
Leach's petrel
Wilson's petrel
Shearwater
Manx shearwater
Sooty shearwater
Balearic shearwater
Cory's shearwater
Great shearwater
Gannet
Cormorant
Shag
Pelican
Blue-footed booby
Gannet
Frigatebird
Tropicbird
White-tailed eagle
Golden eagle
Osprey
Kite|Red kite
Black kite
Marsh harrier
Hen harrier
Montagu's harrier
Pallid harrier
Goshawk
Sparrowhawk
Buzzard
Rough-legged buzzard
Honey buzzard
Kestrel
Merlin
Hobby
Peregrine
Lanner
Gyrfalcon
Eleonora's falcon
Red-footed falcon
Barn owl
Tawny owl
Little owl
Long-eared owl
Short-eared owl
Eagle owl
Snowy owl
Hawk owl
Pygmy owl
Scops owl
Nightjar
Swift
Alpine swift
Pallid swift
Cuckoo
Great spotted cuckoo
Yellow-billed cuckoo
Hoopoe
Bee-eater
Roller
Kingfisher
Hoopoe
Wryneck
Green woodpecker
Great spotted woodpecker
Lesser spotted woodpecker
Middle spotted woodpecker
White-backed woodpecker
Three-toed woodpecker
Black woodpecker
Grey-headed woodpecker
Syrian woodpecker
""",
      r="""Kakapo
Kea
Kaka
Tui
Bellbird
Fantail
Kereru
Kiwi
Weka
Pukeko
Takahe
Moa
Haast's eagle
Huia
Saddleback
Stitchbird
Kokako
Rock wren
Rifleman
Fernbird
Grey warbler
Tomtit
Robin|North Island robin
Whitehead
Yellowhead
Mohua
Long-tailed cuckoo
Shining cuckoo
Morepork
Laughing owl
Little owl
Barn owl
Southern boobook
Emu
Cassowary
Brolga
Jabiru
Brolga
Australian pelican
Kookaburra
Laughing kookaburra
Blue-winged kookaburra
Magpie-lark
Butcherbird
Currawong
Australian magpie
Willy wagtail
Superb fairy-wren
Splendid fairy-wren
Zebra finch
Gouldian finch
Cockatiel
Galah
Sulphur-crested cockatoo
Major Mitchell's cockatoo
Palm cockatoo
Cockatoo|Pink cockatoo
Rainbow lorikeet
Musk lorikeet
Scaly-breasted lorikeet
King parrot
Crimson rosella
Eastern rosella
Pale-headed rosella
Princess parrot
Eclectus parrot
Palm cockatoo
Budgerigar
Regent parrot
Superb parrot
Alexandra's parrot
Australian ringneck
Red-rumped parrot
Bourke's parrot
Turquoisine
Scarlet-chested parrot
""",
      d="""Bowerbird
Satin bowerbird
Spotted bowerbird
Regent bowerbird
Great bowerbird
Lyrebird
Superb lyrebird
Albert's lyrebird
Birds of paradise
Raggiana bird of paradise
Blue bird of paradise
King bird of paradise
Paradisaea
Manucode
Riflebird
Trumpetbird
Sicklebill
Astrapia
Parotia
Lophorina
Cicinnurus
Seleucidis
Ptiloris
Semioptera
Diphyllodes
Drepanornis
Epimachus
Loborhamphus
Paryphephorus
Hornbill
Rhinoceros hornbill
Great hornbill
Helmeted hornbill
Ground hornbill
Toucan
Keel-billed toucan
Toco toucan
Aracari
Mountain toucan
Curassow
Guineafowl
Vulturine guineafowl
Helmeted guineafowl
Crested guineafowl
Hoatzin
Hoatzin
Sunbittern
Kagu
Seriema
Bustard
Great bustard
Little bustard
Houbara bustard
Kori bustard
Secretary bird
Secretarybird
Crane
Common crane
Demoiselle crane
Sarus crane
Brolga
Siberian crane
Red-crowned crane
Sandhill crane
Whooping crane
Black-necked crane
White-naped crane
Hooded crane
Blue crane
Wattled crane
Stanley crane
Grey crowned crane
Black crowned crane
Rail
Water rail
Spotted crake
Baillon's crake
Little crake
Corncrake
Moorhen
Coot
Purple gallinule
Sora
Virginia rail
Sora rail
""",
      k="""Huia
Moa
Aepyornis
Elephant bird
Dodo
Passenger pigeon
Great auk
Labrador duck
Carolina parakeet
Ivory-billed woodpecker
Bachman's warbler
Eskimo curlew
Slender-billed curlew
Pink-headed duck
Spectacled cormorant
Japanese crested ibis
Crested shelduck
Alagoas curassow
Spix's macaw
Glaucous macaw
Kakapo
Takahe
Chatham island black robin
Seychelles warbler
Mauritius kestrel
California condor
Whooping crane
Waldrapp
Northern bald ibis
Bengal florican
Siberian crane
Orange-bellied parrot
Regent honeyeater
Helmeted hornbill
Philippine eagle
Great Indian bustard
Spoon-billed sandpiper
Atlantic puffin
"""),

    Q("ani-fish", "Name a fish",
      p="""Salmon
Trout
Cod
Haddock
Tuna
Mackerel
Herring
Sardine
Pilchard
Bass
Plaice
Sole
Halibut
Hake
Swordfish
Marlin
Shark
Ray|Manta ray
Eel
Carp
Goldfish
Guppy
Tetra
Angelfish
Clownfish
Catfish
Pike
Perch
Bream
Roach
Tench
Barbel
Chub
Dace
Rudd
Minnow
Gudgeon
Stickleback
Bitterling
Weatherfish
Zander
Mackerel
Pollack
Coalfish|Saithe
Whiting
Ling
Conger
Dogfish
Skate
Turbot
Brill
John Dory
Monkfish
Gurnard
Red mullet
Grey mullet
Sea bream
Sea bass
Wrasse
Blenny
Goby
Sculpin
Dragonet
Pipefish
Seahorse
Triggerfish
Pufferfish
Sunfish
Anglerfish
Lanternfish
Hatchetfish
Barracuda
Bonito
Wahoo
Sailfish
Spearfish
Opah
Yellowtail
Amberjack
Jack
Pompano
Snapper
Grouper
Wrasse
Parrotfish
Surgeonfish
Butterflyfish
Damselfish
Anemonefish
Gobies
Lionfish
Stonefish
Boxfish
Filefish
Remora
Cobia
Dolphinfish|Mahi mahi
Swordfish
Sturgeon
Paddlefish
Arapaima
Arawana
Piranha
Electric eel
Knifefish
Hatchetfish
Candiru
Corydoras
Pleco
Oscar
Discus
Angelfish
Ram
Gourami
Betta
Paradise fish
Gourami
Snakehead
Climbing perch
Anabas
Mudskipper
Archerfish
Hatchetfish
Pufferfish
Mola mola
Coelacanth
Lungfish
Bichir
Gar
Bowfin
""",
      t="""Cod
Haddock
Whiting
Saithe|Coalfish
Pollack
Ling
Hake
Halibut
Plaice
Lemon sole
Dover sole
Turbot
Brill
Megrim
Witch flounder
Dab
Flounder
Brill
Topknot
Monkfish
John Dory
Sea bass
Gurnard
Red gurnard
Tub gurnard
Grey gurnard
Mullet
Thick-lipped mullet
Golden grey mullet
Sea bream
Black bream
Couch's bream
Red bream
Bogue
Picarel
Pandora
Wrasse|Ballan wrasse
Cuckoo wrasse
Corkwing
Goldsinny
Rock cook
Blenny|Tompot blenny
Shanny
Goby
Sculpin
Dragonet
Butterfish
Sand eel
Sandeel
Sprat
Anchovy
Pilchard
Herring
Shad
Twaite shad
Allis shad
Salmon
Sea trout
Brown trout
Rainbow trout
Grayling
Char
Arctic char
Smelt
Whitefish
Vendace
Schelly
Powen
Gwyniad
Charr
Pike
Perch
Zander
Ruffe
Bream
Carp
Tench
Barbel
Chub
Dace
Roach
Rudd
Bleak
Silver bream
Crucian carp
Grass carp
Catfish
Wels catfish
Sturgeon
Sterlet
Burbot
Bitterling
Weatherfish
Gudgeon
Stone loach
Spined loach
Bullhead
Stickleback
Three-spined stickleback
Nine-spined stickleback
Minnow
Sunbleak
Pumpkinseed
Bass
Largemouth bass
Smallmouth bass
Bluegill
Crappie
Walleye
Muskellunge
Northern pike
Pickerel
Catfish
Channel catfish
Blue catfish
Flathead catfish
Bullhead
Paddlefish
Gar
Bowfin
Sturgeon
""",
      s="""Arowana
Arapaima
Pacu
Piranha
Red-bellied piranha
Black piranha
Silver dollar
Tetra|Neon tetra
Cardinal tetra
Glowlight tetra
Black widow tetra
Serpae tetra
Rummy-nose tetra
Ember tetra
Penguin tetra
Corydoras
Plecostomus
Otocinclus
Bristlenose
Whiptail
Twig catfish
Banjo catfish
Upside-down catfish
Glass catfish
Synodontis
Oscar
Discus
Angelfish
Ram cichlid
Kribensis
Jack Dempsey
Green terror
Firemouth
Convict cichlid
Jewel cichlid
Mbuna
Peacock cichlid
Frontosa
Tilapia
Guppy
Molly
Platy
Swordtail
Endler's livebearer
Betta|Siamese fighting fish
Gourami|Dwarf gourami
Pearl gourami
Kissing gourami
Giant gourami
Paradise fish
Climbing perch
Snakehead
Mudskipper
Archerfish
Scat
Monos
Milkfish
Barramundi
Threadfin
Tarpon
Bonefish
Ladyfish
Snook
Tarpon
Jack crevalle
Crevalle jack
Horse-eye jack
Blue runner
Rainbow runner
Amberjack
Yellowtail
Pompano
Permit
African pompano
Cobia
Remora
Dolphinfish
Wahoo
King mackerel
Spanish mackerel
Bonito
Skipjack
Albacore
Yellowfin
Bluefin
Bigeye
Dogtooth tuna
Frigate tuna
Bullet tuna
""",
      r="""Coelacanth
Lungfish
Queensland lungfish
African lungfish
South American lungfish
Bichir
Reedfish
Ropefish
Gar
Alligator gar
Longnose gar
Spotted gar
Bowfin
Arapaima
Pirarucu
Arawana
Silver arawana
Black arawana
Asian arawana
Elephant fish
Elephantnose fish
Mormyrid
Knifefish
Black ghost knifefish
Electric eel
Electric catfish
Candiru
Vampire fish
Payara
Traira
Wolf fish
Snakehead
Giant snakehead
Bullseye snakehead
Northern snakehead
Walking catfish
Climbing perch
Anabas
Gourami
Betta
Chocolate gourami
Licorice gourami
Sparkling gourami
Croaking gourami
Killifish
Rivulus
Flagfish
Pupfish
Livebearer
Four-eyed fish
Halfbeak
Needlefish
Flying fish
Saury
Medaka
Ricefish
Stickleback
Pipefish
Seahorse
Seadragon
Leafy seadragon
Weedy seadragon
Ghost pipefish
Trumpetfish
Cornetfish
Flute mouth
Snipefish
Shrimpfish
Razorfish
Snipe eel
Pelican eel
Gulper eel
Sackmouth eel
Fangtooth
Viperfish
Dragonfish
Hatchetfish
Lanternfish
Bristlemouth
Anglerfish
Football fish
Humpback anglerfish
Warty frogfish
Sargassum fish
""",
      d="""Anglerfish
Humpback anglerfish
Footballfish
Frogfish
Sargassum fish
Handfish
Spotted handfish
Red handfish
Blobfish
Snailfish
Mariana snailfish
Hadopelagic
Gulper eel
Pelican eel
Snipe eel
Sawtooth eel
Fangtooth
Viperfish
Dragonfish
Loosejaw
Hatchetfish
Lanternfish
Bristlemouth
Stoplight loosejaw
Barreleye
Spookfish
Macropinna
Telescopefish
Pearleye
Sabretooth
Black swallower
Gulper
Chiasmodon
Tripod fish
Bathypterois
Cusk eel
Grenadier
Rattail
Hagfish
Lamprey
Sea lamprey
Brook lamprey
River lamprey
Slimy eel
Salamander fish
Coelacanth
Latimeria
Lungfish
Bichir
Amphibious fish
Mudskipper
Walking catfish
Climbing gourami
Snakehead
Arapaima
Pirarucu
Arawana
Giant gourami
Gourami
Betta
Siamese fighting fish
Discus
Oscar
Peacock bass
Tigerfish
Goliath tigerfish
Payara
Piranha
Black piranha
Red-bellied piranha
Wimple piranha
Pacu
Tambacu
Silver dollar
Trahira
Wolf fish
Gymnotus
Electric eel
Electric catfish
Candiru
Vampire catfish
Pencil catfish
Banjo catfish
Hairy catfish
Walking catfish
""",
      k="""Coelacanth
Blobfish
Barreleye
Black swallower
Gulper eel
Fangtooth
Viperfish
Tripod fish
Humpback anglerfish
Footballfish
Handfish
Spotted handfish
Red handfish
Smooth handfish
Wolffish
Atlantic wolffish
Lungfish
Bichir
Snailfish
Mariana snailfish
Pseudoliparis
Notoliparis
Hadal snailfish
Abyssal cusk eel
Cusk eel
Grenadier
Rattail
Hagfish
Pacific hagfish
Sea lamprey
Salamanderfish
Amphibious fish
Mudskipper
Archerfish
Halfbeak
Needlefish
Flying fish
Saury
Snipefish
Seadragon
Leafy seadragon
Weedy seadragon
Ghost pipefish
Paddlefish
Sterlet
Beluga sturgeon
Kaluga sturgeon
Chinese paddlefish
"""),

    Q("ani-marine", "Name a sea creature",
      p="""Shark
Dolphin
Whale
Octopus
Squid
Jellyfish
Starfish
Crab
Lobster
Seal
Sea lion
Walrus
Sea turtle
Turtle
Ray
Stingray
Eel
Clownfish
Seahorse
Pufferfish
Swordfish
Tuna
Salmon
Cod
Herring
Sardine
Mackerel
Anchovy
Barracuda
Angelfish
Butterflyfish
Parrotfish
Wrasse
Grouper
Snapper
Bass
Plaice
Sole
Flounder
Halibut
Haddock
Plaice
Oyster
Mussel
Clam
Scallop
Cockle
Whelk
Razor clam
Prawn
Shrimp
Krill
Barnacle
Sea urchin
Sea cucumber
Sea anemone
Coral
Sponge
Jellyfish
Comb jelly
Man o' war|Portuguese man o' war
Sea snake
Sea krait
Moray eel
Conger eel
Electric eel
Hammerhead
Great white shark
Tiger shark
Whale shark
Basking shark
Blue shark
Mako
Nurse shark
Wobbegong
Thresher shark
Greenland shark
Megamouth
Goblin shark
Sawfish
Sawshark
Angel shark
Cookiecutter shark
Lanternshark
Dogfish
Cat shark
Port Jackson shark
Bull shark
Lemon shark
Reef shark
Blacktip
Whitetip
Spinner shark
Silky shark
Sand tiger
Sandbar shark
Dusky shark
Galapagos shark
Ground shark
Horn shark
Nursehound
""",
      t="""Beluga
Narwhal
Orca|Killer whale
Humpback whale
Blue whale
Fin whale
Sei whale
Minke whale
Bryde's whale
Grey whale
Right whale
Bowhead whale
Sperm whale
Pilot whale
Beaked whale
Cuvier's beaked whale
Bottlenose dolphin
Common dolphin
Spinner dolphin
Striped dolphin
Risso's dolphin
White-sided dolphin
White-beaked dolphin
Peale's dolphin
Dusky dolphin
Hourglass dolphin
Hector's dolphin
Maui's dolphin
Amazon river dolphin
Ganges river dolphin
Indus river dolphin
La Plata dolphin
Porpoise|Harbour porpoise
Vaquita
Dall's porpoise
Finless porpoise
Spectacled porpoise
Burmeister's porpoise
Sea otter
Marine otter
Giant otter
Harp seal
Harbour seal
Grey seal
Ringed seal
Bearded seal
Hooded seal
Leopard seal
Crabeater seal
Weddell seal
Ross seal
Elephant seal
Monk seal
Fur seal
Sea lion|California sea lion
Steller sea lion
Australian sea lion
Galapagos sea lion
Walrus
Dugong
Manatee
""",
      s="""Nautilus
Chambered nautilus
Cuttlefish
Giant cuttlefish
Flamboyant cuttlefish
Bobtail squid
Vampire squid
Humboldt squid
Giant squid
Colossal squid
Firefly squid
Glass squid
Reef squid
Caribbean reef squid
Bigfin reef squid
Octopus
Giant Pacific octopus
Common octopus
Blue-ringed octopus
Mimic octopus
Coconut octopus
Dumbo octopus
Blanket octopus
Seven-arm octopus
Argonaut
Paper nautilus
Nautilus
Mantis shrimp
Peacock mantis shrimp
Pistol shrimp
Cleaner shrimp
Brine shrimp
Tiger prawn
King prawn
Lobster|European lobster
American lobster
Spiny lobster
Slipper lobster
Squat lobster
Hermit crab
Fiddler crab
Ghost crab
Spider crab
Japanese spider crab
King crab
Snow crab
Dungeness crab
Blue crab
Stone crab
Mud crab
Yeti crab
Horseshoe crab
Christmas Island crab
Coconut crab
Decorator crab
Boxer crab
Arrow crab
Sea spider
Sea scorpion
Barnacle
Goose barnacle
Acorn barnacle
Sea squirt
Sea pork
Salp
Pyrosome
Comb jelly
Sea gooseberry
Ctenophore
Moon jellyfish
Lion's mane jellyfish
Box jellyfish
Irukandji
Sea wasp
Cannonball jellyfish
Mauve stinger
Compass jellyfish
Fried egg jellyfish
Portuguese man o' war
By-the-wind sailor
Velella
Bluebottle
Hydrozoan
Immortal jellyfish
Turritopsis
Crown jellyfish
""",
      r="""Sea pen
Sea pansy
Sea feather
Sea whip
Sea fan
Gorgonian
Red coral
Black coral
Staghorn coral
Brain coral
Elkhorn coral
Table coral
Mushroom coral
Pipe organ coral
Bubble coral
Torch coral
Hammer coral
Acropora
Pocillopora
Montipora
Zoanthid
Palythoa
Mushroom anemone
Bubble tip anemone
Magnificent sea anemone
Beadlet anemone
Snakelocks anemone
Dahlia anemone
Plumose anemone
Strawberry anemone
Sea urchin|Purple sea urchin
Green sea urchin
Slate pencil urchin
Sand dollar
Heart urchin
Sea biscuit
Brittle star
Feather star
Crinoid
Sea lily
Basket star
Crown of thorns
Sunflower sea star
Ochre sea star
Blue sea star
Cushion star
Common starfish
Spiny starfish
Blood star
Leather star
Sea cucumber
Sea apple
Pineapple sea cucumber
Black sea cucumber
Burrowing cucumber
Deep-sea cucumber
Pteropod
Sea butterfly
Sea angel
Sea hare
Nudibranch
Spanish dancer
Blue dragon
Glaucus
Sea slug
Chromodoris
Cone snail
Cone shell
Cowrie
Whelk
Dog whelk
Periwinkle
Limpets
Top shell
Turban shell
Abalone
Oyster|Pacific oyster
Portuguese oyster
Native oyster
Mussel|Blue mussel
Scallop|King scallop
Queen scallop
Clam|Razor clam
Venus clam
Surf clam
Giant clam
Geoduck
Cockle
Tellin
Sand gaper
Piddock
Shipworm
Cuttlebone
""",
      d="""Sea gooseberry
Ctenophore
Comb jelly
Beroe
Sea walnut
Salp
Pyrosome
Doliolid
Appendicularia
Larvacean
Sea squirt
Tunicate
Ascidian
Sea pork
Bottle squirt
Star squirt
Sea peach
Light bulb tunicate
Sea grape
Molgula
Ciona
Botryllus
Bluebell tunicate
Zoo plankton
Phytoplankton
Zooplankton
Krill|Antarctic krill
Copepod
Amphipod
Isopod
Giant isopod
Sea slater
Skeleton shrimp
Sand hopper
Whale louse
Sea spider
Sea mite
Horseshoe crab
Sea scorpion
Trilobite
Ammonite
Belemnite
Crinoid
Blastoid
Graptolite
Stromatolite
Sponge|Venus flower basket
Barrel sponge
Tube sponge
Breadcrumb sponge
Elephant ear sponge
Bath sponge
Glass sponge
Hexactinellid
Demosponge
Calcareous sponge
Sea walnut
Sea pen
Sea pansy
Sea feather
Sea whip
Sea fan
Gorgonian
Red coral
Black coral
Staghorn coral
Brain coral
""",
      k="""Vampire squid
Colossal squid
Giant squid
Mimic octopus
Blue-ringed octopus
Dumbo octopus
Blanket octopus
Glass squid
Firefly squid
Bobtail squid
Nautilus
Argonaut
Chambered nautilus
Yeti crab
Squat lobster
Mantis shrimp
Pistol shrimp
Immortal jellyfish
Turritopsis dohrnii
Irukandji
Box jellyfish
Portuguese man o' war
Bluebottle
Velella
By-the-wind sailor
Sea angel
Blue dragon
Glaucus atlanticus
Spanish dancer
Cone snail
Geoduck
Shipworm
Giant isopod
Skeleton shrimp
Sea spider
Stromatolite
Venus flower basket
Barrel sponge
Glass sponge
Sea walnut
Crown of thorns
Basket star
Feather star
Sea lily
Sunflower sea star
Ochre sea star
Blood star
Leather star
Sea apple
Black sea cucumber
Sea butterfly
Pteropod
Abyssal sea cucumber
Barreleye fish"""),

    Q("ani-dino", "Name a dinosaur",
      p="""Tyrannosaurus Rex|T rex|T-Rex
Triceratops
Stegosaurus
Brachiosaurus
Diplodocus
Velociraptor|Raptor
Spinosaurus
Ankylosaurus
Archaeopteryx
Allosaurus
Apatosaurus|Brontosaurus
Iguanodon
Pterodactyl|Pterodactylus
Plesiosaur
Mosasaurus
Parasaurolophus
Corythosaurus
Deinonychus
Dilophosaurus
Gallimimus
Compsognathus
Therizinosaurus
Carnotaurus
Giganotosaurus
Argentinosaurus
Baryonyx
Ceratosaurus
Plateosaurus
Protoceratops
Pachycephalosaurus
Styracosaurus
Utahraptor
Dracorex
Sauroposeidon
Supersaurus
Amargasaurus
Kentrosaurus
Euoplocephalus
Nodosaurus
Polacanthus
Hylaeosaurus
Megalosaurus
Cetiosaurus
Camarasaurus
Othnielosaurus
Dryosaurus
Hypsilophodon
Tenontosaurus
Camptosaurus
Muttaburrasaurus
Ouranosaurus
Edmontosaurus
Shantungosaurus
Saurolophus
Lambeosaurus
Hypacrosaurus
Maiasaura
Hadrosaurus
Bactrosaurus
Telmatosaurus
Gryposaurus
Prosaurolophus
Tyrannosaur
Albertosaurus
Daspletosaurus
Tarbosaurus
Yutyrannus
Sinosauropteryx
Oviraptor
Citipati
Anzu
Nomingia
Caudipteryx
Saurornitholestes
Troodon
Stenonychosaurus
Saurornithoides
Zanabazar
Byronosaurus
Ornithomimus
Struthiomimus
Gallimimus
Beishanlong
Deinocheirus
Alvarezsaurus
Mononykus
Shuvuuia
Segnosaurus
Erlikosaurus
Alxasaurus
Beipiaosaurus
Nothronychus
Falcarius
Yi qi
Scansoriopteryx
Epidexipteryx
Microraptor
Sinornithosaurus
Guanlong
Proceratosaurus
Coelophysis
Dilophosaurus
Cryolophosaurus
Ceratosaurus
Abelisaurus
Majungasaurus
Rugops
Carnotaurus
Indosuchus
Rajasaurus
Masiakasaurus
Noasaurus
""",
      t="""Compsognathus
Coelophysis
Plateosaurus
Massospondylus
Riojasaurus
Anchisaurus
Yunnanosaurus
Lufengosaurus
Melanorosaurus
Saturnalia
Eoraptor
Herrerasaurus
Staurikosaurus
Pisanosaurus
Lesothosaurus
Scutellosaurus
Scelidosaurus
Emausaurus
Heterodontosaurus
Fabrosaurus
Abrictosaurus
Lesothosaurus
Hypsilophodon
Dryosaurus
Camptosaurus
Tenontosaurus
Iguanodon
Mantellisaurus
Ouranosaurus
Probactrosaurus
Altirhinus
Muttaburrasaurus
Zalmoxes
Rhabdodon
Thescelosaurus
Parksosaurus
Bugenasaura
Orodromeus
Othnielia
Drinker
Nanosaurus
Gasparinisaura
Valdosaurus
Dysalotosaurus
Callovosaurus
Campylodon
Eolambia
Protohadros
Bactrosaurus
Gilmoreosaurus
Telmatosaurus
Tanius
Claosaurus
Huehuecanauhtlus
Lophorhothon
Eotrachodon
Hadrosaurus
Kritosaurus
Gryposaurus
Prosaurolophus
Saurolophus
Brachylophosaurus
Maiasaura
Edmontosaurus
Shantungosaurus
Anatotitan
Lambeosaurus
Corythosaurus
Hypacrosaurus
Olorotitan
Velafrons
Amurosaurus
Charonosaurus
Parasaurolophus
Tsintaosaurus
Jaxartosaurus
Aralosaurus
""",
      s="""Amargasaurus
Dicraeosaurus
Rebbachisaurus
Nigersaurus
Demandasaurus
Limaysaurus
Cathartesaura
Suuwassea
Apatosaurus
Brontosaurus
Barosaurus
Diplodocus
Seismosaurus
Supersaurus
Cetiosaurus
Patagosaurus
Haplocanthosaurus
Camarasaurus
Brachiosaurus
Giraffatitan
Sauroposeidon
Abydosaurus
Venenosaurus
Cedarosaurus
Paluxysaurus
Euhelopus
Mamenchisaurus
Omeisaurus
Shunosaurus
Datousaurus
Zigongosaurus
Bellusaurus
Jobaria
Nigerosaurus
Malawisaurus
Titanosaurus
Antarctosaurus
Bonitasaura
Rapetosaurus
Nemegtosaurus
Quaesitosaurus
Opisthocoelicaudia
Alamosaurus
Saltasaurus
Neuquensaurus
Laplatasaurus
Argyrosaurus
Lirainosaurus
Ampelosaurus
Magyarosaurus
Rapetosaurus
Isisaurus
Jainosaurus
Titanosaurus
Argentinosaurus
Futalognkosaurus
Puertasaurus
Dreadnoughtus
Patagotitan
Notocolossus
Rukwatitan
Sarmientosaurus
Uberabatitan
Trigonosaurus
Maxakalisaurus
Baurutitan
Gondwanatitan
Aeolosaurus
Overosaurus
Bonatitan
Rocasaurus
Neuquensaurus
Antarctosaurus
""",
      r="""Ceratopsian
Psittacosaurus
Protoceratops
Bagaceratops
Udanoceratops
Leptoceratops
Montanoceratops
Cerasinops
Prenoceratops
Graciliceratops
Zuniceratops
Turanoceratops
Pachyrhinosaurus
Achelousaurus
Einiosaurus
Rubeosaurus
Styracosaurus
Centrosaurus
Monoclonius
Diabloceratops
Albertaceratops
Medusaceratops
Xenoceratops
Spinops
Coronosaurus
Vagaceratops
Kosmoceratops
Mercuriceratops
Judiceratops
Wendiceratops
Regaliceratops
Torosaurus
Triceratops
Nedoceratops
Eotriceratops
Ojoceratops
Tatankaceratops
Agujaceratops
Anchiceratops
Arrhinoceratops
Chasmosaurus
Mojoceratops
Pentaceratops
Utahceratops
Titanoceratops
Coahuilaceratops
Bravoceratops
Ankylosaur
Scelidosaurus
Scutellosaurus
Sarcolestes
Minmi
Gastonia
Sauropelta
Pawpawsaurus
Silvisaurus
Niobrarasaurus
Nodosaurus
Panoplosaurus
Edmontonia
Animantarx
Hungarosaurus
Struthiosaurus
Euoplocephalus
Ankylosaurus
Scolosaurus
Dyoplosaurus
Anodontosaurus
Tarchia
Saichania
Pinacosaurus
Shamosaurus
Talarurus
Tsagantegia
Maleevus
Syrmosaurus
Polacanthus
Hylaeosaurus
Hoplitosaurus
Priodontognathus
""",
      d="""Therizinosaurus
Nothronychus
Erlikosaurus
Segnosaurus
Alxasaurus
Beipiaosaurus
Falcarius
Suzhousaurus
Jianchangosaurus
Neimongosaurus
Nanshiungosaurus
Oviraptor
Citipati
Anzu
Chirostenotes
Caudipteryx
Protarchaeopteryx
Incisivosaurus
Nomingia
Conchoraptor
Khaan
Machairasaurus
Ajancingenia
Heyuannia
Rinchenia
Oksoko
Gigantoraptor
Microraptor
Sinornithosaurus
Zhenyuanlong
Changyuraptor
Xiaotingia
Anchiornis
Scansoriopteryx
Epidexipteryx
Yi qi
Ambopteryx
Archaeopteryx
Pedopenna
Anchiornis
Jianianhualong
Aurornis
Eosinopteryx
Xiaotingia
Serikornis
Balaur
Rahonavis
Jeholornis
Sapeornis
Confuciusornis
Eoenantiornis
Pengornis
Omnivoropteryx
Shenzhouraptor
Jixiangornis
Zhongjianornis
Protopteryx
Longipteryx
Yanornis
Songlingornis
Hongshanornis
Gansus
Ichthyornis
Hesperornis
Baptornis
Enaliornis
Apsaravis
Vegavis
Asteriornis
""",
      k="""Deinocheirus
Therizinosaurus
Gigantoraptor
Yi qi
Ambopteryx
Scansoriopteryx
Epidexipteryx
Microraptor
Anchiornis
Aurornis
Xiaotingia
Jeholornis
Sapeornis
Confuciusornis
Hesperornis
Ichthyornis
Gansus
Vegavis
Asteriornis
Balaur
Rahonavis
Buitreraptor
Austroraptor
Unenlagia
Neuquenraptor
Halszkaraptor
Zhenyuanlong
Sinornithosaurus
Changyuraptor
Dakotaraptor
Achillobator
Utahraptor
Deinonychus
Dromaeosaurus
Saurornitholestes
Velociraptor
Bambiraptor
Atrociraptor
Adasaurus
Tsaagan
Linheraptor
Mahakala
Halszkaraptor
Yi
Epidexipteryx
Ambopteryx"""),

    Q("ani-insect", "Name an insect",
      p="""Ant
Bee
Wasp
Fly
Butterfly
Moth
Beetle
Ladybird
Dragonfly
Damselfly
Grasshopper
Cricket
Locust
Mantis|Praying mantis
Cockroach
Termite
Flea
Louse
Mosquito
Gnat
Midgie|Midge
Aphid
Weevil
Stag beetle
Dung beetle
Bumblebee
Hornet
Cicada
Mayfly
Stonefly
Caddisfly
Earwig
Silverfish
Firefly
Glow-worm
Stick insect
Leaf insect
Katydid
Bush cricket
Field cricket
House cricket
Mole cricket
Water boatman
Pond skater
Water scorpion
Diving beetle
Whirligig beetle
Ground beetle
Click beetle
Bombardier beetle
Carrion beetle
Burying beetle
Sexton beetle
Tiger beetle
Rove beetle
Scarab
Chafer
Cockchafer
Rose chafer
Chafers
June bug
Japanese beetle
Colorado beetle
Potato beetle
Pine weevil
Vine weevil
Bark beetle
Elm bark beetle
Deathwatch beetle
Furniture beetle
Woodworm
Longhorn beetle
Harlequin ladybird
Seven-spot ladybird
Two-spot ladybird
Twenty-two spot ladybird
Orange ladybird
Kidney spot ladybird
Ant
Wood ant
Red ant
Black ant
Flying ant
Bullet ant
Fire ant
Leafcutter ant
Army ant
Driver ant
Weaver ant
Carpenter ant
Pharaoh ant
Crazy ant
Pavement ant
Garden ant
""",
      t="""Red admiral
Painted lady
Peacock
Small tortoiseshell
Comma
Brimstone
Orange tip
Small white
Large white
Green-veined white
Meadow brown
Speckled wood
Ringlet
Gatekeeper
Marbled white
Small skipper
Large skipper
Purple hairstreak
Green hairstreak
Brown argus
Common blue
Holly blue
Small copper
Small heath
Wall
Grayling
Silver-washed fritillary
Dark green fritillary
Pearl-bordered fritillary
High brown fritillary
White admiral
Red admiral
Clouded yellow
Pale clouded yellow
Long-tailed blue
Swallowtail
Wood white
Black hairstreak
White-letter hairstreak
Chequered skipper
Large heath
Scotch argus
Mountain ringlet
Northern brown argus
Duke of Burgundy
Glanville fritillary
Heath fritillary
""",
      s="""Privet hawk-moth
Lime hawk-moth
Poplar hawk-moth
Elephant hawk-moth
Small elephant hawk-moth
Hummingbird hawk-moth
Death's head hawk-moth
Convolvulus hawk-moth
Bedstraw hawk-moth
Eyed hawk-moth
Oleander hawk-moth
Striped hawk-moth
Silver-striped hawk-moth
Spurge hawk-moth
Pine hawk-moth
Broad-bordered bee hawk-moth
Narrow-bordered bee hawk-moth
Chalk carpet
Garden carpet
Common carpet
Red-green carpet
Grey pine carpet
June moth
Emperor moth
Oak eggar
Drinker
Lackey
Tent caterpillar
Buff-tip
Puss moth
Poplar kitten
Kentish glory
Fox moth
Yellow-tail
Brown-tail
Gypsy moth
Vapourer
Rusty tussock
White ermine
Buff ermine
Muslin moth
Cinnabar
Ruby tiger
Garden tiger
Scarlet tiger
Jersey tiger
Cream-spot tiger
Wood tiger
Clouded buff
Peppered moth
Brimstone moth
Swallow-tailed moth
Magpie moth
Clouded magpie
Bordered beauty
Early thorn
Purple thorn
Canary-shouldered thorn
Scalloped oak
Oak beauty
Peppered
Waved umber
Mottled umber
Winter moth
November moth
December moth
""",
      r="""Mantid
Devil's flower mantis
Orchid mantis
Ghost mantis
Dead leaf mantis
Budwing mantis
Carolina mantis
Chinese mantis
European mantis
African mantis
Spiny flower mantis
Jeweled flower mantis
Boxer mantis
Bark mantis
Grass mantis
Ground mantis
Unicorn mantis
Wandering violin mantis
Stick insect
Indian stick insect
Vietnamese stick insect
Lord Howe Island stick insect
Extatosoma tiaratum
Peruvian black beauty
Pink-winged stick insect
Jungle nymph
Giant prickly stick insect
Leaf insect
Jungle nymph
Dragonfly
Emperor dragonfly
Southern hawker
Migrant hawker
Brown hawker
Common hawker
Azure hawker
Golden-ringed dragonfly
Black darter
Common darter
Ruddy darter
Red-veined darter
Yellow-winged darter
Four-spotted chaser
Broad-bodied chaser
Scarce chaser
Downy emerald
Brilliant emerald
Beautiful demoiselle
Banded demoiselle
White-legged damselfly
Common blue damselfly
Azure damselfly
Blue-tailed damselfly
Red-eyed damselfly
Small red-eyed damselfly
Large red damselfly
Emerald damselfly
Variable damselfly
Scarce blue-tailed damselfly
Southern damselfly
Northern damselfly
Dainty damselfly
Willow emerald
Orange-spotted emerald
Hairy dragonfly
Norfolk hawker
Lesser emperor
""",
      d="""Cuckoo wasp
Ruby-tailed wasp
Velvet ant
Mutillid
Cow killer
Jewel wasp
Emerald wasp
Cuckoo bee
Nomad bee
Blood bee
Mining bee
Leafcutter bee
Mason bee
Carder bee
Wool carder bee
Flower bee
Yellow-faced bee
Furrow bee
Sweat bee
Halictid
Andrena
Osmia
Megachile
Bombus
Psithyrus
Honeybee
Apis mellifera
Apis cerana
Apis dorsata
Giant honeybee
Dwarf honeybee
Stingless bee
Melipona
Trigona
Euglossine
Orchid bee
Squash bee
Carpenter bee
Digger bee
Long-horned bee
Shrill carder bee
Brown-banded carder bee
Great yellow bumblebee
Moss carder bee
Tree bumblebee
Red-tailed bumblebee
Early bumblebee
Garden bumblebee
Buff-tailed bumblebee
White-tailed bumblebee
Heath bumblebee
Common carder
Field cuckoo bee
Barbut's cuckoo bee
Large garden bumblebee
Ruderal bumblebee
Short-haired bumblebee
Bilberry bumblebee
Mountain bumblebee
Broken-belted bumblebee
""",
      k="""Goliath beetle
Titan beetle
Hercules beetle
Elephant beetle
Rhinoceros beetle
Atlas beetle
Pill millipede
Giant weta
Deinacrida
Little Barrier giant weta
Mahoenui giant weta
Mercury Islands tusked weta
Ground weta
Tree weta
Cave weta
Lord Howe Island stick insect
Tree lobster
Giant wetapunga
Bombardier beetle
Fairyfly
Megaphragma
Dicopomorpha echmepterygis
Pelecinid wasp
Giant ichneumon wasp
Megarhyssa
Tarantula hawk
Spider wasp
Cicada killer
Beewolf
Velvet ant
Cow killer
Bullet ant
Paraponera clavata
Fire ant
Siafu driver ant
Dorylus
Army ant
Eciton
Leafcutter ant
Atta
Acromyrmex
Honeypot ant
Myrmecocystus
Weaver ant
Oecophylla
Argentine ant
Linepithema humile
Pharaoh ant
Monomorium pharaonis
Yellow crazy ant
Anoplolepis gracilipes
Electric ant
Red imported fire ant
Solenopsis invicta
Zombie ant fungus
Cordyceps"""),

    Q("ani-reptile", "Name a reptile",
      p="""Snake
Lizard
Turtle
Tortoise
Crocodile
Alligator
Gecko
Chameleon
Iguana
Komodo dragon
Python
Cobra
Rattlesnake
Boa constrictor
Anaconda
Viper
Adder
Grass snake
Corn snake
King snake
Milk snake
Garter snake
Rat snake
Coral snake
Copperhead
Mamba
Krait
Taipan
Death adder
Brown snake
Sea snake
Sidewinder
Monitor lizard
Skink
Slow worm
Gila monster
Beaded lizard
Basilisk
Anole
Bearded dragon
Frilled lizard
Horned toad
Uromastyx
Tuatara
Caiman
Gharial
Saltwater crocodile
Nile crocodile
American alligator
Chinese alligator
Leatherback turtle
Green turtle
Hawksbill
Loggerhead
Olive ridley
Kemp's ridley
Snapping turtle
Softshell turtle
Box turtle
Painted turtle
Red-eared slider
Terrapin
Hermann's tortoise
Greek tortoise
Leopard tortoise
Galapagos tortoise
Aldabra tortoise
Pancake tortoise
Box tortoise
Spur-thighed tortoise
Horsfield tortoise
Star tortoise
Sulcata
Desert tortoise
Gopher tortoise
""",
      t="""Aesculapian snake
Smooth snake
Barred grass snake
Dice snake
Montpellier snake
Ladder snake
Horseshoe whip snake
False smooth snake
Cat snake
Sand boa
Viperine snake
Nose-horned viper
Long-nosed viper
Asp viper
Lataste's viper
Seoane's viper
Orsini's viper
Meadow viper
Dahl's whip snake
Four-lined snake
Leopard snake
Green lizard
Italian wall lizard
Common wall lizard
Western green lizard
Sand lizard
Viviparous lizard
Common lizard
Slow worm
Blind worm
Glass lizard
Scheltopusik
Worm lizard
Skink|Common skink
Blue-tongued skink
Shingleback
Five-lined skink
Broad-headed skink
Sandfish skink
Crocodile skink
Emerald skink
Prehensile-tailed skink
Alligator lizard
Southern alligator lizard
Northern alligator lizard
Legless lizard
Anniella
Anguis
Ophisaurus
""",
      s="""Tuatara
Caiman lizard
Dwarf caiman
Spectacled caiman
Yacare caiman
Broad-snouted caiman
Black caiman
Smooth-fronted caiman
Gharial
False gharial
Tomistoma
American crocodile
Orinoco crocodile
Morelet's crocodile
Cuban crocodile
Nile crocodile
West African crocodile
Desert crocodile
Slender-snouted crocodile
Dwarf crocodile
Osborn's dwarf crocodile
Saltwater crocodile
Siamese crocodile
Freshwater crocodile
Philippine crocodile
New Guinea crocodile
Mugger crocodile
Chinese alligator
American alligator
Black caiman
Jacara
Cuvier's dwarf caiman
""",
      r="""Frilled lizard
Bearded dragon
Water dragon
Angle-headed dragon
Boyd's forest dragon
Sailfin dragon
Flying dragon
Draco
Flying gecko
Parachute gecko
Leopard gecko
Crested gecko
Gargoyle gecko
Tokay gecko
Day gecko
Giant day gecko
Gold dust day gecko
Electric blue gecko
Lygodactylus
Mourning gecko
House gecko
Mediterranean gecko
Turkish gecko
Bibrons gecko
Fat-tailed gecko
African fat-tailed gecko
Namib sand gecko
Web-footed gecko
Satiny gecko
Bauer's gecko
Kuhl's gecko
Bent-toed gecko
Homonota
Sphaerodactylus
Uroplatus
Leaf-tailed gecko
Satanic leaf-tailed gecko
Henkel's leaf-tailed gecko
Mossy leaf-tailed gecko
Ebenau's leaf-tailed gecko
Giant leaf-tailed gecko
Fringed gecko
Sarasin's gecko
Gunther's gecko
Crowned gecko
""",
      d="""Boomslang
Twig snake
Bird snake
Vine snake
Egg-eating snake
Dasypeltis
Hognose snake
Eastern hognose
Western hognose
Sand snake
Burrowing asp
Mole viper
Stiletto snake
Purple-glossed snake
Shield-nose snake
Thread snake
Blind snake
Flowerpot snake
Brahminy blind snake
Worm snake
Pipesnake
Rufous beaked snake
African beaked snake
Black mamba
Green mamba
Eastern green mamba
Jameson's mamba
Western green mamba
Cape cobra
Egyptian cobra
Forest cobra
Snouted cobra
Mozambique spitting cobra
Zebra spitting cobra
Black-necked spitting cobra
Red spitting cobra
Nubian spitting cobra
Indochinese spitting cobra
Monocled cobra
Chinese cobra
Taiwan cobra
King cobra
Rinkhals
Ringhals
Water cobra
Banded water cobra
Coral snake
Texas coral snake
Eastern coral snake
Arizona coral snake
False coral snake
Milk snake
Scarlet king snake
Sonora
""",
      k="""Tuatara
Gharial
False gharial
Gila monster
Mexican beaded lizard
Komodo dragon
Galapagos tortoise
Aldabra tortoise
Pinta giant tortoise
Lonesome George
Domingo
Seychelles giant tortoise
Radiated tortoise
Angonoka
Ploughshare tortoise
Spider tortoise
Egyptian tortoise
Berger's tortoise
Blanding's turtle
Spotted turtle
Bog turtle
Wood turtle
Diamondback terrapin
Mangrove terrapin
Cantor's giant softshell
Yangtze giant softshell
Cantor's softshell
Fly river turtle
Pig-nosed turtle
Mary river turtle
Fitzroy river turtle
Irwin's turtle
Elseya
Emydura
Snake-necked turtle
Eastern long-necked turtle
Chelodina
Matamata
Mata mata
Big-headed turtle
Platysternon
Alligator snapping turtle
Common snapping turtle
Sternotherus
Musk turtle
Stinkpot
Mud turtle
Reeves' turtle
Chinese pond turtle
Mauremys
Cuora
Asian box turtle
Spiny turtle
Leaf turtle
Black marsh turtle
Southeast Asian box turtle"""),

    Q("ani-primate", "Name a primate",
      p="""Chimpanzee
Gorilla
Orangutan
Bonobo
Gibbon
Baboon
Mandrill
Macaw|Macaw monkey
Lemur
Ring-tailed lemur
Spider monkey
Howler monkey
Capuchin
Squirrel monkey
Tamarin
Marmoset
Macaque
Rhesus macaque
Japanese macaque
Proboscis monkey
Colobus
Langur
Mangabey
Guenon
Vervet
Mona monkey
Diana monkey
De Brazza's monkey
Talapoin
Patas monkey
Green monkey
Drill
Hamadryas baboon
Olive baboon
Yellow baboon
Chacma baboon
Gelada
Tarsier
Loris
Slow loris
Pygmy slow loris
Sunda slow loris
Slender loris
Potoo
Bushbaby
Galago
Aye-aye
Mouse lemur
Dwarf lemur
Fork-marked lemur
Sportive lemur
Woolly lemur
Avahi
Sifaka
Indri
Ruffed lemur
Brown lemur
Black lemur
Blue-eyed black lemur
Crowned lemur
Red-bellied lemur
Bamboo lemur
Golden bamboo lemur
Greater bamboo lemur
""",
      t="""Marmoset|Common marmoset
Pygmy marmoset
Golden lion tamarin
Cotton-top tamarin
Emperor tamarin
Golden-headed lion tamarin
Red-handed tamarin
Saddleback tamarin
Moustached tamarin
Pied tamarin
Silvery marmoset
Black-tufted marmoset
Wied's marmoset
Buffy-headed marmoset
Goeldi's monkey
Callimico
Capuchin|Tufted capuchin
White-faced capuchin
Weeper capuchin
Squirrel monkey
Common squirrel monkey
Central American squirrel monkey
Spider monkey
Geoffroy's spider monkey
Black spider monkey
Brown spider monkey
Muriqui
Woolly monkey
Woolly spider monkey
Howler monkey
Mantled howler
Black howler
Red howler
Brown howler
Night monkey
Owl monkey
Uakari
Bald uakari
Saki
Bearded saki
White-faced saki
Titi monkey
Red titi
Squirrel monkey
""",
      s="""Colobus|Western colobus
Mantled guereza
King colobus
Ursine colobus
Black-and-white colobus
Red colobus
Olive colobus
Langur|Hanuman langur
Gee's golden langur
Nepal gray langur
Nilgiri langur
Capped langur
Phayre's leaf monkey
Dusky leaf monkey
Thomas's langur
Javan lutung
Silvered langur
Ebony langur
Proboscis monkey
Snub-nosed monkey
Golden snub-nosed monkey
Yunnan snub-nosed monkey
Tonkin snub-nosed monkey
Myanmar snub-nosed monkey
Douc
Red-shanked douc
Gray-shanked douc
Black-shanked douc
Pig-tailed langur
Mentawai langur
Surili
Guenon
Green monkey
Vervet monkey
Grivet
Malbrouck
Tantalus monkey
Campbell's monkey
Lesser spot-nosed monkey
Mona monkey
Campbell's mona
Diana monkey
Roloway monkey
Putty-nosed monkey
Red-eared monkey
Blue monkey
Sykes' monkey
Preuss's monkey
De Brazza's monkey
Bale monkey
""",
      r="""Mandrill
Drill
Baboon|Chacma baboon
Guinea baboon
Olive baboon
Yellow baboon
Hamadryas baboon
Kind baboon
Gelada
Mangabey
Agile mangabey
Golden-bellied mangabey
Sooty mangabey
White-naped mangabey
Collared mangabey
Sanje mangabey
Kipunji
Highland mangabey
Rungwecebus
Macaca
Barbary macaque
Crab-eating macaque
Long-tailed macaque
Pig-tailed macaque
Rhesus macaque
Japanese macaque
Formosan macaque
Lion-tailed macaque
Bonnet macaque
Toque macaque
Assam macaque
Arunachal macaque
Tibetan macaque
Stump-tailed macaque
Pig-tailed macaque
Celebes crested macaque
Moor macaque
Gorontalo macaque
Heck's macaque
""",
      d="""Tarsier
Philippine tarsier
Western tarsier
Eastern tarsier
Spectral tarsier
Dian's tarsier
Horsfield's tarsier
Pygmy tarsier
Siau Island tarsier
Loris
Red slender loris
Gray slender loris
Slow loris
Bengal slow loris
Javan slow loris
Sunda slow loris
Pygmy slow loris
Bornean slow loris
Philippine slow loris
Kayan slow loris
Potoo
Galago
Senegal galago
Mohol galago
Somali galago
Brown greater galago
Silvery greater galago
Northern lesser galago
Southern lesser galago
Dwarf galago
Allen's galago
Bushbaby|Demidoff's bushbaby
Needle-clawed bushbaby
Aye-aye
Daubentonia
Mouse lemur
Gray mouse lemur
Brown mouse lemur
Pygmy mouse lemur
Golden-brown mouse lemur
Goodman's mouse lemur
Dwarf lemur
Fat-tailed dwarf lemur
Greater dwarf lemur
Hairy-eared dwarf lemur
Sportive lemur
Woolly lemur
Fork-marked lemur
Giant mouse lemur
Coquerel's mouse lemur
Sibree's dwarf lemur
""",
      k="""Kipunji
Golden snub-nosed monkey
Tonkin snub-nosed monkey
Pig-tailed langur
Proboscis monkey
Tarsier
Pygmy tarsier
Pygmy marmoset
Goeldi's monkey
Aye-aye
Indri
Sifaka
Silky sifaka
Golden-crowned sifaka
Perrier's sifaka
Coquerel's sifaka
Verreaux's sifaka
Diademed sifaka
Milne-Edwards's sifaka
Van der Decken's sifaka
Ruffed lemur
Black-and-white ruffed lemur
Red ruffed lemur
Greater bamboo lemur
Golden bamboo lemur
Greater dwarf lemur
Hairy-eared dwarf lemur
Sibree's dwarf lemur
Fork-marked lemur
Potto
Angwantibo
False potto
Loris
Red slender loris
Pygmy slow loris
Javan slow loris
Bornean slow loris
Kayan slow loris
Philippine slow loris
Bengal slow loris
Sunda slow loris
Spectral tarsier
Siau Island tarsier
Dian's tarsier
Horsfield's tarsier
Senegal galago
Mohol galago
Needle-clawed bushbaby"""),

    Q("ani-bigcat", "Name a wild cat species",
      p="""Lion
Tiger
Leopard
Cheetah
Jaguar
Cougar|Puma|Mountain lion
Lynx
Wildcat
Bobcat
Snow leopard
Clouded leopard
Serval
Caracal
Ocelot
Margay
Oncilla
Pampas cat
Geoffroy's cat
African golden cat
Asiatic golden cat
Fishing cat
Jungle cat
Sunda leopard cat
Leopard cat
Rusty-spotted cat
Black-footed cat
Sand cat
Chinese mountain cat
European wildcat
Scottish wildcat
Iberian lynx
Canadian lynx
Eurasian lynx
Pallas's cat|Manul
Flat-headed cat
Marbled cat
Bornean bay cat
Andean mountain cat
Kodkod
Andean cat
Pantanal cat
Colocolo
Pampas cat
Jaguarundi
Sunda clouded leopard
Sumatran tiger
Bengal tiger
Siberian tiger
Indochinese tiger
Malayan tiger
South China tiger
Caspian tiger
Javan tiger
Bali tiger
African lion
Asiatic lion
Barbary lion
Cape lion
Snow lion
Amur leopard
Persian leopard
Arabian leopard
Sunda clouded leopard
Sri Lankan leopard
Indian leopard
Indochinese leopard
Javan leopard
Zanzibar leopard
African leopard
Sinai leopard
Anatolian leopard
Caucasian leopard
""",
      t="""Eurasian lynx
Iberian lynx
Canada lynx
Bobcat
Scottish wildcat
European wildcat
African wildcat
Asiatic wildcat
Chinese mountain cat
Sand cat
Black-footed cat
Jungle cat
Pallas's cat|Manul
Leopard cat
Rusty-spotted cat
Fishing cat
Flat-headed cat
Marbled cat
Bornean bay cat
Sunda leopard cat
Visayan leopard cat
Jaguarundi
Cougar|Puma
Puma
Sunda clouded leopard
Mainland clouded leopard
Diard's clouded leopard
Snow leopard
Amur leopard
Indochinese leopard
Sri Lankan leopard
Persian leopard
Arabian leopard
Javan leopard
Zanzibar leopard
Cape leopard
Anatolian leopard
Caucasian leopard
Serval
Caracal
African golden cat
Asiatic golden cat
""",
      s="""Amur tiger
Bali tiger
Bengal tiger
Caspian tiger
Indochinese tiger
Javan tiger
Malayan tiger
Siberian tiger
South China tiger
Sumatran tiger
Bornean tiger
Asiatic lion
Barbary lion
West African lion
Transvaal lion
Masai lion
Abyssinian lion
Congo lion
Katanga lion
Okavango lion
Kalahari lion
Cape lion
Panthera leo melanochaita
Panthera leo persica
American lion
Cave lion
Eurasian cave lion
Smilodon
Machairodus
Homotherium
Megantereon
Dinofelis
Thylacosmilus
Thylacoleo
Barbourofelis
Nimravus
Eusmilus
Aelurodon
Proailurus
Pseudaelurus
""",
      r="""Ocelot
Margay
Oncilla
Tiger cat
Pampas cat
Geoffroy's cat
Kodkod
Andean mountain cat
Colocolo
Pantanal cat
Pallid cat
Montane cat
Muno's cat
Garlepp's cat
Andean cat
Salt desert cat
Pajeros
Lynchailurus
Leopardus
Lynx
Caracal
Serval
Golden cat
Bay cat
Marbled cat
Fishing cat
Flat-headed cat
Rusty-spotted cat
Jungle cat
Sand cat
Black-footed cat
Pallas's cat
Manul
Wildcat
Cyprus wildcat
Corsican wildcat
Cretan wildcat
Scottish wildcat
Sardinian wildcat
Tasmanian tiger|Thylacine
Tasmanian devil
""",
      d="""Margay
Ocelot
Oncilla
Little spotted cat
Tiger cat
Southern tiger cat
Northern tiger cat
Geoffroy's cat
Kodkod
Pampas cat
Pantanal cat
Colocolo
Andean mountain cat
Andean cat
Chinese mountain cat
Sand cat
Arabian sand cat
Black-footed cat
Small-spotted cat
Rusty-spotted cat
Singhala cat
Jungle cat
Indian jungle cat
Fishing cat
Brown cat
Flat-headed cat
Pallas's cat|Manul
Steppe cat
Tibetan manul
Bay cat
Bornean marbled cat
Marbled cat
Leopard cat
Sunda leopard cat
Visayan leopard cat
Iriomote cat
Tsushima leopard cat
Amur leopard cat
Korean leopard cat
Jaguarundi
Eyra
Yagouaroundi
Cougar|Puma
Florida panther
Eastern cougar
Costa Rican puma
Argentine puma
Chilean puma
Eastern South American puma
Northern South American puma
Brazilian puma
Patagonian puma
""",
      k="""Kodkod
Andean mountain cat
Pampas cat
Pantanal cat
Colocolo
Marbled cat
Bornean bay cat
Flat-headed cat
Iriomote cat
Visayan leopard cat
Cyprus wildcat
Corsican wildcat
Cretan wildcat
Sardinian wildcat
Scottish wildcat
Chinese mountain cat
Rusty-spotted cat
Black-footed cat
Arabian sand cat
Günther's cat
Sunda leopard cat
Siberian tiger
Amur leopard
Javan tiger
Bali tiger
Caspian tiger
Zanzibar leopard
Barbary lion
Cape lion
Thylacine
Smilodon
Homotherium"""),

    Q("ani-raptor", "Name a bird of prey",
      p="""Eagle
Hawk
Falcon
Owl
Kestrel
Buzzard
Kite|Red kite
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
Secretarybird
Kookaburra
Steller's sea eagle
Harpy eagle
Philippine eagle
Crowned eagle
Martial eagle
Verreaux's eagle
Wedge-tailed eagle
Bateleur
Snake eagle
Fish eagle
African fish eagle
Bonelli's eagle
Booted eagle
Lesser spotted eagle
Spotted eagle
Imperial eagle
Spanish imperial eagle
Tawny eagle
Steppe eagle
Rough-legged buzzard
Long-legged buzzard
Honey buzzard
Common buzzard
Red-tailed hawk
Cooper's hawk
Sharp-shinned hawk
Peregrine
Lanner falcon
Prairie falcon
Gyrfalcon
Saker falcon
Barbary falcon
Eurasian hobby
Eleonora's falcon
Red-footed falcon
Amur falcon
Aplomado falcon
Brown falcon
Nankeen kestrel
American kestrel
Lesser kestrel
""",
      t="""Hen harrier
Montagu's harrier
Pallid harrier
Northern harrier
Marsh harrier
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
Red goshawk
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
""",
      s="""Bearded vulture|Lammergeier
Egyptian vulture
Griffon vulture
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
King vulture
Andean condor
California condor
Turkey vulture
Black vulture
Lesser yellow-headed vulture
Greater yellow-headed vulture
Condor
Osprey
Secretary bird
Owl|Barn owl
Snowy owl
Great grey owl
Eurasian eagle-owl
Northern hawk-owl
Pygmy owl
Tengmalm's owl
Little owl
Tawny owl
Long-eared owl
Short-eared owl
Tengmalm's owl
Ural owl
Great grey owl
Hawk owl
Boreal owl
Scops owl
Sokoke scops owl
Flammulated owl
Elf owl
Burrowing owl
""",
      r="""Bateleur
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
Bald eagle
White-tailed eagle
Golden eagle
Eastern imperial eagle
Spanish imperial eagle
Steppe eagle
Tawny eagle
Greater spotted eagle
Lesser spotted eagle
Indian spotted eagle
Wedge-tailed eagle
Gurney's eagle
White-bellied sea eagle
Sanford's sea eagle
""",
      d="""Mountain caracara
Crested caracara
Southern caracara
Yellow-headed caracara
Chimango caracara
Black caracara
Red-throated caracara
Laughing falcon
Barred forest falcon
Collared forest falcon
Slaty-backed forest falcon
Buckley's forest falcon
Cryptic forest falcon
Falconet
Black-thighed falconet
White-fronted falconet
Collared falconet
Pygmy falcon
Sooty falcon
Eleonora's falcon
Amur falcon
Red-footed falcon
Merlin
Pigeon hawk
Prairie falcon
Gyrfalcon
Saker falcon
Lanner falcon
Laggar falcon
Barbary falcon
Peregrine falcon
Taita falcon
Hobby
Eurasian hobby
African hobby
Oriental hobby
Australian hobby
""",
      k="""Governor's condor
Chatham Island falcon
Chatham Island sea eagle
Haast's eagle
Aquila moorei
Wood harrier
Reunion harrier
Madagascar harrier
Papuan harrier
Cinereous harrier
Long-winged harrier
Spotted harrier
Black harrier
African marsh harrier
Pallid harrier
Montagu's harrier
Hen harrier
Northern harrier
Eastern marsh harrier
Western marsh harrier
Swamp harrier
Réunion harrier
Eyles's harrier
Forbes's harrier
"""),

    Q("ani-butterfly", "Name a butterfly or moth",
      p="""Monarch
Red admiral
Painted lady
Peacock
Small tortoiseshell
Comma
Brimstone
Orange tip
Small white
Large white
Cabbage white
Meadow brown
Speckled wood
Ringlet
Gatekeeper
Common blue
Holly blue
Purple emperor
Swallowtail
Clouded yellow
Silver-washed fritillary
Hummingbird hawk-moth
Death's head hawk-moth
Elephant hawk-moth
Privet hawk-moth
Poplar hawk-moth
Lime hawk-moth
Emperor moth
Cinnabar moth
Garden tiger moth
Ruby tiger
White ermine
Buff-tip
Puss moth
Peppered moth
Brown-tail
Oak eggar
Fox moth
Drinker
Lackey
Goat moth
Ghost moth
Swift moth
Burnet moth
Six-spot burnet
Five-spot burnet
Narrow-bordered five-spot burnet
Wood tiger
Clouded buff
Purple hairstreak
Green hairstreak
Brown argus
Small copper
Small heath
Wall brown
Grayling
Marbled white
Large skipper
Small skipper
Dingy skipper
Grizzled skipper
Essex skipper
Lulworth skipper
Silver-spotted skipper
Wood white
Green-veined white
Cryptic wood white
Real's wood white
Berger's clouded yellow
Pale clouded yellow
Clouded yellow
Cleopatra
""",
      t="""Purple emperor
White admiral
Red admiral
Camberwell beauty
Large tortoiseshell
Yellow-legged tortoiseshell
Scarce tortoiseshell
Map butterfly
White-letter hairstreak
Black hairstreak
Brown hairstreak
Purple hairstreak
Green hairstreak
Duke of Burgundy
Glanville fritillary
Heath fritillary
High brown fritillary
Dark green fritillary
Silver-washed fritillary
Pearl-bordered fritillary
Small pearl-bordered fritillary
Marsh fritillary
Queen of Spain fritillary
Weaver's fritillary
Shepherd's fritillary
""",
      s="""Mazarine blue
Adonis blue
Chalkhill blue
Common blue
Holly blue
Small blue
Silver-studded blue
Brown argus
Northern brown argus
Scotch argus
Mountain ringlet
Large heath
Small heath
Dingy skipper
Grizzled skipper
Chequered skipper
Large chequered skipper
Silver-spotted skipper
Essex skipper
Lulworth skipper
Small skipper
Large skipper
Fiery skipper
Wood white
Cryptic wood white
Orange tip
Green-veined white
Small white
Large white
Bath white
Berger's clouded yellow
Pale clouded yellow
Clouded yellow
Moorland clouded yellow
Brimstone
Cleopatra
Wood white
Black-veined white
""",
      r="""Scarce swallowtail
Old World swallowtail
Corsican swallowtail
Spanish festoon
Apollo
Clouded Apollo
Southern festoon
Scarce copper
Purple-edged copper
Small copper
Large copper
Sooty copper
Green-underside blue
Idas blue
Silver-studded blue
Turquoise blue
Short-tailed blue
Long-tailed blue
Geranium bronze
Lang's short-tailed blue
Geranium argus
Brown argus
Osiris blue
Eros blue
""",
      d="""Owl butterfly
Blue morpho
Morpho
Glasswing
Greta oto
Zebra longwing
Postman butterfly
Gulf fritillary
Julia butterfly
Orange-barred sulphur
Cloudless sulphur
Common brimstone
Giant swallowtail
Zebra swallowtail
Black swallowtail
Spicebush swallowtail
Tiger swallowtail
Pipevine swallowtail
Polydamas swallowtail
Gold rim swallowtail
Brazilian skipper
Birdwing
Queen Alexandra's birdwing
Rajah Brooke's birdwing
Cairns birdwing
Goliath birdwing
Priamus birdwing
Ornithoptera
Troides
Atlas moth
Hercules moth
Giant silk moth
White witch moth
Cecropia moth
Polyphemus moth
Luna moth
Comet moth
Madagascan moon moth
Emperor gum moth
Regal moth
Hickory horned devil
Death's head hawk-moth
Oleander hawk-moth
Convolvulus hawk-moth
Bedstraw hawk-moth
Striped hawk-moth
Silver-striped hawk-moth
Eyed hawk-moth
""",
      k="""Queen Alexandra's birdwing
Rajah Brooke's birdwing
Goliath birdwing
Atlas moth
Hercules moth
White witch moth
Cecropia moth
Luna moth
Comet moth
Madagascan moon moth
Death's head hawk-moth
Oleander hawk-moth
Hummingbird hawk-moth
Yellow-tailed moth
Hickory horned devil
Regal moth
Giant leopard moth
Hypercompe scribonia
Wood tiger
Heath fritillary
High brown fritillary
Pearl-bordered fritillary
Marsh fritillary
Glanville fritillary
Weaver's fritillary
Shepherd's fritillary
Large blue
Black-veined white
Apollo
Scarce swallowtail
Old World swallowtail
Corsican swallowtail
Spanish festoon
Clouded Apollo
Southern festoon
Mazarine blue
Adonis blue
Chalkhill blue"""),

    Q("ani-beetle", "Name a beetle",
      p="""Ladybird|Ladybug
Stag beetle
Dung beetle
Rhinoceros beetle
Hercules beetle
Goliath beetle
Titan beetle
Elephant beetle
Japanese beetle
Colorado beetle
June bug
Cockchafer
Chafer
Rose chafer
Click beetle
Bombardier beetle
Ground beetle
Tiger beetle
Carrion beetle
Burying beetle
Sexton beetle
Rove beetle
Weevil
Vine weevil
Pine weevil
Bark beetle
Deathwatch beetle
Furniture beetle
Woodworm
Longhorn beetle
Harlequin ladybird
Seven-spot ladybird
Two-spot ladybird
Ten-spot ladybird
Fourteen-spot ladybird
Twenty-two spot ladybird
Orange ladybird
Kidney-spot ladybird
Eyed ladybird
Water beetle
Great diving beetle
Whirligig beetle
Water scavenger beetle
Pond skater
Black clock beetle
Devil's coach horse
Dor beetle
Minotaur beetle
Soldier beetle
Glow-worm
Firefly
Blister beetle
Oil beetle
Violet oil beetle
Cardinal beetle
Flower beetle
Pollen beetle
Flea beetle
Leaf beetle
Asparagus beetle
Lily beetle
Scarlet lily beetle
Tortoise beetle
Shield beetle
Weevil
Nut weevil
Acorn weevil
Giraffe weevil
Snout beetle
True weevil
""",
      t="""Dor beetle
Minotaur beetle
Devil's coach horse
Black clock beetle
Violet ground beetle
Green tiger beetle
Heath tiger beetle
Northern dune tiger beetle
Common tiger beetle
Bombardier beetle
Black sexton beetle
Common sexton beetle
Burying beetle
Carrion beetle
Rove beetle
Devil's coach horse
Staphylinus
Ocypus
Silphidae
Nicrophorus
Thanatophilus
Silpha
Soldier beetle
Cantharis
Rhagonycha
Common red soldier beetle
Firefly
Glow-worm
Lampyris
Luciola
Photinus
Photuris
Pyractomena
Blister beetle
Spanish fly
Oil beetle
Violet oil beetle
Black oil beetle
Rugged oil beetle
Short-necked oil beetle
Meloe
Mylabris
Lytta
Epicauta
""",
      s="""Water beetle
Great diving beetle
Lesser diving beetle
Whirligig beetle
Water scavenger beetle
Silver water beetle
Hygrobia
Hydrophilus
Dytiscus
Acilius
Colymbetes
Agabus
Ilybius
Rhantus
Hydaticus
Graphoderus
Cybister
Great silver beetle
Screech beetle
Hygrobia hermanni
Water penny
Riffle beetle
Crawling water beetle
Haliplus
Brychius
Peltodytes
Noterus
Laccophilus
Copelatus
Platambus
Stictotarsus
Oreodytes
Nebrioporus
Scarodytes
Deronectes
Hydroporus
Graptodytes
Porhydrus
Bidessus
Hygrotus
Coelambus
Herophydrus
Suphrodytes
""",
      r="""Giraffe weevil
New Zealand giraffe weevil
Oak weevil
Acorn weevil
Nut weevil
Hazelnut weevil
Pine weevil
Vine weevil
Pea weevil
Bean weevil
Rice weevil
Granary weevil
Maize weevil
Boll weevil
Cotton boll weevil
Red palm weevil
Palm weevil
Banana weevil
Sisal weevil
Mango weevil
Sweet potato weevil
Carrot weevil
Cabbage seedpod weevil
Clover leaf weevil
Alfalfa weevil
Bark beetle
Elm bark beetle
Spruce bark beetle
Pine bark beetle
Mountain pine beetle
Southern pine beetle
Douglas fir beetle
Ips typographus
Scolytus
Hylastes
Trypodendron
Xylosandrus
Ambrosia beetle
Pinhole borer
Shot hole borer
Coffee berry borer
""",
      d="""Titan beetle
Titanus giganteus
Hercules beetle
Dynastes hercules
Elephant beetle
Megasoma elephas
Actaeon beetle
Megasoma actaeon
Goliath beetle
Goliathus goliatus
Goliathus regius
Goliathus cacicus
Goliathus orientalis
Rhinoceros beetle
Japanese rhinoceros beetle
European rhinoceros beetle
Coconut rhinoceros beetle
Atlas beetle
Chalcosoma atlas
Caucasus beetle
Chalcosoma caucasus
Moellenkampi beetle
Eupatorus gracilicornis
Five-horned rhinoceros beetle
Trilobite beetle
Platerodrilus
Featherwing beetle
Ptiliidae
Fairyfly
Scydosella
Nanometre beetle
Dung beetle
Scarab
Sacred scarab
Scarabaeus sacer
Rainbow scarab
Phanaeus
Onthophagus
Copris
Heliocopris
Deltochilum
Canthon
Sisyphus
Aphodius
Geotrupes
""",
      k="""Titan beetle
Titanus giganteus
Goliath beetle
Goliathus regius
Hercules beetle
Elephant beetle
Actaeon beetle
Atlas beetle
Caucasus beetle
Five-horned rhinoceros beetle
Trilobite beetle
Platerodrilus
Featherwing beetle
Ptiliidae
Fairyfly
Scydosella musawasensis
Nanometre beetle
Giraffe weevil
New Zealand giraffe weevil
Bombardier beetle
Brachinus
Galapagos giant tortoise beetle
Pill beetle
Byrrhus
Hister beetle
Histeridae
Sexton beetle
Nicrophorus
Deathwatch beetle
Xestobium rufovillosum
Death-feigning beetle
Cryptoglossa
Ironclad beetle
Phloeodes diabolicus
Diabolical ironclad beetle
Nosoderma diabolicum"""),
]
