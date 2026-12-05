"""Earth mode: the straits and passages layer (the user, 2026-12-05: "add straits (Drake Passage, Hormuz etc)").
Written from general reference knowledge in my own words; rounded, well-known figures. Each position (`ll`, lon/lat) is
the middle of the narrows, by hand, to about a tenth of a degree. Natural Earth's marine polygons have 36 straits but
lack Hormuz, Bering, Dover, Messina and Kerch, so the list is hand-made.

    python tools/earth5_straits.py      writes data/earth/straits.json

S(name, ll, links, between, width, fact, pri): `links` the two waters it joins; `between` the lands on each side;
`width` the narrowest width (text); `pri` 0 for the famous ones (named at world zoom), 1 for the rest (named zoomed in).
"""
import json, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "earth" / "straits.json"


def S(name, ll, links, between, width, fact, pri=1, kind="Strait"):
    return dict(name=name, ll=ll, links=links, between=between, width=width, fact=fact, pri=pri, kind=kind)


STRAITS = [
    S("Strait of Hormuz", [56.45, 26.55], "the Persian Gulf and the Gulf of Oman", "Iran and Oman (the Musandam peninsula)", "about 39 km",
      "The world's most important oil route: about a fifth of all the oil the world uses passes through it, in tankers from the Gulf's oil fields.", 0),
    S("Strait of Malacca", [100.9, 2.6], "the Andaman Sea (Indian Ocean) and the South China Sea", "Malaysia and the Indonesian island of Sumatra", "about 2.8 km (at its southern end, by Singapore)",
      "One of the busiest shipping lanes on Earth: the shortest sea route between the Indian Ocean and the Pacific, carrying much of the trade between Europe, the Gulf and East Asia.", 0),
    S("Strait of Gibraltar", [-5.6, 35.95], "the Atlantic Ocean and the Mediterranean Sea", "Spain (Europe) and Morocco (Africa)", "about 14 km",
      "The Mediterranean's only natural way to the ocean. About 5.3 million years ago the Atlantic broke through here and refilled the dried-out Mediterranean in a few years: the Zanclean flood.", 0),
    S("Bab-el-Mandeb", [43.4, 12.6], "the Red Sea and the Gulf of Aden (Indian Ocean)", "Yemen (Asia) and Djibouti and Eritrea (Africa)", "about 26 km",
      "Its name means \"the Gate of Grief\". Ships using the Suez Canal must pass through it, so it carries much of the trade between Europe and Asia.", 0),
    S("Bosporus", [29.06, 41.12], "the Black Sea and the Sea of Marmara", "Europe and Asia, through the middle of Istanbul", "about 700 m",
      "It splits Istanbul between two continents, with three bridges and two tunnels across. With the Dardanelles it's the Black Sea's only way to the open sea.", 0),
    S("Dardanelles", [26.45, 40.2], "the Sea of Marmara and the Aegean Sea", "the Gallipoli peninsula (Europe) and Anatolia (Asia), in Türkiye", "about 1.2 km",
      "The ancient Hellespont, near the city of Troy. The Gallipoli campaign of 1915-16 was fought on its shores.", 1),
    S("Drake Passage", [-64.5, -58.5], "the Atlantic and the Pacific, in the Southern Ocean", "Cape Horn (South America) and the Antarctic Peninsula", "about 800 km",
      "The roughest sea crossing in the world: the Antarctic Circumpolar Current, the strongest current on Earth, squeezes through it with nothing to stop the wind all the way round the world. Its opening, about 30-40 million years ago, helped Antarctica freeze over.", 0, "Passage"),
    S("Bering Strait", [-168.9, 65.8], "the Bering Sea (Pacific) and the Chukchi Sea (Arctic Ocean)", "Russia (Asia) and Alaska, United States (North America)", "about 82 km",
      "In the ice age, with the sea lower, it was dry land, the Bering land bridge, and the first people walked across it into the Americas. In the middle lie the two Diomede Islands, 4 km apart, on either side of the International Date Line.", 0),
    S("Strait of Dover", [1.45, 51.0], "the English Channel and the North Sea", "England and France", "about 33 km",
      "The busiest shipping lane in the world, and the shortest crossing between Britain and mainland Europe; the Channel Tunnel runs under it. On a clear day you can see France from the white cliffs of Dover.", 0),
    S("Strait of Magellan", [-70.9, -53.6], "the Atlantic and the Pacific", "mainland Chile and Tierra del Fuego", "about 2 km",
      "Ferdinand Magellan's fleet found it in 1520, on the first voyage round the world. Before the Panama Canal it was the safest way from the Atlantic to the Pacific.", 0),
    S("Taiwan Strait", [119.5, 24.3], "the East China Sea and the South China Sea", "mainland China and Taiwan", "about 130 km",
      "One of the busiest waterways in East Asia, and a tense one: China claims Taiwan, which governs itself.", 1),
    S("Korea Strait", [129.1, 34.4], "the Sea of Japan (East Sea) and the East China Sea", "South Korea and Japan", "about 200 km",
      "The Tsushima islands split it in two; the Battle of Tsushima (1905), where Japan's navy beat Russia's, was fought here.", 1),
    S("Tsugaru Strait", [140.6, 41.45], "the Sea of Japan and the Pacific", "the Japanese islands of Honshu and Hokkaido", "about 19 km",
      "The Seikan Tunnel runs under it, 54 km long: one of the longest railway tunnels in the world.", 1),
    S("La Pérouse Strait", [142.0, 45.7], "the Sea of Japan and the Sea of Okhotsk", "Hokkaido (Japan) and Sakhalin (Russia)", "about 40 km",
      "Named after the French explorer who sailed through in 1787; sea ice drifts through it in winter.", 1),
    S("Luzon Strait", [121.0, 20.5], "the Philippine Sea (Pacific) and the South China Sea", "Taiwan and the Philippine island of Luzon", "about 250 km",
      "Undersea cables between East Asia and the rest of the world run along its floor; it has some of the tallest underwater waves known.", 1),
    S("Strait of Singapore", [103.95, 1.2], "the Strait of Malacca and the South China Sea", "Singapore and Indonesia's Riau Islands", "about 16 km",
      "Singapore grew rich as a port on this strait; ships wait at anchor off it in their hundreds.", 1),
    S("Sunda Strait", [105.8, -6.0], "the Java Sea and the Indian Ocean", "the Indonesian islands of Java and Sumatra", "about 24 km",
      "Krakatoa stands in it: its eruption in 1883 was one of the deadliest in history and was heard nearly 5,000 km away.", 1),
    S("Lombok Strait", [115.75, -8.6], "the Java Sea and the Indian Ocean", "the Indonesian islands of Bali and Lombok", "about 20 km",
      "Deep water that never dried out in the ice ages: it marks the Wallace Line, where Asia's animals give way to Australia's.", 1),
    S("Makassar Strait", [118.4, -2.0], "the Celebes Sea and the Java Sea", "Borneo and Sulawesi", "about 100 km",
      "Part of the Wallace Line, between the animals of Asia and those of Australia and New Guinea.", 1),
    S("Torres Strait", [142.4, -10.2], "the Arafura Sea and the Coral Sea", "Australia (Cape York) and New Guinea", "about 150 km",
      "Shallow and full of islands, the home of the Torres Strait Islanders; in the ice age it was a land bridge joining Australia and New Guinea.", 1),
    S("Bass Strait", [146.0, -39.8], "the Indian Ocean and the Tasman Sea", "mainland Australia (Victoria) and Tasmania", "about 240 km",
      "A rough, shallow sea; Tasmania was joined to the mainland across it until about 12,000 years ago.", 1),
    S("Cook Strait", [174.6, -41.2], "the Tasman Sea and the Pacific", "New Zealand's North Island and South Island", "about 22 km",
      "Named after James Cook, who sailed through in 1770; it's known for strong winds and tides.", 1),
    S("Mozambique Channel", [41.5, -18.0], "the Indian Ocean, along Africa's east coast", "Mozambique (Africa) and Madagascar", "about 420 km",
      "Madagascar split away from Africa about 165 million years ago; the channel is the gap it left.", 1, "Channel"),
    S("Strait of Messina", [15.63, 38.23], "the Tyrrhenian Sea and the Ionian Sea", "Sicily and mainland Italy", "about 3 km",
      "Ancient sailors feared it: the myths of the monster Scylla and the whirlpool Charybdis come from its strong currents.", 1),
    S("Strait of Otranto", [18.9, 40.2], "the Adriatic Sea and the Ionian Sea", "Italy and Albania", "about 72 km",
      "The Adriatic's way to the rest of the Mediterranean.", 1),
    S("Strait of Bonifacio", [9.25, 41.33], "the Tyrrhenian Sea and the western Mediterranean", "Corsica (France) and Sardinia (Italy)", "about 11 km",
      "Shallow and rocky, with strong winds; big tankers are asked to keep out of it.", 1),
    S("Øresund", [12.7, 55.9], "the Kattegat (North Sea) and the Baltic Sea", "Denmark (Zealand) and Sweden", "about 4 km",
      "The Øresund Bridge and tunnel join Copenhagen and Malmö across it. Denmark charged ships a toll to pass for over 400 years, until 1857.", 1, "Sound"),
    S("Kerch Strait", [36.55, 45.3], "the Sea of Azov and the Black Sea", "Crimea and Russia's Taman peninsula", "about 4 km",
      "The Sea of Azov's only way to the open sea. Russia built a bridge across it after taking Crimea from Ukraine in 2014.", 1),
    S("Strait of Tiran", [34.45, 27.97], "the Gulf of Aqaba and the Red Sea", "Egypt (Sinai) and Saudi Arabia", "about 13 km",
      "Egypt closing it to Israel's ships in 1967 was one of the causes of the Six-Day War.", 1),
    S("Palk Strait", [79.6, 9.9], "the Bay of Bengal and the Gulf of Mannar", "India and Sri Lanka", "about 53 km",
      "Adam's Bridge (Rama Setu), a chain of shoals and sandbanks, almost joins the two countries across its south.", 1),
    S("Davis Strait", [-58.0, 66.5], "Baffin Bay and the Labrador Sea (Atlantic)", "Greenland and Canada's Baffin Island", "about 300 km",
      "Icebergs from Greenland's glaciers drift south through it towards the Atlantic shipping lanes.", 1),
    S("Denmark Strait", [-27.0, 66.5], "the Greenland Sea and the North Atlantic", "Greenland and Iceland", "about 290 km",
      "Under it lies the world's biggest waterfall: cold, dense water pours about 3.5 km down the sea floor, far more water than any river.", 1),
    S("Hudson Strait", [-70.5, 62.0], "Hudson Bay and the Labrador Sea (Atlantic)", "Canada's Baffin Island and Quebec", "about 70 km",
      "Frozen for much of the year; Henry Hudson sailed through in 1610 looking for a way to Asia.", 1),
    S("Northwest Passage", [-100.0, 74.3], "the Atlantic and the Pacific, through the Arctic", "the islands of northern Canada", "a maze of channels, the narrowest a few kilometres",
      "Explorers searched for it for 400 years; Roald Amundsen first sailed it in 1903-06. As the Arctic's sea ice shrinks, it's open for longer each summer.", 0, "Passage"),
    S("Straits of Florida", [-80.6, 24.0], "the Gulf of Mexico and the Atlantic", "Florida (the Keys) and Cuba", "about 150 km",
      "The Gulf Stream, one of the strongest currents in the world, flows out to the Atlantic through it.", 1),
    S("Yucatán Channel", [-85.8, 21.6], "the Caribbean Sea and the Gulf of Mexico", "Mexico's Yucatán peninsula and Cuba", "about 210 km",
      "The warm water that feeds the Gulf Stream flows into the Gulf of Mexico through it.", 1, "Channel"),
    S("Strait of Juan de Fuca", [-123.9, 48.3], "the Salish Sea and the Pacific", "Washington, United States and Vancouver Island, Canada", "about 18 km",
      "The border between the United States and Canada runs down its middle; ships for Seattle and Vancouver pass through it.", 1),
]


def main():
    out = {"straits": STRAITS}
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"straits.json: {len(STRAITS)} straits and passages, {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
