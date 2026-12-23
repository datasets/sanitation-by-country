In 2000 almost three in four people in India used no toilet and went outdoors, in fields, bushes or open water. By 2024 it was about one in 15. That is roughly 680 million fewer people, two-thirds of the fall in the whole world. This dataset gives the share of people using no toilet (the official term is open defecation), a basic toilet or a safely managed one, for 214 countries and territories every year from 2000 to 2024.

## What stands out

- **India still has the most people using no toilet, about 98 million.** Nigeria comes next with 42 million.
- **Cambodia and Nepal fell even further.** Cambodia went from 88% to 5%, and Nepal from 68% to under 1%.
- **In Nigeria and Niger the share fell but the number of people rose.** Niger went from 81% to 66% while its population more than doubled, so the number of people going outdoors grew from 9 million to 18 million.
- **More than half of the people still going outdoors live in sub-Saharan Africa**: about 200 million of 354 million.

## Data

- `data/sanitation.csv`: one row per place and year, with the three percentages, the population and the number of people using no toilet.
- `data/sanitation-urban-rural.csv`: the same percentages for towns and for the countryside.

Both files include the world, seven regions and four income groups; the `type` column keeps them apart from countries.

"At least basic" means a toilet that keeps waste away from people and is not shared with another household. "Safely managed" means its waste is also safely treated or disposed of, and is already counted in "at least basic". The number of people is our calculation: the percentage times the World Bank's population figure.

## Caveats

- **These are estimates.** WHO and UNICEF [fit a straight line](https://washdata.org/topics/methods/estimation-methods) through each country's surveys and censuses. The lines show the long trend, not what happened in a given year.
- **India's progress is disputed.** Not everyone with a toilet uses it. [Researchers who revisited villages](https://docs.iza.org/dp12065.pdf) in four northern states in 2018 estimated that 44% of people there still went outdoors, including about 23% of those with a toilet at home. The figure here for that year is 31%, but it covers the whole of rural India.
- **Some countries stop early.** Thirty have no open defecation figure for 2024. Eritrea's last, for 2016, was 67%.
- **Urban and rural figures do not always average to the national one** if you weight them by the World Bank's urban and rural populations. Nepal's are furthest out.

## Source and licence

The estimates are made by the [WHO/UNICEF Joint Monitoring Programme](https://washdata.org) (JMP). We take them from the World Bank, which republishes them in its [World Development Indicators](https://data.worldbank.org/indicator/SH.STA.ODFC.ZS) under the [Creative Commons Attribution 4.0 licence](https://datacatalog.worldbank.org/public-licenses#cc-by) (CC BY 4.0). Credit the World Bank and WHO/UNICEF JMP.

## Upkeep

Updated every two years, when WHO and UNICEF publish new household estimates and the World Bank adds them. A job checks monthly and saves any change that passes a data check. Figures quoted here use the estimates published in August 2025.
