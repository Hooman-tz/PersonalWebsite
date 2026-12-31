---
title: "Looking for breast cancer in an NMR spectrum"
summary: "An undergraduate research project in Tehran, using proton NMR and chemometrics to find small molecules that differ between breast cancer patients and healthy people."
date: 2026-12-31
project: "Chemometrics and Intelligent Laboratory Systems, 2022"
draft: false
---

Before Raman, I worked with NMR. As an undergraduate at Sharif University of Technology I joined Hadi Parastar's chemometrics lab, on a project about breast cancer.

Cancer changes how cells use energy and building blocks, and that changes the mixture of small molecules, or metabolites, in the body. Proton NMR records many of them in a single spectrum. We recorded spectra of blood serum from 18 women with metastatic breast cancer and 24 healthy controls. The study was untargeted, which means we didn't choose the molecules to look for in advance.

## Getting a clean measurement

The metabolites have to be extracted from the serum first, and the result depends on how you do it. We optimized four conditions, including the solvent mixture and the mixing time, with a Box-Behnken design. It varies them together, so 27 experiments were enough to see how they interact.

## Two kinds of question

We analyzed the spectra with two methods. PLS-DA looks for the differences that best separate patients from healthy controls. DD-SIMCA describes one group and asks whether a new sample belongs to it.

Both separated the two groups with 100% sensitivity and specificity. With 42 people, all the patients at an advanced stage, that is an early result. It would need testing on many more people, including patients with early cancer, before it could support a diagnosis.

The models also pointed to 13 metabolites behind the separation, including lactic acid, cysteine and glucose. That list may be the more useful outcome, because it gives biologists something specific to follow up.

I still use the same habits with Raman data: design the experiment before measuring, and ask which part of the spectrum a model is using.

Pedram Esmaeili, Maryam Khalilvand and I contributed equally to this work. The paper is [Untargeted metabolomics based on nuclear magnetic resonance spectroscopy and multivariate classification techniques for identifying metabolites associated with breast cancer patients](https://doi.org/10.1016/j.chemolab.2022.104519).
