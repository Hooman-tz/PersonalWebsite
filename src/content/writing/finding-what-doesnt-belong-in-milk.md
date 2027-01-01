---
title: "Finding what doesn't belong in milk"
summary: "Standard protein tests count nitrogen, so nitrogen-rich additives can pass for protein. We tested whether Raman spectra and machine learning can tell them apart."
date: 2026-12-31
project: "Food Control, 2026"
draft: false
---

Milk is often valued by its protein content, and the conventional way to measure protein is to measure nitrogen. That leaves a loophole. Melamine, urea and ammonium sulfate all contain plenty of nitrogen and no protein, so adding them makes poor milk look better on paper. In 2008, melamine added to milk in China affected about 300,000 infants and young children.[^gossner]

A Raman spectrum responds to the molecules themselves, so it can separate melamine from protein where a nitrogen count can't.

## The experiment

We spiked milk in the lab with known amounts of the three compounds, alone and in mixtures, and recorded Raman spectra. After removing the background and smoothing the spectra, we asked two questions: has this milk been adulterated, and with how much of what?

- Telling pure milk from adulterated milk was right 96% of the time.
- Sorting samples into milk, ammonium sulfate, melamine or urea was right 93% of the time.
- Of the six regression models we compared, support vector regression measured the amounts best. Its typical error (RMSE) was 27.4 ppm for ammonium sulfate, 30.4 ppm for melamine and 27.4 ppm for urea.

## What those numbers mean

An error near 30 ppm is useful for screening. It can't confirm that milk meets the legal limits for melamine, which are 1 ppm in infant formula and 2.5 ppm in other foods. These were also samples we prepared ourselves, and milk from many farms will vary more.

Milk fluoresces, which adds background to every spectrum. In a follow-up preprint,[^preprint] we measured it with a two-laser [SERDS](/writing/serds-shifting-the-laser/) instrument, which suppresses that background. Of the combinations we compared, SERDS spectra processed with common-mode rejection and modelled with XGBoost gave the best predictions.

Zahra Poursorkh is the first author of both studies. The published paper appeared in *Food Control*.[^paper]

[^gossner]: Gossner, C. M.-E.; Schlundt, J.; Ben Embarek, P.; Hird, S.; Lo-Fo-Wong, D.; Beltran, J. J. O.; Teoh, K. N.; Tritscher, A. The Melamine Incident: Implications for International Food and Feed Safety. *Environ. Health Perspect.* **2009**, *117*, 1803–1808. DOI: [10.1289/ehp.0900949](https://doi.org/10.1289/ehp.0900949)
[^preprint]: Poursorkh, Z.; Solomatova, N.; Larose, M.; Tavakolizadeh, H.; Cole, C.; Prescott, P.; Yamaoka, N.; Shokatian, S.; Grant, E. Common Mode Rejection-SERDS Enhances Fluorescence Suppression and Machine Learning Quantification of Milk Adulterants. *SSRN* **2026**, preprint. DOI: [10.2139/ssrn.7008723](https://doi.org/10.2139/ssrn.7008723)
[^paper]: Poursorkh, Z.; Solomatova, N.; Tavakolizadeh, H.; Cole, C.; Shokatian, S.; Grant, E. Detection of Non-Protein Nitrogen (NPN) Milk Adulterants Using Raman Spectroscopy with Machine Learning. *Food Control* **2026**, *181*, 111737. DOI: [10.1016/j.foodcont.2025.111737](https://doi.org/10.1016/j.foodcont.2025.111737)
