---
title: "Predicting paper from pulp"
summary: "Testing pulp means making paper from it and measuring the sheet. With Canfor, we asked how much of that a Raman spectrum and a fiber analyzer could tell us first."
date: 2026-12-31
project: "Analytical Chemistry, 2025"
draft: false
---

A pulp mill needs to know what kind of paper its pulp will make. The standard way to find out is to test it in the lab for strength, brightness, bulk and a long list of other properties. The tests are manual and slow, so the results arrive too late to steer the process that made the pulp.

My PhD includes a project with Canfor Pulp Innovation on a faster route. We took two measurements that are quick to make and trained models to predict the lab results from them.

## Two views of the same pulp

A Raman spectrum carries information about the chemistry and structure of the cellulose. A PulpEye analyzer, which works online, measures the fibers themselves: their length, width and curl, and the pulp's freeness, which describes how easily water drains from it. Paper depends on both, so we joined the two sets of numbers for each sample.

The dataset covers more than 500 production pulp samples, each with a full set of conventional test results to learn from.

## What we found

The models predict 20 paper properties. XGBoost, which builds many small decision trees, consistently did better than partial least squares, the usual linear method for spectra. The models drew on both the Raman spectra and the fiber measurements. For many properties, though not all, the best models had errors comparable to those of the lab tests.

## From models to an app

We also built PulpBrain, a desktop app that imports the spectra, stores them beside the fiber data and shows predicted values next to measured ones. The [code is public](https://github.com/Hooman-tz/PulpBrain) and comes with synthetic data to try. It includes one model, for tensile index. The others were trained on proprietary data and stay private.

![PulpBrain showing its data tables](/images/pulpbrain.webp)

*PulpBrain, shown with synthetic data.*

Zahra Poursorkh is the first author of the paper, which appeared in *Analytical Chemistry*.[^paper]

[^paper]: Poursorkh, Z.; Tavakolizadeh, H.; Christy, A.; Tsai, W.; Bicho, P.; Grant, E. Fusing Raman Spectra with Fiber Metrics in Machine Learning Models That Predict the Physical–Mechanical Properties of Paper. *Anal. Chem.* **2025**, *97*, 15808–15817. DOI: [10.1021/acs.analchem.5c01768](https://doi.org/10.1021/acs.analchem.5c01768)
