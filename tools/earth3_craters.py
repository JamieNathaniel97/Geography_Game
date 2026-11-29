"""Earth mode, stage 3 (jobs/geoscience.md): impact craters and the fossil evidence for continental drift, for
tools/build_earth3.py. Written from general reference knowledge in my own words; rounded figures (decisions to check).
Crater positions come from Wikidata (CC0) by English Wikipedia title, checked against the rough position here.

CRATERS: confirmed impact craters (the biggest, the oldest, the best-kept, the famous) and three airbursts or meteorite
falls without a big crater (kind "airburst"). diameter: km (the original rim, as usually given); age: years ago, or the
year for the airbursts.
FOSSILS: the classic map of fossils shared by continents now far apart (Snider-Pellegrini 1858, du Toit 1937, and in
every textbook since). Each area is a rough ellipse [lon, lat, rx, ry] in degrees, drawn from that map: approximate, not
the fossil sites themselves.
"""


def C(wiki, name, country, ll, diameter, age, note, kind="crater"):
    return dict(wiki=wiki, name=name, country=country, ll=ll, diameter=diameter, age=age, note=note, kind=kind)


CRATERS = [
    C("Vredefort impact structure", "Vredefort", "South Africa", [27.5, -27.0], 250, 2.02e9,
      "The largest known impact structure on Earth; what's left today is a ring of hills, the Vredefort Dome."),
    C("Chicxulub crater", "Chicxulub", "Mexico", [-89.5, 21.3], 180, 66e6,
      "The asteroid, about 10 km across, that ended the age of dinosaurs; the crater is buried under the Yucatán, traced by a ring of sinkholes (cenotes)."),
    C("Sudbury Basin", "Sudbury Basin", "Canada", [-81.18, 46.6], 130, 1.85e9,
      "One of the largest and oldest; the melted rock left rich nickel and copper ores, mined for over a century."),
    C("Popigai crater", "Popigai", "Russia", [111.0, 71.65], 100, 35.7e6,
      "The impact turned graphite into tiny diamonds: there may be trillions of carats in its rocks."),
    C("Manicouagan Reservoir", "Manicouagan", "Canada", [-68.7, 51.38], 85, 214e6,
      "A ring-shaped lake round the crater's central island, easy to see from space ('the eye of Quebec')."),
    C("Acraman crater", "Acraman", "Australia", [135.45, -32.02], 90, 580e6, "Its debris is found in rocks 300 km away."),
    C("Chesapeake Bay impact crater", "Chesapeake Bay crater", "United States", [-76.0, 37.28], 85, 35.5e6,
      "Buried under the bay; it helps explain why the land here sinks and the groundwater is salty."),
    C("Morokweng impact structure", "Morokweng", "South Africa", [23.53, -26.47], 70, 146e6,
      "Buried under the Kalahari sand; a piece of the asteroid itself was found in a drill core."),
    C("Kara crater", "Kara", "Russia", [64.15, 69.1], 65, 70e6, "On the Yugorsky Peninsula by the Kara Sea."),
    C("Yarrabubba crater", "Yarrabubba", "Australia", [118.83, -27.17], 70, 2.23e9,
      "The oldest known impact crater on Earth; it may have struck when much of the planet was covered in ice."),
    C("Charlevoix impact structure", "Charlevoix", "Canada", [-70.3, 47.53], 54, 450e6, "Towns and farms sit in the crater along the St Lawrence River."),
    C("Siljan Ring", "Siljan Ring", "Sweden", [14.87, 61.03], 52, 377e6, "The largest known impact crater in Europe; lakes curve round its rim."),
    C("Araguainha crater", "Araguainha", "Brazil", [-52.99, -16.78], 40, 254e6, "The largest known impact crater in South America."),
    C("Mjølnir crater", "Mjølnir", "Norway (Barents Sea)", [29.67, 73.8], 40, 142e6, "Under the sea floor; named after Thor's hammer."),
    C("Mistastin Lake", "Mistastin", "Canada", [-63.3, 55.88], 28, 36e6, "Its rocks are so like the Moon's that it's used to train astronauts."),
    C("Nördlinger Ries", "Nördlinger Ries", "Germany", [10.6, 48.88], 24, 14.8e6,
      "The town of Nördlingen sits inside it; its church is built of suevite, rock made in the impact, full of tiny diamonds."),
    C("Haughton impact structure", "Haughton", "Canada", [-89.68, 75.38], 23, 31e6, "On Devon Island in the Arctic; scientists use it to practise for Mars."),
    C("Gosses Bluff crater", "Gosses Bluff", "Australia", [132.31, -23.82], 22, 142e6, "Its central ring of hills, Tnorala, is sacred to the Western Arrernte people."),
    C("Rochechouart impact structure", "Rochechouart", "France", [0.93, 45.82], 23, 207e6,
      "So worn down there's no crater to see, but the town's old buildings are made of impact rock."),
    C("Lake Lappajärvi", "Lappajärvi", "Finland", [23.67, 63.15], 23, 76e6, "A lake fills the crater."),
    C("Aorounga crater", "Aorounga", "Chad", [19.1, 19.1], 13, 345e6, "In the Sahara, its rings worn out by the wind; it may be one of a chain of craters."),
    C("Lake Bosumtwi", "Lake Bosumtwi", "Ghana", [-1.41, 6.5], 10.5, 1.07e6, "Ghana's only natural lake; the Ashanti people consider it sacred."),
    C("Pingualuit crater", "Pingualuit", "Canada", [-73.66, 61.28], 3.4, 1.4e6, "Its lake is one of the clearest in the world, filled only by rain and snow."),
    C("Lonar Lake", "Lonar Lake", "India", [76.51, 19.98], 1.8, 570e3,
      "One of very few craters in basalt, like the Moon's; its lake is salty and alkaline. Its age is debated."),
    C("Meteor Crater", "Meteor Crater (Barringer)", "United States", [-111.02, 35.03], 1.2, 50e3,
      "The best-preserved impact crater on Earth; the first proved to be from an impact."),
    C("Tswaing crater", "Tswaing", "South Africa", [28.08, -25.41], 1.13, 220e3, "A small crater with a salt lake, near Pretoria."),
    C("Wolfe Creek crater", "Wolfe Creek", "Australia", [127.8, -19.17], 0.88, 120e3, "Called Kandimalal by the Djaru people."),
    C("Henbury Meteorites Conservation Reserve", "Henbury craters", "Australia", [133.15, -24.57], 0.18, 4.2e3,
      "A dozen small craters from a meteorite that broke up in the air."),
    C("Kaali crater", "Kaali", "Estonia", [22.67, 58.37], 0.11, 3.5e3, "Struck when people lived nearby; it may appear in old legends."),
    C("Tunguska event", "Tunguska", "Russia", [101.9, 60.9], 0, 1908,
      "On 30 June 1908 a space rock exploded in the air over Siberia and flattened about 80 million trees over 2,000 km². No crater.", "airburst"),
    C("Chelyabinsk meteor", "Chelyabinsk", "Russia", [61.1, 54.9], 0, 2013,
      "On 15 February 2013 a space rock about 20 m across exploded over the city; the blast broke windows and injured about 1,500 people. A piece fell into Lake Chebarkul.",
      "airburst"),
    C("Sikhote-Alin meteorite", "Sikhote-Alin", "Russia", [134.66, 46.16], 0, 1947,
      "On 12 February 1947 an iron meteorite broke up in the air and made about 100 small craters; tonnes of iron pieces were found.", "airburst"),
]

FOSSILS = [
    dict(id="mesosaurus", name="Mesosaurus", what="A small freshwater reptile, about 1 m long", age="about 299–270 million years ago",
         note="Found only in southern Africa and South America. It lived in lakes and couldn't have swum across an ocean, so the two continents must have been joined.",
         areas=[[-51, -27, 5, 6], [18.5, -26.5, 4.5, 4]]),
    dict(id="glossopteris", name="Glossopteris", what="A seed fern, a tree several metres tall", age="about 299–252 million years ago",
         note="Its seeds were too big to blow across oceans, yet it's found in South America, Africa, Madagascar, India, Australia and Antarctica: the southern continents, joined as Gondwana.",
         areas=[[-55, -30, 9, 8], [25, -25, 10, 8], [46.5, -20, 2.5, 5.5], [80, 21, 7, 5], [145, -29, 9, 9], [165, -80, 15, 4]]),
    dict(id="lystrosaurus", name="Lystrosaurus", what="A pig-sized, plant-eating relative of mammals", age="about 252–247 million years ago",
         note="It survived the great extinction 252 million years ago. Found in Africa, India and Antarctica (and in China and Russia): a land animal that couldn't cross oceans.",
         areas=[[25, -31, 6, 3], [86, 23.5, 3, 2], [175, -84.5, 10, 1.5]]),
    dict(id="cynognathus", name="Cynognathus", what="A wolf-sized, meat-eating relative of mammals", age="about 247–237 million years ago",
         note="Found in South America and southern Africa: another land animal on both sides of the Atlantic.",
         areas=[[-67, -30, 3.5, 4], [26, -30.5, 5, 2.5]]),
]
