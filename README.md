# RetroEngineering

Historical investigations of Indian infrastructure. Each study starts with a decision an engineer faced, reconstructs what the records support and tests what changes when the same problem is approached today.

**Study 01 · Eight feet of water | Khadakwasla, Pune**

[Interactive exhibit](https://sanh2o.github.io/retro-engineering/) · [Working paper](paper/khadakwasla.pdf) · [Source register](data/sources.json) · [Evidence notes](research/evidence.md)

Visvesvaraya remembered adding about a quarter to storage. The [early Poona gazetteer](https://gazetteers.maharashtra.gov.in/cultural.maharashtra.gov.in/english/gazetteer/Poona%20District/Poona-II/agri_motasthal.html) has two starting volumes. The [1906–07 administration report](https://qdl.qa/en/archive/81055/vdc_100145400424.0x0000aa) credits the automatic gates with 794 million cubic feet (Mcft) of additional dependable end-of-monsoon storage.

| Comparison | Arithmetic | Interpretation |
| --- | ---: | --- |
| Earlier above-canal capacity | 794 / 3,161 = 25.12% | A plausible reading of the memoir |
| Earlier whole reservoir | 794 / 4,911 = 16.17% | Same increment, different base |
| Later design above outlet | 794 / 3,955 = 20.08% | Share of the later total |
| Eight-foot slab at 3,535 acres | 1,231.88 / 4,911 = 25.08% | Similar percentage, incompatible volume |

The reported volumes reconcile exactly. **3,161 + 794 = 3,447 + 508 = 3,955 Mcft.** The 508 is a Poona water-supply deduction in the [reservoir statement](https://irrigation.sindh.gov.pk/files/Books/43.pdf#page=162). Match the canal and outlet elevations before treating these records as measurements on a common physical datum. The archive does not identify the memoir's denominator or quantify what crews using planks would have retained in the same years.

## Explore

Open [index.html](index.html) directly in a browser after downloading the repository. No server, network or third-party library is needed for the experiments. Follow the water level through the 1897 monsoon, change the assumed flooded area, draw the pressure distribution on an ideal masonry joint and trace the old weir credit through the annual accounts. Linked archives require a connection.

## Reproduce

Run these commands from the repository root with Python 3.9+ and GNU coreutils or equivalent.

```sh
python3 scripts/build.py --check
sha256sum -c SHA256SUMS.txt
```

On macOS use `shasum -a 256 -c SHA256SUMS.txt`. To rebuild the HTML and calculated data after editing the input or template, run `python3 scripts/build.py`. The printable working paper has its own editable source. From the repository root run `pdflatex -output-directory=paper paper/khadakwasla.tex` twice with a TeX distribution including TikZ, Latin Modern and hyperref. PDF metadata can change when rebuilding. Check narrative numbers manually against the new results before release, then update the manifest using `python3 scripts/manifest.py`.

| Path | Contents |
| --- | --- |
| data/observations.csv | 29 transcribed values with units and source letters |
| data/sources.json | 13 entries with locators, URLs and reading limits |
| data/results.json | Computed quantities at full numerical precision |
| data/sensitivity.csv | 808 assumed area and depth combinations |
| app/index.html | Source template for the self-contained root HTML |
| paper/ | Five-page PDF and editable LaTeX |
| research/ | Audit trail, archive verification and follow-up protocol |

### Scope

Historical education only. No current operating recommendation or dam safety certification. The next proposed investigations are the Bhor Ghat survey and staged investment at Krishna Raja Sagara. Comparison of project delivery across countries or decades needs a separate matched sample.
