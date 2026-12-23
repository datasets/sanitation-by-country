# Provenance

Retrieved 23 December 2026 with `python3 scripts/build.py --archive` (User-Agent `DataHub (datahub.io)`). Each file is one unedited answer from the World Bank API, gzipped.

Address: `https://api.worldbank.org/v2/country/all/indicator/<indicator>?format=json&per_page=30000&date=2000:2026`, and `https://api.worldbank.org/v2/country?format=json&per_page=1000` for `countries.json.gz`.

| File | sha256 |
|---|---|
| SH.STA.BASS.RU.ZS.json.gz | 317d5ea00d1a14c03a84c5e7c105df6ba0425a44b683259b5711a13a86718a82 |
| SH.STA.BASS.UR.ZS.json.gz | 1efbcd2bdd141a4938a6dfd6f2313337d614f8cda278470dfa9a7013b5b0da91 |
| SH.STA.BASS.ZS.json.gz | fd0ec53bea020d2e0468b247682ab23f1f720b8bead23b3a2a53f57daa33f0d5 |
| SH.STA.ODFC.RU.ZS.json.gz | 5536b796a45d4efbc3001d7444c0268c9a48d50fc468b8ff644566a367ffc243 |
| SH.STA.ODFC.UR.ZS.json.gz | e66f115a285d57235d83dd26a0b853db7b47fc24366893a8191836e508976f8e |
| SH.STA.ODFC.ZS.json.gz | d62859b2018c6c33ee7b489d2cae9a73bb4d9c236bfba010c8f6f7bc715e6495 |
| SH.STA.SMSS.RU.ZS.json.gz | ebcc9a18533675468f8136a2e67f77e78a6aa840acb827fc536132b9f8d04efe |
| SH.STA.SMSS.UR.ZS.json.gz | 26cd8510250684e8d4941626dfe208dea33d73876de073585595e3620a0298fd |
| SH.STA.SMSS.ZS.json.gz | fe8288ea80916f3dc50779a582da2899c45b1970ff56c69a8a5c131082d7fc66 |
| SP.POP.TOTL.json.gz | bf8300385c17f970afbef55862e7298a6e107ca26accf7e246297f10994de7da |
| countries.json.gz | 44ac615da80ab54c5b0bbbba5bf9a5320cfc472bcf318fcfcb4c0510cac1cba7 |

## Licence

World Bank series metadata, `https://api.worldbank.org/v2/sources/2/series/SH.STA.ODFC.ZS/metadata?format=json` (the same for all ten indicators): "License_Type: CC BY-4.0", "License_URL: https://datacatalog.worldbank.org/public-licenses#cc-by". That page says the licence "allows users to copy, modify and distribute data in any format for any purpose, including commercial use. Users are only obligated to give appropriate credit (attribution) and indicate if they have made any changes".

Metadata source line: WHO/UNICEF Joint Monitoring Programme (JMP), washdata.org, published 25 August 2025, accessed by the World Bank 30 September 2025.

## Why not washdata.org

The JMP is the producer. Its site links to UNICEF's legal page (https://www.unicef.org/legal) for terms, which says use of UNICEF internet material "for any purpose" is "prohibited unless prior written permission is obtained". No data file was downloaded from it. data.unicef.org was not contacted.

## Changes made

Percentages rounded to two decimals; the world, seven regions and four income groups kept, the World Bank's other overlapping groups dropped; number of people calculated as percentage times population (SP.POP.TOTL), rounded to the nearest 100.
