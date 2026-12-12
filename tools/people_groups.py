"""History games, people: groups for the multiple-choice answers (the user, 2026-12-12: "more choices (4) and more
related (all Greek philosophers or all US Founding Fathers etc) on the famous people multi choice").

Each group is a set of people from data/people.json (their names exactly as there) who belong together, so the wrong
choices can come from the same group as the answer: all Founding Fathers, all Impressionists, all Roman emperors.
A person can be in several groups. Written by hand from Wikipedia's lists (Founding Fathers of the United States, List of
Roman emperors, List of popes, Impressionism...), 2026-12-12.

Used by tools/build_people.py (apply), and on its own on the shipped file:
    python tools/people_groups.py        adds "grp" (the person's groups) to data/people.json; prints unknown names
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

GROUPS = {
    "Ancient Greek philosophers": ["Thales", "Anaximander", "Pythagoras", "Xenophanes", "Heraclitus", "Anaxagoras", "Empedocles",
                                   "Protagoras", "Socrates", "Plato", "Diogenes of Sinope", "Aristotle", "Epicurus"],
    "Ancient Greek writers": ["Hesiod", "Sappho", "Aesop", "Aeschylus", "Sophocles", "Herodotus", "Euripides", "Thucydides",
                              "Aristophanes", "Xenophon", "Menander", "Demosthenes"],
    "Ancient Greek scientists": ["Hippocrates", "Archimedes", "Eratosthenes", "Ptolemy", "Galen", "Pythagoras", "Thales", "Hypatia"],
    "Roman writers and thinkers": ["Plautus", "Cato the Elder", "Cicero", "Lucretius", "Catullus", "Virgil", "Horace", "Ovid",
                                   "Seneca", "Tacitus", "Juvenal", "Pliny the Younger", "Epictetus", "Marcus Aurelius"],
    "Roman emperors": ["Augustus", "Tiberius", "Caligula", "Claudius", "Nero", "Vespasian", "Titus", "Trajan", "Hadrian",
                       "Marcus Aurelius", "Constantine the Great", "Justinian I"],
    "Rulers of ancient Egypt": ["Akhenaten", "Nefertiti", "Tutankhamun", "Cleopatra"],
    "Ancient conquerors": ["Cyrus the Great", "Alexander the Great", "Hannibal", "Julius Caesar", "Ashoka", "Qin Shi Huang"],
    "Founding Fathers of the United States": ["George Washington", "John Adams", "Thomas Jefferson", "James Madison",
                                              "Alexander Hamilton", "Benjamin Franklin", "James Monroe", "Thomas Paine"],
    "US presidents": ["George Washington", "John Adams", "Thomas Jefferson", "James Madison", "James Monroe", "John Quincy Adams",
                      "Andrew Jackson", "Martin Van Buren", "William Henry Harrison", "John Tyler", "James K. Polk", "Zachary Taylor",
                      "Millard Fillmore", "Franklin Pierce", "James Buchanan", "Abraham Lincoln", "Andrew Johnson", "Ulysses S. Grant",
                      "Rutherford B. Hayes", "James A. Garfield", "Chester A. Arthur", "Grover Cleveland", "Benjamin Harrison",
                      "William McKinley", "Theodore Roosevelt", "William Howard Taft", "Woodrow Wilson", "Warren G. Harding",
                      "Calvin Coolidge", "Herbert Hoover", "Franklin Delano Roosevelt", "Harry S. Truman", "Dwight D. Eisenhower",
                      "John F. Kennedy", "Lyndon B. Johnson", "Richard Nixon", "Gerald Ford", "Jimmy Carter", "Ronald Reagan"],
    "English and British monarchs": ["Alfred the Great", "William the Conqueror", "Richard I of England", "Henry VIII of England",
                                     "Mary I", "Elizabeth I of England", "Charles I of England", "George III of Great Britain",
                                     "Victoria", "Edward VII", "George V", "Edward VIII", "George VI", "Elizabeth II"],
    "The Tudors and their rivals": ["Henry VIII of England", "Anne Boleyn", "Mary I", "Elizabeth I of England", "Mary, Queen of Scots",
                                    "Thomas More", "Philip II of Spain"],
    "French kings, queens and emperors": ["Henry IV of France", "Louis XIV of France", "Louis XV of France", "Louis XVI of France",
                                          "Marie Antoinette", "Napoleon", "Napoleon III"],
    "French Revolution and Napoleon's wars": ["Louis XVI of France", "Marie Antoinette", "Maximilien Robespierre", "Napoleon",
                                              "Arthur Wellesley, 1st Duke of Wellington", "Alexander I of Russia", "Carl von Clausewitz"],
    "Russian tsars and empresses": ["Ivan the Terrible", "Peter the Great", "Catherine II of Russia", "Alexander I of Russia",
                                    "Nicholas I of Russia", "Alexander II of Russia", "Nicholas II of Russia"],
    "Soviet leaders": ["Vladimir Lenin", "Joseph Stalin", "Leon Trotsky", "Nikita Khrushchev", "Leonid Brezhnev", "Yuri Andropov",
                       "Konstantin Chernenko", "Mikhail Gorbachev"],
    "European kings and emperors": ["Frederick Barbarossa", "Charles V, Holy Roman Emperor", "Philip II of Spain",
                                    "Isabella I of Castile", "Frederick II of Prussia", "Maria Theresa of Austria", "Wilhelm II",
                                    "Francesc Ferran of Austria", "Pedro II of Brazil"],
    "Popes": ["Saint Peter", "Gregory I", "Alexander VI", "Pius IX", "Leo XIII", "Pius X", "Benedict XV", "Pius XI", "Pius XII",
              "John XXIII", "Paul VI", "John Paul I", "John Paul II", "Benedict XVI", "Pope Francis"],
    "Christian saints and theologians": ["Saint Peter", "Paul the Apostle", "Saint Nicholas", "Jerome", "John Chrysostom",
                                         "Augustine of Hippo", "Hildegard of Bingen", "Francis of Assisi", "Thomas Aquinas",
                                         "Joan of Arc", "Teresa of Ávila", "Mother Teresa"],
    "The Reformation": ["Jan Hus", "Erasmus", "Martin Luther", "Huldrych Zwingli", "John Calvin", "Thomas More"],
    "Early caliphs and the Prophet's family": ["Muhammad", "Abu Bakr", "Umar ibn Al-Khattāb", "Uthman ibn Affan",
                                               "Alī ibn Abī Ṭālib", "Husayn ibn Ali", "Aisha", "Fatima"],
    "Ottoman sultans": ["Osman I", "Mehmed II", "Suleiman the Magnificent", "Abdul Hamid II"],
    "Mughal emperors": ["Babur", "Akbar", "Shah Jahan"],
    "Mongol and Turkic conquerors": ["Genghis Khan", "Kublai Khan", "Timur", "Babur"],
    "Japan's unifiers and emperors": ["Oda Nobunaga", "Toyotomi Hideyoshi", "Tokugawa Ieyasu", "Emperor Meiji", "Hirohito"],
    "Chinese rulers and leaders": ["Qin Shi Huang", "Wu Zetian", "Kublai Khan", "Empress Dowager Cixi", "Sun Yat-sen",
                                   "Chiang Kai-shek", "Mao Zedong", "Zhou Enlai", "Deng Xiaoping", "Jiang Zemin"],
    "Ancient Indian thinkers and rulers": ["The Buddha", "Chanakya", "Ashoka", "Nagarjuna", "Aryabhata", "Brahmagupta"],
    "Medieval Islamic scholars": ["Avicenna", "Averroes", "Ibn al-Haytham", "Al-Biruni", "Al-Ghazali", "Ibn Khaldun",
                                  "Ibn Battuta", "Omar Khayyám", "Moshe ben Maimon"],
    "Persian poets": ["Ferdowsi", "Omar Khayyám", "Rumi", "Saadi", "Hafez"],
    "Chinese poets and thinkers": ["Confucius", "Sima Qian", "Li Bai", "Du Fu", "Zhu Xi", "Lu Xun"],
    "Leaders of Latin American independence": ["Simón Bolívar", "José de San Martín", "Bernardo O'Higgins",
                                               "Miguel Hidalgo Y Costilla", "Toussaint Louverture", "José Martí", "Túpac Amaru II"],
    "Mexican leaders and revolutionaries": ["Moctezuma II", "Miguel Hidalgo Y Costilla", "Benito Juárez", "Pancho Villa",
                                            "Emiliano Zapata"],
    "Native American leaders": ["Tecumseh", "Sitting Bull", "Crazy Horse", "Gerónimo", "Chief Joseph", "Pocahontas", "Sequoyah"],
    "American Civil War": ["Abraham Lincoln", "Ulysses S. Grant", "Robert E. Lee", "Harriet Tubman", "Andrew Johnson"],
    "First World War leaders": ["Woodrow Wilson", "David Lloyd George", "Georges Clemenceau", "Wilhelm II", "Paul von Hindenburg",
                                "Nicholas II of Russia", "Francesc Ferran of Austria", "Mustafa Kemal Atatürk"],
    "Second World War leaders": ["Winston Churchill", "Franklin Delano Roosevelt", "Joseph Stalin", "Adolf Hitler", "Benito Mussolini",
                                 "Hirohito", "Charles de Gaulle", "Chiang Kai-shek", "Harry S. Truman", "Neville Chamberlain"],
    "Second World War commanders": ["Erwin Rommel", "Georgy Zhukov", "Douglas MacArthur", "Dwight D. Eisenhower", "George Marshall",
                                    "Hermann Göring"],
    "Nazi leaders": ["Adolf Hitler", "Hermann Göring", "Joseph Goebbels", "Heinrich Himmler"],
    "Cold War leaders": ["John F. Kennedy", "Nikita Khrushchev", "Fidel Castro", "Mao Zedong", "Richard Nixon", "Ronald Reagan",
                         "Mikhail Gorbachev", "Margaret Thatcher", "Leonid Brezhnev", "Che Guevara"],
    "Indian independence leaders": ["Mahatma Gandhi", "Jawaharlal Nehru", "Mohammad Ali Jinnah", "B. R. Ambedkar", "Indira Gandhi",
                                    "Sheikh Mujibur Rahman"],
    "African independence leaders": ["Kwame Nkrumah", "Jomo Kenyatta", "Patrice Lumumba", "Julius Nyerere", "Ahmed Sékou Touré",
                                     "Amílcar Cabral", "Léopold Sédar Senghor", "Samora Moisés Machel", "Nelson Mandela",
                                     "Thomas Sankara", "Robert Mugabe", "Haile Selassie I"],
    "Middle East leaders": ["Gamal Abdel Nasser", "Anwar Sadat", "Hosni Mubarak", "David Ben-Gurion", "Golda Meir", "Yitzhak Rabin",
                            "Shimon Peres", "Ariel Sharon", "Yasser Arafat", "Saddam Hussein", "Ruhollah Khomeini", "Muammar Gaddafi"],
    "Dictators of the 20th century": ["Adolf Hitler", "Joseph Stalin", "Benito Mussolini", "Francisco Franco", "Pol Pot", "Idi Amin",
                                      "Augusto Pinochet", "Nicolae Ceaușescu", "Kim Il-sung", "Enver Hoxha", "Saddam Hussein"],
    "Civil rights and freedom campaigners": ["Martin Luther King Jr.", "Rosa Parks", "Malcolm X", "Harriet Tubman", "Nelson Mandela",
                                             "Steve Biko", "Desmond Tutu", "Mahatma Gandhi", "Marcus Garvey"],
    "Campaigners for women's rights": ["Mary Wollstonecraft", "Emmeline Pankhurst", "Kate Sheppard", "Clara Zetkin", "Rosa Luxemburg",
                                       "Emma Goldman", "Jane Addams", "Simone de Beauvoir", "Bertha von Suttner"],
    "Renaissance artists": ["Donatello", "Sandro Botticelli", "Leonardo da Vinci", "Michelangelo", "Raphael", "Titian", "El Greco"],
    "Baroque painters": ["Caravaggio", "Peter Paul Rubens", "Artemisia Gentileschi", "Diego Velázquez", "Rembrandt", "Johannes Vermeer"],
    "Impressionists and Post-Impressionists": ["Édouard Manet", "Edgar Degas", "Paul Cézanne", "Claude Monet", "Pierre-Auguste Renoir",
                                               "Paul Gauguin", "Vincent van Gogh"],
    "Modern artists": ["Gustav Klimt", "Edvard Munch", "Wassily Kandinsky", "Henri Matisse", "Pablo Picasso", "Marc Chagall",
                       "Joan Miró", "Salvador Dalí", "Frida Kahlo", "Diego Rivera", "Jackson Pollock", "Andy Warhol"],
    "Architects": ["Mimar Sinan", "Antoni Gaudí", "Frank Lloyd Wright", "Le Corbusier", "Oscar Niemeyer", "Gustave Eiffel"],
    "Film directors": ["Sergei Eisenstein", "Alfred Hitchcock", "Akira Kurosawa", "Ingmar Bergman", "Federico Fellini",
                       "Stanley Kubrick", "Andrei Tarkovsky", "David Lynch", "Orson Welles", "Satyajit Ray", "Charlie Chaplin"],
    "Hollywood stars": ["Charlie Chaplin", "Buster Keaton", "Mary Pickford", "Mae West", "Humphrey Bogart", "Fred Astaire",
                        "Marlene Dietrich", "Clark Gable", "Cary Grant", "Greta Garbo", "Henry Fonda", "Joan Crawford",
                        "Katharine Hepburn", "John Wayne", "Bette Davis", "Vivien Leigh", "Ingrid Bergman", "Rita Hayworth",
                        "Kirk Douglas", "Judy Garland", "Marlon Brando", "Lauren Bacall", "Paul Newman", "Marilyn Monroe",
                        "Sidney Poitier", "Audrey Hepburn", "Grace Kelly", "James Dean", "Elizabeth Taylor"],
    "Baroque and Classical composers": ["Giovanni Pierluigi da Palestrina", "Antonio Vivaldi", "Johann Sebastian Bach",
                                        "George Frideric Handel", "Joseph Haydn", "Wolfgang Amadeus Mozart", "Ludwig van Beethoven"],
    "Romantic composers": ["Niccolò Paganini", "Gioachino Rossini", "Franz Schubert", "Hector Berlioz", "Felix Mendelssohn",
                           "Frédéric Chopin", "Robert Schumann", "Clara Schumann", "Franz Liszt", "Richard Wagner", "Giuseppe Verdi",
                           "Johannes Brahms", "Georges Bizet", "Pyotr Ilyich Tchaikovsky", "Antonín Dvořák", "Edvard Grieg",
                           "Giacomo Puccini", "Gustav Mahler"],
    "20th-century composers": ["Claude Debussy", "Jean Sibelius", "Maurice Ravel", "Béla Bartók", "Igor Stravinsky",
                               "Heitor Villa-Lobos", "Dmitri Shostakovich"],
    "Rock and pop stars": ["Elvis Presley", "John Lennon", "George Harrison", "Jimi Hendrix", "Jim Morrison", "Janis Joplin",
                           "Freddie Mercury", "David Bowie", "Michael Jackson", "Prince", "Kurt Cobain", "Amy Winehouse",
                           "George Michael", "Ozzy Osbourne", "Frank Zappa", "Tina Turner", "Whitney Houston", "Bob Marley"],
    "Jazz, soul and blues singers": ["Louis Armstrong", "Ella Fitzgerald", "Ray Charles", "James Brown", "Aretha Franklin",
                                     "Frank Sinatra", "Bing Crosby", "Édith Piaf"],
    "Explorers of the Age of Discovery": ["Zheng He", "Christopher Columbus", "Amerigo Vespucci", "Vasco da Gama",
                                          "Ferdinand Magellan", "Hernán Cortés", "Jacques Cartier", "Francis Drake", "Abel Tasman",
                                          "James Cook"],
    "Polar explorers and mountaineers": ["Fridtjof Nansen", "Roald Amundsen", "Edmund Hillary", "Leif Erikson"],
    "Space pioneers": ["Konstantin Tsiolkovsky", "Wernher von Braun", "Yuri Gagarin", "Neil Armstrong"],
    "Scientific Revolution": ["Nicolaus Copernicus", "Tycho Brahe", "Galileo Galilei", "Johannes Kepler", "Francis Bacon",
                              "René Descartes", "Christiaan Huygens", "Antonie van Leeuwenhoek", "Robert Boyle", "Robert Hooke",
                              "Isaac Newton", "Pierre de Fermat"],
    "Pioneers of electricity and invention": ["Benjamin Franklin", "Alessandro Volta", "André-Marie Ampère", "Georg Simon Ohm",
                                              "Michael Faraday", "Charles-Augustin de Coulomb", "James Clerk Maxwell", "Nikola Tesla",
                                              "Thomas Edison", "Heinrich Hertz", "Guglielmo Marconi", "Alexander Graham Bell",
                                              "James Watt"],
    "Atomic and quantum physicists": ["Max Planck", "Ernest Rutherford", "Joseph John Thomson", "Marie Curie", "Albert Einstein",
                                      "Niels Bohr", "Erwin Schrödinger", "Werner Heisenberg", "Wolfgang Pauli", "Paul Dirac",
                                      "Enrico Fermi", "Louis de Broglie", "Max Born", "Lise Meitner", "J. Robert Oppenheimer",
                                      "Richard Feynman"],
    "Mathematicians": ["Fibonacci", "Pierre de Fermat", "Leonhard Euler", "Joseph-Louis Lagrange", "Pierre-Simon Laplace",
                       "Joseph Fourier", "Carl Friedrich Gauss", "Nikolai Ivanovich Lobachevsky", "Bernhard Riemann", "Georg Cantor",
                       "Henri Poincaré", "David Hilbert", "Srinivasa Ramanujan", "Kurt Gödel", "John von Neumann", "Alan Turing",
                       "John Forbes Nash", "Ada Lovelace", "Charles Babbage"],
    "Biologists and doctors": ["Edward Jenner", "Jean-Baptiste de Lamarck", "Charles Darwin", "Alfred Russel Wallace", "Gregor Mendel",
                               "Louis Pasteur", "Thomas Henry Huxley", "Ernst Haeckel", "Robert Koch", "Alexander Fleming",
                               "Rosalind Franklin", "James Watson", "Jane Goodall", "Rachel Carson", "Florence Nightingale"],
    "Economists": ["Adam Smith", "Thomas Robert Malthus", "John Stuart Mill", "Karl Marx", "John Maynard Keynes", "Friedrich Hayek",
                   "Milton Friedman"],
    "Psychologists": ["Sigmund Freud", "Carl Jung", "Alfred Adler", "Ivan Pavlov", "Jean Piaget", "Erick Fromm"],
    "German philosophers": ["Gottfried Wilhelm Leibniz", "Immanuel Kant", "Johann Gottlieb Fichte", "Georg Wilhelm Friedrich Hegel",
                            "Arthur Schopenhauer", "Ludwig Feuerbach", "Karl Marx", "Friedrich Engels", "Friedrich Nietzsche",
                            "Edmund Husserl", "Martin Heidegger", "Theodor W. Adorno", "Jürgen Habermas"],
    "British philosophers": ["Thomas Hobbes", "John Locke", "George Berkeley", "David Hume", "Edmund Burke", "Jeremy Bentham",
                             "John Stuart Mill", "Herbert Spencer", "Bertrand Russell", "Ludwig Wittgenstein"],
    "French philosophers": ["René Descartes", "Blaise Pascal", "Voltaire", "Jean-Jacques Rousseau", "Denis Diderot",
                            "Auguste Comte", "Henri Bergson", "Jean-Paul Sartre", "Simone de Beauvoir", "Albert Camus",
                            "Michel Foucault", "Jacques Derrida"],
    "Anarchists and socialists": ["Pierre-Joseph Proudhon", "Mikhail Bakunin", "Peter Kropotkin", "Karl Marx", "Friedrich Engels",
                                  "Rosa Luxemburg", "Emma Goldman", "Antonio Gramsci", "Leon Trotsky"],
    "Elizabethan and Jacobean writers": ["William Shakespeare", "Christopher Marlowe", "John Donne", "Francis Bacon"],
    "Spanish Golden Age": ["Miguel de Cervantes", "Lope de Vega", "Pedro Calderón de la Barca", "El Greco", "Diego Velázquez",
                           "Teresa of Ávila"],
    "English Romantic poets": ["William Blake", "William Wordsworth", "Samuel Taylor Coleridge", "Lord Byron", "Percy Bysshe Shelley",
                               "John Keats", "Mary Shelley"],
    "Victorian writers": ["Charles Dickens", "Charlotte Brontë", "Emily Brontë", "George Eliot", "Thomas Hardy", "Lewis Carroll",
                          "Robert Louis Stevenson", "Bram Stoker", "Arthur Conan Doyle", "Oscar Wilde", "Alfred Tennyson"],
    "Russian writers": ["Alexander Pushkin", "Nikolai Gogol", "Mikhail Lermontov", "Ivan Turgenev", "Fyodor Dostoyevsky",
                        "Leo Tolstoy", "Anton Chekhov", "Maxim Gorky", "Mikhail Bulgakov", "Boris Pasternak", "Anna Akhmatova",
                        "Vladimir Nabokov", "Aleksandr Solzhenitsyn", "Vladimir Mayakovsky", "Joseph Brodsky"],
    "French novelists": ["Stendhal", "Honoré de Balzac", "Victor Hugo", "Alexandre Dumas", "George Sand", "Gustave Flaubert",
                         "Émile Zola", "Jules Verne", "Guy de Maupassant", "Marcel Proust", "Albert Camus"],
    "German-language writers": ["Johann Wolfgang von Goethe", "Friedrich Schiller", "Gotthold Ephraim Lessing", "Heinrich Heine",
                                "Thomas Mann", "Hermann Hesse", "Rainer Maria Rilke", "Franz Kafka", "Bertolt Brecht",
                                "Erich Maria Remarque", "Stefan Zweig", "Heinrich Böll", "Günter Grass"],
    "American writers": ["Edgar Allan Poe", "Nathaniel Hawthorne", "Herman Melville", "Henry David Thoreau", "Walt Whitman",
                         "Emily Dickinson", "Mark Twain", "Jack London", "F. Scott Fitzgerald", "Ernest Hemingway",
                         "William Faulkner", "John Steinbeck", "J. D. Salinger", "Harper Lee", "Toni Morrison", "Maya Angelou",
                         "Jack Kerouac", "Kurt Vonnegut", "Truman Capote"],
    "Science fiction and fantasy writers": ["Jules Verne", "H. G. Wells", "H. P. Lovecraft", "J. R. R. Tolkien", "C. S. Lewis",
                                            "Isaac Asimov", "Robert A. Heinlein", "Arthur C. Clarke", "Ray Bradbury",
                                            "Stanisław Lem", "Ursula K. Le Guin", "Terry Pratchett"],
    "Latin American writers": ["Sor Juana Inés de la Cruz", "Jorge Luis Borges", "Pablo Neruda", "Gabriel García Márquez",
                               "Octavio Paz", "Gabriela Mistral", "Mario Vargas Llosa", "Miguel Ángel Asturias"],
    "Children's writers": ["Hans Christian Andersen", "Lewis Carroll", "J. M. Barrie", "Astrid Lindgren", "Roald Dahl",
                           "Charles Perrault", "Jean de La Fontaine", "Aesop"],
    "Sports stars": ["Pelé", "Diego Maradona", "Johan Cruyff", "Franz Beckenbauer", "Muhammad Ali", "Don Bradman", "Bobby Fischer"],
}


def apply(people):
    """Adds "grp" (a list of group names) to every person in a group; returns the names not found."""
    by = {p["name"]: p for p in people}
    unknown = []
    for p in people:
        p.pop("grp", None)
    for g, names in GROUPS.items():
        for n in names:
            if n in by:
                by[n].setdefault("grp", []).append(g)
            else:
                unknown.append(f"{g}: {n}")
    return unknown


if __name__ == "__main__":
    path = ROOT / "data" / "people.json"
    people = json.loads(path.read_text(encoding="utf8"))
    unknown = apply(people)
    path.write_text(json.dumps(people, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(f"{len(GROUPS)} groups; {sum(1 for p in people if p.get('grp'))} people in at least one")
    for u in unknown:
        print("  ! not in data/people.json:", u)
