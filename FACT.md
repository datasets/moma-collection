# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
csv.field_size_limit(10**7)
a=list(csv.DictReader(open('data/acquisitions-by-year.csv')))
d=collections.defaultdict(lambda:[0,0])
for x in a: k=int(x['year'])//10*10; d[k][0]+=int(x['works_single_artist_known_gender']); d[k][1]+=int(x['works_by_women'])
print({k:round(100*v[1]/v[0],1) for k,v in sorted(d.items()) if v[0]})
f=lambda lo,hi: (lambda s: sum(int(x['works_by_women']) for x in s)/sum(int(x['works_single_artist_known_gender']) for x in s))([x for x in a if lo<=int(x['year'])<=hi])
print('pre-1970', f(1900,1969), 'since 2010', f(2010,2026), 'all', f(1900,2026))
w=list(csv.DictReader(open('data/artworks.csv',newline='')))
print(len(w), collections.Counter(x['department'] for x in w).most_common(4), collections.Counter(x['artist'] for x in w).most_common(3))
print('no gender', sum(not x['gender'] for x in w), 'no acq date', sum(not x['date_acquired'] for x in w))
PY
```

Expected: by decade 1930s 2.7%, 1980s 11.2%, 1990s 24.7%, 2010s 27.0%, 2020s 27.0%; before 1970 3.5% (4.6% without the Mies van der Rohe works); since 2010 27.0%; all 13.8% (19,327 of 139,566 by acquisition year; 20,311 of 144,210 counting works without an acquisition date). 161,042 works; Drawings & Prints 82,268, Architecture & Design 34,770, Photography 33,870, Painting & Sculpture 4,093; Mies van der Rohe 16,264, Atget 5,032, Bourgeois 3,336. 8,839 works with no gender; 5,463 with no acquisition date. Artists: 16,023, 3,308 with no gender.
