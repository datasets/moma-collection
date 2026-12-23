Women made 27% of the works by individual artists that the Museum of Modern Art has acquired since 2010, against 2% to 12% in each decade from the 1930s to the 1980s. Across the whole collection they made 14%. Every work in MoMA's collection database (161,000 of the almost 200,000 works in the New York museum's collection, from prints and photographs to paintings, design and film) with artist, date, medium, department and the date it was acquired, plus the 16,000 artists behind them, from the museum's own open data.

Updated monthly from MoMA's published files (see Upkeep).

## What stands out

- **Women's share of acquisitions has risen, unevenly.** Among works by a single artist whose gender MoMA records, women made 3% of those acquired in the 1930s, 9% in the 1940s, 2% in the 1960s (when the Mies van der Rohe archive arrived), 11% in the 1980s, 25% in the 1990s and 27% since 2010.
- **Most of the collection is on paper.** Drawings and prints are half of all objects (82,000), followed by architecture and design (35,000) and photography (34,000). Paintings and sculpture are 4,000.
- **A few artists dominate the counts.** Ludwig Mies van der Rohe has 16,000 objects, almost all from his architectural archive, acquired mostly in the 1960s; Eugène Atget 5,000 photographs; Louise Bourgeois 3,300.

## Data

### data/acquisitions-by-year.csv

One row per acquisition year, 1929-2026 (98 rows): works acquired, works by a single artist with a recorded gender, and of those, works by women (gender recorded as female, transgender woman or female (transwoman); 2 works recorded as "woman, non-binary" are not counted as women). Our count from `artworks.csv`.

### data/artworks.csv

One row per object (161,080 rows). Columns: `object_id`, `accession_number`, `title`, `artist`, `constituent_ids` (artist ids, matching `artists.csv`), `nationality` and `gender` (one value per artist, separated by semicolons; a part is empty where MoMA records nothing for that artist), `date` (as MoMA writes it, free text), `year` (first four-digit year in `date`, our derivation), `medium`, `classification`, `department`, `date_acquired`, `credit_line`, `height_cm`, `width_cm`, `cataloged` (false for records MoMA marks as incomplete and not yet curator-approved) and `url` (the work's page on moma.org).

### data/artists.csv

One row per artist (16,027 rows): `constituent_id`, `name`, `nationality`, `gender`, `birth_year`, `death_year`, `wikidata_id` and `ulan_id` (Getty Union List of Artist Names).

Compared with MoMA's files: column names are plain; the parenthesised multi-artist fields are split into semicolon lists; line breaks inside fields become spaces; MoMA's 0 for an unknown year is left empty; and image URLs, artist bios, the artists' life dates in the artworks file (they are in `artists.csv`), the on-view location, the full dimensions text and the rarely filled measurement columns (depth, diameter, weight, duration and others) are left out. Values are otherwise as published.

## Caveats

- **Gender is what MoMA records.** It is missing for 9,000 works and 3,300 artists, and the women's share counts only works by a single artist with a recorded gender and an acquisition date (140,000 works).
- **Counts are objects, not artworks of equal weight.** A photograph, a page of an illustrated book and a painting each count once, and large archives (Mies van der Rohe's in the 1960s) swing a decade's numbers.
- **35% of records are not yet curator-approved** (`cataloged` false), and 5,500 objects have no acquisition date.

## Source and licence

Source: The Museum of Modern Art, collection data (Artworks.csv and Artists.csv), https://github.com/MuseumofModernArt/collection, commit 6aa8da0a95e8 (22 December 2026), retrieved 23 December 2026. `archive/sources.json` records the URLs, sizes and sha256 of the files used.

Licence: CC0 1.0 (public domain dedication) by the Museum of Modern Art. MoMA asks users to credit it and cite the dataset (doi:10.5281/zenodo.25529495). Images are not included. MoMA asks reusers to say when the data has been changed (see above) and not to imply its endorsement.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads MoMA's files on the 3rd of every month and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if MoMA's column headers change. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
