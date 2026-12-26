"""Cameroon, 1884–1972 (Timelines.md priority 3, "Cameroon", kind C, 1884–1961): a story on the time machine's world map: the German treaty with Duala kings (1884); the borders agreed by 1894 and the north taken by 1902; New Cameroon (1911); Rudolf Duala Manga Bell (1914);
the First World War (1914–1916); the French and British Cameroons (1916–1961); Free France (1940); the war of the UPC (1955–1971); independence (1960); the votes of 1961 and the federation. One more moment, 1972, says how the federation ended, and what came of it.

Shapes: today's countries and Cameroon's regions (Natural Earth), and tools/colonies.py (New Cameroon from Cliopatria; the British strip in the north, now in Nigeria, by hand; the neighbours' colonies). By hand, approximate: the coast that Germany held in 1884,
Victoria (now Limbe), British until 1887 (a dot), the "Duck's Bill" between the rivers Logone and Chari, German until 1911, and the land each side held at the start of 1915.

Facts from English Wikipedia, in my own words, read 2026-12-26: "Kamerun" (the protectorate from July and August 1884; forced labour, floggings and massacres), "Gustav Nachtigal", "Limbe, Cameroon" (Victoria handed over on 28 March 1887), "Adamawa Emirate" (split by the treaties of 1893 and 1894), "Neukamerun" (4 November 1911; 465,000 to
760,000 square kilometres), "Rudolf Duala Manga Bell" (hanged on 8 August 1914), "Kamerun campaign" (Douala taken on 27 September 1914; over by March 1916), "British Cameroon", "French Cameroon" (Leclerc in Douala, 27 August 1940), "Southern Cameroons", "Ruben Um Nyobè" (killed on 13 September 1958), "Bamileke War" (most
estimates: tens of thousands of dead), "1961 British Cameroons referendum" (11 February 1961: 60% for Nigeria in the north, 70.5% for Cameroon in the south), "Cameroon", "Flag of Cameroon" and "Anglophone Crisis" (fighting since September 2017; thousands of dead).
"""
import functools

import shapely

import colonies
import tlkit
from worldstory import cells, stop

TITLE = "Cameroon, 1884–1972"
KIND, MAP, GROUP = "story", "world", "country"
SUBJECTS = ["CMR"]
MIN, MAX = 1884, 1973
CREDIT = "Borders: the app's world map, Natural Earth and Cliopatria (CC BY 4.0); approximate. Flags: Wikimedia Commons."
NOTE = "Borders inland are approximate until about 1913."

GER, RED, BLUE, GREEN = "#6b6f78", "#c8506e", "#4d6fc4", "#3f9f5f"
HOLDERS = {
    "ger": {"n": "Kamerun, a German colony", "short": "Kamerun (German)", "col": GER, "flags": [(MIN, "de-bwr")], "years": "1884–1916", "cap": "Douala, then Buea, then Yaoundé"},
    "claim": {"n": "Claimed by Germany, not yet ruled by it", "short": "Claimed by Germany", "col": GER, "hatch": True, "inner": True, "years": "until about 1902", "note": "Britain and France agreed to the claim. Most of it was the emirate of Adamawa, part of the Sokoto Caliphate."},
    "neu": {"n": "New Cameroon, French until 1911", "short": "New Cameroon", "col": "#9d8f78", "flags": [(MIN, "de-bwr")], "years": "1911–1914", "note": "Germany gave it up in the war. It is now in Gabon, the Republic of the Congo, the Central African Republic and Chad."},
    "allied": {"n": "Held by British, French and Belgian troops", "short": "Held by the Allies", "col": "#8f62b8", "hatch": True, "inner": True, "years": "from 1914"},
    "br": {"n": "The British Cameroons", "short": "British Cameroons", "col": RED, "flags": [(MIN, "uk")], "years": "1916–1961", "note": "Two strips of land, run from Nigeria: first for the League of Nations, and from 1946 for the United Nations."},
    "fr": {"n": "French Cameroon", "short": "French Cameroon", "col": BLUE, "flags": [(MIN, "fr"), (1957.82, "cm-1957")], "years": "1916–1960", "cap": "Yaoundé", "note": "France ran it for the League of Nations, and from 1946 for the United Nations. It governed itself from 1957."},
    "cm": {"n": "Cameroon", "short": "Cameroon", "col": GREEN, "flags": [(MIN, "cm-1957"), (1961.75, "cm-1961")], "years": "independent since 1960", "cap": "Yaoundé"},
    "west": {"n": "West Cameroon, one of Cameroon's two states", "short": "West Cameroon", "col": GREEN, "hatch": True, "inner": True, "flags": [(MIN, "cm-1961")], "years": "1961–1972", "cap": "Buea", "note": "It had its own government, and English was its language."},
    "ng": {"n": "Nigeria", "short": "Nigeria", "col": "#d99a3a", "light": True, "flags": [(MIN, "ng")], "years": "independent since 1960"},
    "ob": {"n": "Ruled by Britain", "short": "Ruled by Britain", "col": RED, "light": True, "flags": [(MIN, "uk")]},
    "of": {"n": "Ruled by France", "short": "Ruled by France", "col": BLUE, "light": True, "flags": [(MIN, "fr")]},
    "os": {"n": "Spanish Guinea", "short": "Spanish Guinea", "col": "#d9c24a", "light": True, "years": "until 1968", "note": "Now Equatorial Guinea."},
}


@functools.cache
def lands():
    c = tlkit.country
    A = lambda *n: tlkit.polygonal(tlkit.admin1("CMR", list(n)).intersection(c("CMR")))
    both = lambda g, h: tlkit.polygonal(g.intersection(h))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    cm, south, north, neu = c("CMR"), A("Nord-Ouest", "Sud-Ouest"), colonies.kamnga(), colonies.neukamerun()
    vic = both(cm, shapely.Point(9.2, 4.0).buffer(0.11))
    sea = tlkit.box(7.5, 2.0, 10.2, 5.2).difference(tlkit.union(cm, c("NGA"), c("GNQ"), c("GAB")))
    coast = cut(both(cm, max(getattr(tlkit.polygonal(sea), "geoms", [sea]), key=lambda p: p.area).buffer(0.24)), vic)
    chari = [(15.04, 12.11), (15.3, 11.95), (15.55, 11.6), (15.75, 11.35), (16.2, 11.05), (16.45, 10.75), (16.71, 10.48), (17.0, 10.2), (17.2, 10.0)]
    beak = both(c("TCD"), shapely.Polygon(chari + [(15.2, 10.0), (14.8, 11.0), (14.9, 12.2)]))
    first = tlkit.union(A("Littoral", "Sud-Ouest", "Sud", "Centre"))
    held15 = tlkit.union(A("Littoral", "Sud-Ouest", "Extrême-Nord", "Est"), north, neu)
    return {"cm": cm, "south": south, "north": north, "neu": neu, "vic": vic, "coast": coast, "beak": beak, "first": first, "held15": held15, "east": cut(cm, south)}


@functools.cache
def pieces():
    L = lands()
    U, cut = tlkit.union, lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    box = tlkit.box(2.5, -6, 24.5, 17)

    def around(y, *own):
        o = {k: tlkit.polygonal(cut(colonies.held(who, y).buffer(0), L["cm"], *own).intersection(box)) for k, who in (("ob", "britain"), ("of", "france"), ("os", "spain"))}
        return {k: g for k, g in o.items() if not g.is_empty}

    old = U(L["cm"], L["north"], L["beak"])
    new = U(L["cm"], L["north"], L["neu"])
    ng = tlkit.country("NGA")
    return cells([
        (1884.0, around(1884.1)),
        (1884.53, {"ob": U(L["vic"], *[g for g in [around(1884.6).get("ob")] if g is not None]), "ger": L["coast"], **{k: g for k, g in around(1884.6).items() if k != "ob"}}),
        (1887.24, {"ger": U(L["coast"], L["vic"]), **around(1887.3)}),
        (1889.9, {"ger": L["first"], **around(1890.0)}),
        (1894.2, {"ger": L["first"], "claim": old, **around(1894.7, old)}),
        (1902.0, {"ger": old, **around(1903.3, old)}),
        (1911.9, {"neu": L["neu"], "ger": new, **around(1912.0, new)}),
        (1914.95, {"allied": L["held15"], "ger": new, **around(1914.6, new)}),
        (1916.2, {"br": U(L["south"], L["north"]), "fr": L["east"], **around(1916.25, L["north"])}),
        (1960.0, {"br": U(L["south"], L["north"]), "cm": L["east"], **around(1960.05, L["north"])}),
        (1960.75, {"br": U(L["south"], L["north"]), "cm": L["east"], "ng": ng, **around(1960.8, ng)}),
        (1961.42, {"br": L["south"], "cm": L["east"], "ng": ng, **around(1961.45, ng)}),
        (1961.75, {"west": L["south"], "cm": L["cm"], "ng": ng, **around(1961.8, ng)}),
        (1968.78, {"west": L["south"], "cm": L["cm"], "ng": ng}),
        (1972.38, {"cm": L["cm"], "ng": ng}),
    ], HOLDERS, tol=0.02, tiny=0.004, clip="50")


V = tlkit.view
V_CM = V(7.2, 1.0, 17.4, 13.6)
V_BIG = V(6.6, -2.6, 20.0, 13.6)
V_COAST = V(8.2, 2.3, 12.4, 6.6)
DOUALA, YAOUNDE, BUEA = (9.7, 4.05), (11.52, 3.87), (9.24, 4.16)
STOPS = [
    stop(1884.54, "Duala kings trade with Britain and Germany on this coast. In July 1884 a German envoy, Gustav Nachtigal, gets some of them to sign a treaty, before Britain can.", V_COAST,
         [("treaty", *DOUALA, "Douala"), ("city", 9.2, 4.02, "Victoria (Limbe)")]),
    stop(1894.25, "By 1894 Germany has agreed its borders with Britain and France, as far as Lake Chad. So far it rules only the south. The north is Adamawa, a Muslim emirate.", V_CM,
         [("city", *DOUALA, "Douala"), ("city", *YAOUNDE, "Yaoundé"), ("label", 13.6, 8.6, "Adamawa")]),
    stop(1902.1, "It takes the north by 1902. Its companies grow cocoa, bananas and rubber with forced labour. Its officers flog workers, and massacre people who resist.", V_CM,
         [("battle", 13.4, 9.3, "Garoua"), ("battle", 10.1, 6.0, "Bafut"), ("capital", *BUEA, "Buea")]),
    stop(1911.95, "In 1911 Germany lets France have Morocco. In return, France gives it a big piece of French Congo: New Cameroon. The colony now reaches the Congo River.", V_BIG,
         [("capital", *BUEA, "Buea")]),
    stop(1914.61, "Germany plans to clear the Duala from their river, to give the bank to Europeans. King Rudolf Duala Manga Bell fights it with petitions. In August 1914 they hang him.", V_COAST,
         [("star", *DOUALA, "Douala")]),
    stop(1915.0, "The First World War has just begun. British, French and Belgian troops attack from all sides, and take Douala in September. The Germans hold on in the hills.", V_BIG,
         [("battle", *DOUALA, "Douala"), ("battle", 14.14, 11.04, "Mora"), ("capital", *YAOUNDE, "Yaoundé")]),
    stop(1916.25, "By early 1916 most of the Germans have fled to Spanish Guinea, which is neutral. France takes four-fifths of Cameroon, and Britain two strips next to Nigeria.", V_BIG,
         [("city", *DOUALA, "Douala"), ("city", *YAOUNDE, "Yaoundé")]),
    stop(1922.6, "From 1922 they run them for the League of Nations. France rules its part from Yaoundé, in French. Britain rules its strips from Nigeria, in English.", V_CM,
         [("capital", *YAOUNDE, "Yaoundé"), ("city", *BUEA, "Buea")]),
    stop(1940.66, "In June 1940 Germany defeats France. In August a French officer, Leclerc, lands at Douala, and Cameroon joins General de Gaulle, who fights on.", V_CM,
         [("ship", 9.45, 3.75, ""), ("star", *DOUALA, "Douala")]),
    stop(1955.55, "A party called the UPC wants independence, and one Cameroon again. France bans it in 1955. It fights on from the forest, and in 1958 soldiers kill its leader, Ruben Um Nyobè.", V_CM,
         [("battle", 10.85, 3.95, "Boumnyebel"), ("battle", 10.42, 5.47, "Bamileke country")]),
    stop(1960.03, "On 1 January 1960 the French part becomes independent, as Cameroon. The rebels fight the new government too, and France helps it. In all, tens of thousands die.", V_CM,
         [("capital", *YAOUNDE, "Yaoundé"), ("battle", 10.42, 5.47, "Bamileke country")]),
    stop(1961.13, "In February 1961 the British part votes: join Nigeria, or Cameroon? To be a country of its own isn't on offer. The north picks Nigeria, and the south Cameroon.", V_CM,
         [("city", *BUEA, "Buea"), ("city", 13.27, 10.27, "Mubi")]),
    stop(1961.76, "The north joins Nigeria in June. On 1 October 1961 the south joins Cameroon, as one of its two states, East and West. The new flag has a star for each.", V_CM,
         [("capital", *YAOUNDE, "Yaoundé"), ("city", *BUEA, "Buea")]),
    stop(1972.4, "In 1972 a vote ends the two states. Many English-speakers in the west feel pushed aside. Since 2017 some have fought for their own country, and thousands have died.", V_CM,
         [("capital", *YAOUNDE, "Yaoundé"), ("city", 10.16, 5.96, "Bamenda")]),
]
