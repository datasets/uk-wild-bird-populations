# Fact check: uk-wild-bird-populations

Claims: description, README lede, "What stands out", chart title and labels.

```sh
python3 scripts/build.py   # rebuilds data/ from archive/*.ods
grep '^UK,' data/group-trends.csv
grep '^UK,All species,All' data/species-trends.csv | grep long-term | sort -t, -k9 -g | head -5
grep -E '^UK,All species,All,(Starling|House Sparrow|Red Kite|Buzzard|Goldfinch|Cetti)' data/species-trends.csv | grep long-term
grep -E '^UK,(All species|Farmland),All,2025' data/bird-population-indices.csv
```

Cross-check: Worksheets 1, 3 and 5 of archive/Wild_bird_populations_in_the_UK_and_England.ods and the release summary in archive/release-page.json (UK breeding bird indicator down 19% since 1970).
