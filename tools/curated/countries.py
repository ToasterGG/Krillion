"""Country prompts built from one master list.

ORDER matters: the first entries are the ones a UK player is most likely to
shout at a screen, and the ranking feeds the rarity tiers.
"""
from .util import Q

# (name, continent, familiarity 1=obvious .. 6=obscure)
COUNTRIES = """
China,Asia,1
India,Asia,1
United States|USA|US|America,North America,1
Brazil,South America,1
Russia,Europe,1
France,Europe,1
Germany,Europe,1
Japan,Asia,1
United Kingdom|UK|Britain|Great Britain,Europe,1
Italy,Europe,1
Canada,North America,1
Australia,Oceania,1
Spain,Europe,2
Mexico,North America,2
Egypt,Africa,2
Turkey|Turkiye,Asia,2
Greece,Europe,2
Ireland,Europe,2
Netherlands|Holland,Europe,2
Portugal,Europe,2
Sweden,Europe,2
Norway,Europe,2
Poland,Europe,2
Switzerland,Europe,3
Belgium,Europe,3
Austria,Europe,3
Denmark,Europe,3
Finland,Europe,3
Argentina,South America,3
South Africa,Africa,3
South Korea|Korea,Asia,3
Thailand,Asia,3
New Zealand,Oceania,3
Jamaica,North America,3
Iceland,Europe,3
Cuba,North America,3
Nigeria,Africa,3
Kenya,Africa,3
Morocco,Africa,3
Ukraine,Europe,3
Czech Republic|Czechia,Europe,3
Hungary,Europe,3
Romania,Europe,3
Peru,South America,3
Chile,South America,3
Colombia,South America,3
Vietnam,Asia,3
Pakistan,Asia,3
Saudi Arabia,Asia,3
Israel,Asia,3
Singapore,Asia,3
Malaysia,Asia,3
Indonesia,Asia,3
Philippines,Asia,3
United Arab Emirates|UAE|Dubai,Asia,3
Croatia,Europe,4
Bulgaria,Europe,4
Slovakia,Europe,4
Slovenia,Europe,4
Serbia,Europe,4
Albania,Europe,4
Lithuania,Europe,4
Latvia,Europe,4
Estonia,Europe,4
Belarus,Europe,4
Georgia,Asia,4
Armenia,Asia,4
Azerbaijan,Asia,4
Kazakhstan,Asia,4
Uzbekistan,Asia,4
Afghanistan,Asia,4
Iran,Asia,4
Iraq,Asia,4
Syria,Asia,4
Lebanon,Asia,4
Jordan,Asia,4
Qatar,Asia,4
Kuwait,Asia,4
Bahrain,Asia,4
Oman,Asia,4
Yemen,Asia,4
Bangladesh,Asia,4
Sri Lanka,Asia,4
Nepal,Asia,4
Bhutan,Asia,4
Myanmar|Burma,Asia,4
Cambodia,Asia,4
Laos,Asia,4
Mongolia,Asia,4
Taiwan,Asia,4
Fiji,Oceania,4
Samoa,Oceania,4
Tonga,Oceania,4
Papua New Guinea,Oceania,4
Ethiopia,Africa,4
Ghana,Africa,4
Senegal,Africa,4
Tanzania,Africa,4
Uganda,Africa,4
Zimbabwe,Africa,4
Zambia,Africa,4
Namibia,Africa,4
Botswana,Africa,4
Mozambique,Africa,4
Madagascar,Africa,4
Angola,Africa,4
Cameroon,Africa,4
Ivory Coast|Cote d'Ivoire,Africa,4
Algeria,Africa,4
Tunisia,Africa,4
Libya,Africa,4
Sudan,Africa,4
Somalia,Africa,4
Rwanda,Africa,4
Democratic Republic of the Congo|DR Congo|DRC,Africa,4
Congo|Republic of the Congo,Africa,4
Venezuela,South America,4
Ecuador,South America,4
Bolivia,South America,4
Uruguay,South America,4
Paraguay,South America,4
Guatemala,North America,4
Honduras,North America,4
Nicaragua,North America,4
Costa Rica,North America,4
Panama,North America,4
Belize,North America,4
El Salvador,North America,4
Dominican Republic,North America,4
Haiti,North America,4
Bahamas,North America,4
Barbados,North America,4
Trinidad and Tobago,North America,4
Guyana,South America,4
Suriname,South America,4
Malta,Europe,5
Cyprus,Europe,5
Luxembourg,Europe,5
Monaco,Europe,5
Andorra,Europe,5
San Marino,Europe,5
Liechtenstein,Europe,5
Moldova,Europe,5
Bosnia and Herzegovina|Bosnia,Europe,5
Montenegro,Europe,5
North Macedonia|Macedonia,Europe,5
Kosovo,Europe,5
Maldives,Asia,5
Mauritius,Africa,5
Seychelles,Africa,5
Cape Verde|Cabo Verde,Africa,5
Gabon,Africa,5
Benin,Africa,5
Togo,Africa,5
Burkina Faso,Africa,5
Mali,Africa,5
Niger,Africa,5
Chad,Africa,5
Central African Republic,Africa,5
South Sudan,Africa,5
Eritrea,Africa,5
Djibouti,Africa,5
Guinea,Africa,5
Sierra Leone,Africa,5
Liberia,Africa,5
Gambia,Africa,5
Guinea-Bissau,Africa,5
Mauritania,Africa,5
Lesotho,Africa,5
Eswatini|Swaziland,Africa,5
Malawi,Africa,5
Burundi,Africa,5
Comoros,Africa,5
Sao Tome and Principe,Africa,5
Equatorial Guinea,Africa,5
Bhutan,Asia,5
Brunei,Asia,5
Timor-Leste|East Timor,Asia,5
Solomon Islands,Oceania,5
Vanuatu,Oceania,5
Kiribati,Oceania,5
Tuvalu,Oceania,5
Nauru,Oceania,5
Palau,Oceania,5
Marshall Islands,Oceania,5
Micronesia,Oceania,5
Saint Lucia,North America,5
Saint Vincent and the Grenadines,North America,5
Grenada,North America,5
Antigua and Barbuda,North America,5
Saint Kitts and Nevis,North America,5
Dominica,North America,5
Turkmenistan,Asia,6
Kyrgyzstan,Asia,6
Tajikistan,Asia,6
North Korea,Asia,6
Palestine,Asia,6
Sahrawi Arab Democratic Republic|Western Sahara,Africa,6
Myanmar,Asia,6
Somaliland,Africa,6
Transnistria,Europe,6
Abkhazia,Asia,6
South Ossetia,Asia,6
Nagorno-Karabakh,Asia,6
Northern Cyprus,Asia,6
Vatican City|Holy See,Europe,6
Greenland,North America,6
Faroe Islands,Europe,6
Gibraltar,Europe,6
Bermuda,North America,6
Falkland Islands,South America,6
Cayman Islands,North America,6
Turks and Caicos Islands,North America,6
British Virgin Islands,North America,6
Anguilla,North America,6
Montserrat,North America,6
Saint Helena,Africa,6
Pitcairn Islands,Oceania,6
Niue,Oceania,6
Cook Islands,Oceania,6
Tokelau,Oceania,6
American Samoa,Oceania,6
Guam,Oceania,6
Northern Mariana Islands,Oceania,6
Puerto Rico,North America,6
United States Virgin Islands,North America,6
Aruba,North America,6
Curacao,North America,6
Bonaire,North America,6
Guadeloupe,North America,6
Martinique,North America,6
Reunion,Africa,6
Mayotte,Africa,6
French Guiana,South America,6
New Caledonia,Oceania,6
French Polynesia,Oceania,6
Wallis and Futuna,Oceania,6
Norfolk Island,Oceania,6
Christmas Island,Asia,6
Cocos Islands,Asia,6
Ascension Island,Africa,6
Tristan da Cunha,Africa,6
Isle of Man,Europe,6
Jersey,Europe,6
Guernsey,Europe,6
Alderney,Europe,6
Sark,Europe,6
Antarctica|Antarctic,Antarctica,6
United States Minor Outlying Islands,Oceania,6
Federated States of Micronesia,Oceania,6
Saint Barthelemy,North America,6
Saint Martin,North America,6
Sint Maarten,North America,6
Saba,North America,6
Sint Eustatius,North America,6
Abu Dhabi,Asia,6
""".strip()


def _parse():
    rows = []
    for line in COUNTRIES.split("\n"):
        line = line.strip()
        if not line:
            continue
        name, region, fam = line.rsplit(",", 2)
        rows.append((name, region, int(fam)))
    return rows


ROWS = _parse()


def _for(region):
    names = [n for n, r, f in ROWS if r == region]
    return "\n".join(names)


ALL = "\n".join(n for n, r, f in ROWS)

BANKS = [
    Q("geo-country", "Name a country", p=ALL),
    Q("geo-europe", "Name a country in Europe", p=_for("Europe")),
    Q("geo-asia", "Name a country in Asia", p=_for("Asia")),
    Q("geo-africa", "Name a country in Africa", p=_for("Africa")),
    Q("geo-americas", "Name a country in the Americas", p=_for("North America") + "\n" + _for("South America")),
    Q("geo-oceania", "Name a country in Oceania", p=_for("Oceania")),
]
