Women made 27% of the art the Museum of Modern Art has acquired since 2010, up from under 5% before 1970. Across the whole collection they made 14%. Every object in MoMA's collection in New York (161,000 artworks, from prints and photographs to paintings, design and film) with artist, date, medium, department and the date it was acquired, plus the 16,000 artists behind them, from the museum's own open data.

Updated monthly from MoMA's published files (see Upkeep).

## What stands out

- **Women's share of acquisitions has risen steadily.** Among works by a single artist whose gender MoMA records, women made 3% of those acquired in the 1930s, 11% in the 1980s, 25% in the 1990s and 27% since 2010.
- **Most of the collection is on paper.** Drawings and prints are half of all objects (82,000), followed by architecture and design (35,000) and photography (34,000). Paintings and sculpture are 4,000.
- **A few artists dominate the counts.** Ludwig Mies van der Rohe has 16,000 objects, almost all from his architectural archive, acquired in the 1960s; Eugène Atget 5,000 photographs; Louise Bourgeois 3,300.

## Data

### data/acquisitions-by-year.csv

One row per acquisition year, 1929-2026 (98 rows): works acquired, works by a single artist with a recorded gender, and of those, works by women. Our count from `artworks.csv`.

### data/artworks.csv

One row per object (161,042 rows). Columns: `object_id`, `accession_number`, `title`, `artist`, `constituent_ids` (artist ids, matching `artists.csv`), `nationality` and `gender` (one value per artist, separated by semicolons), `date` (as MoMA writes it, free text), `year` (first four-digit year in `date`, our derivation), `medium`, `classification`, `department`, `date_acquired`, `credit_line`, `height_cm`, `width_cm` and `url` (the work's page on moma.org).

### data/artists.csv

One row per artist (16,023 rows): `constituent_id`, `name`, `nationality`, `gender`, `birth_year`, `death_year`, `wikidata_id` and `ulan_id` (Getty Union List of Artist Names).

Compared with MoMA's files, column names are plain, the parenthesised multi-artist fields are split into semicolon lists, MoMA's 0 for an unknown year is left empty, and image URLs, artist bios, the full dimensions text and the rarely filled measurement columns (depth, diameter, weight, duration and others) are left out. Everything else is as published.

## Caveats

- **Gender is what MoMA records.** It is missing for 9,000 works and 3,300 artists, and the women's share counts only works by a single artist with a recorded gender (144,000 works).
- **Counts are objects, not artworks of equal weight.** A photograph, a page of an illustrated book and a painting each count once, and large archives (Mies van der Rohe's in the 1960s) swing a decade's numbers.
- **The collection includes works not yet fully catalogued**, and 5,500 objects have no acquisition date.

## Source and licence

Source: The Museum of Modern Art, collection data (Artworks.csv and Artists.csv), https://github.com/MuseumofModernArt/collection, commit b33c6bc36291 (15 December 2026), retrieved 19 December 2026. `archive/sources.json` records the URLs, sizes and sha256 of the files used.

Licence: CC0 1.0 (public domain dedication) by the Museum of Modern Art. MoMA asks users to credit it and cite the dataset (doi:10.5281/zenodo.25237715). The dedication covers this metadata only, not images of the works or the works themselves.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads MoMA's files on the 3rd of every month and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if MoMA's column headers change. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
