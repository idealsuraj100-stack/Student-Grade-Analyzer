Search Engine Corpus — read me first
=====================================

This folder has 40 short plain-text articles for the mini search engine project.
It is NOT one of the documents — this file is `.md`, not `.txt`, on purpose, so a
`glob("*.txt")` or `os.listdir()` filtered to `.txt` files will naturally skip it.
If your code just does `os.listdir()` with no filtering, skip this filename
explicitly.

What's here
-----------
40 documents, ~80-120 words each, across 8 topics (5 docs per topic):

  space_*      Space exploration (Mars rovers, the Moon landing, black holes, ...)
  cooking_*    Cooking & food (pasta, spices, root vegetables, bread, diet)
  sports_*     Sports (tennis, marathon training, basketball, records, football)
  tech_*       Programming & technology (Python, memory, web servers, viruses, wifi)
  history_*    Ancient history (Rome, Egypt, royal courts, the Silk Road, Greece)
  animals_*    Animals & wildlife (pythons, dog training, ocean life, birds, big cats)
  health_*     Health & medicine (cells, diet, medical training, vaccines, memory)
  music_*      Music & arts (rock bands, classical composers, records, jazz)

Filenames are prefixed by topic (e.g. `tech_01_python_language.txt`) purely so
you can sanity-check your own search results while debugging — your index
should treat each file as an opaque document, not parse meaning out of its name.

Why this corpus is worth testing against
-----------------------------------------
Several words show up in MORE THAN ONE topic, on purpose, with a different
meaning each time. These are good test cases for your boolean queries (do you
actually filter correctly, or just return anything containing the word?) and
for your TF-IDF ranking (does the more topically-relevant document rank
higher?):

  python    - a snake (animals_01) AND a programming language (tech_01)
  court     - a basketball court (sports_03) AND a royal court (history_03)
  virus     - a biological virus (health_04) AND a computer virus (tech_04)
  memory    - human memory (health_05) AND computer memory (tech_02)
  server    - a tennis serve (sports_01) AND a web server (tech_03)
  band      - a rock band (music_01) AND a radio frequency band (tech_05)
  training  - shows up in health, animals, sports, AND space — good NOT-query test
  diet      - shows up in cooking AND health
  record    - shows up in animals, sports, AND music (three different senses)

A query like `python AND NOT snake` or `training AND NOT sports` only makes
sense to test because these overlaps exist — try them once your boolean query
support works, to check you're not just doing a naive substring match.
