import re
# Words/phrases that are clearly scraped metadata rather than answers.
META = set("""ancient history anthropology archaeology architecture art artisan author bandwagon barter
biodiversity biological anthropology biology bureaucracy capitalist economy caste century civil war
classical antiquity climate climate change coercion colony communism consumerism crop rotation
cultural critic culture cultural universal diplomacy division of labour ecology economic surplus
economics economist egalitarianism empire encyclopedia ethnography etiquette evolution evolution of languages
fertile crescent feudalism globalization hierarchy historian historiography history human sacrifice
hunter-gatherer imperialism indigenous peoples industry institution irrigation kinship law linguistics
literature manuscript mathematics merchant military monarchy money mythology neolithic nomadic
paleolithic pastoralism philosophy political economy pottery prehistory printing propaganda
religion renaissance ritual sculpture serfdom slavery social class social stratification sociology
stone age taboo taxation technology textile the arts theology trade tradition tribe urbanisation
warfare writing bronze age iron age middle ages antiquity era epoch polity civilization civilisation
farm farmer farming agriculture husbandry hunter gatherer domestication nomad nomads
nutrition cuisine culinary gastronomy food processing food preservation food safety food industry
ingredient ingredients recipe recipes dish dishes meal meals cooking food drink drinks beverage
animal animals species genus family order class phylum kingdom taxonomy taxon subspecies breed
bird birds fish fishes reptile reptiles mammal mammals insect insects plant plants flower flora
fungus fungi bacteria virus disease diseases medicine medical health biology chemistry physics
sport sports athlete athletes team teams club clubs league leagues tournament championship
competition olympic olympics stadium arena referee coach manager player players match game games
music musical instrument instruments genre genres song songs album albums band bands singer
singer-songwriter musician musicians composer composers orchestra opera ballet dance dancing
film films movie movies actor actress director directors cinema television tv show shows series
programme program channel network studio production entertainment celebrity
book books novel novels author authors writer writers poet poets poetry literature publisher
art artist artists painter painters painting paintings museum museums gallery galleries
country countries city cities town towns village villages island islands river rivers lake lakes
mountain mountains sea seas ocean oceans desert deserts forest forests valley valleys
tech technology software hardware computer computers internet website websites app apps
game games video board card role-playing
list lists category categories concept concepts term terms word words name names
example examples type types kind kinds form forms style styles
other others misc miscellaneous general various related popular common typical
""".split())

def is_junk(s):
    t = s.strip()
    if not t: return True
    if len(t) > 46: return True
    if t[0].islower(): return True
    if re.search(r'[<>{}\[\]|=_*]', t): return True
    low = t.lower()
    if low in META: return True
    # single generic word that's a category noun (already covered) or 1-2 chars
    if len(t) <= 2: return True
    if re.fullmatch(r'[A-Za-z]+ [A-Za-z]+', t) and low.split()[0] in ('List','Category','History','Culture','Food','Names'):
        return True
    return False
