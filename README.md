The UK's common breeding birds are a fifth down on 1970 by DEFRA's indicator. Farmland birds are down by almost two thirds, woodland birds by a third, and seabirds have halved since 1986. The UK has lost 99% of its turtle doves and 85% of its starlings. A few groups have done well: ducks, geese and waders wintering in the UK have almost doubled since the mid-1970s, and red kites and buzzards are back.

## What stands out

- **Farmland birds are down 63% since 1970.** The UK farmland bird index fell from 100 to 37 by 2025. Specialists that depend on farmland, such as the grey partridge, tree sparrow and corn bunting, are down 75%. Most of the fall came between the late 1970s and early 1990s, but it has picked up again: down 12% since 2020.
- **Turtle doves have almost gone.** Of the UK's tracked species, the turtle dove fell furthest, by 99% from 1970 to 2024, followed by the willow tit (97%), capercaillie (97%) and tree sparrow (95%). Familiar garden birds fell too: starlings by 85% and house sparrows by 71% (since 1976).
- **Seabirds have halved since 1986**, and fell by a fifth between 2020 and 2025; DEFRA links recent seabird declines to avian flu.
- **Common birds overall are down 19%.** The all-species index of breeding birds fell from 100 in 1970 to 81 in 2025, and it is still falling (down 5% since 2020).
- **Some birds are booming.** Wintering waterbirds have almost doubled since winter 1975/76, and of 117 species in the all-species indicator, 41 are classed as increasing: Cetti's warbler (up about 14 times since 1988), red kites (9 times since 2003), buzzards (5 times since 1970) and goldfinches (3 times).

## Data

Three tables, each for the UK and for England (`country`), with DEFRA's bird groups (`group`) and sub-indicators (`subgroup`; `All` is the whole group):

- `data/bird-population-indices.csv`: the yearly population index for each group, 1970 to 2025 (the first year of each series = 100), unsmoothed and smoothed, with the confidence interval of the smoothed index.
- `data/group-trends.csv`: change in each group's smoothed index over the long term (since the series began) and the short term (since 2020), with DEFRA's credible interval and whether the change is statistically significant.
- `data/species-trends.csv`: long-term and short-term population change for 148 species and populations in the UK (136 in England; some species are split into races or populations), with DEFRA's trend class (strong or weak increase, little change, weak or strong decline). Breeding species run to 2024, wintering waterbirds to winter 2023/24. A species is usually listed under All species and again under each group and subgroup it counts towards; wintering waterbirds and a few others appear only in their group.

Groups: all species (the overall breeding bird indicator), farmland, woodland, water and wetland, seabirds, upland, and wintering waterbirds (ducks, geese, swans and waders that spend the winter in the UK).

## Method

- **Each index starts at 100.** The first year differs by group: 1970 for all species, farmland and woodland; 1975 for wetland birds and wintering waterbirds; 1986 for seabirds; 1994 for upland birds. Compare groups by their change, not by the level of the index, when the start years differ.
- **The headline changes use the smoothed index.** DEFRA fits a smoothed trend through the yearly values and reports change between its first and last points (`group-trends.csv`). The yearly `index` column is the unsmoothed value; it is blank in 2020 (COVID-19) for every group and in 2001 (foot-and-mouth disease) for all but seabirds and wintering waterbirds, when most fieldwork stopped.
- **Wintering waterbirds are counted by winter.** In the index file the year is the winter starting that year (1975 is winter 1975/76), and the series runs to winter 2024/25. DEFRA gives no confidence intervals or significance for them.
- **Species trends run to 2024** for breeding birds (short term 2019 to 2024) and to winter 2023/24 for wintering waterbirds (written 2023; short term 2018 to 2023), a year behind the group indices. For wintering waterbirds DEFRA's annual change column holds total change divided by the number of years, as a fraction; we replace it with the compound yearly rate, as DEFRA gives for breeding species (Avocet, 1989 to 2023: up 1,200%, 7.84% a year). Seabird species are not in the species table: DEFRA publishes them in the Seabird Monitoring Programme report. No short-term trend can be calculated for merlin, black grouse, dotterel, golden eagle, hen harrier and twite.
- **2026 revisions.** DEFRA revised the overall indicators this year (species time series, duplicated trends and start dates corrected, two species added to the UK index), changed how long-term species trends are classed and revised the seabird method. Do not mix these figures with earlier editions.
- **Rounding.** Values are DEFRA's (apart from the wintering annual rates above), rounded to 3 decimals (indices), 4 (change ratios) or 2 (percentages); note markers are removed from names. The build (`scripts/build.py`) reads the archived workbook in `archive/`.

## Source and licence

DEFRA, [Wild bird populations in the UK and England, 1970 to 2025](https://www.gov.uk/government/statistics/wild-bird-populations-in-the-uk), Accredited Official Statistics, published 13 October 2026, compiled with the RSPB, the British Trust for Ornithology (BTO), the Wildfowl and Wetlands Trust (WWT) and the Joint Nature Conservation Committee (JNCC). Data tables: [Wild_bird_populations_in_the_UK_and_England.ods](https://assets.publishing.service.gov.uk/media/6ac76df3f1ba855cc196a901/Wild_bird_populations_in_the_UK_and_England.ods), retrieved 12 December 2026 (SHA-256 in `archive/PROVENANCE.md`).

Licence: [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Please credit: Contains public sector information licensed under the Open Government Licence v3.0. Source: DEFRA, Wild bird populations in the UK and England (2026), with RSPB, BTO, WWT and JNCC.

This is a frozen snapshot of the October 2026 release. DEFRA publishes a new edition every year.
