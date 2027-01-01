---
title: "A Raman instrument that scans on its own"
summary: "Mapping a sample can mean hundreds of spectra. Here is what the software has to look after so that nobody has to sit beside the instrument."
date: 2026-12-31
project: "Grant Lab software"
draft: false
---

One Raman spectrum is easy to record by hand. A [chemical map](/writing/raman-imaging-and-choosing-a-method/) is different: it needs a spectrum at every point of a grid, and a sample such as a rock or a leaf is rarely flat or uniform. I write the software that runs these scans on the Grant Lab's two-laser instrument.

The software controls the lasers, spectrometer, motion stage and camera from a web page. It runs grids and well plates without someone moving the sample.

## What changes from point to point

Focus comes first. If the surface rises or falls, the laser spot spreads and the signal drops, so the software refocuses as it goes. Brightness varies too. A weak spot needs a longer exposure, while a strongly fluorescent one can saturate the detector, so the exposure has to adapt.

Having two lasers adds another job. [SERDS](/writing/serds-shifting-the-laser/) subtracts one spectrum from the other, and it works best when both lasers deliver matched power. The software balances them.

## What goes wrong overnight

Long scans fail in ordinary ways: a device stops answering, or a program hangs. A separate supervisor watches for crashes and hangs. The code is also tested automatically after every change, because a bug that shows up halfway can cost the whole scan.

There is a smaller version too, which only collects data and runs on a Raspberry Pi beside the instrument.

Spectra are processed live, so you can see early whether a scan is worth finishing.

You can see measured samples and a chemical map from the lab at [serds.ca](https://serds.ca).


