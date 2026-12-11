"""Herkent het merk aan het begin van een producttitel, als de winkel het niet apart meegeeft."""
import re

STORE_BRANDS = {
    "ah": ["AH Biologisch", "AH Excellent", "AH Terra", "AH Basic", "AH"],
    "jumbo": ["Jumbo Biologisch", "Jumbo"],
    "dirk": ["1 de Beste", "Dirk"],
    "lidl": [],
    "aldi": [],
}

BRANDS = sorted({
    "Alpro", "Almhof", "Appelsientje", "Arla", "Ariel", "Bertolli", "Becel", "Blue Band", "Bolletje", "Bonduelle", "Brinta",
    "Calvé", "Campina", "Chaudfontaine", "Chiquita", "Chocomel", "Coca-Cola", "Conimex", "Coolbest", "Croma", "Danone",
    "De Ruijter", "Douwe Egberts", "Dove", "Dr. Oetker", "Dreft", "Duyvis", "Fanta", "Fairy", "Fristi", "Garden Gourmet",
    "Grand'Italia", "Grolsch", "Haribo", "Heineken", "Heinz", "Hak", "Hero", "Hertog", "Honig", "Iglo", "Innocent", "Jazz",
    "Kellogg's", "Kanis & Gunnink", "KitKat", "Knorr", "L'OR", "Lavazza", "Lay's", "Liga", "Lipton", "Maggi", "Magnum",
    "Melkunie", "Milka", "Mora", "Nescafé", "Nestlé", "Nivea", "Nutella", "Oatly", "Ola", "Optimel", "Oral-B", "Page",
    "Peijnenburg", "Pepsi", "Persil", "Pickwick", "Pink Lady", "Pringles", "Quaker", "Red Bull", "Red Band", "Remia",
    "Robijn", "Senseo", "Smarties", "Spa", "Sprite", "Starbucks", "Sultana", "Taksi", "Tony's Chocolonely", "Unox",
    "Valess", "Venz", "Verkade", "Viennetta", "Vivera", "Wasa", "Wicky", "Zaanse Hoeve", "Zwan", "Zwitsal", "Andrélon",
    "Calgon", "Davitamon", "Elvea", "Felix", "Whiskas", "Gourmet", "Grand Italia", "Hellmann's", "Inproba", "Jillz",
    "Karvan Cévitam", "Lassie", "Lotus", "Mars", "Mentos", "Twix", "Snickers", "M&M's", "Oreo", "Philadelphia",
    "Président", "Schwartau", "Silvo", "Vifit", "Yoplait", "Zonnatura", "Ben & Jerry's", "Cup-a-Soup", "Old Amsterdam",
    "Beemster", "Leerdammer", "Galbani", "Unox", "Dubbelfrisss", "DubbelFrisss", "Tuc", "Doritos", "Cheetos", "Kotányi",
    "Verstegen", "Axe", "Rexona", "Leffe", "Hertog Jan", "Amstel", "Bavaria", "Jupiler", "Hollandia", "Gillette", "Head & Shoulders", "Pantene", "Sensodyne", "Zendium", "Prodent", "Sisi", "7-Up", "Royal Club", "Brand", "Kwatta", "Lu", "Hak", "Silan", "Biotex", "Witte Reus", "Sunil", "Omo", "Glorix", "HG", "Swiffer", "Cif", "Ajax",
}, key=len, reverse=True)


def guess_brand(title, store=None):
    t = (title or "").strip()
    t2 = re.sub(r"^(alle|diverse)\s+", "", t, flags=re.I)
    for b in STORE_BRANDS.get(store or "", []) + BRANDS:
        if re.match(re.escape(b) + r"(\b|\s|$)", t2, re.I):
            return b
    return None
