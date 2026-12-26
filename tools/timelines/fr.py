"""How France's borders changed (Timelines.md priority 3, kind B; shelved in November 2026, built last and flagged): on France's own map, from the
eve of the Revolution of 1789 to today: the small lands of other rulers inside the kingdom; all that the Revolution and Napoleon added, up to the
empire of 1812; the borders of 1814 and of 1815; Savoy and Nice (1860), Menton and Roquebrune (1861); Alsace and part of Lorraine, lost and won
back twice; the occupation of 1940–1944; Tende and La Brigue (1947); and the Saar under French protection (1947–1956).

Colours: land that was part of France in the map's history colour; land occupied in the Second World War in a second one, and land that France ran
without making it part of itself in a third (TINTS); Catalonia, joined to the empire by decrees that were never published, hatched ("Claimed").

Shapes: France's own map and the grey land round it (widened for this: tools/build_fr.py), cut along Natural Earth's departments and provinces and,
inside France, today's communes (geoBoundaries): the papal land round Avignon, Montbéliard, Salm, Saarwerden, Mulhouse, the county of Nice, Menton
and Roquebrune, Tende and La Brigue. The demarcation line of 1940 goes through the communes that French Wikipedia lists along it. By hand, from the
words of the treaties: the borders of 1814 through Savoy, the Saar, the Palatinate and Belgium, those of 1789 on the Saar and round Landau,
Philippeville and Mariembourg, the villages of Gex given to Geneva; the North Sea line of the decree of 13 December 1810 (from the Rhine at Wesel by
Haltern, Telgte, the Weser and Stolzenau to the Elbe above Lauenburg); the Papal States' south; Illyria's edge in Carniola and Carinthia. The land
the king of Italy kept in 1860 in the upper Tinée and Vésubie has no line that I could find in words: by hand, to the 560 km² that the
Alpes-Maritimes gained in 1947 (on this map, about 550).

Not drawn: colonies, and Algeria, which was run as part of France (the note says so); the Ionian Islands (1797–1799 and 1807–1814); the front of
1914–1918 (the world-map story has it); the Rhineland, occupied 1918–1930, and the French zone in Germany and Austria after 1945; Piombino, Lucca and
other small lands of Napoleon's family, which are left out or in with their neighbours; the smaller enclaves of 1789.

Facts, in my own words, from the treaties of 30 May 1814 and 20 November 1815 (napoleon-empire.org), the peace treaty with Italy of 1947 (Article 2) and
English and French Wikipedia: "Territorial evolution of France", "Avignon", "Comtat Venaissin", "County of Nice", "Département du Mont-Blanc",
"Mont-Terrible", "Principauté de Montbéliard", "Principauté de Salm-Salm", "County of Saarwerden", "Anglo-Corsican Kingdom", "Left Bank of the
Rhine", "Subalpine Republic", "Ligurian Republic", "Kingdom of Etruria", "Kingdom of Holland", "Bouches-de-l'Elbe", "Illyrian Provinces", "First French
Empire", "Pays de Gex", "Landau", "Saarlouis", "Philippeville", "Mariembourg", "Treaty of Turin (1860)", "Annexion de la Savoie", "Menton", "Free Cities
of Menton and Roquebrune", "Treaty of Frankfurt (1871)", "Alsace–Lorraine", "Ligne de démarcation (France)", "Case Anton", "Zone d'occupation italienne en
France", "Vichy France", "Liberation of France", "Colmar Pocket", "Tende", "La Brigue", "Saar Protectorate" and "Territory of the Saar Basin", all read
2026-12-26.
"""
import functools
import json
import pathlib

import shapely
from shapely.geometry import box, shape

import tlkit
from usalands import _river

TITLE = "How France's borders changed"
KIND = "land"
MAP = "fr"
GROUP = "country"
SUBJECTS = ["FRA"]
MIN, MAX = 1789, 2024
INTRO = "Drag back through France's history"
WHO, WHOSE = "France", "France's"
NOTE = "Approximate: drawn along today's communes and provinces, and by hand. Colonies aren't shown, nor Algeria, run as part of France."
SPEED = 1100
TWO_LINE = True
BOX = ((-5.4, 40.9), (14.4, 54.4))  # (Brittany to Rome and Lübeck)
CREDIT = "Borders: the map's own, Natural Earth and geoBoundaries (ARCEP); some by hand; approximate. Flags: Wikimedia Commons."
HOLDERS = {}
TINTS = {"war": ("Occupied, 1940–1944", "#8a5cc7"), "run": ("Run by France", "#3f8f86")}

# --- today's communes, by name ---
ORANGE_AND_PROVENCE = """Orange, Courthézon, Jonquières, Gigondas, Suzette, Violès, Mondragon, Sault, Aurel, Monieux, Saint-Trinit, Saint-Christol,
Saint-Marcellin-lès-Vaison, Apt, Auribeau, Buoux, Caseneuve, Castellet-en-Luberon, Gargas, Gignac, Gordes, Goult, Joucas, Lacoste, Lagarde-d'Apt, Lioux,
Murs, Roussillon, Rustrel, Saignon, Saint-Martin-de-Castillon, Saint-Pantaléon, Saint-Saturnin-lès-Apt, Sivergues, Viens, Villars, Beaumettes, Ansouis, La
Bastide-des-Jourdans, La Bastidonne, Beaumont-de-Pertuis, Cabrières-d'Aigues, Cadenet, Cucuron, Grambois, Lauris, Lourmarin, Mérindol, Mirabeau, La
Motte-d'Aigues, Pertuis, Peypin-d'Aigues, Puget, Puyvert, Saint-Martin-de-la-Brasque, Sannes, La Tour-d'Aigues, Vaugines, Villelaure, Vitrolles-en-Lubéron"""
MONTBELIARD = """Abbévillers, Aibre, Allenjoie, Allondans, Arbouans, Audincourt, Badevel, Bart, Bavans, Belverne, Bethoncourt, Bretigney, Brognard, Clairegoutte,
Courcelles-lès-Montbéliard, Couthenans, Dambenois, Dampierre-les-Bois, Dasle, Désandans, Dung, Étobon, Étouvans, Étupes, Exincourt, Fesches-le-Châtel,
Frédéric-Fontaine, Grand-Charmont, Issans, Laire, Magny-Danigon, Montbéliard, Nommay, Présentevillers, Raynans, Sainte-Marie, Sainte-Suzanne,
Saint-Julien-lès-Montbéliard, Semondans, Sochaux, Taillecourt, Valentigney, Le Vernoy, Vieux-Charmont, Voujeaucourt"""
SALM = """Senones, Ménil-de-Senones, Belval, Châtas, Moussey, La Petite-Raon, Le Puid, Le Vermont, Vieux-Moulin, Le Saulcy, Le Mont, Celles-sur-Plaine,
Allarmont, Luvigny, Raon-sur-Plaine, Vexaincourt, Saint-Stail, Grandrupt"""
SALM_EAST = "Plaine, Saulxures, La Broque, Grandfontaine"  # (lost in 1871 with the canton of Schirmeck)
SAARWERDEN = """Altwiller, Bissert, Diedendorf, Harskirchen, Herbitzheim, Hinsingen, Keskastel, Oermingen, Rimsdorf, Sarre-Union, Sarrewerden, Schopperten,
Vœllerdingen, Wolfskirchen, Adamswiller, Asswiller, Baerendorf, Berg, Bettwiller, Burbach, Butten, Dehlingen, Diemeringen, Domfessel, Drulingen, Durstel,
Eschwiller, Eywiller, Gœrlingen, Gungwiller, Hirschland, Kirrberg, Lorentzen, Mackwiller, Ottwiller, Rauwiller, Ratzwiller, Rexingen, Siewiller,
Thal-Drulingen, Volksberg, Waldhambach, Weislingen, Weyer"""
# Provence's communes in today's Alpes-Maritimes, on the Var's right bank and south of the Estéron: the arrondissement of Grasse
GRASSE = """Aiglun, Amirat, Andon, Antibes, Auribeau-sur-Siagne, Bézaudun-les-Alpes, Biot, Bouyon, Briançonnet, Cabris, Cagnes-sur-Mer, Caille, Cannes, Carros,
Caussols, Châteauneuf-Grasse, Cipières, Collongues, Conségudes, Courmes, Coursegoules, Escragnolles, Gars, Gattières, Gourdon, Grasse, Gréolières, La
Colle-sur-Loup, La Gaude, La Roque-en-Provence, La Roquette-sur-Siagne, Le Bar-sur-Loup, Le Broc, Le Cannet, Le Mas, Le Rouret, Le Tignet, Les Ferres, Les
Mujouls, Mandelieu-la-Napoule, Mouans-Sartoux, Mougins, Opio, Pégomas, Peymeinade, Roquefort-les-Pins, Saint-Auban, Saint-Cézaire-sur-Siagne, Saint-Jeannet,
Saint-Laurent-du-Var, Saint-Paul-de-Vence, Saint-Vallier-de-Thiey, Sallagriffon, Séranon, Spéracèdes, Théoule-sur-Mer, Tourrettes-sur-Loup, Valbonne,
Valderoure, Vallauris, Vence, Villeneuve-Loubet"""
# the demarcation line of 25 June 1940, from the Swiss border to the Spanish one: these communes' middles, and towns it ran beside
LINE = [(6.35, 46.25), (6.08, 46.08), (5.83, 46.08), (5.80, 46.17), (5.86, 46.24), (5.90, 46.32), (5.98, 46.42), (6.07, 46.50), (5.996, 46.514), (5.963, 46.57), (5.898, 46.745), (5.75, 46.85), (5.62, 46.95), (5.476, 47.021),
        (5.403, 46.974), (5.397, 46.937), (5.144, 46.928), (5.012, 46.891), (4.86, 46.79), (4.712, 46.713), (4.40, 46.67), (4.298, 46.597), (4.113, 46.43), (3.99, 46.47), (3.973, 46.442), (3.824, 46.436), (3.649, 46.482),
        (3.579, 46.531), (3.377, 46.511), (3.31, 46.56), (3.251, 46.674), (3.05, 46.911), (2.954, 46.896), (2.883, 46.915), (2.733, 46.956), (2.646, 46.991), (2.502, 46.988), (2.366, 47.02), (2.272, 47.043), (2.207, 47.078),
        (2.156, 47.13), (2.07, 47.22), (1.93, 47.265), (1.564, 47.275), (1.36, 47.27), (1.18, 47.335), (0.987, 47.325), (0.86, 47.15), (0.816, 47.042), (0.816, 46.918), (0.802, 46.775), (0.66, 46.57), (0.522, 46.483), (0.545, 46.281),
        (0.49, 46.13), (0.492, 46.09), (0.45, 45.993), (0.45, 45.898), (0.42, 45.824), (0.40, 45.73), (0.409, 45.511), (0.383, 45.466), (0.30, 45.25), (0.223, 45.129), (0.156, 45.01), (0.016, 44.853), (-0.05, 44.80), (-0.077, 44.69),
        (-0.235, 44.55), (-0.21, 44.44), (-0.27, 44.254), (-0.31, 44.037), (-0.47, 43.89), (-0.55, 43.761), (-0.575, 43.65), (-0.649, 43.587), (-0.676, 43.541), (-0.775, 43.494), (-0.918, 43.468), (-0.932, 43.412), (-1.03, 43.315),
        (-1.099, 43.225), (-1.225, 43.16), (-1.27, 43.09), (-1.30, 42.9)]
NORTH = shapely.Polygon(LINE + [(-6.0, 42.9), (-6.0, 51.6), (9.0, 51.6), (9.0, 46.25)])
# the land Italy held from November 1942 to September 1943: from the Swiss border by Bellegarde, Nantua, Ambérieu, La Verpillière and Vienne to the Rhône, down it to above Avignon, then to Toulon (without Vaucluse and
# the Bouches-du-Rhône: Avignon, Aix and Marseille were the Germans')
ALPS = shapely.Polygon([(6.35, 46.35), (6.08, 46.17), (5.83, 46.10), (5.72, 46.15), (5.60, 46.15), (5.36, 45.96), (5.14, 45.63), (4.95, 45.63), (4.87, 45.52), (4.80, 45.30), (4.82, 45.05), (4.88, 44.93), (4.82, 44.75), (4.76, 44.56), (4.66, 44.35),
                        (4.60, 44.25), (4.60, 43.6), (5.75, 43.55), (5.80, 43.35), (5.93, 43.12), (5.93, 42.8), (8.2, 42.8), (8.2, 46.5), (6.8, 46.6)])
# --- Savoy's west, France's until 1815 (the treaty of 1814: without Montmélian, Saint-Pierre-d'Albigny, Albertville, the mountains past Faverges and Thônes, La Roche-sur-Foron) ---
SAVOY_WEST = shapely.Polygon([(5.5, 46.3), (5.97, 46.2), (6.05, 46.2), (6.135, 46.16), (6.165, 46.105), (6.24, 46.08), (6.29, 46.07), (6.33, 46.03), (6.36, 45.99), (6.45, 45.985), (6.555, 45.96), (6.50, 45.90), (6.45, 45.84), (6.40, 45.79),
                              (6.375, 45.765), (6.33, 45.735), (6.28, 45.71), (6.21, 45.66), (6.17, 45.605), (6.10, 45.565), (6.04, 45.55), (5.99, 45.525), (5.96, 45.50), (5.945, 45.45), (5.94, 45.38), (5.4, 45.38)])
# --- what Italy kept in 1860 and gave up in 1947, west of Tende: the upper Tinée and Vésubie; and Libre and Piène, east of Breil ---
UPPER_VALLEYS = shapely.Polygon([(6.95, 44.33), (7.015, 44.23), (7.07, 44.20), (7.105, 44.155), (7.14, 44.105), (7.18, 44.09), (7.24, 44.085), (7.285, 44.075), (7.335, 44.055), (7.375, 44.025), (7.42, 44.02), (7.47, 44.045), (7.50, 44.13), (7.56, 44.12), (7.6, 44.1),
                                 (7.8, 44.1), (7.8, 44.4), (7.0, 44.4)])
LIBRE = shapely.Polygon([(7.535, 43.90), (7.53, 43.92), (7.54, 43.945), (7.535, 43.965), (7.55, 43.985), (7.65, 43.985), (7.65, 43.86)])
PASSES = [shapely.Polygon([(6.87, 45.665), (6.865, 45.685), (6.885, 45.70), (6.93, 45.70), (6.93, 45.66)]),  # (the Little St Bernard)
          shapely.Polygon([(6.90, 45.18), (6.885, 45.215), (6.89, 45.24), (6.92, 45.262), (6.96, 45.268), (7.0, 45.255), (7.04, 45.22), (7.0, 45.15)]),  # (Mont Cenis)
          shapely.Polygon([(6.555, 45.125), (6.565, 45.10), (6.60, 45.07), (6.625, 45.035), (6.66, 45.015), (6.72, 45.05), (6.70, 45.15), (6.62, 45.145)]),  # (Mont Thabor and the narrow valley below it)
          shapely.Polygon([(6.74, 44.95), (6.735, 44.97), (6.75, 44.99), (6.81, 45.0), (6.81, 44.94)])]  # (Chaberton)
# --- beyond today's borders ---
RHINE_FROM = (8.232, 48.967)
SAARLOUIS = shapely.Polygon([(6.30, 49.45), (6.37, 49.48), (6.43, 49.485), (6.52, 49.455), (6.60, 49.43), (6.64, 49.40), (6.70, 49.37), (6.765, 49.345), (6.79, 49.31), (6.82, 49.27), (6.80, 49.23), (6.74, 49.15), (6.6, 49.1), (6.3, 49.3)])
SAARBRUCKEN = shapely.Polygon([(6.6, 49.0), (6.82, 49.27), (6.80, 49.33), (6.86, 49.42), (6.95, 49.395), (7.0, 49.33), (7.05, 49.28), (7.08, 49.21), (7.11, 49.14), (7.12, 49.0)])
LANDAU = shapely.Point(8.115, 49.2).buffer(0.045, 12)
QUEICH = shapely.Polygon([(7.80, 49.0), (7.80, 49.05), (7.86, 49.08), (7.93, 49.13), (7.98, 49.18), (8.06, 49.20), (8.17, 49.205), (8.28, 49.21), (8.37, 49.235), (8.45, 49.25), (8.6, 49.0), (8.23, 48.9)])
PHILIPPEVILLE = tlkit.union(shapely.Point(4.545, 50.197).buffer(0.05, 12), shapely.Point(4.52, 50.093).buffer(0.045, 12))
# (Belgium's communes in the cantons that the treaty of 1814 left to France)
KEPT_1814 = """Dour, Honnelles, Merbes-le-Château, Erquelinnes, Beaumont, Sivry-Rance, Froidchapelle, Chimay, Momignies, Walcourt, Cerfontaine, Philippeville, Florennes,
Doische, Couvin, Viroinval, Beauraing, Gedinne, Bièvre, Vresse-sur-Semois"""
GEX = shapely.Polygon([(6.03, 46.215), (6.055, 46.20), (6.08, 46.205), (6.10, 46.225), (6.13, 46.237), (6.15, 46.243), (6.22, 46.26), (6.22, 46.36), (6.05, 46.36), (6.0, 46.25)])
BERN_JURA = shapely.Polygon([(6.80, 47.05), (6.95, 47.09), (7.08, 47.05), (7.16, 47.10), (7.28, 47.16), (7.33, 47.19), (7.45, 47.24), (7.60, 47.30), (7.60, 47.6), (6.80, 47.6)])
LAUFEN = shapely.Polygon([(7.31, 47.41), (7.36, 47.445), (7.42, 47.47), (7.50, 47.475), (7.565, 47.46), (7.56, 47.43), (7.52, 47.405), (7.47, 47.385), (7.40, 47.375)])
NORTH_SEA = shapely.Polygon([(5.8, 51.6), (6.61, 51.65), (7.18, 51.74), (7.50, 51.86), (7.85, 51.96), (8.40, 52.10), (8.86, 52.21), (8.93, 52.28), (8.92, 52.35), (9.00, 52.45), (9.07, 52.52), (9.83, 52.93), (10.22, 53.13), (10.45, 53.21), (10.62, 53.355),
                             (10.62, 53.8), (9.6, 53.8), (8.5, 54.2), (6.0, 54.2), (5.8, 52.0)])
LAUENBURG = shapely.Polygon([(10.27, 53.30), (10.33, 53.52), (10.36, 53.62), (10.45, 53.70), (10.58, 53.76), (10.60, 53.80), (10.62, 53.87), (10.72, 53.91), (10.80, 53.99), (11.3, 54.05), (11.3, 53.3)])  # (with Lübeck)
NAPLES = shapely.Polygon([(13.33, 41.0), (13.33, 41.31), (13.32, 41.40), (13.42, 41.46), (13.52, 41.53), (13.58, 41.60), (13.55, 41.68), (13.48, 41.75), (13.40, 41.86), (13.20, 41.95), (13.06, 42.05), (13.02, 42.17), (12.97, 42.30), (12.93, 42.42), (12.90, 42.50),
                          (12.94, 42.58), (13.03, 42.62), (13.15, 42.66), (13.25, 42.80), (14.5, 42.8), (14.5, 41.0)])
FLANDERS = shapely.Polygon([(3.2, 51.1), (3.2, 51.41), (3.5, 51.42), (3.62, 51.41), (3.72, 51.409), (3.85, 51.409), (3.95, 51.39), (4.25, 51.385), (4.3, 51.1)])  # (south of the Western Scheldt)
VALSESIA = shapely.Polygon([(7.84, 45.95), (7.90, 45.86), (7.97, 45.80), (8.05, 45.755), (8.13, 45.73), (8.20, 45.71), (8.28, 45.72), (8.36, 45.68), (8.45, 45.75), (8.4, 46.1), (7.9, 46.1)])  # (joined to the Italian Republic)
OLTREPO = shapely.Polygon([(8.55, 45.02), (8.80, 45.06), (8.95, 45.09), (9.10, 45.12), (9.25, 45.12), (9.40, 45.10), (9.40, 44.6), (8.55, 44.6)])
# Carniola with Kranjska Gora and Kamnik but without Styria; then west Carinthia with Villach and Lienz
CARNIOLA = shapely.Polygon([(13.3, 46.6), (14.45, 46.45), (14.60, 46.40), (14.83, 46.33), (14.95, 46.20), (15.05, 46.13), (15.17, 46.08), (15.35, 46.00), (15.50, 45.93), (15.62, 45.86), (15.75, 45.8), (15.3, 45.2), (13.0, 45.2), (13.0, 46.6)])
CARINTHIA = shapely.Polygon([(12.2, 46.5), (12.2, 47.1), (13.0, 47.2), (13.75, 47.0), (13.90, 46.85), (13.98, 46.70), (14.05, 46.60), (14.05, 46.3), (12.2, 46.3)])


@functools.cache
def _parts():
    return tlkit.map_parts("fr")


@functools.cache
def _communes():
    """[(name, shape)]: today's communes (geoBoundaries)"""
    d = json.loads((pathlib.Path(__file__).resolve().parents[1] / "downloads" / "fr" / "geoboundaries" / "FRA_ADM5.geojson").read_text(encoding="utf8"))
    return [(f["properties"]["shapeName"].replace("½", "œ"), shapely.make_valid(shape(f["geometry"]))) for f in d["features"]]  # (the file's œ is broken)


def communes(names, w, s, e, n, but=None):
    """the communes with these names in a box of degrees, joined (but: a department: all of its communes except these)"""
    want = {x.strip() for x in names.replace("\n", " ").split(",")}
    here = [(k, g) for k, g in _communes() if (b := g.bounds) and w <= (b[0] + b[2]) / 2 <= e and s <= (b[1] + b[3]) / 2 <= n]
    lost = want - {k for k, _ in here}
    assert not lost, f"no commune here: {sorted(lost)}"
    if but is not None:
        here = [(k, g) for k, g in here if k not in want and but.contains(g.representative_point())]
    return tlkit.polygonal(shapely.union_all([g for k, g in here if but is not None or k in want]).buffer(0.0005))


def dept(*names):
    return tlkit.admin1("FRA", list(names), grow=0)


@functools.cache
def lands():
    P = _parts()
    own = tlkit.union(*[g for k, g in P.items() if k.startswith("FR-") and k != "FR-COR"])
    papal = tlkit.union(communes(ORANGE_AND_PROVENCE, 4.62, 43.6, 5.8, 44.45, but=dept("Vaucluse")), communes("Rochegude, Bouchet", 4.7, 44.2, 5.0, 44.4))
    maritime = dept("Alpes-Maritimes").buffer(0.02)
    tende = tlkit.union(communes("Tende, La Brigue", 7.3, 43.9, 7.8, 44.3), communes("Breil-sur-Roya", 7.4, 43.8, 7.6, 44.1).intersection(LIBRE), UPPER_VALLEYS.intersection(maritime))
    west = communes("Menton, Roquebrune-Cap-Martin", 7.3, 43.6, 7.6, 43.9)
    nice = maritime.difference(communes(GRASSE, 6.6, 43.4, 7.3, 44.0)).difference(tlkit.union(box(6.5, 43.4, 7.17, 43.72), box(6.5, 43.4, 6.88, 43.935)))
    savoy = dept("Savoie", "Haute-Savoie")
    rest = dept(*[n for n in tlkit.admin1_names("FRA") if n not in ("Guadeloupe", "Guyane française", "La Réunion", "Martinique", "Mayotte", "Bas-Rhin", "Haute-Rhin", "Moselle", "Savoie", "Haute-Savoie")])
    # (slivers of the map beyond the departments go to the piece beside them)
    groups = {
        "avignon": papal, "menton": west, "tende": tende, "passes": tlkit.union(*PASSES).intersection(tlkit.union(dept("Savoie", "Hautes-Alpes").buffer(0.02))), "nice": nice,
        "savoyw": savoy.intersection(SAVOY_WEST), "savoye": savoy,
        "mulhouse": communes("Mulhouse, Illzach", 7.2, 47.6, 7.5, 47.9), "saarwerden": communes(SAARWERDEN, 6.9, 48.75, 7.4, 49.05), "salme": communes(SALM_EAST, 7.0, 48.3, 7.3, 48.6),
        "alsace": dept("Bas-Rhin", "Haute-Rhin", "Moselle"), "salm": communes(SALM, 6.8, 48.3, 7.25, 48.6), "montb": communes(MONTBELIARD, 6.5, 47.35, 7.05, 47.75),
        "north": NORTH.intersection(rest), "alps": ALPS.intersection(rest).difference(dept("Vaucluse", "Bouches-du-Rhône").buffer(0.01)),
    }
    out = tlkit.split(own, groups, reach=0.03)
    out["south"] = tlkit.union(*[out.pop("south", shapely.Polygon()), out.pop(None)])
    out["corsica"] = P["FR-COR"]
    keys = list(out)
    out = dict(zip(keys, [tlkit.polygonal(g) for g in shapely.coverage_simplify([tlkit.polygonal(out[k]) for k in keys], 0.004)]))  # (shared borders stay shared: no seams)

    deu, bel, nld, che, ita, esp = (P["T-" + k] for k in ("DEU", "BEL", "NLD", "CHE", "ITA", "ESP"))
    it = lambda *names: ita.intersection(tlkit.admin1("ITA", list(names), grow=0.02))
    cut = lambda g, *q: tlkit.polygonal(g.difference(tlkit.union(*q)))
    de = lambda *names: tlkit.admin1("DEU", list(names), grow=0.02)
    # Germany: the Rhine's left bank, the Saar, the Palatinate's south; the North Sea coast
    rhine = _river("Rhine", RHINE_FROM, 5.9, 48.9, 8.6, 52.0)
    left = deu.intersection(shapely.Polygon(rhine + [(5.6, 52.0), (5.6, 48.9)]).buffer(0)).intersection(de("Rheinland-Pfalz", "Saarland", "Nordrhein-Westfalen"))
    saar = tlkit.polygonal(left.intersection(tlkit.admin1("DEU", ["Saarland"], grow=0)))
    out["saarlouis"] = saar.intersection(SAARLOUIS)
    out["saarbrucken"] = cut(saar.intersection(SAARBRUCKEN), out["saarlouis"])
    out["saar"] = cut(saar, out["saarlouis"], out["saarbrucken"])
    out["landau"] = left.intersection(LANDAU)
    out["queich"] = cut(left.intersection(QUEICH), out["landau"], saar)
    out["rhine"] = cut(left, saar, out["landau"], out["queich"])
    holstein = tlkit.admin1("DEU", ["Schleswig-Holstein"], grow=0)
    out["northsea"] = tlkit.union(cut(deu.intersection(NORTH_SEA).intersection(de("Niedersachsen", "Bremen", "Hamburg", "Nordrhein-Westfalen")), holstein, left), deu.intersection(holstein).intersection(LAUENBURG))
    # the Low Countries
    limburg = nld.intersection(tlkit.admin1("NLD", ["Limburg"], grow=0.02))
    flanders = nld.intersection(FLANDERS)
    out["philippeville"] = bel.intersection(PHILIPPEVILLE)
    out["hainaut"] = cut(tlkit.split(bel, {"hainaut": tlkit.districts("be", "ADM4", KEPT_1814)}, reach=0.05)["hainaut"], out["philippeville"])
    out["belgium"] = cut(tlkit.union(bel, P["T-LUX"], limburg, flanders), out["philippeville"], out["hainaut"])
    out["holland"] = cut(nld, limburg, flanders)
    # Switzerland
    ch = lambda *names: che.intersection(tlkit.admin1("CHE", list(names), grow=0.01))
    out["gex"] = ch("Genève").intersection(GEX)
    out["geneva"] = cut(ch("Genève"), out["gex"])
    out["basel"] = tlkit.union(ch("Jura"), ch("Bern").intersection(BERN_JURA), ch("Basel-Landschaft").intersection(LAUFEN))
    out["valais"] = ch("Valais")
    # Italy
    livorno = it("Livorno")
    out["elba"] = livorno.intersection(box(9.7, 42.5, 10.46, 42.95))
    out["piedmont"] = cut(tlkit.union(it("Turin", "Aoste", "Biella", "Vercelli", "Asti", "Alessandria", "Cuneo"), it("Pavia").intersection(OLTREPO)), VALSESIA, it("Novara", "Verbano-Cusio-Ossola"))
    out["genoa"] = cut(it("Imperia", "Savona", "Genova", "La Spezia"), out["piedmont"])
    out["parma"] = cut(it("Parma", "Piacenza"), out["piedmont"], out["genoa"])
    out["tuscany"] = cut(tlkit.union(it("Firenze", "Prato", "Pistoia", "Arezzo", "Siena", "Grosseto", "Pisa"), livorno), box(9.0, 42.0, 10.46, 43.2), out["genoa"], it("Lucca", "Massa-Carrara", "Bologna", "Modena", "Ravenna", "Forlì-Cesena", "Rimini", "Pesaro e Urbino"))
    out["rome"] = cut(it("Perugia", "Terni", "Viterbo", "Roma", "Rieti", "Frosinone", "Latina"), NAPLES, out["tuscany"], it("Pesaro e Urbino", "Ancona", "Macerata", "Arezzo", "Siena", "Grosseto", "Ascoli Piceno", "L'Aquila"))
    # Illyria: Carniola, Gorizia, Trieste, Istria, Croatia south-west of the Sava, Dalmatia with Ragusa and Kotor, west Carinthia
    sava = list(shapely.LineString(tlkit.river10("Sava", 15.2, 44.9, 17.2, 46.1)).simplify(0.02).coords)
    croatia = P["T-HRV"].intersection(shapely.Polygon((sava if sava[0][0] < sava[-1][0] else sava[::-1]) + [(17.0, 45.1), (17.0, 44.3), (19.5, 43.0), (19.5, 41.9), (12.5, 41.9), (12.5, 45.6), (15.2, 45.9)]).buffer(0))
    kotor = P["T-MNE"].intersection(shapely.Polygon([(18.4, 42.45), (18.55, 42.52), (18.75, 42.52), (18.85, 42.38), (19.0, 42.2), (18.9, 42.1), (18.3, 42.3)]))
    out["illyria"] = tlkit.union(croatia, kotor, P["T-SVN"].intersection(CARNIOLA), it("Trieste", "Gorizia"), P["T-AUT"].intersection(CARINTHIA).intersection(tlkit.admin1("AUT", ["Kärnten", "Tirol"], grow=0.01)))
    out["catalonia"] = esp.intersection(tlkit.admin1("ESP", ["Barcelona", "Gerona", "Lérida", "Tarragona"], grow=0.01))
    out["monaco"] = P["T-MCO"]
    return {k: tlkit.polygonal(g) for k, g in out.items()}


BASE = ("north", "south", "alps", "avignon", "corsica", "savoyw", "savoye", "nice", "menton", "tende", "passes", "alsace", "mulhouse", "saarwerden", "salm", "salme", "montb")
GERMAN = {"as": "Occupied by Germany", "as_to": 1944, "tint": "war"}
ITALIAN = {"as": "Occupied by Italy, then Germany", "as_to": 1944, "tint": "war"}
SAAR = {"as": "Under French protection", "as_from": 1947, "tint": "run"}
# (Alsace and Moselle: ceded in 1871, French again from November 1918, taken by Germany in 1940 without any treaty)
EAST = [(1918, 1940), (1945, None)]


def pieces():
    L = lands()

    def P(pid, name, held, fr, **k):
        base = {"base": 1} if pid in BASE else {}
        return tlkit.piece(pid, name, L[pid], held, clip=False, tol=0 if base else 0.004, nd=3, **base, **{"from": fr}, **k)  # (a fine grid: some of these are a few villages)

    return [
        P("north", "Northern and western France", [(MIN, None)], "the old kingdom of France; Germany occupied it in 1940, down to the line drawn by the armistice", as_from=1940, **GERMAN),
        P("south", "Central and southern France", [(MIN, None)], "the old kingdom of France; from 1940 the government at Vichy ran it, and in November 1942 German troops moved in too", as_from=1942, **GERMAN),
        P("alps", "Dauphiné and Provence", [(MIN, None)], "the old kingdom of France; Italian troops held it from November 1942 to September 1943, then German ones", as_from=1942, **ITALIAN),
        P("avignon", "Avignon and the Comtat Venaissin", [(1791, None)], "the Popes, who had held the Comtat since 1274 and Avignon since 1348; most of the communes voted to join France", as_from=1942, **GERMAN),
        P("corsica", "Corsica", [(MIN, 1794), (1796, None)], "Genoa, in 1768; from 1794 to 1796 it was a kingdom under Britain's George III; the first part of France to be freed, in October 1943",
          **{"as": "Occupied by Italy", "as_from": 1942, "as_to": 1943, "tint": "war"}),
        P("savoyw", "Western Savoy", [(1792, 1815), (1860, None)], "the kings of Sardinia: taken in 1792, given back in 1815, and ceded in 1860; in most places the vote offered only 'yes' papers", as_from=1942, **ITALIAN),
        P("savoye", "Eastern Savoy", [(1792, 1814), (1860, None)], "the kings of Sardinia: taken in 1792, given back in 1814, and ceded in 1860; in most places the vote offered only 'yes' papers", as_from=1942, **ITALIAN),
        P("nice", "The county of Nice", [(1793, 1814), (1860, None)], "the kings of Sardinia: annexed in 1793, given back in 1814, and ceded in 1860 after a vote that Garibaldi, born in Nice, called rigged", as_from=1942, **ITALIAN),
        P("menton", "Menton and Roquebrune", [(1793, 1814), (1861, None)], "Monaco, which they had broken away from in 1848; its prince sold his rights for four million francs", as_from=1940, **ITALIAN),
        P("tende", "Tende, La Brigue and the upper valleys", [(1793, 1814), (1947, None)], "Italy, by the peace treaty of 1947, and then a vote there; in 1860 its king had kept them when he ceded Nice"),
        P("passes", "Land at four Alpine passes", [(1802, 1814), (1947, None)], "Italy, by the peace treaty of 1947: the Little St Bernard, Mont Cenis, Mont Thabor and Chaberton"),
        P("alsace", "Alsace and Moselle", [(MIN, 1871), *EAST], "Germany, which took them in 1871, and again in 1940, that time without a treaty; France had won most of Alsace in the 17th century, and Lorraine in 1766"),
        P("mulhouse", "Mulhouse", [(1798, 1871), *EAST], "Mulhouse itself, a small republic allied to the Swiss, which voted to join France in 1798; German in 1871–1918 and 1940–1944, with the rest of Alsace"),
        P("saarwerden", "The county of Saarwerden", [(1793, 1871), *EAST], "the counts of Nassau, and small German lords beside them; German in 1871–1918 and 1940–1944, with the rest of Alsace"),
        P("salm", "The principality of Salm", [(1793, None)], "its prince; its people asked to join, short of food after France stopped selling them any", as_from=1940, **GERMAN),
        P("salme", "The principality of Salm", [(1793, 1871), *EAST], "its prince; its people asked to join, short of food after France stopped selling them any; German in 1871–1918 and 1940–1944, with Alsace"),
        P("montb", "Montbéliard", [(1793, None)], "the dukes of Württemberg, who gave it up by treaty in 1796", as_from=1940, **GERMAN),
        # --- beyond today's borders: France's in 1789 ---
        P("landau", "Landau", [(MIN, 1815)], "the Holy Roman Empire, in the 17th century: a fortress on its own in the Palatinate"),
        P("philippeville", "Philippeville and Mariembourg", [(MIN, 1815)], "Spain, in 1659: two fortresses inside what is now Belgium"),
        P("gex", "Six villages by Lake Geneva", [(MIN, 1815)], "Savoy, in 1601, with the Pays de Gex; given to Geneva in 1815 to join it to the rest of Switzerland"),
        P("saarlouis", "Saarlouis", [(MIN, 1815), (1947, 1957)], "Lorraine: Louis XIV built the fortress in 1680; Prussia's from 1815; France took charge of the Saar after the Second World War", **SAAR),
        # --- won by the Revolution and Napoleon ---
        P("saarbrucken", "Saarbrücken", [(1798, 1815), (1947, 1957)], "the counts of Nassau; Prussia's from 1815; France took charge of the Saar after the Second World War", **SAAR),
        P("saar", "The rest of the Saar", [(1798, 1814), (1947, 1957)], "small German states; Prussia's and Bavaria's from 1815; France took charge of the Saar after the Second World War", **SAAR),
        P("queich", "The Palatinate's south", [(1793, 1815)], "small German states between the rivers Lauter and Queich"),
        P("rhine", "The Rhine's west bank", [(1798, 1814)], "Prussia and many small German states: occupied in 1794, organised as four departments in 1798, and ceded by treaties of 1797 and 1801"),
        P("hainaut", "Beaumont, Chimay, Florennes and Gedinne", [(1795, 1815)], "Austria, and the prince-bishop of Liège; France was allowed to keep them in 1814, but not in 1815"),
        P("belgium", "Belgium, Liège and Luxembourg", [(1795, 1814)], "Austria, and the prince-bishop of Liège; with Maastricht and Dutch Flanders, from the Dutch Republic"),
        P("basel", "The bishopric of Basel", [(1793, 1814)], "its prince-bishop; the south, round Moutier and Biel, followed in 1797"),
        P("geneva", "Geneva", [(1798, 1814)], "Geneva's own republic, annexed in 1798"),
        P("monaco", "Monaco", [(1793, 1814)], "its princes, the Grimaldi family"),
        P("piedmont", "Piedmont", [(1802, 1814)], "the king of Sardinia, who had fled in 1798; France had run it since 1800"),
        P("elba", "Elba", [(1802, 1814)], "Tuscany, Naples and the prince of Piombino; Napoleon was sent here in 1814"),
        P("genoa", "Genoa", [(1805, 1814)], "the Ligurian Republic, which Napoleon had made out of the Republic of Genoa in 1797"),
        P("parma", "Parma and Piacenza", [(1808, 1814)], "a Bourbon duke; French troops had held it since 1796"),
        P("tuscany", "Tuscany", [(1808, 1814)], "the kingdom of Etruria, which Napoleon had made in 1801 for the Bourbons of Parma, and dissolved in 1807"),
        P("rome", "Rome and Umbria", [(1809, 1814)], "Pope Pius VII, whom French troops then took away as a prisoner"),
        P("illyria", "The Illyrian Provinces", [(1809, 1814)], "Austria, by the Treaty of Schönbrunn, and Napoleon's Kingdom of Italy; run by a governor, apart from the 130 departments"),
        P("valais", "The Valais", [(1810, 1814)], "its own small republic; Napoleon wanted the road over the Simplon Pass"),
        P("holland", "Holland", [(1810, 1813)], "its king, Louis Bonaparte, Napoleon's own brother, who had put Dutch interests first"),
        P("northsea", "The North Sea coast", [(1811, 1814)], "Hamburg, Bremen, Lübeck, Oldenburg and other German states"),
        P("catalonia", "Catalonia", [(1812, 1814)], "decrees of January 1812 made it four French departments, but the war in Spain went on and the change was never completed", **{"as": "Claimed by France"}),
    ]


def today():
    """Today's border of France (the map's own outline), drawn dashed to compare with."""
    g = tlkit.union(*[v for k, v in _parts().items() if k.startswith("FR-")])
    lines = [list(p.exterior.coords) for p in getattr(g.simplify(0.01), "geoms", [g]) if p.area > 0.02]
    return tlkit.rounded(shapely.MultiLineString(lines))


F = lambda *fl: {"f": [list(x) for x in fl]}
STOPS = [
    (1789, "The Revolution begins; small lands of other rulers lie inside France", F(("fr-1789", "the Kingdom of France"))),
    (1791, "Avignon and the land round it, the Popes' for centuries, join France", F(("fr-1790", "France, 1790–1794"))),
    (1792, "France becomes a republic, and its army takes Savoy"),
    (1793, "The king is executed; Nice and small states inside France are annexed"),
    (1794, "Corsica breaks away for two years, under Britain's king", F(("fr", "France"))),
    (1795, "Belgium, Liège and Luxembourg, taken in war, become part of France"),
    (1798, "France adds the Rhine's west bank, Geneva and Mulhouse"),
    (1802, "Napoleon, who seized power in 1799, adds Piedmont"),
    (1805, "Napoleon, emperor since 1804, adds Genoa"),
    (1808, "He adds Tuscany and Parma, and goes to war in Spain"),
    (1809, "He takes Rome, and the Pope with it, and lands beyond the Adriatic"),
    (1810, "He takes Holland from his own brother, and the Valais"),
    (1811, "He takes the North Sea coast, to keep British goods out"),
    (1812, "The empire at its widest: 130 departments, and Catalonia on paper"),
    (1814, "Napoleon falls; France keeps its borders of 1792 and a little more", F(("fr-1814", "the Kingdom of France"))),
    (1815, "After Waterloo, western Savoy, the Saar and Landau are lost too"),
    (1830, "A revolution in July brings back the blue, white and red flag", F(("fr", "France"))),
    (1860, "Savoy and Nice join, the price of France's help to Italy in war"),
    (1861, "Monaco sells its rights to Menton and Roquebrune"),
    (1871, "Beaten by Prussia, France loses Alsace and part of Lorraine"),
    (1918, "Victory in the First World War brings them back"),
    (1940, "Germany occupies the north and west, and takes Alsace for itself"),
    (1942, "The south is occupied too; of 76,000 Jews deported by 1944, few survive"),
    (1944, "The Allies land in Normandy; most of France is free by autumn"),
    (1945, "The last of Alsace is freed, and the war ends"),
    (1947, "Italy gives up Tende and La Brigue; France runs the Saar"),
    (1957, "The Saar joins West Germany, after its people voted against staying apart"),
]
