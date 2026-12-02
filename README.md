# Measuring the flavor composition of high-energy astrophysical neutrino sources

The figures of the paper, more figures, the numbers behind every one of them, and the code that draws them. By Mauricio Bustamante (Niels Bohr Institute, University of Copenhagen). The paper: [arXiv:2612.02406](https://arxiv.org/abs/2612.02406).

The paper forecasts how well eight neutrino telescopes could measure the flavor composition of the high-energy neutrinos from individual sources: IceCube, KM3NeT/ARCA, Baikal-GVD, P-ONE, TRIDENT, NEON, HUNT and IceCube-Gen2. Unless a figure says otherwise, the forecasts assume 10 years of data per telescope for steady sources and 158 days for the 2014-15 flare of TXS 0506+056, a source composition from pion decay, and every systematic uncertainty fitted.

## How to use it

* **To look at a figure**: open its PDF in `figures/` (the paper's in `figures/paper/`, numbered as in the paper; the others in a folder per topic).
* **To use the numbers**: every file in `data/` is a CSV file that starts with a few lines beginning with `#` saying what it holds, followed by a header row.
* **To redraw the figures**: `pip install -r requirements.txt` (Python 3.12 tested), with a LaTeX installation on the path (the figures' text is typeset by LaTeX), then open a notebook in `notebooks/` and run all its cells, or run `python make_figures.py` to redraw every figure. Each notebook explains each of its figures: what it shows, how to read it, and which data files it uses.

## The repository

```
README.md          this file
LICENSE            the license (GNU GPL v3)
requirements.txt   the Python packages the notebooks need
make_figures.py    runs every notebook, redrawing every figure
notebooks/         one notebook per topic, each figure explained
plotting/          the plotting code the notebooks share, and the figures' style
figures/           the figures (PDF): paper/ and one folder per topic
data/              the numbers behind every figure (CSV)
```

## Figures

### The paper's figures (`figures/paper/`)

| File | Description |
|---|---|
| [`fig01_steady_source_and_flare.pdf`](figures/paper/fig01_steady_source_and_flare.pdf) | **Fig. 1.** The flavor composition at Earth that the telescopes could measure from NGC 1068 in 10 years and from the 2014-15 flare of TXS 0506+056, as observed and ten times brighter, with published and lower shower thresholds. |
| [`fig02_schematic.pdf`](figures/paper/fig02_schematic.pdf) | **Fig. 2.** A schematic: the two kinds of source, the flavor composition at the source and at Earth, and the telescopes' sites. |
| [`fig03_spectra.pdf`](figures/paper/fig03_spectra.pdf) | **Fig. 3.** The sources' neutrino spectra, IceCube's measurements and the diffuse flux, with the shower thresholds. |
| [`fig04_steady_sources.pdf`](figures/paper/fig04_steady_sources.pdf) | **Fig. 4.** NGC 1068 and the steady TXS 0506+056, at the published shower thresholds and at lower ones. |
| [`fig05_flares.pdf`](figures/paper/fig05_flares.pdf) | **Fig. 5.** A TXS 0506+056-like flare: its 2014-15 fluence and ten times more, within 158, 10 and 1 days. |
| [`fig06_telescopes_and_thresholds.pdf`](figures/paper/fig06_telescopes_and_thresholds.pdf) | **Fig. 6.** NGC 1068: the telescopes added one at a time against the water telescopes' shower threshold. |
| [`fig07_stacks.pdf`](figures/paper/fig07_stacks.pdf) | **Fig. 7.** Four stacked Seyfert galaxies, and a population of TXS 0506+056-like flares. |
| [`fig08_source_nue_fraction.pdf`](figures/paper/fig08_source_nue_fraction.pdf) | **Fig. 8.** The fraction of electron neutrinos made at the source, for sources that make no tau neutrinos. |
| [`fig09_cooled_flare.pdf`](figures/paper/fig09_cooled_flare.pdf) | **Fig. 9.** The 2014-15 flare of TXS 0506+056 with its pions and muons cooling in a magnetic field: its flux and flavor fractions at Earth, and the flavor composition the telescopes would measure. |
| [`fig10_magnetic_field.pdf`](figures/paper/fig10_magnetic_field.pdf) | **Fig. 10.** The magnetic field in the source measured at 68% and 95% C.L. against the true field, for the flare and for the flare with ten times its fluence. |
| [`figA1_telescope_areas.pdf`](figures/paper/figA1_telescope_areas.pdf) | **Fig. A.1.** The eight telescopes' effective areas for tracks and for showers. |
| [`figA2_telescope_pointing.pdf`](figures/paper/figA2_telescope_pointing.pdf) | **Fig. A.2.** The eight telescopes' median angular errors for tracks and for showers. |
| [`figB1_events_energy_ngc1068.pdf`](figures/paper/figB1_events_energy_ngc1068.pdf) | **Fig. B.1.** Events around NGC 1068 against measured energy, per telescope and sample: the source's, per flavor, and the backgrounds. |
| [`figE1_cooling.pdf`](figures/paper/figE1_cooling.pdf) | **Fig. E.1.** How strongly a source without synchrotron cooling is excluded, against the true critical energy. |
| [`figF1_shower_threshold.pdf`](figures/paper/figF1_shower_threshold.pdf) | **Fig. F.1.** How strongly muon damping, neutron decay and no tau neutrinos are excluded, against the water telescopes' shower threshold. |
| [`figF2_ngc1068_model_spectra.pdf`](figures/paper/figF2_ngc1068_model_spectra.pdf) | **Fig. F.2.** NGC 1068 with four spectra: IceCube's power law, a power law with a cutoff, and the disk-corona and torus-wind models. |
| [`figF3_variants.pdf`](figures/paper/figF3_variants.pdf) | **Fig. F.3.** How each alternative modeling choice changes the results of all eight telescopes. |

### `figures/flavor_at_earth/`

| File | Description |
|---|---|
| [`telescopes_one_at_a_time.pdf`](figures/flavor_at_earth/telescopes_one_at_a_time.pdf) | The telescopes added one at a time (68% regions): NGC 1068, the steady TXS 0506+056 and its 2014-15 flare. |
| [`other_true_compositions.pdf`](figures/flavor_at_earth/other_true_compositions.pdf) | Sources whose true composition is muon-damped or neutron decay. |
| [`flares_suppressed_below_30TeV.pdf`](figures/flavor_at_earth/flares_suppressed_below_30TeV.pdf) | As Fig. 5, for a flare whose spectrum is suppressed below 30 TeV. |
| [`telescopes_and_thresholds_flare.pdf`](figures/flavor_at_earth/telescopes_and_thresholds_flare.pdf) | As Fig. 6, for the 2014-15 flare of TXS 0506+056. |
| [`icecube_turnon_ngc1068.pdf`](figures/flavor_at_earth/icecube_turnon_ngc1068.pdf) | NGC 1068 with the water telescopes selecting showers at least as well as IceCube does (HUNT keeps its own), next to their published selections. |
| [`icecube_turnon_txs_steady.pdf`](figures/flavor_at_earth/icecube_turnon_txs_steady.pdf) | The same for the steady TXS 0506+056. |
| [`icecube_turnon_seyferts.pdf`](figures/flavor_at_earth/icecube_turnon_seyferts.pdf) | The same for the four stacked Seyfert galaxies. |

### `figures/flavor_at_the_source/`

| File | Description |
|---|---|
| [`nue_fraction_profiles.pdf`](figures/flavor_at_the_source/nue_fraction_profiles.pdf) | Δχ² against the electron-neutrino fraction at the source, for single sources. |
| [`nue_fraction_intervals.pdf`](figures/flavor_at_the_source/nue_fraction_intervals.pdf) | The 68% and 95% intervals on the electron-neutrino fraction at the source, for every source, stack and telescope set. |
| [`cooled_sources.pdf`](figures/flavor_at_the_source/cooled_sources.pdf) | Sources whose pions and muons cool, fitted with one constant composition; their true composition from low to high energy. |
| [`magnetic_field_with_existing.pdf`](figures/flavor_at_the_source/magnetic_field_with_existing.pdf) | As Fig. 10, with a third panel: the brighter flare seen by the existing telescopes alone. |

### `figures/what_it_takes/`

| File | Description |
|---|---|
| [`number_of_sources.pdf`](figures/what_it_takes/number_of_sources.pdf) | How strongly muon damping, neutron decay and no tau neutrinos at the source are excluded, against the number of stacked NGC 1068-like sources. |
| [`flare_fluence_and_duration.pdf`](figures/what_it_takes/flare_fluence_and_duration.pdf) | The same against a flare's fluence, within 158, 10 and 1 days, with and without the suppression below 30 TeV. |
| [`flare_population.pdf`](figures/what_it_takes/flare_population.pdf) | The expected number of TXS 0506+056-like flares in 10 years per fluence: the population's weights. |

### `figures/robustness/`

| File | Description |
|---|---|
| [`icecube_samples.pdf`](figures/robustness/icecube_samples.pdf) | IceCube alone built from different public samples (MESE or HESE starting events, with or without the through-going tracks of IceTracks DR2). |

### `figures/inputs/`

| File | Description |
|---|---|
| [`fluxes.pdf`](figures/inputs/fluxes.pdf) | The sources' spectra, NGC 1068's model spectra, the stacked Seyfert galaxies, and the atmospheric and diffuse background fluxes. |
| [`telescope_areas_ngc1068_bins.pdf`](figures/inputs/telescope_areas_ngc1068_bins.pdf) | As Fig. A.1, in the bins of NGC 1068's analysis. |
| [`telescope_pointing_ngc1068_bins.pdf`](figures/inputs/telescope_pointing_ngc1068_bins.pdf) | As Fig. A.2, in the bins of NGC 1068's analysis. |
| [`events_energy_txs_steady.pdf`](figures/inputs/events_energy_txs_steady.pdf) | Events around the steady TXS 0506+056 against measured energy. |
| [`events_energy_txs_flare.pdf`](figures/inputs/events_energy_txs_flare.pdf) | Events around the 2014-15 flare against measured energy. |
| [`events_angle_ngc1068.pdf`](figures/inputs/events_angle_ngc1068.pdf) | Events around NGC 1068 against the angle from the source. |
| [`events_angle_txs_steady.pdf`](figures/inputs/events_angle_txs_steady.pdf) | Events around the steady TXS 0506+056 against the angle from the source. |
| [`events_angle_txs_flare.pdf`](figures/inputs/events_angle_txs_flare.pdf) | Events around the 2014-15 flare against the angle from the source. |
| [`event_counts.pdf`](figures/inputs/event_counts.pdf) | Events near NGC 1068 and the steady TXS 0506+056, per telescope and sample, with their backgrounds. |

## Notebooks (`notebooks/`)

| File | What it draws |
|---|---|
| [`1_flavor_at_earth.ipynb`](notebooks/1_flavor_at_earth.ipynb) | The flavor triangles: Figs. 1, 4, 5, 6 and 7, and the triangles in `figures/flavor_at_earth/`. |
| [`2_flavor_at_the_source.ipynb`](notebooks/2_flavor_at_the_source.ipynb) | The electron-neutrino fraction at the source and the magnetic field: Figs. 8, 9, 10 and E.1, and `figures/flavor_at_the_source/`. |
| [`3_what_it_takes.ipynb`](notebooks/3_what_it_takes.ipynb) | Lower shower thresholds, more sources, brighter flares: Fig. F.1 and `figures/what_it_takes/`. |
| [`4_robustness.ipynb`](notebooks/4_robustness.ipynb) | NGC 1068's spectrum, the modeling choices and IceCube's samples: Figs. F.2 and F.3, and `figures/robustness/`. |
| [`5_inputs.ipynb`](notebooks/5_inputs.ipynb) | The sources and the telescopes' sites, spectra, fluxes, the telescopes and the events: Figs. 2, 3, A.1, A.2 and B.1, and `figures/inputs/`. |

## Plotting code (`plotting/`)

| File | Description |
|---|---|
| [`__init__.py`](plotting/__init__.py) | Loads the package: `from plotting import data, style, triangles`. |
| [`data.py`](plotting/data.py) | Reading the CSV files in `data/`. |
| [`style.py`](plotting/style.py) | Type sized for print, colors, legends, labels and axes. |
| [`triangles.py`](plotting/triangles.py) | Flavor triangles: regions, markers, labels. |
| [`schematic.py`](plotting/schematic.py) | The schematic of Fig. 2: the source icons, the globe and the layout. |
| [`matplotlibrc`](plotting/matplotlibrc) | The figures' matplotlib style (Palatino through LaTeX). |

## Data (`data/`)

Each file's description is the first line of its own header.

| File | Description |
|---|---|
| [`benchmarks_at_earth.csv`](data/benchmarks_at_earth.csv) | Flavor composition at Earth of three source compositions, after oscillations (NuFIT 6.1, normal ordering, best fit). |

### `data/benchmark_exclusion/` (6 files)

Δχ² against muon damping, neutron decay and no tau neutrinos at the source, as thresholds, numbers of sources, fluences or modeling choices change.

| File | Description |
|---|---|
| [`flare_fluence_and_duration.csv`](data/benchmark_exclusion/flare_fluence_and_duration.csv) | A TXS 0506+056-like flare: its fluence in units of the 2014-15 flare's, released within the given number of days. |
| [`icecube_samples.csv`](data/benchmark_exclusion/icecube_samples.csv) | IceCube alone, built from different public samples: starting events (MESE: medium-energy starting events; HESE: high-energy starting events, above 60 TeV), with or without the through-going tracks of IceTracks DR2. |
| [`number_of_sources.csv`](data/benchmark_exclusion/number_of_sources.csv) | N sources with NGC 1068's flux, spread evenly over five equal-area declination bands, fitted jointly; 10 yr. |
| [`shower_threshold.csv`](data/benchmark_exclusion/shower_threshold.csv) | Every water telescope's published shower selection moved down in energy by one factor (HUNT kept at its 10 TeV floor); threshold_TeV is KM3NeT/ARCA's half-efficiency deposited energy for horizontal showers (published: 6.9 TeV). |
| [`shower_threshold_published.csv`](data/benchmark_exclusion/shower_threshold_published.csv) | Each water telescope's published shower selection: half-efficiency deposited energy for horizontal showers. |
| [`variants.csv`](data/benchmark_exclusion/variants.csv) | Each alternative modeling choice made alone, all eight telescopes: Delta chi^2 with the alternative over Delta chi^2 of the main result, against muon damping and neutron decay. |

### `data/cooling/` (4 files)

Sources whose pions and muons cool by synchrotron losses.

| File | Description |
|---|---|
| [`critical_energy_profiles.csv`](data/cooling/critical_energy_profiles.csv) | Delta chi^2 against the fitted critical energy, for each true critical energy; all eight telescopes (for the flare with ten times the fluence, also the existing ones). The magnetic field follows from E_c [GeV] = 1.965e9 / (B / 1 G). |
| [`flare_cooled_fluxes.csv`](data/cooling/flare_cooled_fluxes.csv) | The 2014-15 flare of TXS 0506+056 with synchrotron cooling of its pions and muons in a magnetic field B (E_c = 200, 20, 2 TeV for B = 1e4, 1e5, 1e6 G), for the same pions produced: E^2 times the all-flavor flux at Earth [GeV cm^-2 s^-1], averaged over the 158 days, and the flavor fractions at Earth (empty where no flux is left). |
| [`flare_detected_energies.csv`](data/cooling/flare_detected_energies.csv) | The true energies of the neutrinos from the 2014-15 flare (no cooling) that all eight telescopes detect: the central 68% and 90% ranges, for all events and for showers only. |
| [`no_cooling.csv`](data/cooling/no_cooling.csv) | A source whose pions and muons cool by synchrotron losses above a critical energy E_c: Delta chi^2 with which a source without cooling is excluded. spectrum: the intrinsic spectrum known, or with a free curvature (unknown). E_c [GeV] = 1.965e9 / (B / 1 G). |

### `data/events/` (6 files)

The events around each source, per telescope and sample.

| File | Description |
|---|---|
| [`angle__ngc1068.csv`](data/events/angle__ngc1068.csv) | NGC 1068, 10 yr. Events per square degree against the angle from the source, every measured energy of the analysis added. Bins in GeV (energy) or degrees (angle). The source's events per flavor (true composition pion decay); the backgrounds: atmospheric neutrinos, atmospheric muons and the diffuse astrophysical flux. Empty: none. |
| [`angle__txs_flare.csv`](data/events/angle__txs_flare.csv) | TXS 0506+056, 2014-15 flare, 158 d. Events per square degree against the angle from the source, every measured energy of the analysis added. Bins in GeV (energy) or degrees (angle). The source's events per flavor (true composition pion decay); the backgrounds: atmospheric neutrinos, atmospheric muons and the diffuse astrophysical flux. Empty: none. |
| [`angle__txs_steady.csv`](data/events/angle__txs_steady.csv) | TXS 0506+056, steady, 10 yr. Events per square degree against the angle from the source, every measured energy of the analysis added. Bins in GeV (energy) or degrees (angle). The source's events per flavor (true composition pion decay); the backgrounds: atmospheric neutrinos, atmospheric muons and the diffuse astrophysical flux. Empty: none. |
| [`energy__ngc1068.csv`](data/events/energy__ngc1068.csv) | NGC 1068, 10 yr. Events per decade of measured energy, inside the angle around the source that holds half of the source's events in each energy bin of the analysis. Bins in GeV (energy) or degrees (angle). The source's events per flavor (true composition pion decay); the backgrounds: atmospheric neutrinos, atmospheric muons and the diffuse astrophysical flux. Empty: none. |
| [`energy__txs_flare.csv`](data/events/energy__txs_flare.csv) | TXS 0506+056, 2014-15 flare, 158 d. Events per decade of measured energy, inside the angle around the source that holds half of the source's events in each energy bin of the analysis. Bins in GeV (energy) or degrees (angle). The source's events per flavor (true composition pion decay); the backgrounds: atmospheric neutrinos, atmospheric muons and the diffuse astrophysical flux. Empty: none. |
| [`energy__txs_steady.csv`](data/events/energy__txs_steady.csv) | TXS 0506+056, steady, 10 yr. Events per decade of measured energy, inside the angle around the source that holds half of the source's events in each energy bin of the analysis. Bins in GeV (energy) or degrees (angle). The source's events per flavor (true composition pion decay); the backgrounds: atmospheric neutrinos, atmospheric muons and the diffuse astrophysical flux. Empty: none. |

### `data/flare_population/` (1 files)

The weights of the population of flares.

| File | Description |
|---|---|
| [`flare_population.csv`](data/flare_population/flare_population.csv) | Expected number of TXS 0506+056-like flares in 10 yr per fluence bin (bins start at fluence_lo and are 0.6 x fluence_lo wide on the plot), for N(>F) proportional to F^-3/2 with one flare at least as bright as the 2014-15 flare per decade. |

### `data/flavor_triangles/` (154 files)

Δχ² on a grid of flavor compositions at Earth, one file per triangle. File names: `<source>__<telescopes>__<shower thresholds>[__true-<composition>][__spectrum-<model>][__Ec-<critical energy> or __B-<magnetic field>]`; `index.csv` says what each file holds.

<details><summary>Every file</summary>

| File | Description |
|---|---|
| [`flare_population__all_eight__published.csv`](data/flavor_triangles/flare_population__all_eight__published.csv) | A population of TXS 0506+056-like flares, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`flare_population__icecube__published.csv`](data/flavor_triangles/flare_population__icecube__published.csv) | A population of TXS 0506+056-like flares, 10 yr; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`flare_population__icecube_arca_gvd__published.csv`](data/flavor_triangles/flare_population__icecube_arca_gvd__published.csv) | A population of TXS 0506+056-like flares, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`index.csv`](data/flavor_triangles/index.csv) | One row per triangle file in this folder: what it holds. |
| [`ngc1068__all_eight__icecube-turnon.csv`](data/flavor_triangles/ngc1068__all_eight__icecube-turnon.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Water telescopes with IceCube's shower turn-on where it keeps more (HUNT its own); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__all_eight__lower-1.4TeV.csv`](data/flavor_triangles/ngc1068__all_eight__lower-1.4TeV.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__all_eight__lower-2.3TeV.csv`](data/flavor_triangles/ngc1068__all_eight__lower-2.3TeV.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__all_eight__lower-4.1TeV.csv`](data/flavor_triangles/ngc1068__all_eight__lower-4.1TeV.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__all_eight__published.csv`](data/flavor_triangles/ngc1068__all_eight__published.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__all_eight__published__Ec-3.2TeV.csv`](data/flavor_triangles/ngc1068__all_eight__published__Ec-3.2TeV.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 3.2 TeV |
| [`ngc1068__all_eight__published__Ec-32TeV.csv`](data/flavor_triangles/ngc1068__all_eight__published__Ec-32TeV.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 32 TeV |
| [`ngc1068__all_eight__published__spectrum-cutoff.csv`](data/flavor_triangles/ngc1068__all_eight__published__spectrum-cutoff.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law with a cutoff |
| [`ngc1068__all_eight__published__spectrum-disk-corona.csv`](data/flavor_triangles/ngc1068__all_eight__published__spectrum-disk-corona.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: disk-corona model |
| [`ngc1068__all_eight__published__spectrum-torus-wind.csv`](data/flavor_triangles/ngc1068__all_eight__published__spectrum-torus-wind.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: torus-wind model |
| [`ngc1068__all_eight__published__true-muon-damped.csv`](data/flavor_triangles/ngc1068__all_eight__published__true-muon-damped.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: muon damped, (0:1:0); spectrum: power law |
| [`ngc1068__all_eight__published__true-neutron-decay.csv`](data/flavor_triangles/ngc1068__all_eight__published__true-neutron-decay.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: neutron decay, (1:0:0); spectrum: power law |
| [`ngc1068__icecube__published.csv`](data/flavor_triangles/ngc1068__icecube__published.csv) | NGC 1068, 10 yr; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube__published__true-muon-damped.csv`](data/flavor_triangles/ngc1068__icecube__published__true-muon-damped.csv) | NGC 1068, 10 yr; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: muon damped, (0:1:0); spectrum: power law |
| [`ngc1068__icecube__published__true-neutron-decay.csv`](data/flavor_triangles/ngc1068__icecube__published__true-neutron-decay.csv) | NGC 1068, 10 yr; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: neutron decay, (1:0:0); spectrum: power law |
| [`ngc1068__icecube_arca__lower-1.4TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca__lower-1.4TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca__lower-2.3TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca__lower-2.3TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca__lower-4.1TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca__lower-4.1TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca__published.csv`](data/flavor_triangles/ngc1068__icecube_arca__published.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd__icecube-turnon.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__icecube-turnon.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Water telescopes with IceCube's shower turn-on where it keeps more (HUNT its own); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd__lower-1.4TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__lower-1.4TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd__lower-2.3TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__lower-2.3TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd__lower-4.1TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__lower-4.1TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd__published.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__published.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd__published__Ec-3.2TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__published__Ec-3.2TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 3.2 TeV |
| [`ngc1068__icecube_arca_gvd__published__Ec-32TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__published__Ec-32TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 32 TeV |
| [`ngc1068__icecube_arca_gvd__published__spectrum-cutoff.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__published__spectrum-cutoff.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law with a cutoff |
| [`ngc1068__icecube_arca_gvd__published__spectrum-disk-corona.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__published__spectrum-disk-corona.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: disk-corona model |
| [`ngc1068__icecube_arca_gvd__published__spectrum-torus-wind.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__published__spectrum-torus-wind.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: torus-wind model |
| [`ngc1068__icecube_arca_gvd__published__true-muon-damped.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__published__true-muon-damped.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: muon damped, (0:1:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd__published__true-neutron-decay.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd__published__true-neutron-decay.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: neutron decay, (1:0:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone__lower-1.4TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone__lower-1.4TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD + P-ONE; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone__lower-2.3TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone__lower-2.3TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD + P-ONE; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone__lower-4.1TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone__lower-4.1TeV.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD + P-ONE; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone__published.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone__published.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD + P-ONE; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident__lower-1.4TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident__lower-1.4TeV.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident__lower-2.3TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident__lower-2.3TeV.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident__lower-4.1TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident__lower-4.1TeV.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident__published.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident__published.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident_neon__lower-1.4TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident_neon__lower-1.4TeV.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident_neon__lower-2.3TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident_neon__lower-2.3TeV.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident_neon__lower-4.1TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident_neon__lower-4.1TeV.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident_neon__published.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident_neon__published.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident_neon_hunt__lower-1.4TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident_neon_hunt__lower-1.4TeV.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON + HUNT; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident_neon_hunt__lower-2.3TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident_neon_hunt__lower-2.3TeV.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON + HUNT; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident_neon_hunt__lower-4.1TeV.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident_neon_hunt__lower-4.1TeV.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON + HUNT; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__icecube_arca_gvd_pone_trident_neon_hunt__published.csv`](data/flavor_triangles/ngc1068__icecube_arca_gvd_pone_trident_neon_hunt__published.csv) | NGC 1068, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON + HUNT; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`ngc1068__true_path__Ec-3.2TeV.csv`](data/flavor_triangles/ngc1068__true_path__Ec-3.2TeV.csv) | NGC 1068, 10 yr: the true flavor composition at Earth of a source whose muons cool above a critical energy of 3.2 TeV, from low to high neutrino energy. |
| [`ngc1068__true_path__Ec-32TeV.csv`](data/flavor_triangles/ngc1068__true_path__Ec-32TeV.csv) | NGC 1068, 10 yr: the true flavor composition at Earth of a source whose muons cool above a critical energy of 32 TeV, from low to high neutrino energy. |
| [`seyferts__all_eight__icecube-turnon.csv`](data/flavor_triangles/seyferts__all_eight__icecube-turnon.csv) | NGC 1068 + NGC 4151 + CGCG 420-015 + NGC 3079, stacked, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Water telescopes with IceCube's shower turn-on where it keeps more (HUNT its own); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`seyferts__all_eight__published.csv`](data/flavor_triangles/seyferts__all_eight__published.csv) | NGC 1068 + NGC 4151 + CGCG 420-015 + NGC 3079, stacked, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`seyferts__icecube__published.csv`](data/flavor_triangles/seyferts__icecube__published.csv) | NGC 1068 + NGC 4151 + CGCG 420-015 + NGC 3079, stacked, 10 yr; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`seyferts__icecube_arca_gvd__published.csv`](data/flavor_triangles/seyferts__icecube_arca_gvd__published.csv) | NGC 1068 + NGC 4151 + CGCG 420-015 + NGC 3079, stacked, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__all_eight__lower-1.4TeV.csv`](data/flavor_triangles/txs_flare__all_eight__lower-1.4TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__all_eight__lower-2.3TeV.csv`](data/flavor_triangles/txs_flare__all_eight__lower-2.3TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__all_eight__lower-4.1TeV.csv`](data/flavor_triangles/txs_flare__all_eight__lower-4.1TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__all_eight__published.csv`](data/flavor_triangles/txs_flare__all_eight__published.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__all_eight__published__B-1e4G.csv`](data/flavor_triangles/txs_flare__all_eight__published__B-1e4G.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 196 TeV |
| [`txs_flare__all_eight__published__B-1e5G.csv`](data/flavor_triangles/txs_flare__all_eight__published__B-1e5G.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 19.6 TeV |
| [`txs_flare__all_eight__published__B-1e6G.csv`](data/flavor_triangles/txs_flare__all_eight__published__B-1e6G.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 1.97 TeV |
| [`txs_flare__all_eight__published__Ec-3.2TeV.csv`](data/flavor_triangles/txs_flare__all_eight__published__Ec-3.2TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 3.2 TeV |
| [`txs_flare__all_eight__published__Ec-32TeV.csv`](data/flavor_triangles/txs_flare__all_eight__published__Ec-32TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 32 TeV |
| [`txs_flare__all_eight__published__true-muon-damped.csv`](data/flavor_triangles/txs_flare__all_eight__published__true-muon-damped.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: muon damped, (0:1:0); spectrum: power law |
| [`txs_flare__all_eight__published__true-neutron-decay.csv`](data/flavor_triangles/txs_flare__all_eight__published__true-neutron-decay.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: neutron decay, (1:0:0); spectrum: power law |
| [`txs_flare__icecube__published.csv`](data/flavor_triangles/txs_flare__icecube__published.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube__published__true-muon-damped.csv`](data/flavor_triangles/txs_flare__icecube__published__true-muon-damped.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: muon damped, (0:1:0); spectrum: power law |
| [`txs_flare__icecube__published__true-neutron-decay.csv`](data/flavor_triangles/txs_flare__icecube__published__true-neutron-decay.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: neutron decay, (1:0:0); spectrum: power law |
| [`txs_flare__icecube_arca__lower-1.4TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca__lower-1.4TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca__lower-2.3TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca__lower-2.3TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca__lower-4.1TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca__lower-4.1TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca__published.csv`](data/flavor_triangles/txs_flare__icecube_arca__published.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd__lower-1.4TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__lower-1.4TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd__lower-2.3TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__lower-2.3TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd__lower-4.1TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__lower-4.1TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__published.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd__published__B-1e4G.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__published__B-1e4G.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 196 TeV |
| [`txs_flare__icecube_arca_gvd__published__B-1e5G.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__published__B-1e5G.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 19.6 TeV |
| [`txs_flare__icecube_arca_gvd__published__B-1e6G.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__published__B-1e6G.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 1.97 TeV |
| [`txs_flare__icecube_arca_gvd__published__Ec-3.2TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__published__Ec-3.2TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 3.2 TeV |
| [`txs_flare__icecube_arca_gvd__published__Ec-32TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__published__Ec-32TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law; critical energy 32 TeV |
| [`txs_flare__icecube_arca_gvd__published__true-muon-damped.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__published__true-muon-damped.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: muon damped, (0:1:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd__published__true-neutron-decay.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd__published__true-neutron-decay.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: neutron decay, (1:0:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone__lower-1.4TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone__lower-1.4TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD + P-ONE; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone__lower-2.3TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone__lower-2.3TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD + P-ONE; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone__lower-4.1TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone__lower-4.1TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD + P-ONE; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone__published.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone__published.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD + P-ONE; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident__lower-1.4TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident__lower-1.4TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident__lower-2.3TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident__lower-2.3TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident__lower-4.1TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident__lower-4.1TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident__published.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident__published.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident_neon__lower-1.4TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident_neon__lower-1.4TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT + NEON; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident_neon__lower-2.3TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident_neon__lower-2.3TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT + NEON; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident_neon__lower-4.1TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident_neon__lower-4.1TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT + NEON; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident_neon__published.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident_neon__published.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT + NEON; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident_neon_hunt__lower-1.4TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident_neon_hunt__lower-1.4TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT + NEON + HUNT; Lowered: KM3NeT/ARCA at 1.4 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident_neon_hunt__lower-2.3TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident_neon_hunt__lower-2.3TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT + NEON + HUNT; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident_neon_hunt__lower-4.1TeV.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident_neon_hunt__lower-4.1TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT + NEON + HUNT; Lowered: KM3NeT/ARCA at 4.1 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__icecube_arca_gvd_pone_trident_neon_hunt__published.csv`](data/flavor_triangles/txs_flare__icecube_arca_gvd_pone_trident_neon_hunt__published.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: ... + P-ONE + TRIDENT + NEON + HUNT; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare__true_path__Ec-3.2TeV.csv`](data/flavor_triangles/txs_flare__true_path__Ec-3.2TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d: the true flavor composition at Earth of a source whose muons cool above a critical energy of 3.2 TeV, from low to high neutrino energy. |
| [`txs_flare__true_path__Ec-32TeV.csv`](data/flavor_triangles/txs_flare__true_path__Ec-32TeV.csv) | TXS 0506+056, 2014-15 flare, 158 d: the true flavor composition at Earth of a source whose muons cool above a critical energy of 32 TeV, from low to high neutrino energy. |
| [`txs_flare_suppressed_x10_10d__all_eight__published.csv`](data/flavor_triangles/txs_flare_suppressed_x10_10d__all_eight__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 10 d, suppressed below 30 TeV; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x10_10d__icecube__published.csv`](data/flavor_triangles/txs_flare_suppressed_x10_10d__icecube__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 10 d, suppressed below 30 TeV; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x10_10d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_suppressed_x10_10d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 10 d, suppressed below 30 TeV; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x10_158d__all_eight__published.csv`](data/flavor_triangles/txs_flare_suppressed_x10_158d__all_eight__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 158 d, suppressed below 30 TeV; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x10_158d__icecube__published.csv`](data/flavor_triangles/txs_flare_suppressed_x10_158d__icecube__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 158 d, suppressed below 30 TeV; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x10_158d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_suppressed_x10_158d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 158 d, suppressed below 30 TeV; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x10_1d__all_eight__published.csv`](data/flavor_triangles/txs_flare_suppressed_x10_1d__all_eight__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 1 d, suppressed below 30 TeV; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x10_1d__icecube__published.csv`](data/flavor_triangles/txs_flare_suppressed_x10_1d__icecube__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 1 d, suppressed below 30 TeV; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x10_1d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_suppressed_x10_1d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 1 d, suppressed below 30 TeV; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x1_10d__all_eight__published.csv`](data/flavor_triangles/txs_flare_suppressed_x1_10d__all_eight__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 10 d, suppressed below 30 TeV; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x1_10d__icecube__published.csv`](data/flavor_triangles/txs_flare_suppressed_x1_10d__icecube__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 10 d, suppressed below 30 TeV; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x1_10d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_suppressed_x1_10d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 10 d, suppressed below 30 TeV; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x1_158d__all_eight__published.csv`](data/flavor_triangles/txs_flare_suppressed_x1_158d__all_eight__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 158 d, suppressed below 30 TeV; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x1_158d__icecube__published.csv`](data/flavor_triangles/txs_flare_suppressed_x1_158d__icecube__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 158 d, suppressed below 30 TeV; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x1_158d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_suppressed_x1_158d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 158 d, suppressed below 30 TeV; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x1_1d__all_eight__published.csv`](data/flavor_triangles/txs_flare_suppressed_x1_1d__all_eight__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 1 d, suppressed below 30 TeV; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x1_1d__icecube__published.csv`](data/flavor_triangles/txs_flare_suppressed_x1_1d__icecube__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 1 d, suppressed below 30 TeV; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_suppressed_x1_1d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_suppressed_x1_1d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 1 d, suppressed below 30 TeV; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x10_10d__all_eight__published.csv`](data/flavor_triangles/txs_flare_x10_10d__all_eight__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 10 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x10_10d__icecube__published.csv`](data/flavor_triangles/txs_flare_x10_10d__icecube__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 10 d; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x10_10d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_x10_10d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 10 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x10_158d__all_eight__published.csv`](data/flavor_triangles/txs_flare_x10_158d__all_eight__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x10_158d__icecube__published.csv`](data/flavor_triangles/txs_flare_x10_158d__icecube__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 158 d; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x10_158d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_x10_158d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x10_1d__all_eight__published.csv`](data/flavor_triangles/txs_flare_x10_1d__all_eight__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 1 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x10_1d__icecube__published.csv`](data/flavor_triangles/txs_flare_x10_1d__icecube__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 1 d; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x10_1d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_x10_1d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 10 x the 2014-15 fluence in 1 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x1_10d__all_eight__published.csv`](data/flavor_triangles/txs_flare_x1_10d__all_eight__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 10 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x1_10d__icecube__published.csv`](data/flavor_triangles/txs_flare_x1_10d__icecube__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 10 d; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x1_10d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_x1_10d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 10 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x1_1d__all_eight__published.csv`](data/flavor_triangles/txs_flare_x1_1d__all_eight__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 1 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x1_1d__icecube__published.csv`](data/flavor_triangles/txs_flare_x1_1d__icecube__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 1 d; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_flare_x1_1d__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_flare_x1_1d__icecube_arca_gvd__published.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 1 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__all_eight__icecube-turnon.csv`](data/flavor_triangles/txs_steady__all_eight__icecube-turnon.csv) | TXS 0506+056, steady, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Water telescopes with IceCube's shower turn-on where it keeps more (HUNT its own); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__all_eight__lower-2.3TeV.csv`](data/flavor_triangles/txs_steady__all_eight__lower-2.3TeV.csv) | TXS 0506+056, steady, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Lowered: KM3NeT/ARCA at 2.3 TeV; true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__all_eight__published.csv`](data/flavor_triangles/txs_steady__all_eight__published.csv) | TXS 0506+056, steady, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__all_eight__published__true-muon-damped.csv`](data/flavor_triangles/txs_steady__all_eight__published__true-muon-damped.csv) | TXS 0506+056, steady, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: muon damped, (0:1:0); spectrum: power law |
| [`txs_steady__all_eight__published__true-neutron-decay.csv`](data/flavor_triangles/txs_steady__all_eight__published__true-neutron-decay.csv) | TXS 0506+056, steady, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: neutron decay, (1:0:0); spectrum: power law |
| [`txs_steady__icecube__published.csv`](data/flavor_triangles/txs_steady__icecube__published.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__icecube__published__true-muon-damped.csv`](data/flavor_triangles/txs_steady__icecube__published__true-muon-damped.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: muon damped, (0:1:0); spectrum: power law |
| [`txs_steady__icecube__published__true-neutron-decay.csv`](data/flavor_triangles/txs_steady__icecube__published__true-neutron-decay.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: neutron decay, (1:0:0); spectrum: power law |
| [`txs_steady__icecube_arca__published.csv`](data/flavor_triangles/txs_steady__icecube_arca__published.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube + KM3NeT/ARCA; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__icecube_arca_gvd__icecube-turnon.csv`](data/flavor_triangles/txs_steady__icecube_arca_gvd__icecube-turnon.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Water telescopes with IceCube's shower turn-on where it keeps more (HUNT its own); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__icecube_arca_gvd__published.csv`](data/flavor_triangles/txs_steady__icecube_arca_gvd__published.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__icecube_arca_gvd__published__true-muon-damped.csv`](data/flavor_triangles/txs_steady__icecube_arca_gvd__published__true-muon-damped.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: muon damped, (0:1:0); spectrum: power law |
| [`txs_steady__icecube_arca_gvd__published__true-neutron-decay.csv`](data/flavor_triangles/txs_steady__icecube_arca_gvd__published__true-neutron-decay.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: neutron decay, (1:0:0); spectrum: power law |
| [`txs_steady__icecube_arca_gvd_pone__published.csv`](data/flavor_triangles/txs_steady__icecube_arca_gvd_pone__published.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD + P-ONE; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__icecube_arca_gvd_pone_trident__published.csv`](data/flavor_triangles/txs_steady__icecube_arca_gvd_pone_trident__published.csv) | TXS 0506+056, steady, 10 yr; telescopes: ... + P-ONE + TRIDENT; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__icecube_arca_gvd_pone_trident_neon__published.csv`](data/flavor_triangles/txs_steady__icecube_arca_gvd_pone_trident_neon__published.csv) | TXS 0506+056, steady, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |
| [`txs_steady__icecube_arca_gvd_pone_trident_neon_hunt__published.csv`](data/flavor_triangles/txs_steady__icecube_arca_gvd_pone_trident_neon_hunt__published.csv) | TXS 0506+056, steady, 10 yr; telescopes: ... + P-ONE + TRIDENT + NEON + HUNT; Published shower selections (KM3NeT/ARCA: 6.9 TeV); true composition at the source: pion decay, (1:2:0); spectrum: power law |

</details>

### `data/icecube_diffuse_flavor/` (1 files)

IceCube's measured flavor composition of the diffuse flux (MESE, 11.4 yr; data release doi:10.7910/DVN/CBNMEB, CC0 1.0), drawn in Fig. 1.

| File | Description |
|---|---|
| [`icecube_mese_2026.csv`](data/icecube_diffuse_flavor/icecube_mese_2026.csv) | IceCube's measured flavor composition of the diffuse flux of high-energy neutrinos: -2 Delta ln L (ts) over the flavor triangle at Earth, from 11.4 years of MESE events, for a broken power law (IceCube, Phys. Rev. Lett. 137, 081002 (2026), arXiv:2510.24957; data release doi:10.7910/DVN/CBNMEB, CC0 1.0). |

### `data/maps/` (2 files)

The telescopes' sites and the land outlines drawn in Fig. 2.

| File | Description |
|---|---|
| [`telescope_sites.csv`](data/maps/telescope_sites.csv) | The telescopes' sites drawn in Fig. 2 (latitude north, longitude east, in degrees). |
| [`ne_50m_land.geojson`](data/maps/ne_50m_land.geojson) | Natural Earth's 1:50m land polygons (naturalearthdata.com, public domain), from github.com/nvkelso/natural-earth-vector at commit 693f1142. |

### `data/source_nue_fraction/` (16 files)

Δχ² against the electron-neutrino fraction at the source, and every interval on it.

<details><summary>Every file</summary>

| File | Description |
|---|---|
| [`intervals.csv`](data/source_nue_fraction/intervals.csv) | 68% and 95% C.L. intervals (one parameter) on the electron-neutrino fraction at the source, f_e,S; true pion decay (1/3); every systematic uncertainty fitted. Empty: the interval reaches no edge it could be measured against. Rows in the order of the summary figure. |
| [`scans/flare_population__all_eight.csv`](data/source_nue_fraction/scans/flare_population__all_eight.csv) | A population of TXS 0506+056-like flares, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2. |
| [`scans/index.csv`](data/source_nue_fraction/scans/index.csv) | One row per scan in this folder, with its 68% and 95% C.L. intervals on f_e,S (one parameter). |
| [`scans/ngc1068__all_eight.csv`](data/source_nue_fraction/scans/ngc1068__all_eight.csv) | NGC 1068, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2. |
| [`scans/ngc1068__icecube.csv`](data/source_nue_fraction/scans/ngc1068__icecube.csv) | NGC 1068, 10 yr; telescopes: IceCube. |
| [`scans/ngc1068__icecube_arca_gvd.csv`](data/source_nue_fraction/scans/ngc1068__icecube_arca_gvd.csv) | NGC 1068, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD. |
| [`scans/seyferts__all_eight.csv`](data/source_nue_fraction/scans/seyferts__all_eight.csv) | NGC 1068 + three Seyfert galaxies, stacked, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2. |
| [`scans/txs_flare__all_eight.csv`](data/source_nue_fraction/scans/txs_flare__all_eight.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2. |
| [`scans/txs_flare__icecube.csv`](data/source_nue_fraction/scans/txs_flare__icecube.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube. |
| [`scans/txs_flare__icecube_arca_gvd.csv`](data/source_nue_fraction/scans/txs_flare__icecube_arca_gvd.csv) | TXS 0506+056, 2014-15 flare, 158 d; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD. |
| [`scans/txs_flare_suppressed_x1_158d__all_eight.csv`](data/source_nue_fraction/scans/txs_flare_suppressed_x1_158d__all_eight.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 158 d, suppressed below 30 TeV; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2. |
| [`scans/txs_flare_suppressed_x1_158d__icecube.csv`](data/source_nue_fraction/scans/txs_flare_suppressed_x1_158d__icecube.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 158 d, suppressed below 30 TeV; telescopes: IceCube. |
| [`scans/txs_flare_suppressed_x1_158d__icecube_arca_gvd.csv`](data/source_nue_fraction/scans/txs_flare_suppressed_x1_158d__icecube_arca_gvd.csv) | TXS 0506+056-like flare, 1 x the 2014-15 fluence in 158 d, suppressed below 30 TeV; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD. |
| [`scans/txs_steady__all_eight.csv`](data/source_nue_fraction/scans/txs_steady__all_eight.csv) | TXS 0506+056, steady, 10 yr; telescopes: All eight: ... + P-ONE + TRIDENT + NEON + HUNT + IceCube-Gen2. |
| [`scans/txs_steady__icecube.csv`](data/source_nue_fraction/scans/txs_steady__icecube.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube. |
| [`scans/txs_steady__icecube_arca_gvd.csv`](data/source_nue_fraction/scans/txs_steady__icecube_arca_gvd.csv) | TXS 0506+056, steady, 10 yr; telescopes: IceCube + KM3NeT/ARCA + Baikal-GVD. |

</details>

### `data/spectra/` (6 files)

The sources' and the backgrounds' fluxes, and IceCube's measurements drawn in Fig. 3.

| File | Description |
|---|---|
| [`background_fluxes.csv`](data/spectra/background_fluxes.csv) | E^2 times the flux per steradian [GeV cm^-2 s^-1 sr^-1]: the diffuse astrophysical flux per flavor (nu + nubar; IceCube's combined fit, PRD 113, 062002, broken power law) and the atmospheric nu_mu + nubar_mu and nu_e + nubar_e fluxes (H4a x SIBYLL-2.3d) near the horizon (cos zenith = -0.05) and up-going (-0.95). |
| [`icecube_diffuse_band.csv`](data/spectra/icecube_diffuse_band.csv) | IceCube's combined fit, 68% band as its data release builds it (the envelope of the released parameter sets inside the 68% region; over 13.7 TeV-4.7 PeV), per flavor times 4 pi sr [GeV cm^-2 s^-1]. |
| [`icecube_diffuse_segments.csv`](data/spectra/icecube_diffuse_segments.csv) | IceCube's diffuse flux in 13 energy bands (PRD 113, 062002), times 4 pi sr [GeV cm^-2 s^-1]; a band whose 68% range reaches zero is a 68% upper limit (E2_flux_all_sky its top). |
| [`icecube_flare_band.csv`](data/spectra/icecube_flare_band.csv) | IceCube's box-window fit of the 2014-15 flare of TXS 0506+056 (Science 361, 147): the envelope of the separate 68% ranges of its flux at 100 TeV and its index, over its stated sensitive range [GeV cm^-2 s^-1]; our construction (the paper gives no joint region). |
| [`icecube_ngc1068_band.csv`](data/spectra/icecube_ngc1068_band.csv) | IceCube's 2026 fit of NGC 1068 (ApJL 1000, L26, Fig. 5; read from the figure), 68% band, per flavor (all-flavor / 3) [GeV cm^-2 s^-1]. |
| [`source_fluxes.csv`](data/spectra/source_fluxes.csv) | E^2 times the nu_mu + nubar_mu flux at Earth [GeV cm^-2 s^-1] of each source as the forecasts use it (the flare's averaged over its 158 days). NGC 1068, TXS 0506+056 and its flare are normalized to the signal events IceCube fitted; NGC 4151, CGCG 420-015 and NGC 3079 likewise; NGC 1068's model spectra keep their published heights. |

### `data/telescopes/` (5 files)

The telescopes' effective areas, angular errors and event counts.

| File | Description |
|---|---|
| [`angular_errors__ngc1068_bins.csv`](data/telescopes/angular_errors__ngc1068_bins.csv) | Median angle between a source neutrino and its event, against measured energy, at NGC 1068's declination, in the bins of its analysis. Baikal-GVD's showers: the 3 deg its collaboration states. |
| [`angular_errors__txs_declination.csv`](data/telescopes/angular_errors__txs_declination.csv) | Median angle between a source neutrino and its event, against measured energy, at TXS 0506+056's declination (+5.7 deg). Baikal-GVD's showers: the 3 deg its collaboration states. |
| [`effective_areas__ngc1068_bins.csv`](data/telescopes/effective_areas__ngc1068_bins.csv) | Effective area at NGC 1068's declination, in the bins of its analysis, averaged over the day: nu_mu + nubar_mu for tracks, nu_e + nubar_e for showers (per neutrino, nu and nubar averaged). KM3NeT/ARCA's and Baikal-GVD's track areas on the energy bins of the tables they come from. |
| [`effective_areas__txs_declination.csv`](data/telescopes/effective_areas__txs_declination.csv) | Effective area at TXS 0506+056's declination (+5.7 deg), averaged over the day: nu_mu + nubar_mu for tracks, nu_e + nubar_e for showers (per neutrino, nu and nubar averaged). KM3NeT/ARCA's and Baikal-GVD's track areas on the energy bins of the tables they come from. |
| [`event_counts.csv`](data/telescopes/event_counts.csv) | Events in 10 yr inside the innermost ring of each measured-energy bin (radius: half the source's median angular error there), summed over energy. |

## Citation

If you use these results, data or code, please cite the paper:

M. Bustamante, *Measuring the flavor composition of high-energy astrophysical neutrino sources*, [arXiv:2612.02406](https://arxiv.org/abs/2612.02406) [astro-ph.HE] (2026).

BibTeX, from [INSPIRE](https://inspirehep.net/literature/3236536):

```bibtex
@article{Bustamante:2026kbl,
    author = "Bustamante, Mauricio",
    title = "{Measuring the flavor composition of high-energy astrophysical neutrino sources}",
    eprint = "2612.02406",
    archivePrefix = "arXiv",
    primaryClass = "astro-ph.HE",
    month = "12",
    year = "2026"
}
```

## License

This repository, its code, data and figures, is released under the GNU General Public License, version 3; see [`LICENSE`](LICENSE).
