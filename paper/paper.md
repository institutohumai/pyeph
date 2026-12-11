---
title: "PyEPH: Python tools for reproducible analysis of Argentina's Permanent Household Survey"
tags:
  - python
  - survey-data
  - argentina
  - social-science
  - statistics
date: 2026-12-10
bibliography: paper.bib
authors:
  - name: Carolina Trogliero
    affiliation: Instituto Humai
  - name: Mariano Valdez
    affiliation: Instituto Humai
  - name: Maria Gaska
    affiliation: Instituto Humai
corresponding_author:
  name: Mariano Valdez
  affiliation: Instituto Humai
---

## Summary

Argentina's Permanent Household Survey (Encuesta Permanente de Hogares, EPH) is one of the most used public microdata sources for social and labor analysis in the country. It supports poverty measurement, labor market indicators, and housing analyses used by researchers, journalists, public institutions, and civil society organizations. Even though EPH data are public, practical use is difficult for many teams because analysts must repeatedly solve the same operational tasks: downloading files from official sources, harmonizing labels and formats, and implementing official formulas in a consistent way. PyEPH addresses this problem for Python users by offering a single open source workflow for EPH retrieval, preparation, and key socioeconomic calculations [@trogliero2022pyeph; @indec2016metodologia; @indecbases].

PyEPH is distributed under the MIT license and is publicly available on GitHub since 2022-02-19 [@githubrepo2026]. The current release is version 1.7.1. The package also provides documentation hosted on Read the Docs, with examples and guides for common analysis paths [@pyephdocs2026].

## Statement of need

The EPH ecosystem has a clear and recurring reproducibility challenge. Analysts often work across multiple survey waves and base designs, while needing comparable outputs over time for poverty, labor, and dwelling indicators. In practice, this creates fragile ad hoc scripts that are hard to maintain, audit, and share.

PyEPH was created to reduce that friction in Python-based workflows. It centralizes three sets of tasks that are repeatedly required in empirical work: (1) acquiring core inputs such as EPH microdata and official complementary tables, (2) applying validated calculations used in social indicators, and (3) bridging structural differences between EPH bases from different periods. This reduces duplicated effort and improves methodological consistency across projects that rely on the same official statistical sources [@indec2016metodologia].

The need is also practical and language-specific. While R users have a mature package for EPH workflows, Python users in Argentina lacked an equivalent path with local methodological assumptions encoded as reusable components. PyEPH fills that gap with a native Python option for researchers and data teams that standardize on pandas-based pipelines [@pradier2024eph].

## State of the field

The closest comparable software is the R package `eph` from rOpenSci/CRAN, which provides tools for downloading and manipulating EPH data [@pradier2024eph]. That project has made a significant contribution to reproducible EPH analysis in R and demonstrates strong community demand for reusable survey tooling.

PyEPH was developed as a separate library rather than a contribution to the R package because the core adoption need was different: a Python-native implementation for teams whose production analysis stack is Python. The objective was not to duplicate language ecosystems for its own sake, but to remove a practical barrier in local research and teaching contexts where Python is the default environment.

Relative to the R alternative, PyEPH contributes two capabilities that are central for many users in this ecosystem. First, it includes Python implementations of official poverty-related components used in local analysis workflows, including poverty lines inputs and equivalent-adult based transformations aligned with documented methods [@indec2016metodologia]. Second, it includes a comparability bridge for EPH bases from different periods, exposed as reusable tooling inside the package, to support longitudinal and cross-period workflows without rebuilding harmonization logic in each project.

In addition, the package has been used together with standardized storage practices for EPH microdata in companion workflows, reducing repeated extraction and restructuring costs when teams collaborate across repositories.

## Software design

PyEPH is organized into three modules aligned with typical analysis stages.

`pyeph.get` handles data acquisition. It provides interfaces for retrieving EPH microdata and related official inputs such as basic basket data and equivalent-adult tables, so users can obtain required inputs from one entry point.

`pyeph.calc` provides calculation classes for indicators commonly required in applied social analysis, including poverty, labor market, and dwelling-related outputs. The design emphasizes validated computations and predictable tabular outputs that can be chained with downstream pandas operations.

`pyeph.tools` provides interoperability helpers for cross-period and cross-module workflows. This includes comparability utilities, official label mapping, and merge helpers for combining modules in reproducible scripts.

The design philosophy favors explicit, auditable transformations over hidden convenience abstractions. Analysts can inspect each stage of the workflow and preserve intermediate artifacts in notebooks or scripts. This is important in policy and social research contexts where methodological transparency matters as much as final numbers.

For quality assurance, the project maintains an automated test suite with 38 tests, covering core retrieval, comparability behavior, and error handling pathways. Combined with public versioning and open development history, this test baseline supports stable reuse by external teams [@githubrepo2026].

## Research impact statement

PyEPH currently shows early but concrete adoption signals, with no evidence of formal academic citation yet. A search across OpenAlex, DataCite, OpenCitations, CORE, OpenAIRE, and CONICET Digital on 2026-12-10 returned zero papers citing the library. We therefore do not claim publication impact at this stage.

Instead, impact is documented through measurable software and community use. PyPI reports 312 downloads in the last month and 122 in the last week (queried on 2026-12-10) [@pypistats2026]. The repository shows 21 stars, 11 forks, and six contributors with sustained commit activity since 2022 [@githubrepo2026].

Adoption is also visible in educational and applied repositories. The package is used in teaching materials in `institutohumai/cursos-python` and appears in domain-specific research workflows such as `lauticouget/desercion_escolar_argentina` [@cursospython2026; @desercion2026]. The project was also presented in a dedicated SciPy LatAm 2022 talk focused on PyEPH. Dissemination through regional open science training channels, including MetaDocencia, further indicates practical uptake by Spanish-speaking data practitioners [@metadocencia2024].

Taken together, these indicators describe an early-adoption phase: active technical use, integration in training and applied analysis, and community visibility, but still no traceable citation footprint in indexed scholarly literature.

## AI usage disclosure

The first draft of this manuscript was written with assistance from an AI coding/writing agent. The authors reviewed, edited, and validated the final content, including all factual statements and references.

## Acknowledgements

We thank the broader open source and social data communities in Argentina that maintain reusable workflows around EPH data, and the maintainers of related tooling in the R ecosystem. We also acknowledge INDEC for publishing the official survey and methodological materials that enable transparent secondary analysis [@indec2016metodologia; @indecbases].

## References

References are provided through `paper.bib` and cited in the text.
