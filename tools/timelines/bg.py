"""How Bulgaria's borders changed (Timelines.md priority 3, kind B): like Russia's timeline, on Bulgaria's own map: the large
Bulgaria promised by the Treaty of San Stefano (March 1878) and never set up; the principality left by the Treaty of Berlin (July
1878); Eastern Rumelia joined (1885), without Kardzhali and the villages of Tamrash (given back in 1886); the Balkan Wars (Pirin, the
Rhodopes, Strandzha, Western Thrace and Strumica gained, Southern Dobruja lost, 1912–1913); the First World War, and the Treaty of
Neuilly (1919: Western Thrace, Strumica, Tsaribrod and Bosilegrad lost); Southern Dobruja back (1940); Macedonia, Thrace and the
Pirot and Vranje districts held in both wars.

Colours: Bulgaria's own land in the map's history colour; what San Stefano promised in a second one, only in 1878 ("gone": it was
never Bulgaria's, so it isn't "lost" afterwards); land held only in war in a third.

Shapes: Bulgaria's own map, cut along today's municipalities (geoBoundaries), and the grey land round it: North Macedonia's and
Serbia's municipalities, Natural Earth's provinces of Greece, and rivers (the Nestos, as on Greece's timeline). By hand: San
Stefano's border, from the treaty's sixth article (the Vranje and Kumanovo districts, Tetovo, Mount Korab, the Black Drin, west of
Ohrid, Korçë and Kastoria, south of Giannitsa, the Vardar's mouth, north of Thessaloniki, the coast from the Struma to Porto Lagos, the
Rhodope crest, north of Edirne, Lüleburgaz and the Black Sea at Midye); the Enos–Midia line; the Struma in Greece; and the
Great Morava. Not drawn: Edirne, held from March to July 1913; northern Dobruja, which the Central Powers ran together in 1916–1918;
the land Bulgaria's army guarded for Germany in Serbia and west of the Struma in 1942–1944; the villages near Zaječar given up in 1919.

Facts from English Wikipedia, in my own words: "Treaty of San Stefano" (3 March 1878), "Treaty of Berlin (1878)" (13 July 1878), "Eastern
Rumelia", "Republic of Tamrash", "Bulgarian unification" (September 1885; the Tophane Agreement, 5 April 1886), "Serbo-Bulgarian War",
"Bulgarian Declaration of Independence" (5 October 1908), "First Balkan War", "Second Balkan War", "Treaty of Bucharest (1913)", "Treaty
of Constantinople (1913)", "Bulgaria during World War I" (14 October 1915 – 30 September 1918), "Bulgarian occupation of Serbia (World
War I)", "Treaty of Neuilly-sur-Seine" (27 November 1919), "Western Outlands", "Treaty of Craiova" (7 September 1940), "Bulgaria during
World War II" (1 March 1941 – 9 September 1944), "The Holocaust in Bulgaria" (11,343 people; 48,000), "1946 Bulgarian republic
referendum" and "Bulgaria", all read 2026-12-26.
"""
import functools

import shapely
from shapely.geometry import box

import tlkit
from timelines import gr as greece

TITLE = "How Bulgaria's borders changed"
KIND = "land"
MAP = "bg"
GROUP = "country"
SUBJECTS = ["BGR"]
MIN, MAX = 1878, 2024
INTRO = "Drag back through Bulgaria's history"
WHO, WHOSE = "Bulgaria", "Bulgaria's"
NOTE = "Approximate: drawn along today's districts, and by hand. Until 1908 Bulgaria was under the Ottoman sultan."
SPEED = 1100
TWO_LINE = True
BOX = ((19.6, 40.0), (29.3, 44.9))  # (Ohrid to the Bosporus)
CREDIT = "Borders: the map's own, Natural Earth and geoBoundaries; some by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}
TINTS = {"promised": ("Promised in March 1878", "#3f8f86"), "war": ("Held in war", "#8a5cc7")}

SDOBRUJA = ("Silistra, Alfatar, Kaynardzha, Dulovo, Glavinitsa, Sitovo, Tutrakan, Tervel, Krushari, Dobrich, Dobrichka, Balchik, Kavarna, Shabla, "
            "General Toshevo")
RUMELIA = ("Plovdiv, Maritsa, Rodopi, Asenovgrad, Kuklen, Sadovo, Rakovski, Brezovo, Kaloyanovo, Saedinenie, Stamboliyski, Krichim, Perushtitsa, "
           "Hisarya, Karlovo, Sopot, Parvomay, Laki, Chepelare, Pazardzhik, Panagyurishte, Strelcha, Lesichovo, Septemvri, Belovo, Velingrad, Rakitovo, "
           "Peshtera, Bratsigovo, Batak, Stara Zagora, Kazanlak, Maglizh, Pavel Banya, Gurkovo, Nikolaevo, Radnevo, Galabovo, Chirpan, Bratya Daskalovi, "
           "Opan, Sliven, Nova Zagora, Tvarditsa, Kotel, Yambol, Tundzha, Straldzha, Elhovo, Bolyarovo, Burgas, Kameno, Sredets, Sozopol, Primorsko, "
           "Pomorie, Nesebar, Aytos, Karnobat, Sungurlare, Ruen, Haskovo, Dimitrovgrad, Harmanli, Simeonovgrad, Lyubimets, Topolovgrad, Mineralni Bani, "
           "Stambolovo")
KARDZHALI = "Kardzhali, Chernoochene, Devin, Borino"  # (Kardzhali, and the villages of Tamrash round Devin)
RHODOPE = ("Smolyan, Banite, Madan, Rudozem, Nedelino, Zlatograd, Dospat, Ardino, Dzhebel, Momchilgrad, Kirkovo, Krumovgrad, Madzharovo, Ivaylovgrad, "
           "Svilengrad, Malko Tarnovo, Tsarevo")
PIRIN = ("Blagoevgrad, Simitli, Razlog, Bansko, Belitsa, Yakoruda, Kresna, Strumyarni, Sandanski, Petrich, Gotse Delchev, Garmen, Hadzhidimovo, Satovcha")
STRUMICA = "Strumitsa, Novo Selo, Bosilovo, Vasilevo"
WEST_MK = ("Tetovo, Bogovinje, Brvenitsa, Zhelino, Teartse, Jegunovtse, Vrapchishte, Gostivar, Mavrovo and Rostusha, Debar, Centar Zhupa, Struga, Vevchani, Kichevo, Zajas, "
           "Oslomej, Drugovo, Vraneshtitsa")  # (Italy's in 1941–1943)
OUTLANDS = "Dimitrovgrad Municipality, Bosilegrad Municipality"
PIROT = ("Pirot Municipality, Babusnica Municipality, Vranje City, Surdulica Municipality, Vladicin Han Municipality, Bujanovac Municipality, Trgoviste Municipality, "
         "Crna Trava Municipality")
# the lands promised at San Stefano, all round: from the Danube along Serbia's new border, then as in the docstring
STEFANO = shapely.Polygon([
    (22.68, 44.21), (22.55, 43.95), (22.42, 43.72), (22.62, 43.48), (22.5, 43.35), (22.3, 43.25), (22.15, 43.08), (22.1, 42.9), (21.95, 42.8), (21.75, 42.68), (21.65, 42.5), (21.5, 42.35),
    (21.4, 42.24), (21.2, 42.17), (21.0, 42.15), (20.75, 42.08), (20.6, 41.95), (20.53, 41.8), (20.45, 41.6), (20.42, 41.35), (20.38, 41.1), (20.4, 40.9), (20.38, 40.7), (20.55, 40.5), (20.82, 40.38), (21.1, 40.42),
    (21.3, 40.5), (21.6, 40.72), (21.85, 40.95), (22.1, 40.9), (22.3, 40.76), (22.5, 40.66), (22.72, 40.5), (22.85, 40.66), (22.98, 40.76), (23.15, 40.76), (23.45, 40.68), (23.75, 40.7), (23.85, 40.6),
    (24.3, 40.55), (24.9, 40.75), (25.1, 40.88), (25.12, 41.02), (24.95, 41.17), (24.72, 41.33), (24.5, 41.48), (24.45, 41.6), (24.6, 41.7), (24.8, 41.7), (25.0, 41.72), (25.3, 41.68), (25.7, 41.72),
    (26.1, 41.75), (26.3, 41.78), (26.5, 41.86), (26.75, 41.86), (26.95, 41.78), (27.1, 41.62), (27.2, 41.45), (27.36, 41.38), (27.5, 41.5), (27.72, 41.63), (27.9, 41.66), (28.3, 41.62), (28.6, 42.0), (28.6, 43.78),
    (28.0, 43.95), (27.7, 44.3), (26.0, 44.2), (24.0, 44.0), (22.9, 44.23)])
ENOS_MIDIA = shapely.Polygon([(25.9, 40.6), (26.08, 40.72), (28.1, 41.62), (28.3, 41.7), (28.3, 42.2), (25.9, 42.2)])
# the Maritsa's right bank, which the Ottomans kept in 1913 and gave Bulgaria in 1915: Dimotika, Orestiada and Karaağaç
ISLES = tlkit.union(box(24.5, 40.55, 24.82, 40.82), box(25.4, 40.33, 25.75, 40.56))  # (Thasos and Samothrace)
DIMOTIKA = shapely.Polygon([(26.32, 41.24), (26.25, 41.33), (26.22, 41.45), (26.24, 41.6), (26.3, 41.74), (26.75, 41.75), (26.75, 41.2), (26.45, 41.2)])
# the Struma from the border to its mouth: the Greek lands Bulgaria held in war lie east of it
STRUMA = [(23.36, 41.4), (23.3, 41.27), (23.27, 41.2), (23.32, 41.12), (23.45, 41.07), (23.6, 40.98), (23.72, 40.92), (23.8, 40.85), (23.86, 40.78), (23.9, 40.6)]
# the Great Morava to Stalać, then between the South and West Morava to Kosovo: Bulgaria's zone in Serbia in 1915–1918
MORAVA = [(21.05, 44.72), (21.1, 44.55), (21.15, 44.3), (21.2, 44.05), (21.35, 43.9), (21.4, 43.75), (21.42, 43.62), (21.35, 43.45), (21.2, 43.3), (21.0, 43.1), (20.85, 42.95), (20.75, 42.75), (20.6, 42.55), (20.45, 42.35), (20.55, 42.05)]


@functools.cache
def _parts():
    return tlkit.map_parts("bg")


@functools.cache
def lands():
    P = _parts()
    own = tlkit.union(*[v for k, v in P.items() if k.startswith("BG-")])
    B = lambda names: tlkit.districts("bg", "ADM2", names)
    named = [n for t in (SDOBRUJA, RUMELIA, KARDZHALI, RHODOPE, PIRIN) for n in t.split(", ")]
    groups = {"sdobruja": B(SDOBRUJA), "rumelia": B(RUMELIA), "kardzhali": B(KARDZHALI), "rhodope": B(RHODOPE), "pirin": B(PIRIN),
              "principality": B([n for n in tlkit.units("bg", "ADM2") if n not in named])}
    out = tlkit.split(own, groups, reach=0.1)
    out.pop(None)
    out = dict(zip(out, [tlkit.polygonal(g) for g in shapely.coverage_simplify(list(out.values()), 0.004)]))  # (shared borders stay shared: no seams)
    mk = tlkit.split(P["T-MKD"], {"strumica": tlkit.districts("mk", "ADM2", STRUMICA), "wmk": tlkit.districts("mk", "ADM2", WEST_MK),
                                  "vardar": tlkit.districts("mk", "ADM2", [n for n in tlkit.units("mk", "ADM2") if n not in (STRUMICA + ", " + WEST_MK).split(", ")])}, reach=0.1)
    out.update({k: mk[k] for k in ("strumica", "wmk", "vardar")})
    zone = shapely.Polygon(MORAVA + [(20.55, 41.8), (24.0, 41.8), (24.0, 45.0), (21.05, 45.0)])
    rs = tlkit.split(P["T-SRB"], {"outlands": tlkit.districts("rs", "ADM2", OUTLANDS), "pirot": tlkit.districts("rs", "ADM2", PIROT), "morava": zone}, reach=0.05)
    out["outlands"], out["pirot"] = rs["outlands"], rs["pirot"]
    kosovo = P["T-KOS"].intersection(zone)
    out["morava"] = tlkit.union(rs["morava"], kosovo)
    grc, tur, west = P["T-GRC"], P["T-TUR"], greece.nestos_west()
    amth = grc.intersection(box(23.0, 40.4, 26.8, 41.9))
    thrace = amth.difference(west).difference(ISLES).intersection(box(24.0, 40.75, 26.8, 41.9))
    out["wthrace"] = thrace.difference(DIMOTIKA)
    out["dimotika"] = tlkit.union(thrace.intersection(DIMOTIKA), tur.intersection(DIMOTIKA).intersection(box(26.2, 41.55, 26.56, 41.72)))
    out["isles"], amth = grc.intersection(ISLES), amth.difference(ISLES)
    out["emacedonia"] = amth.intersection(west).intersection(shapely.Polygon(STRUMA + [(25.2, 40.5), (25.2, 41.9), (23.36, 41.9)]))
    out["ethrace"] = tur.intersection(ENOS_MIDIA).difference(out["dimotika"])
    # what San Stefano promised, less what became the principality
    every = tlkit.union(own, P["T-MKD"], P["T-SRB"], P["T-GRC"], P["T-TUR"], P["T-ALB"], P["T-KOS"])
    out["promised"] = every.intersection(STEFANO).difference(ISLES).difference(tlkit.union(out["principality"], out["sdobruja"], out["outlands"]).buffer(0.002))
    out["promised"] = tlkit.union(*[g for g in tlkit.polygonal(out["promised"]).geoms if g.area > 0.05])  # (no slivers along the Danube)
    return {k: tlkit.polygonal(g) for k, g in out.items()}


BASE = ("principality", "sdobruja", "rumelia", "kardzhali", "rhodope", "pirin")
OTT13 = "the Ottoman Empire, in the First Balkan War (1912–1913)"


def pieces():
    L = lands()

    def P(pid, name, held, fr, **k):
        base = {"base": 1} if pid in BASE else {}
        return tlkit.piece(pid, name, L[pid], held, clip=False, tol=0 if base else 0.006, **base, **{"from": fr}, **k)

    war = lambda what, **k: {"as": what, "tint": "war", **k}
    return [
        P("principality", "The Principality of Bulgaria", [(MIN, None)], "the Ottoman Empire, after Russia's war of 1877–1878; under the sultan until 1908"),
        P("promised", "The Bulgaria promised at San Stefano", [(1878, 1878)], "the Ottoman Empire, by its treaty with Russia (3 March 1878); taken away again in July 1878, by the Treaty of Berlin",
          **{"as": "Promised to Bulgaria", "tint": "promised", "gone": 1}),
        P("sdobruja", "Southern Dobruja", [(MIN, 1913), (1916, 1918), (1940, None)],
          "the Ottoman Empire (1878); lost to Romania in 1913, held again in 1916–1918, and returned by the Treaty of Craiova (1940)", **war("Held in war", as_from=1916, as_to=1918)),
        P("rumelia", "Eastern Rumelia", [(1885, None)], "a self-governing Ottoman province, set up in 1878, which joined Bulgaria in September 1885"),
        P("kardzhali", "Kardzhali and Tamrash", [(1885, 1886), (1912, None)], "Eastern Rumelia (1885); given back to the Ottoman Empire in 1886, and gained again in the First Balkan War (1912–1913)"),
        P("rhodope", "The southern Rhodopes, Svilengrad and Strandzha", [(1912, None)], OTT13),
        P("pirin", "Pirin Macedonia (Blagoevgrad)", [(1912, None)], OTT13),
        P("strumica", "Strumica", [(1912, 1919), (1941, 1944)], OTT13 + "; given up by the Treaty of Neuilly (1919), and held again in the Second World War", **war("Held in war", as_from=1941)),
        P("wthrace", "Western Thrace", [(1912, 1919), (1941, 1944)],
          OTT13 + "; given up by the Treaty of Neuilly (1919), and Greece's from 1920; held again in the Second World War", **war("Held in war", as_from=1941)),
        P("dimotika", "Dimotika and Karaagach, west of the Maritsa", [(1912, 1913), (1915, 1919)],
          "the Ottoman Empire: taken in 1912 and lost again in 1913, then ceded in 1915, for joining its side in the war; given up by the Treaty of Neuilly (1919)"),
        P("outlands", "Tsaribrod (Dimitrovgrad) and Bosilegrad", [(MIN, 1919), (1941, 1944)],
          "the Ottoman Empire (1878); given up to the future Yugoslavia by the Treaty of Neuilly (1919), and held again in the Second World War", **war("Held in war", as_from=1941)),
        P("ethrace", "Eastern Thrace, to the Enos–Midia line", [(1912, 1913)], "the Ottoman Empire, in the First Balkan War; it took the land back in July 1913, during the Second", **war("Held in war")),
        P("emacedonia", "Serres, Drama and Kavala", [(1912, 1913), (1916, 1918), (1941, 1944)], "the Ottoman Empire, in the First Balkan War (1912); lost to Greece in 1913, and held again in both world wars",
          **war("Held in war")),
        P("isles", "Thasos and Samothrace", [(1941, 1944)], "Greece, in the Second World War", **war("Held in war")),
        P("vardar", "Vardar Macedonia: Skopje, Bitola and Ohrid", [(1915, 1918), (1941, 1944)], "Serbia (1915), and Yugoslavia (1941), beside Germany in both world wars", **war("Held in war")),
        P("wmk", "The west of Macedonia: Tetovo, Debar and Struga", [(1915, 1918)], "Serbia, in the First World War; Italy held it in the Second", **war("Held in war")),
        P("pirot", "Pirot and Vranje", [(1915, 1918), (1941, 1944)], "Serbia (1915), and Yugoslavia (1941), beside Germany in both world wars", **war("Held in war")),
        P("morava", "Eastern Serbia, with Niš, and Kosovo's east", [(1915, 1918)], "Serbia, in the First World War; a Serbian uprising in 1917 was crushed, and about 20,000 people died", **war("Held in war")),
    ]


def today():
    """Today's border of Bulgaria, drawn dashed to compare with."""
    return tlkit.outline(tlkit.union(*[v for k, v in _parts().items() if k.startswith("BG-")]), 0.03, 0.01)


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1878, "Russia beats the Ottomans, and promises a large Bulgaria at San Stefano"),
    (1879, "Cut down in Berlin: only a principality, under the Ottoman sultan", F(("bg-1879", "Bulgaria, 1879–1946"))),
    (1885, "Eastern Rumelia joins; Serbia attacks, and is beaten"),
    (1886, "The sultan accepts it, and gets Kardzhali and Tamrash back"),
    (1908, "Bulgaria declares full independence, and its prince becomes tsar"),
    (1912, "First Balkan War: with its neighbours, Bulgaria beats the Ottomans"),
    (1913, "It attacks its allies, and loses much, with Southern Dobruja"),
    (1915, "In the First World War, beside Germany, it occupies Macedonia"),
    (1916, "It takes Kavala from Greece, and Southern Dobruja from Romania"),
    (1918, "Its front breaks, and it leaves the lands it occupied"),
    (1919, "The Treaty of Neuilly takes its Aegean coast, and Strumica"),
    (1940, "Romania gives Southern Dobruja back"),
    (1941, "Bulgaria joins the Axis, and occupies Macedonia and Thrace"),
    (1943, "It hands over 11,343 Jews of the occupied lands; protests save its own 48,000"),
    (1944, "The Red Army arrives; Bulgaria changes sides, and leaves the occupied lands"),
    (1946, "A vote ends the monarchy, under communist rule"),
    (1989, "Communist rule ends"),
    (2007, "Bulgaria joins the European Union", F(("bg-1879", "Bulgaria"))),
]
