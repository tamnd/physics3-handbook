# Shelf B: Physics of life, Earth and technology

Shelf B holds physics applied to living things, to the Earth and to the machines people build, from a first-year volume on the physics of sport, cooking and music to research on the brain, the climate and society. It starts in year 1 with B1 Physics of Everyday Things, an elective that needs only M1 and that a reader can do with friends, a phone and a kitchen. Year 2 brings B2 Energy and Environmental Physics, year 3 B3 Biological Physics, and year 4 B4 Geophysics. Six graduate volumes follow: B5 Medical Physics, B6 Atmosphere, Ocean and Climate Physics, B7 Chemical Physics, B8 Molecular and Cellular Biophysics, B9 Nuclear Energy and Radiation, and B14 The Physics of Computing, which goes from the transistor to the qubit and asks what the physical limits of computation are. Four research volumes end the shelf: B10 Seismology and the Deep Earth, B11 Climate Dynamics and Earth System Models, B12 Physics of the Brain and B13 Physics of Society and Economics. The shelf takes its mechanics and fluids from shelf M (M1, M5, M7), its thermal and statistical physics from shelf T (T1, T2, T6), its electromagnetism from shelf E (E1, E3, E4), its nuclear physics from H1, its quantum physics from shelf Q (Q4, Q5), its soft matter and semiconductors from shelf C (C4, C5) and its computing from F11. Within the shelf, B2 opens B6 and B9, B3 opens B8, B4 opens B10, B6 opens B11 and B8 opens B12. The shelf is the home of Interdisciplinary Physics, Physics of Living Systems and Energy Science & Technology at graduate level, and of Networks at research level. Its volumes use open data: the USGS earthquake catalogue, IRIS and EarthScope seismograms, NOAA and ERA5 climate records, CMIP6 model output, the reports of the IPCC, the Protein Data Bank, the FlyWire connectome, nuclear data from the NNDC and the Materials Project. The Lean parts tie to Mathlib and to Physlib (formerly PhysLean; github.com/leanprover-community/physlib, on Lean v4.36.0), whose folders `Physlib/Thermodynamics`, `Physlib/FluidDynamics`, `Physlib/QuantumMechanics` and `Physlib/Units` and the top-level `QuantumInfo` this shelf uses. Physlib and Mathlib have little for biophysics, geophysics and medical physics, and the entries say so with the reason.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| B1 | Physics of Everyday Things | undergraduate | 1 | 300 | Twelve everyday effects measured with a phone and a kitchen, each fitted by a model |
| B2 | Energy and Environmental Physics | undergraduate | 2 | 380 | The Earth's energy balance and the physical limits of each energy source, from real data |
| B3 | Biological Physics | undergraduate | 3 | 420 | Life at low Reynolds number and high noise: diffusion, DNA elasticity and the nerve impulse |
| B4 | Geophysics | undergraduate | 4 | 420 | An earthquake located and the Earth's core found from real seismograms |
| B5 | Medical Physics | graduate | | 420 | CT, MRI and PET images reconstructed from raw data, and a proton dose planned |
| B6 | Atmosphere, Ocean and Climate Physics | graduate | | 450 | Climate sensitivity from a radiative-convective model, compared with IPCC AR6 |
| B7 | Chemical Physics | graduate | | 420 | From the Schrödinger equation to a reaction rate |
| B8 | Molecular and Cellular Biophysics | graduate | | 420 | Free energies and motor steps from single-molecule data |
| B9 | Nuclear Energy and Radiation | graduate | | 380 | Criticality, reactor kinetics, decay heat and dose computed and checked |
| B10 | Seismology and the Deep Earth | research | | 380 | Tomography and normal modes from real waveforms, up to the inner core |
| B11 | Climate Dynamics and Earth System Models | research | | 420 | A climate model run in Go and the AR6 attribution of warming reproduced |
| B12 | Physics of the Brain | research | | 380 | Spiking networks, attractor memories and the fly connectome analysed |
| B13 | Physics of Society and Economics | research | | 360 | Fat tails, epidemics on networks and traffic jams: models that meet data |
| B14 | The Physics of Computing | graduate | | 380 | The physical limits of computing, from Landauer's bound to the surface-code threshold |

Totals: 14 volumes, 5,530 pages. Undergraduate: 4 volumes, 1,520 pages (year 1: 1 volume, 300 pages; year 2: 1 volume, 380 pages; year 3: 1 volume, 420 pages; year 4: 1 volume, 420 pages). Graduate: 6 volumes, 2,470 pages. Research: 4 volumes, 1,540 pages.

## Undergraduate

### B1 Physics of Everyday Things

```yaml
code: B1
title: Physics of Everyday Things
slug: physics-of-everyday-things
shelf: B
level: undergraduate
year: 1
prereqs: [M1]
math3: []
pages: 300
physh: ["General Physics", "Interdisciplinary Physics"]
status: planned
```

**Why read it.** Physics is not only in the lab. It is in the curve of a free kick, the time it takes to boil an egg, the sound of a guitar, the clouds over your house and the beat of your heart. You learn to see these with a physicist's eyes, to measure them with a phone and a kitchen, and to argue about them with friends, which is the best way to learn them.

**Milestone.** Twelve everyday effects, one per chapter, each measured by the reader with a phone or kitchen tools and each explained by a model that fits the data within its error: for example, the range of a spinning ball with drag and the Magnus force, the cooking time of an egg as the square of its size, and the harmonics of a guitar string as a function of its tension.

**Chapters.** Part I Sport and the body. 1 Kicks and throws: why does a spinning ball curve? Projectiles with drag and the Magnus force, tested on football, tennis and cricket. 2 Running and jumping: how high can you jump, and why? Force, power and energy in the body, measured with a phone. 3 Bounces and collisions: why does a tennis ball bounce better than a squash ball? Coefficients of restitution and energy loss. 4 The human body as an engine: where do the calories go? Metabolic power, efficiency and keeping warm. 5 Bicycles and balance: why does a moving bike not fall? Steering geometry and the myths about gyroscopes. Part II The kitchen. 6 Cooking: why does a turkey take hours and a steak minutes? Heat diffusion, the time scale L²/D, and the microwave oven. 7 Boiling, freezing and pressure: why do pasta instructions fail on a mountain? Phase changes, the pressure cooker and ice cream with salt. 8 Water at small scales: why does a paper clip float? Surface tension, capillary rise and the "tea-leaf paradox". Part III Sound, light and weather. 9 Music: why does a violin sound different from a flute at the same note? Strings, pipes and harmonics, first look (M6 is the home of musical acoustics). 10 Colour and light: why is the sky blue and the sunset red? Scattering, rainbows and the screen of your phone. 11 Weather at home: why do clouds form and why does the pressure drop before rain? Humidity, dew point, lapse rate and fronts. 12 Safety: why do helmets and crumple zones save lives? Impulse, crash times and the physics of falls.

**Experiments.** Home labs, many done in pairs or groups: a sprint timed with the phyphox acoustic stopwatch between two phones; jump height and take-off power from the phone's accelerometer (phyphox) held at the waist; the bounce height of balls recorded by the sound of each bounce (phyphox "inelastic collision" experiment); the curve of a spinning beach ball filmed with a phone and tracked frame by frame; a bicycle's stability tested by pushing it riderless at several speeds; egg cooking times for small and large eggs and the cooling of a cup of tea with a kitchen thermometer, fitted to Newton's law of cooling; the speed of light from the spacing of melted spots on a bar of chocolate in a microwave oven, with the turntable removed; the boiling point of water at home and, when a reader travels, in the mountains; capillary rise in straws of different sizes; guitar string frequencies from the phyphox audio spectrum as the tension changes, with the tension set by a kitchen scale; a bottle organ tuned with water; a rainbow made with a glass of water or a garden hose and its angle measured; a cloud in a plastic bottle; a home weather station with an ESP32 and a BME280 sensor (temperature, humidity, pressure) whose data a group of readers compare across cities; heart rate and breathing rate with the phone camera and the accelerometer; a crumple test with an egg in boxes dropped from a fixed height. Real data: weather records for the reader's city from NOAA's Global Historical Climatology Network; world-record progression in athletics from public records.

**Simulations.** `kick`: integrates a ball with drag and the Magnus force; check: the no-drag parabola and the measured range of a thrown ball. `cook`: heat diffusion into a sphere; check: the analytic series solution and the L² scaling of cooking time. `string`: the wave on a string with fixed ends; check: harmonics at f_n = n v/(2L). `rainbow`: rays through a water drop; check: the primary bow at about 42 degrees and the secondary at about 51 degrees. `crash`: forces in a crash with and without a crumple zone; check: the impulse is the same and the peak force falls with the stopping time.

**Sources.** Walker, *The Flying Circus of Physics* (2nd edition, 2007); Barham, *The Science of Cooking* (2001); Cross, *Physics of Baseball and Softball* (2011).

**Lean.** The volume needs little formal mathematics. Lean boxes check the projectile range without drag, the scaling of diffusion time with size by a change of variables, the harmonics of a string (Physlib has the wave equation in `Physlib/ClassicalMechanics/WaveEquation` and the harmonic oscillator in `Physlib/ClassicalMechanics/HarmonicOscillator`), and the ideal-gas law of the weather chapter (`Physlib/Thermodynamics/IdealGas`). Drag, the Magnus force and bicycle stability rest on measured coefficients and have little support. Units of every displayed equation are checked with the units layer of ../43-lean.md.

**Links.** Uses math3:N1 Calculus. It opens no volume in the catalogue; a reader who enjoys it goes on to M2 Oscillations and Waves, T1 Thermal Physics and B2 Energy and Environmental Physics.

### B2 Energy and Environmental Physics

```yaml
code: B2
title: Energy and Environmental Physics
slug: energy-and-environmental-physics
shelf: B
level: undergraduate
year: 2
prereqs: [T1, E1]
math3: []
pages: 380
physh: ["Energy Science & Technology", "Interdisciplinary Physics"]
status: planned
```

**Why read it.** Every debate about energy and climate is, in the end, about numbers. You learn to make those numbers yourself: how much energy a country uses, how much each source can supply, what limits each conversion, and how carbon dioxide warms the planet.

**Milestone.** The Earth's energy balance with a layer model of the greenhouse effect and the logarithmic forcing of carbon dioxide, and the physical limit of each main conversion (Carnot for heat engines, Betz for wind, Shockley-Queisser for solar cells), each applied to real data to build an energy budget for the reader's home and country.

**Chapters.** 1 Energy in numbers: how much energy does a person use? Units, flows and Sankey diagrams of a country. 2 The Earth's energy balance: why is the Earth not frozen? Radiative equilibrium, albedo and the temperature of 255 K. 3 The greenhouse effect: how does a trace gas warm the planet? Layer models, absorption bands and the forcing 5.35 ln(C/C₀) W/m². 4 Heat engines and power plants: why is a power station only 40 percent efficient? Carnot, Rankine and combined cycles. 5 Heat pumps and buildings: how can a heat pump deliver more heat than the electricity it uses? Coefficients of performance, insulation and U-values. 6 Solar energy: how much sunlight reaches a roof? The solar spectrum, photovoltaic cells and the Shockley-Queisser limit. 7 Wind and water: why can a turbine capture at most 59 percent? The Betz limit, hydropower and tides. 8 Storage: how do you keep energy for a windless night? Batteries, pumped hydro, hydrogen and their efficiencies. 9 Nuclear energy, first look: why does fission release so much energy? Binding energy, fission and fusion (B9 is the home). 10 The electric grid: why must supply match demand every second? AC power, grid frequency and inertia. 11 Transport: how much energy does it take to move a car, a train or a plane? Drag, rolling resistance and efficiency. 12 Pollution and its spread: where does smoke go? Diffusion, plumes and particulate matter. 13 Scenarios: can a country run on renewables? Energy budgets with real data and their limits.

**Experiments.** Home labs: the current-voltage curve of a small solar panel measured with an Arduino and a set of resistors, giving the fill factor and the efficiency; the efficiency of an electric kettle with a plug-in power meter and a thermometer; the coefficient of performance of a fridge from its power use and the heat it removes from a known mass of water; the heat loss of a cool box measured by the melting of ice; the temperature of the clear sky measured with an infrared thermometer, which shows the downwelling infrared radiation of the greenhouse effect; the frequency of the electric grid recorded over a day from a low-voltage AC adapter and an Arduino, with the dips when demand jumps; particulate matter measured with a low-cost sensor near a road and in a park. Real data: the Keeling curve of carbon dioxide at Mauna Loa (NOAA Global Monitoring Laboratory); the Energy Institute Statistical Review of World Energy; Our World in Data energy datasets; the ASTM G173 reference solar spectrum; national grid data published by transmission operators.

**Simulations.** `balance`: a zero-dimensional energy-balance model with layers; check: 255 K with no atmosphere and the warming of a single grey layer, 2^(1/4) times larger. `pv`: the Shockley-Queisser limit; check: a maximum near 33 percent for a band gap near 1.34 eV. `betz`: actuator-disk theory; check: the maximum power coefficient 16/27. `house`: the heat loss and heat-pump demand of a house over a year; check: the energy balance closes for each month. `grid`: the swing equation for a small grid; check: the frequency drop after losing a generator against the analytic inertia formula.

**Sources.** MacKay, *Sustainable Energy: Without the Hot Air* (2009); Andrews and Jelley, *Energy Science: Principles, Technologies, and Impacts* (3rd edition, 2017); Pierrehumbert, *Principles of Planetary Climate* (2010), chapters 3 and 4.

**Lean.** Lean boxes check the radiative-equilibrium temperature and the layer model as linear algebra, the Carnot bound from the entropy inequality (Physlib's `Physlib/Thermodynamics` has temperature and the ideal gas but no Carnot cycle yet, so the box states the inequality as a hypothesis), the Betz limit as a maximisation, and the Stefan-Boltzmann law from Planck's law (`Physlib/QuantumMechanics/Blackbody/PlancksLaw.lean`). The forcing formula and the solar-cell model rest on fitted and measured quantities. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N4 Ordinary Differential Equations and math3:C5 Data Analysis. Opens B6 Atmosphere, Ocean and Climate Physics and B9 Nuclear Energy and Radiation.

### B3 Biological Physics

```yaml
code: B3
title: Biological Physics
slug: biological-physics
shelf: B
level: undergraduate
year: 3
prereqs: [T2]
math3: [math3:P1]
pages: 420
physh: ["Physics of Living Systems", "Polymers & Soft Matter"]
status: planned
```

**Why read it.** A cell is a small, warm, wet machine that works in a world where thermal noise is as strong as its own forces. You learn the physics of that world: diffusion, low Reynolds number, entropic forces and molecular machines, and you see why a physicist's estimates explain so much of biology.

**Milestone.** The physics of life at small scales, measured and modelled: the diffusion constant and Boltzmann's constant from Brownian motion in milk, the worm-like chain fitted to published DNA stretching data, and the Hodgkin-Huxley model of the nerve impulse solved and compared with the 1952 squid-axon data.

**Chapters.** 1 The numbers of biology: how big, how fast, how many? Sizes, energies and times in a cell, with kT as the unit. 2 Diffusion and random walks: how does a molecule find its target? Fick's law, the Einstein relation and Perrin's experiment. 3 Life at low Reynolds number: how does a bacterium swim? Stokes flow and Purcell's scallop theorem recalled (M5), flagella and swimming strategies. 4 Entropy and free energy in the cell: why do molecules self-assemble? Free energy, the Boltzmann distribution and entropic forces. 5 Chemical forces: what drives osmosis? Chemical potential, osmotic pressure and the Donnan equilibrium. 6 Polymers and DNA: why does DNA resist stretching? The freely jointed and worm-like chains and the force-extension curve. 7 Membranes: why are cells round? Bending energy, lipid bilayers and vesicles. 8 Electrostatics in water: why are charges screened in a cell? Debye-Hückel theory and its biological scale. 9 Molecular machines: how does kinesin walk? Brownian ratchets, steps of 8 nm and the force-velocity relation. 10 The nerve impulse: how does a signal travel along an axon? The cable equation and the Hodgkin-Huxley model. 11 Sensing at the limit: how few photons can you see? Rod cells, photon counting and the Berg-Purcell limit on chemical sensing. 12 Gene circuits and noise: why do identical cells behave differently? Stochastic gene expression and simple circuits. 13 Patterns in biology: how does a leopard get its spots? Turing patterns and morphogen gradients.

**Experiments.** Home labs: Brownian motion of fat droplets in diluted milk filmed through a clip-on phone microscope lens, tracked and fitted to give the diffusion constant and an estimate of Boltzmann's constant; osmosis in potato slices in salt solutions, weighed on a kitchen scale; a toy swimmer in corn syrup to show that reciprocal strokes go nowhere; the electrical activity of the reader's own muscles or heart recorded with an AD8232 or EMG module and an Arduino powered only by a battery or laptop on battery; diffusion of food colouring in gelatin photographed over days. Historic data: Perrin's Brownian motion data (1909); Hodgkin and Huxley's squid-axon measurements (1952); the DNA stretching data of Smith, Finzi and Bustamante (1992 and 1996) with the Marko-Siggia worm-like chain formula (1995); Berg and Brown's tracking of swimming E. coli (1972); the kinesin steps of Svoboda, Schmidt, Schnapp and Block (1993).

**Simulations.** `walk`: random walks and diffusion; check: ⟨x²⟩ = 2Dt in one dimension and the Gaussian limit. `track`: particle tracking from video frames; check: recovers the diffusion constant of simulated movies. `wlc`: a Monte Carlo worm-like chain under tension; check: the Marko-Siggia interpolation formula. `hh`: the Hodgkin-Huxley equations; check: the threshold, the shape of the action potential and the conduction speed against the 1952 values. `turing`: a reaction-diffusion system; check: the wavelength of the pattern against linear stability analysis.

**Sources.** Nelson, *Biological Physics: Energy, Information, Life* (2004); Phillips, Kondev, Theriot and Garcia, *Physical Biology of the Cell* (2nd edition, 2012); Bialek, *Biophysics: Searching for Principles* (2012).

**Lean.** Little support for the biology. Lean boxes check the diffusion kernel as a solution of the heat equation, the Einstein relation from the Boltzmann distribution (Physlib has Boltzmann's constant and the canonical ensemble in `Physlib/StatisticalMechanics`), the mean-square extension of a freely jointed chain, and the linear stability step of the Turing analysis. The Hodgkin-Huxley model and molecular motors rest on fitted rate functions, and Mathlib and Physlib have no models of them. Units are checked as in ../43-lean.md.

**Links.** Uses math3:P1 Probability, math3:P4 Stochastic Processes and math3:C23 Mathematical Biology. Opens B8 Molecular and Cellular Biophysics.

### B4 Geophysics

```yaml
code: B4
title: Geophysics
slug: geophysics
shelf: B
level: undergraduate
year: 4
prereqs: [M5, E4]
math3: [math3:N9]
pages: 420
physh: ["Interdisciplinary Physics", "Fluid Dynamics"]
status: planned
```

**Why read it.** No one has been deeper than about 12 km into the Earth, yet geophysicists know that it has a liquid iron outer core and a solid inner core. You learn how physics finds this out: from earthquakes, gravity, magnetism and heat, using the same public data that geophysicists use.

**Milestone.** An earthquake located by the reader from arrival times in real seismograms, travel-time curves built from global data that reveal the shadow zone of the core, and a model of the Earth's density that fits its mass and moment of inertia.

**Chapters.** 1 The shape and gravity of the Earth: why is the Earth not a sphere? The geoid, rotation and gravity anomalies. 2 Isostasy: why do mountains have roots? Airy and Pratt models and post-glacial rebound. 3 Seismic waves: what kinds of waves cross the Earth? P, S and surface waves, recalled from M7 and applied to the Earth. 4 Earthquakes: what happens on a fault? Elastic rebound, magnitude, energy and the Gutenberg-Richter law. 5 Locating earthquakes: how do you find where an earthquake started? Arrival times, grid search and uncertainty. 6 The Earth's interior: how did seismologists find the core? Travel-time curves, the shadow zone (Oldham, Gutenberg, Lehmann) and PREM. 7 Plate tectonics: how fast do continents move? Magnetic stripes, GPS velocities and plate motions on a sphere. 8 Heat flow: why is the ocean floor deeper where it is older? Conduction, the cooling half-space and mantle convection. 9 Geomagnetism: where does the Earth's field come from? The dipole, secular variation, reversals and the geodynamo, first look. 10 Electrical and electromagnetic methods: how do you see water and ores underground? Resistivity and induction surveys. 11 Exploration geophysics: how do you image the ground with sound? Reflection seismology and migration. 12 Tsunamis and hazards: why did a tsunami cross the Pacific in 2025? Shallow-water waves recalled from M10, warnings and risk.

**Experiments.** Home labs: a phone seismometer (phyphox accelerometer on the floor) that records footsteps and a dropped weight, and two phones at different distances that give the speed of waves in the floor; gravity measured with a pendulum and the phone's timer to four digits, and its change with latitude compared with readers in other countries; the Earth's magnetic field and its declination with the phone magnetometer, compared with the NOAA World Magnetic Model; isostasy with wooden blocks floating in water; a model of reflection seismology with a loudspeaker, a microphone and layers of material. Real and historic data: the USGS earthquake catalogue (ComCat) for the Gutenberg-Richter law and for the Kamchatka earthquake of Mw 8.8 on 29 July 2025, the largest since Tohoku in 2011; seismograms from the IRIS and EarthScope data services and from the Raspberry Shake citizen network; the 2023 Kahramanmaraş (Turkey) earthquake of Mw 7.8; the PREM model (Dziewonski and Anderson, 1981); GRACE gravity data; INTERMAGNET geomagnetic observatory records.

**Simulations.** `locate`: locates an earthquake by grid search; check: recovers synthetic sources and gives error ellipses that cover the truth. `raytrace`: rays through a spherically layered Earth; check: the P-wave shadow zone between about 104 and 140 degrees for PREM. `earthmodel`: integrates density from the centre; check: the Earth's mass and its moment of inertia factor of 0.3307. `gutenberg`: fits the Gutenberg-Richter law with the maximum-likelihood b-value; check: b near 1 for global catalogues and recovery of b on synthetic catalogues. `halfspace`: the cooling of oceanic lithosphere; check: seafloor depth grows as the square root of age, against the analytic solution.

**Sources.** Lowrie, *Fundamentals of Geophysics* (2nd edition, 2007); Stein and Wysession, *An Introduction to Seismology, Earthquakes, and Earth Structure* (2003); Turcotte and Schubert, *Geodynamics* (3rd edition, 2014).

**Lean.** Little support. Geophysics has no formal library in Mathlib or Physlib: the Earth's structure is inferred from data, not proved. Lean boxes check the travel-time algebra of a layered flat Earth, Snell's law for rays, the error-function solution of the cooling half-space as a solution of the heat equation, and the moment of inertia of a layered sphere. Physlib's wave equation (`Physlib/ClassicalMechanics/WaveEquation`) supports chapter 3. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N9 Partial Differential Equations and math3:C20 Mathematics of the Earth and the Sky. Opens B10 Seismology and the Deep Earth.

## Graduate

### B5 Medical Physics

```yaml
code: B5
title: Medical Physics
slug: medical-physics
shelf: B
level: graduate
prereqs: [H1, E3]
math3: [math3:N8]
pages: 420
physh: ["Interdisciplinary Physics", "Physics of Living Systems", "Nuclear Physics", "Accelerators & Beams"]
status: planned
state: 2026-12
```

**Why read it.** A hospital is full of physics: X-ray tubes, accelerators, superconducting magnets, positron emitters and ultrasound probes. You learn how each one makes an image or a dose, how the images are reconstructed by mathematics, and how physicists keep the dose to the patient safe.

**Milestone.** The reader reconstructs images from raw data in the three main modalities (a CT slice by filtered back-projection, an MRI image from k-space, a PET image by MLEM) and plans a simple proton treatment whose Bragg peak sits on a target, with stopping powers checked against the NIST PSTAR tables.

**Chapters.** 1 Radiation meets matter: why do X-rays pass through skin but not bone? Photoelectric effect, Compton scattering and pair production, with attenuation coefficients. 2 Charged particles in tissue: why do protons stop at a fixed depth? The Bethe-Bloch formula, range and the Bragg peak. 3 Dosimetry: how much radiation did the patient get? Absorbed dose, kerma, ionisation chambers and cavity theory. 4 Radiobiology: why is a treatment split into many small doses? The linear-quadratic model and fractionation. 5 X-ray imaging: what sets the contrast and the noise of a radiograph? The X-ray tube, spectra, detectors and the detective quantum efficiency. 6 Computed tomography: how do you rebuild a slice from projections? The Radon transform, the central slice theorem and filtered back-projection. 7 Ultrasound imaging: how does an echo become an image? Pulse-echo imaging, beamforming and Doppler flow (the wave physics is homed in M6). 8 Nuclear medicine: how do you image a tracer? Gamma cameras, SPECT, positron annihilation and PET. 9 Iterative reconstruction: why do modern scanners not use back-projection alone? MLEM, OSEM and noise. 10 Magnetic resonance: how do protons in water make an image? The Bloch equations, relaxation times T1 and T2, and spin echoes. 11 MRI encoding: what is k-space? Gradients, Fourier encoding, sequences and fast imaging. 12 Radiotherapy with photons: how do you shape a dose to a tumour? Linacs, multileaf collimators and treatment planning. 13 Proton and ion therapy: when are protons better than photons? Range uncertainty, pencil-beam scanning and FLASH. 14 Safety and quality: how do you protect patients and staff? Dose limits, shielding and quality assurance.

**Experiments.** Bench measurements: attenuation of gamma rays from a check source or of light in layers of tinted film, fitted to an exponential; a table-top optical CT made with a phone camera, a turntable and a translucent object in water, reconstructed by the reader's own back-projection code; an ultrasound range finder (HC-SR04 and an Arduino) used to make a one-dimensional echo image of objects in water; nuclear magnetic resonance in the Earth's field or with a teaching NMR kit where one is available. Real data: the fastMRI raw k-space data (NYU Langone and Meta AI); CT and PET studies from The Cancer Imaging Archive (TCIA); photon attenuation coefficients from NIST XCOM; proton and electron stopping powers from NIST PSTAR and ESTAR.

**Simulations.** `radon`: forward and inverse Radon transform; check: reconstructs the Shepp-Logan phantom, and the error falls as the number of angles grows. `bloch`: integrates the Bloch equations; check: free precession at the Larmor frequency, T1 recovery, T2 decay and a spin echo. `kspace`: images from k-space data; check: a phantom is recovered by the inverse FFT, and undersampling gives the predicted aliasing. `mlem`: MLEM reconstruction for PET; check: the likelihood rises at each iteration, and a phantom is recovered. `bragg`: proton depth-dose from the Bethe-Bloch formula; check: CSDA ranges in water within a few percent of NIST PSTAR. `photonmc`: a Monte Carlo of photon transport in water; check: narrow-beam attenuation against NIST XCOM.

**Recent research.** The Iseult whole-body MRI scanner at 11.7 T, at NeuroSpin in France, gave its first in vivo images of the human brain in 2024 (Boulant and coauthors, Nature Methods, 2024). FLASH radiotherapy gives the dose at ultra-high dose rates, and animal studies have reported less damage to normal tissue at the same tumour control; the FAST-01 trial was the first in human of proton FLASH, with 8 Gy at a dose rate of at least 40 Gy/s to bone metastases in ten patients (Mascia and coauthors, JAMA Oncology, published online in 2022). Deep-learning reconstruction of undersampled MRI has public benchmarks in the fastMRI challenge. The chapter states what is open: the biological mechanism of the FLASH effect, and how to certify learned reconstructions for clinical use.

**Sources.** Bushberg, Seibert, Leidholdt and Boone, *The Essential Physics of Medical Imaging* (3rd edition, 2012); Khan and Gibbons, *Khan's The Physics of Radiation Therapy* (5th edition, 2014); Kak and Slaney, *Principles of Computerized Tomographic Imaging* (1988).

**Lean.** Little support, for two reasons: medical physics rests on measured cross sections and dose data, and the key transform of tomography, the Radon transform, is not in Mathlib. Lean boxes check what Mathlib does give: the Fourier transform and its inversion (`Mathlib/Analysis/Fourier/FourierTransform.lean` and `Inversion.lean`) for MRI encoding, the solution of the linear Bloch equations as a linear ODE, the exponential attenuation law, and the property that the MLEM step keeps counts nonnegative. The central slice theorem is stated with the Radon transform as a definition in the box and is marked as not yet in Mathlib. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N8 Fourier Analysis, math3:N40 Inverse Problems and math3:C6 Signal Processing. It opens no volume in the catalogue.

### B6 Atmosphere, Ocean and Climate Physics

```yaml
code: B6
title: Atmosphere, Ocean and Climate Physics
slug: atmosphere-ocean-and-climate-physics
shelf: B
level: graduate
prereqs: [M5, B2]
math3: []
pages: 450
physh: ["Fluid Dynamics", "Interdisciplinary Physics"]
status: planned
state: 2026-12
```

**Why read it.** Weather and climate are fluid dynamics on a rotating sphere, driven by sunlight and shaped by water. You learn the physics of the atmosphere and ocean, from radiation and convection to geostrophic flow and Rossby waves, and you learn how physicists estimate how much the planet will warm.

**Milestone.** A one-dimensional radiative-convective model in the style of Manabe and Wetherald (1967) gives the warming for doubled carbon dioxide with and without feedbacks, and the reader compares the result with the IPCC AR6 assessment of equilibrium climate sensitivity (best estimate 3 °C, likely range 2.5 to 4 °C), using ERA5 and satellite data to test each step.

**Chapters.** 1 The atmosphere at rest: why does air get colder with height? Hydrostatic balance, the lapse rate and potential temperature. 2 Radiation: how does the atmosphere absorb and emit? Line spectra, the radiative transfer equation and the emission height. 3 Convection and moisture: why do thunderstorms form? Moist adiabats, the Clausius-Clapeyron relation and convective instability. 4 Radiative-convective equilibrium: what sets the temperature of the surface? The Manabe-Wetherald model and climate sensitivity. 5 Rotating fluids: why does wind blow along the isobars? The Coriolis force recalled from M1, geostrophic and thermal wind balance. 6 The general circulation: why are there deserts at 30 degrees? Hadley cells, jets and the eddy-driven circulation. 7 Waves in the atmosphere: why do weather systems move east? Rossby waves, gravity waves and baroclinic instability. 8 The ocean circulation: why is Europe warmer than Labrador? Ekman transport, Sverdrup balance, western boundary currents and the overturning circulation. 9 Clouds and aerosols: why are clouds the largest uncertainty? Cloud radiative effects and aerosol-cloud interactions. 10 The carbon cycle: where does emitted carbon dioxide go? Ocean uptake, the land sink and the airborne fraction. 11 Feedbacks and sensitivity: how much warming per doubling? Water vapour, lapse rate, albedo and cloud feedbacks, and the AR6 assessment. 12 Past climates: what caused the ice ages? Milankovitch cycles and ice-core records. 13 Observing the climate: how do physicists know that the planet is warming? Thermometers, satellites, reanalyses, Argo floats and the energy imbalance.

**Experiments.** Bench measurements: a rotating tank on a record player or lazy Susan with dye, showing Taylor columns and the transition from Hadley flow to baroclinic eddies as the rotation rate grows; infrared absorption of carbon dioxide in a tube measured with a thermal camera or thermopile; a cloud chamber for condensation. Real data: ERA5 reanalysis from the Copernicus Climate Data Store; NOAA radiosonde profiles for lapse rates; CERES EBAF top-of-atmosphere fluxes; Argo float profiles of ocean temperature and salinity; HadCRUT5 and GISTEMP surface temperatures; the NOAA Global Monitoring Laboratory carbon dioxide record; the Vostok and EPICA ice-core records; spectral line data from HITRAN.

**Simulations.** `rce`: a single-column radiative-convective model with a grey or band radiation scheme; check: the pure radiative profile against the analytic grey solution, and the response to doubled carbon dioxide against the logarithmic forcing. `rossby`: the barotropic vorticity equation on a beta plane; check: Rossby wave speeds against the dispersion relation. `ekman`: the Ekman spiral; check: the analytic solution and the net transport 90 degrees to the wind. `stommel`: the Stommel two-box model of the overturning; check: the two stable states and the hysteresis loop. `milank`: insolation from orbital elements; check: the 65 degree north summer insolation of published orbital solutions.

**Recent research.** The IPCC Sixth Assessment Report (AR6) Working Group I report (2021) assessed the warming of 2011 to 2020 at 1.09 °C above 1850 to 1900 and the equilibrium climate sensitivity as likely 2.5 to 4 °C, very likely 2 to 5 °C, with a best estimate of 3 °C. The Working Group II and III reports followed in 2022 and the Synthesis Report in March 2023. The Seventh Assessment cycle (AR7) is under way: as of December 2026 there are no agreed approval dates for the Working Group reports; the plans under discussion put the Working Group approvals in 2028, with a Special Report on Climate Change and Cities planned for March 2027 and the Synthesis Report by late 2029. The Copernicus Climate Change Service found that 2024 was the warmest year in the ERA5 record and the first calendar year more than 1.5 °C above the 1850 to 1900 level. Machine-learning weather models now compete with physics-based ones in medium-range forecasts: GraphCast (Lam and coauthors, Science, 2023), GenCast (Price and coauthors, Nature, 2024), and ECMWF's AIFS, which became operational on 25 February 2025, with its ensemble version on 1 July 2025. Manabe and Hasselmann shared half of the 2021 Nobel Prize in Physics for climate modelling. The chapter states what is open: the cloud feedback, the pattern effect, and how far learned models can be trusted outside their training climate.

**Sources.** Vallis, *Atmospheric and Oceanic Fluid Dynamics* (2nd edition, 2017); Pierrehumbert, *Principles of Planetary Climate* (2010); Hartmann, *Global Physical Climatology* (2nd edition, 2016); IPCC, *Climate Change 2021: The Physical Science Basis*, Working Group I contribution to AR6 (2021).

**Lean.** Partial support. Physlib's `Physlib/FluidDynamics` has the continuity equation, incompressible flow, the Euler and Navier-Stokes momentum equations and body forces, which the boxes use to state the primitive equations before the hydrostatic and Boussinesq approximations. Lean boxes check geostrophic balance as a linear solve, the Rossby wave dispersion relation from the linearised vorticity equation, the Ekman spiral as the solution of a linear ODE, the dry adiabat from the ideal-gas law (`Physlib/Thermodynamics/IdealGas`), and the two equilibria of the Stommel model. Radiative transfer with real spectra and cloud physics rest on data and parameterisations and have no formal support. Units are checked as in ../43-lean.md.

**Links.** Uses math3:C44 Geophysical Fluid Dynamics, math3:N9 Partial Differential Equations and math3:N10 Dynamical Systems. Opens B11 Climate Dynamics and Earth System Models.

### B7 Chemical Physics

```yaml
code: B7
title: Chemical Physics
slug: chemical-physics
shelf: B
level: graduate
prereqs: [Q4, T2]
math3: []
pages: 420
physh: ["Atomic, Molecular & Optical", "Statistical Physics & Thermodynamics", "Interdisciplinary Physics"]
status: planned
state: 2026-12
```

**Why read it.** Chemistry is quantum mechanics and statistical mechanics applied to molecules. You learn how to compute a molecule's energy and shape, how spectra reveal its motion, and how the rate of a reaction follows from the shape of an energy surface and the jiggling of its surroundings.

**Milestone.** From the Schrödinger equation to a reaction rate: the reader's Hartree-Fock code gives the energy of H₂ in a minimal basis (−1.1167 hartree at 1.4 bohr in STO-3G, as in Szabo and Ostlund), a potential energy surface gives a vibrational frequency compared with the measured H₂ fundamental of 4161 cm⁻¹, and transition state theory and Kramers' theory give rates that match a molecular dynamics simulation.

**Chapters.** 1 The Born-Oppenheimer approximation: why can nuclei be treated as slow? Separation of electronic and nuclear motion, and potential energy surfaces. 2 Molecular orbitals: why does H₂ bond and He₂ not? LCAO, the variational principle and simple Hückel theory. 3 Hartree-Fock: how do you compute a many-electron molecule? The self-consistent field, basis sets and the Roothaan equations. 4 Electron correlation: what does Hartree-Fock miss? Configuration interaction, perturbation theory and coupled cluster, first look. 5 Density functional theory: how can the density replace the wave function? Hohenberg-Kohn, Kohn-Sham and exchange-correlation functionals. 6 Rotational and vibrational spectra: what do infrared and microwave spectra tell you? Rigid rotors, anharmonic oscillators and selection rules. 7 Electronic spectra and photochemistry: why are molecules coloured? Franck-Condon factors, fluorescence and conical intersections. 8 Thermochemistry: how do you get a reaction energy from first principles? Partition functions of molecules and equilibrium constants. 9 Transition state theory: how fast does a reaction go? Activated complexes, the Eyring equation and tunnelling corrections. 10 Reactions in solution: how does friction change a rate? Kramers' theory and the turnover. 11 Electron transfer: why are some fast reactions slower when they release more energy? Marcus theory and the inverted region. 12 Molecular dynamics: how do you simulate a liquid? Force fields, integrators, thermostats and free energy methods. 13 Ultrafast chemistry: can you watch a bond break? Femtosecond pump-probe spectroscopy (Zewail, Nobel Prize in Chemistry 1999) and attosecond pulses.

**Experiments.** Bench measurements: the absorption spectrum of a dye with a phone spectrometer (a diffraction grating and a phone camera), compared with a particle-in-a-box model of conjugated chains; the temperature dependence of a clock reaction rate in a water bath, fitted to the Arrhenius law; fluorescence of tonic water (quinine) under ultraviolet light and its quenching by salt. Real data: infrared spectra and thermochemistry from the NIST Chemistry WebBook; computed and measured molecular properties from the NIST Computational Chemistry Comparison and Benchmark Database (CCCBDB); line lists from HITRAN.

**Simulations.** `hf`: a restricted Hartree-Fock program with Gaussian basis sets; check: the STO-3G energy of H₂ at 1.4 bohr of −1.1167 hartree. `pes`: the H₂ potential curve and its vibrational levels from a one-dimensional Schrödinger solver; check: the harmonic limit and the fundamental against 4161 cm⁻¹. `md`: Lennard-Jones molecular dynamics with a velocity Verlet integrator; check: energy conservation and the radial distribution function of a reference argon liquid. `kramers`: Langevin dynamics over a barrier; check: the rate in the high-friction limit against Kramers' formula. `marcus`: electron-transfer rates; check: the inverted parabola of Marcus theory.

**Recent research.** The 2023 Nobel Prize in Physics went to Agostini, Krausz and L'Huillier for attosecond pulses of light, which now follow electrons in molecules. Machine-learned interatomic potentials trained on quantum chemistry data are now common in molecular dynamics, and the chapter treats them as fits that must be validated against the reference method. The chapter states what is open: the exchange-correlation functional, accurate methods for strongly correlated molecules, and nonadiabatic dynamics in large systems.

**Sources.** Szabo and Ostlund, *Modern Quantum Chemistry* (1982); Levine, *Quantum Chemistry* (7th edition, 2014); Frenkel and Smit, *Understanding Molecular Simulation* (2nd edition, 2002).

**Lean.** Partial support. Physlib's `Physlib/QuantumMechanics` (hydrogen atom and harmonic oscillator) supports the opening chapters, and `Physlib/StatisticalMechanics/CanonicalEnsemble` supports the partition functions of chapter 8. Lean boxes check the variational principle for a Hermitian matrix (the Rayleigh quotient bounds the lowest eigenvalue), the secular determinant of the two-orbital Hückel problem, the Eyring rate as a ratio of partition functions, and the conservation of energy by the exact flow that velocity Verlet approximates. Basis-set integrals and functionals are numerical and are not formalised. Units are checked as in ../43-lean.md.

**Links.** Uses math3:A2 Advanced Linear Algebra, math3:C3 Numerical Linear Algebra and math3:C19 Statistical Mechanics. It opens no volume in the catalogue.

### B8 Molecular and Cellular Biophysics

```yaml
code: B8
title: Molecular and Cellular Biophysics
slug: molecular-and-cellular-biophysics
shelf: B
level: graduate
prereqs: [B3, C4]
math3: []
pages: 420
physh: ["Physics of Living Systems", "Polymers & Soft Matter", "Interdisciplinary Physics"]
status: planned
state: 2026-12
```

**Why read it.** Since the 1990s physicists have been able to pull on a single protein, watch a single motor step and count single molecules in a living cell. You learn the physics behind these measurements and what they show about how proteins fold, how motors work and why cells are noisy.

**Milestone.** Free energies and motor steps from single-molecule data: the reader recovers a folding free energy from nonequilibrium pulling data with the Jarzynski equality and the Crooks theorem, extracts step sizes from motor traces with a step-finding algorithm, and predicts the noise of gene expression that is measured in single cells.

**Chapters.** 1 Single-molecule tools: how do you hold one molecule? Optical tweezers, magnetic tweezers and atomic force microscopy. 2 Fluorescence at the single-molecule level: how do you see one molecule? FRET, photobleaching steps and super-resolution microscopy. 3 Protein folding: how does a chain find its shape? Energy landscapes, two-state kinetics and Levinthal's paradox. 4 Structure from physics: how do you see the atoms of a protein? X-ray crystallography, cryo-electron microscopy and learned structure prediction. 5 Fluctuation theorems: how do you get equilibrium free energies from nonequilibrium work? Jarzynski and Crooks, with RNA hairpin data. 6 Molecular motors: how does myosin pull and kinesin walk? Mechanochemical cycles, stall forces and efficiency. 7 The cytoskeleton: why is a cell stiff? Semiflexible polymers, actin networks and treadmilling. 8 Membranes and channels: how does an ion channel choose its ion? Gating, selectivity and single-channel recordings. 9 Phase separation in cells: why do some organelles have no membrane? Biomolecular condensates and Flory-Huggins theory. 10 Noise in gene expression: why are identical cells different? Intrinsic and extrinsic noise and the telegraph model. 11 Signalling and sensing: how does a bacterium follow sugar? Chemotaxis, adaptation and the limits of sensing. 12 Mechanics of cells: how does a cell feel its surroundings? Adhesion, traction forces and mechanosensing. 13 Energy and information in the cell: what does it cost to compute in a cell? Proofreading, the cost of accuracy and the thermodynamics of sensing.

**Experiments.** Bench measurements: an optical tweezers kit, where available, calibrated from the power spectrum of a trapped bead; a home stretch test of a rubber band and a polymer gel for entropic elasticity; fluorescence photobleaching steps observed in public single-molecule movies. Real and historic data: the Protein Data Bank (PDB) and the Electron Microscopy Data Bank (EMDB); the AlphaFold Protein Structure Database; the RNA hairpin pulling data of Liphardt and coauthors (2002) and the Crooks test of Collin and coauthors (2005); the kinesin steps of Svoboda and coauthors (1993); the dual-reporter gene noise of Elowitz, Levine, Siggia and Swain (2002); BioNumbers for cell-scale constants.

**Simulations.** `jarzynski`: Langevin pulling of a two-state molecule; check: the Jarzynski estimate converges to the known free energy, and the forward and reverse work distributions cross at ΔG. `steps`: a step-finding algorithm for noisy traces; check: recovers 8 nm steps in synthetic kinesin traces. `gillespie`: the Gillespie algorithm for gene expression; check: the Fano factor of the telegraph model against its analytic value. `chemotaxis`: a run-and-tumble swimmer with adaptation; check: the drift velocity against linear response theory. `flory`: Flory-Huggins free energy and phase diagram; check: the critical point χ_c = (1/√N_A + 1/√N_B)²/2, which tends to 1/2 for a long polymer in a small-molecule solvent.

**Recent research.** Cryo-electron microscopy, recognised by the 2017 Nobel Prize in Chemistry, now gives near-atomic structures of large complexes. AlphaFold2 (Jumper and coauthors, Nature, 2021) predicts protein structures with accuracy close to experiment for many proteins, and the 2024 Nobel Prize in Chemistry went to Baker for computational protein design and to Hassabis and Jumper for protein structure prediction. Biomolecular condensates became a major field after Brangwynne and coauthors showed in 2009 that P granules behave as liquid droplets. The chapter states what is open: how condensates are regulated, how motors coordinate, and what learned structure prediction says about dynamics.

**Sources.** Phillips, Kondev, Theriot and Garcia, *Physical Biology of the Cell* (2nd edition, 2012); Howard, *Mechanics of Motor Proteins and the Cytoskeleton* (2001); Dill and Bromberg, *Molecular Driving Forces* (2nd edition, 2010).

**Lean.** Little support, because molecular biophysics rests on measured structures and fitted kinetic models that no library formalises. Lean boxes check the Jarzynski equality for a finite two-state Markov process, Jensen's inequality giving the second law ⟨W⟩ ≥ ΔF, the stationary mean and variance of the telegraph model, and the spinodal and critical point of the Flory-Huggins free energy. Units are checked as in ../43-lean.md.

**Links.** Uses math3:P4 Stochastic Processes, math3:P6 Stochastic Calculus and math3:C23 Mathematical Biology. Opens B12 Physics of the Brain.

### B9 Nuclear Energy and Radiation

```yaml
code: B9
title: Nuclear Energy and Radiation
slug: nuclear-energy-and-radiation
shelf: B
level: graduate
prereqs: [H1, B2]
math3: []
pages: 380
physh: ["Energy Science & Technology", "Nuclear Physics", "Interdisciplinary Physics"]
status: planned
state: 2026-12
```

**Why read it.** Nuclear power supplies about a tenth of the world's electricity, and its risks drive much of the public debate. You learn the physics of a reactor, why it stays critical, how it is controlled, what happens when control fails, and how radiation dose is measured and judged.

**Milestone.** Criticality, kinetics, decay heat and dose computed and checked: the reader computes the critical size of a bare reactor by one-group diffusion theory and by a Monte Carlo neutron transport code, solves the point-kinetics equations for a reactivity step, and computes decay heat after shutdown compared with the Way-Wigner formula.

**Chapters.** 1 Fission: why does uranium split? The liquid-drop model, barriers, fission products and energy release. 2 Neutron cross sections: how likely is each reaction? Resonances, the 1/v law and evaluated nuclear data (ENDF). 3 The chain reaction: what makes a reactor critical? The multiplication factor and the four-factor formula. 4 Neutron diffusion: how big must a reactor be? One-group and two-group diffusion and the buckling. 5 Neutron transport by Monte Carlo: how do you compute k exactly? Random walks of neutrons and the power iteration. 6 Reactor kinetics: why can a reactor be controlled at all? Delayed neutrons and the point-kinetics equations. 7 Feedback and safety: why does a hotter reactor slow down? Temperature coefficients, void coefficients and stability. 8 Heat removal: what limits the power of a reactor? Heat transfer, boiling and decay heat. 9 Reactor types: what is the difference between a PWR, a BWR, a fast reactor and a small modular reactor? Designs and fuel cycles. 10 Accidents: what went wrong at Chernobyl in 1986 and Fukushima in 2011? The physics of each accident. 11 Waste and the fuel cycle: what happens to spent fuel? Radioactivity over time, reprocessing and geological disposal. 12 Dosimetry and radiation protection: how dangerous is a dose? Absorbed, equivalent and effective dose, background radiation and the debate on low doses. 13 Natural reactors and other uses: how did a reactor run in Gabon two billion years ago? Oklo, isotopes for medicine and space power; fusion is recalled from E10.

**Experiments.** Bench measurements: a Geiger counter with potassium chloride salt substitute as a weak beta and gamma source, giving counting statistics and the inverse-square law; the background count rate indoors, outdoors and on a flight, compared with published dose rates; shielding of the potassium chloride source by paper, aluminium and lead foil. Real data: evaluated cross sections from ENDF/B-VIII.0 (2018) through the National Nuclear Data Center; reactor data from the IAEA Power Reactor Information System (PRIS); citizen radiation measurements from Safecast; decay data from the NNDC.

**Simulations.** `diffusion`: one-group diffusion for slab, cylinder and sphere; check: the critical size against the analytic buckling. `mcn`: a Monte Carlo neutron transport code with power iteration; check: k for a bare sphere of known cross sections against diffusion theory in the large-size limit. `kinetics`: point kinetics with six delayed groups; check: the prompt jump and the stable period from the inhour equation. `decayheat`: decay heat after shutdown from a sum of exponentials; check: the Way-Wigner formula within its stated accuracy. `counts`: counting statistics; check: Poisson variance in the reader's Geiger data.

**Recent research.** The National Ignition Facility reached fusion ignition in December 2022, releasing 3.15 MJ from 2.05 MJ of laser energy, and set a record of 8.6 MJ from 2.08 MJ (a target gain of 4.13) on 7 April 2025 (the physics is homed in E10). ITER's 2024 baseline puts the start of research operation in 2034, deuterium-deuterium operation in 2035 and deuterium-tritium operation in 2039. The chapter states what is open: the safety case of new small reactor designs, the long-term behaviour of waste repositories, and the effects of low doses of radiation.

**Sources.** Lamarsh and Baratta, *Introduction to Nuclear Engineering* (3rd edition, 2001); Duderstadt and Hamilton, *Nuclear Reactor Analysis* (1976); Turner, *Atoms, Radiation, and Radiation Protection* (3rd edition, 2007).

**Lean.** Partial support. Lean boxes check the critical buckling of a bare slab and sphere as the lowest eigenvalue of the Laplacian with zero boundary values, the solution of the linear point-kinetics equations as a matrix exponential, the Bateman solution of a two-member decay chain, and the Poisson distribution of counts (`Mathlib/Probability/Distributions`). Cross sections are evaluated data and are not formalised. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N9 Partial Differential Equations, math3:C13 Monte Carlo Methods and math3:N4 Ordinary Differential Equations. It opens no volume in the catalogue.

### B14 The Physics of Computing

```yaml
code: B14
title: The Physics of Computing
slug: the-physics-of-computing
shelf: B
level: graduate
prereqs: [C5, Q5]
math3: [math3:P5]
pages: 380
physh: ["Quantum Information, Science & Technology", "Condensed Matter, Materials & Applied Physics", "Statistical Physics & Thermodynamics", "Interdisciplinary Physics"]
status: planned
state: 2026-12
```

**Why read it.** Every computation is a physical process: it moves charge, dissipates heat and takes time. You learn what physics allows and forbids, from the switching of a transistor to the cost of erasing a bit and the error rates of qubits, so that you can judge any claim about the future of computing.

**Milestone.** The physical limits of computing, from Landauer's bound to the surface-code threshold: the reader derives the energy cost of erasure (kT ln 2 per bit) and compares it with the measured value of Bérut and coauthors (2012), measures the subthreshold swing of a real MOSFET against the 60 mV per decade limit at room temperature, and simulates the surface code to find its threshold.

**Chapters.** 1 Information is physical: why does erasing a bit cost energy? Landauer's principle, Maxwell's demon and Bennett's resolution. 2 Reversible computing: can you compute without dissipating heat? Reversible gates, Bennett's construction and adiabatic logic. 3 The transistor: how does a MOSFET switch? Band bending, the inversion layer and the current-voltage curve (the device physics is homed in C5). 4 The subthreshold limit: why can a transistor not switch with less than 60 mV per decade? Boltzmann statistics and the thermionic limit. 5 Scaling: why did clock speeds stop rising around 2005? Moore's law, Dennard scaling and its end. 6 Wires and heat: why does moving data cost more than computing? Interconnect delay, RC scaling and power density. 7 Memory: how do you store a bit? DRAM, flash, magnetic memory (spintronics recalled from C17) and the memory wall. 8 Beyond CMOS: what could replace the transistor? Tunnel FETs, spintronics, photonics and neuromorphic hardware. 9 Ultimate limits: how fast can any physical system compute? The Margolus-Levitin bound, Bremermann's limit and the Bekenstein bound. 10 Communication: how many bits can a channel carry? Shannon capacity, noise and the energy per bit. 11 Qubits: what can be built as a qubit? Superconducting circuits, trapped ions, neutral atoms, spins and photons (the hardware is homed in Q13). 12 Noise in qubits: why do qubits lose their state? T1, T2, gate errors and their physical sources. 13 Error correction: how can noisy qubits compute reliably? Stabiliser codes, the surface code and the threshold theorem (the theory is homed in Q10). 14 The energy of computing: how much energy do data centres and quantum computers use? Measurements, models and limits.

**Experiments.** Bench measurements: a ring oscillator built from a 74HC04 hex inverter, whose frequency and current against supply voltage give the energy per switching event (CV²); the subthreshold current of a small MOSFET measured with an Arduino and a shunt resistor, giving the swing in mV per decade at room temperature and in a fridge; the heating of a microcontroller running a busy loop measured with a thermocouple. Real data and services: the IEEE International Roadmap for Devices and Systems (IRDS) tables; device and material data from the Materials Project; small circuits run on public cloud quantum processors, such as the IBM Quantum platform, to measure T1, T2 and the fidelity of a Bell state.

**Simulations.** `landauer`: a Langevin particle in a double well driven through an erasure protocol; check: the mean work approaches kT ln 2 for slow protocols, as in the 2012 measurement. `mosfet`: a long-channel MOSFET model; check: the subthreshold swing equals (kT/q) ln 10 times the body factor. `ringosc`: a ring oscillator from inverter models; check: the period equals 2N times the stage delay. `shannon`: channel capacity and the energy per bit; check: the Shannon limit of −1.6 dB for Eb/N0. `surface`: the surface code under independent bit-flip noise with minimum-weight perfect matching; check: a code-capacity threshold near 10.3 percent and logical error rates that fall with distance below it.

**Recent research.** The end of Dennard scaling in the mid-2000s stopped the rise of clock rates, and gains now come from parallelism and specialised hardware. Google's Willow processor showed surface-code memories below threshold in 2024, with a distance-7 code on the 105-qubit chip whose logical error rate fell by a factor Λ = 2.14 for each step in code distance (Google Quantum AI and collaborators, Nature, published 9 December 2024). The 2025 Nobel Prize in Physics went to Clarke, Devoret and Martinis for macroscopic quantum tunnelling and energy quantisation in an electric circuit, the basis of superconducting qubits. The chapter states what is open: the energy cost of error correction at scale, whether any beyond-CMOS switch can beat CMOS in energy per useful operation, and how close practical systems can come to Landauer's bound.

**Sources.** Feynman, *Feynman Lectures on Computation* (1996); Sze and Ng, *Physics of Semiconductor Devices* (3rd edition, 2007); Nielsen and Chuang, *Quantum Computation and Quantum Information* (2000); Bennett, *The Thermodynamics of Computation: A Review* (International Journal of Theoretical Physics, 1982).

**Lean.** Good support for the information side. Physlib's `Physlib/QuantumMechanics/HilbertSpaces/Qubit` defines qubits and the Hadamard, Pauli and phase gates, and the top-level `QuantumInfo` folder has channels and entropy. Mathlib has the binary entropy function (`Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean`), the Kraft inequality (`Mathlib/InformationTheory/Coding/Kraft.lean`) and Hamming distance (`Mathlib/InformationTheory/Hamming.lean`). Lean boxes check that the gates are unitary, that reversible gates are bijections, the entropy argument behind Landauer's bound for a two-state system, the stabiliser relations of the repetition code, and the subthreshold swing formula from the Boltzmann factor (`Physlib/StatisticalMechanics/BoltzmannConstant.lean`). Device models and the threshold value are numerical. Units are checked as in ../43-lean.md.

**Links.** Uses math3:P5 Information Theory, math3:C38 Quantum Computation, math3:D5 Coding Theory and math3:D14 Computational Complexity. It opens no volume in the catalogue.

## Research

### B10 Seismology and the Deep Earth

```yaml
code: B10
title: Seismology and the Deep Earth
slug: seismology-and-the-deep-earth
shelf: B
level: research
prereqs: [B4, M7, F6]
math3: []
pages: 380
physh: ["Interdisciplinary Physics", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Seismology is the main way to see inside the Earth and other planets, and earthquakes remain one of the hardest problems in physics to predict. You learn the theory and the data methods of modern seismology, from normal modes and moment tensors to tomography, ambient noise and machine-learned catalogues, up to the questions that are open in 2026.

**Milestone.** The reader builds images of the deep Earth from real waveforms: normal-mode frequencies computed for PREM and compared with spectra of a great earthquake, a moment tensor inverted from public seismograms and compared with the Global CMT solution, and a travel-time tomography of a region from catalogue picks.

**Chapters.** 1 Elastic waves in an Earth model: what does the wave equation become in a sphere? Rays, the Earth-flattening transformation and travel times. 2 Normal modes: how does the whole Earth ring after a great earthquake? Spheroidal and toroidal modes, splitting and the free oscillations. 3 The seismic source: what does a seismogram say about a fault? Moment tensors, focal mechanisms and finite faults. 4 Earthquake physics: why does a fault slip suddenly? Rate-and-state friction, stick-slip and slow earthquakes. 5 Earthquake statistics: can aftershocks be forecast? Omori's law, the ETAS model and operational forecasting. 6 Seismic tomography: how do you make a three-dimensional image of the mantle? Linearised inversion, resolution and regularisation. 7 The mantle: what are the large low-velocity provinces? Slabs, plumes and the mineral physics of the deep Earth. 8 The core: why does the inner core look different east and west? Anisotropy, differential rotation and its changes. 9 Ambient noise: how can the hum of the ocean image the crust? Cross-correlation and the Green's function. 10 Machine learning in seismology: can a network find more earthquakes than an analyst? Phase pickers, dense catalogues and their limits. 11 Planetary seismology: how was the core of Mars found? InSight and the seismology of other worlds. 12 Open problems: can earthquakes be predicted? What is known and what is not.

**Experiments.** Bench measurements: a Raspberry Shake or a home-built geophone recording local and distant earthquakes, whose records the reader compares with the USGS catalogue; a slider-spring stick-slip experiment with sandpaper on a board, pulled at constant speed, giving stick-slip cycles and their statistics. Real data: waveforms from the IRIS and EarthScope data services; the USGS ComCat catalogue; Global CMT moment tensors; the great Tohoku earthquake of 2011 and the Kamchatka earthquake of Mw 8.8 on 29 July 2025 (USGS event us6000qw60) for normal-mode spectra; the PREM model; InSight seismic data from the NASA Planetary Data System.

**Simulations.** `modes`: normal modes of a layered elastic sphere; check: frequencies of low-order modes of PREM against published tables. `mt`: moment tensor inversion from long-period waveforms; check: recovers synthetic sources, and matches the Global CMT solution for a large event. `ratestate`: a spring-block with rate-and-state friction; check: the stability boundary k_c = σ(b−a)/D_c. `etas`: simulates and fits the ETAS model; check: the fit recovers the parameters of synthetic catalogues. `tomo`: linearised travel-time tomography with damping; check: checkerboard tests recover the input pattern where the ray coverage is dense. `xcorr`: ambient-noise cross-correlation; check: recovers the Green's function between two stations in a synthetic diffuse field.

**Recent research.** Analyses of repeating earthquakes reported that the inner core began to move backward relative to the mantle around 2010 (Wang, Vidale and coauthors, Nature, June 2024), and a follow-up in Nature Geoscience in February 2025 reported changes near the inner-core surface. The InSight lander detected the core of Mars from seismic waves reflected at its boundary (Stähler and coauthors, Science, 2021). Ambient-noise tomography (Shapiro and coauthors, Science, 2005) now maps the crust without earthquakes. Deep-learning phase pickers have produced catalogues with many more small earthquakes than analyst catalogues. The Kamchatka earthquake of Mw 8.8 on 29 July 2025 was the largest since Tohoku in 2011 and sent a tsunami across the Pacific. The chapter states what is open: whether earthquakes can be predicted, the cause of inner-core anisotropy and its changes, and the composition of the large low-velocity provinces.

**Sources.** Aki and Richards, *Quantitative Seismology* (2nd edition, 2002); Dahlen and Tromp, *Theoretical Global Seismology* (1998); Shearer, *Introduction to Seismology* (3rd edition, 2019); Scholz, *The Mechanics of Earthquakes and Faulting* (3rd edition, 2019).

**Lean.** Little support. The Earth model and its properties are inferred from data, and Mathlib and Physlib have no elastodynamics in a sphere. Lean boxes check the linear stability of the spring-block model with rate-and-state friction, the eigenvalue problem of a vibrating string as a model of mode counting, the least-squares normal equations of tomography with damping, and the stationarity of the Poisson process used for background seismicity. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N40 Inverse Problems, math3:N23 Special Functions, Asymptotics and Approximation, math3:C20 Mathematics of the Earth and the Sky and math3:P4 Stochastic Processes. It opens no volume in the catalogue.

### B11 Climate Dynamics and Earth System Models

```yaml
code: B11
title: Climate Dynamics and Earth System Models
slug: climate-dynamics-and-earth-system-models
shelf: B
level: research
prereqs: [B6, F11]
math3: [math3:C10]
pages: 420
physh: ["Fluid Dynamics", "Interdisciplinary Physics", "Nonlinear Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** Climate projections come from Earth system models: some of the largest programs in science, which couple the atmosphere, ocean, ice, land and carbon. You learn how such models are built and tested, what physics sets their behaviour, where they disagree, and how their results become the assessments of the IPCC.

**Milestone.** A climate model run in Go and the AR6 attribution of warming reproduced: the reader builds a shallow-water dynamical core on the sphere that passes Williamson test case 2, couples a simple model of climate variability and response, and reproduces the main AR6 attribution result (warming since 1850 to 1900 almost all from human influence) from public CMIP6 output and observations with an optimal-fingerprint regression.

**Chapters.** 1 What an Earth system model is: what goes into a climate model? Components, coupling and resolution. 2 Dynamical cores: how do you solve fluid equations on a sphere? Grids, spectral and finite-volume methods and test cases. 3 Parameterisation: how do you represent clouds smaller than a grid box? Convection, clouds, turbulence and their tuning. 4 Stochastic climate: why does a slow ocean redden the spectrum of weather? Hasselmann's model and the fluctuation-dissipation view of climate response. 5 Climate variability: what drives El Niño? ENSO, the recharge oscillator and teleconnections. 6 The ocean overturning: can the AMOC collapse? The Stommel model, salt-advection feedback and model evidence. 7 Tipping points: which parts of the climate system can change abruptly? Bifurcations, early-warning signals and their limits. 8 Forcing and response: how much warming per tonne of carbon? Effective radiative forcing, transient response and the TCRE. 9 Detection and attribution: how do scientists know that the warming is human-caused? Optimal fingerprinting and event attribution. 10 Model intercomparison: why do models disagree? CMIP6, CMIP7 and emergent constraints. 11 Machine learning in climate science: can a learned model replace a dynamical core? Learned weather models, hybrid models and their tests. 12 From science to assessment: how does the IPCC work? The assessment cycle, the uncertainty language and the AR7 cycle.

**Experiments.** Real data: CMIP6 model output through the Earth System Grid Federation (ESGF); ERA5 reanalysis; HadCRUT5 and GISTEMP surface temperatures; CERES EBAF radiation; Argo ocean profiles; the NOAA ENSO indices; the RAPID array record of the AMOC at 26.5 degrees north; WeatherBench 2 for the evaluation of learned weather models. The reader reproduces published figures from these data and states where the reproduction differs.

**Simulations.** `swe`: a shallow-water model on the sphere; check: Williamson test case 2 (steady geostrophic flow) holds its initial state to the published error levels, and mass and energy are conserved. `hasselmann`: a stochastic energy-balance model; check: the red spectrum and the autocorrelation time C/λ of the analytic solution. `recharge`: the recharge oscillator of ENSO; check: the period of the linear oscillator against the analytic formula. `stommel`: the two-box overturning model with noise; check: the bifurcation diagram and the rise of variance and autocorrelation before the tipping point. `fingerprint`: optimal fingerprint regression; check: recovers known scaling factors from synthetic data with noise drawn from control runs.

**Recent research.** The IPCC AR6 Working Group I report (2021) concluded that it is unequivocal that human influence has warmed the atmosphere, ocean and land, and assessed the warming of 2011 to 2020 at 1.09 °C above 1850 to 1900. The Coupled Model Intercomparison Project is in its seventh phase (CMIP7), whose Fast Track experiments are under way to feed the AR7 cycle; its Rapid Evaluation Framework launched on 9 March 2026. The AR7 cycle has no agreed approval dates for the Working Group reports as of December 2026: plans under discussion put the Working Group approvals in 2028, the Special Report on Climate Change and Cities in March 2027, and the Synthesis Report by late 2029. Copernicus found 2024 to be the first calendar year more than 1.5 °C above the 1850 to 1900 level in ERA5. Machine-learned weather models (GraphCast, 2023; GenCast, 2024; ECMWF's operational AIFS, 2025) now match or beat physics-based models on many medium-range scores, while their use for climate projection remains open. The review of Ghil and Lucarini (Reviews of Modern Physics, 2020) frames climate as a nonequilibrium, forced dynamical system. The chapter states what is open: cloud feedbacks and the spread of climate sensitivity, the stability of the AMOC, and whether learned models can extrapolate to climates they have not seen.

**Sources.** Vallis, *Atmospheric and Oceanic Fluid Dynamics* (2nd edition, 2017); Washington and Parkinson, *An Introduction to Three-Dimensional Climate Modeling* (2nd edition, 2005); Ghil and Lucarini, *The Physics of Climate Variability and Climate Change* (Reviews of Modern Physics, 2020); IPCC, *Climate Change 2021: The Physical Science Basis*, Working Group I contribution to AR6 (2021).

**Lean.** Partial support. Physlib's `Physlib/FluidDynamics` states the continuity and momentum equations from which the shallow-water equations are derived; the boxes state the derivation's assumptions and check the conservation of mass and energy for the continuous shallow-water system. Lean boxes also check the saddle-node bifurcation of the Stommel model, the stationary variance of the Ornstein-Uhlenbeck process of Hasselmann's model, the eigenvalues of the linear recharge oscillator, and the generalised least-squares estimator of fingerprinting. The model components themselves are numerical and are not formalised. Units are checked as in ../43-lean.md.

**Links.** Uses math3:C10 Numerical PDE, math3:C44 Geophysical Fluid Dynamics, math3:N10 Dynamical Systems, math3:P6 Stochastic Calculus and math3:C27 Uncertainty Quantification. It opens no volume in the catalogue.

### B12 Physics of the Brain

```yaml
code: B12
title: Physics of the Brain
slug: physics-of-the-brain
shelf: B
level: research
prereqs: [B8, T6]
math3: []
pages: 380
physh: ["Physics of Living Systems", "Networks", "Interdisciplinary Physics"]
status: planned
state: 2026-12
```

**Why read it.** The brain has about 86 billion neurons, and physics has given neuroscience many of its key models: the integrate-and-fire neuron, the attractor network, the critical network. You learn these models, how they meet data, and how the first whole-brain wiring diagrams are changing the field.

**Milestone.** Spiking networks, attractor memories and the fly connectome analysed: the reader simulates a balanced network of integrate-and-fire neurons and checks its asynchronous irregular state, measures the capacity of a Hopfield network against the value 0.138N of Amit, Gutfreund and Sompolinsky, builds a ring attractor that holds a heading, and computes network statistics of the FlyWire whole-brain connectome.

**Chapters.** 1 From Hodgkin-Huxley to simple neurons: how much detail does a neuron model need? Reduction to the leaky integrate-and-fire and FitzHugh-Nagumo models (the Hodgkin-Huxley model is recalled from B3). 2 Spike statistics: is the brain's code noisy? Poisson spike trains, the Fano factor and information in spikes. 3 Population dynamics: how do you describe millions of neurons? Wilson-Cowan and mean-field rate equations. 4 Balanced networks: why do cortical neurons fire irregularly? The balance of excitation and inhibition. 5 Attractor memories: how can a network store memories? The Hopfield model, its capacity and its statistical mechanics. 6 Continuous attractors: how does the brain hold a direction or a place? Ring attractors, head-direction cells, place cells and grid cells. 7 Learning and plasticity: how do synapses change? Hebbian learning, spike-timing-dependent plasticity and stability. 8 Criticality: is the brain poised at a phase transition? Neuronal avalanches, branching processes and the evidence. 9 Oscillations and synchrony: why does the brain have rhythms? Kuramoto models and gamma oscillations. 10 Connectomics: what does a complete wiring diagram tell you? Electron-microscopy connectomes of the worm, the fly and the mouse. 11 Measuring the brain: what do EEG, MEG and fMRI measure? The physics of each signal and its limits. 12 Coding and efficiency: why is the brain built the way it is? Efficient coding, energy cost and the limits of the theory.

**Experiments.** Bench measurements: the reader's own EEG alpha rhythm, with eyes open and closed, recorded with a low-cost open-hardware EEG board powered only by a battery; reaction-time statistics measured with a phone app and fitted to a drift-diffusion model. Real data: the FlyWire whole-brain connectome of the adult fruit fly through FlyWire Codex; the MICrONS cubic-millimetre mouse visual cortex dataset through MICrONS Explorer; the Allen Brain Observatory (two-photon and Neuropixels recordings); neurophysiology data from the DANDI archive; EEG and fMRI datasets from OpenNeuro.

**Simulations.** `lif`: leaky integrate-and-fire neurons; check: the firing rate against the analytic f-I curve. `balanced`: a sparse balanced network of excitatory and inhibitory neurons; check: irregular firing with coefficient of variation near 1 and weak pairwise correlations. `hopfield`: the Hopfield network; check: retrieval fails above a load near 0.138 patterns per neuron for large networks. `ring`: a ring attractor; check: a bump of activity that holds a heading and moves with an input velocity. `avalanche`: a critical branching process; check: avalanche size distribution with exponent 3/2 at the branching ratio 1. `connectome`: graph statistics of a connectome; check: degree distributions and motif counts match those published for the dataset.

**Recent research.** The FlyWire consortium published the first whole-brain connectome of an adult fly, with about 140,000 neurons (Dorkenwald and coauthors, Nature, October 2024), and the MICrONS consortium published a cubic-millimetre connectome of mouse visual cortex with matched functional recordings (Nature, 2025); Nature Methods named electron-microscopy connectomics its Method of the Year 2025. Neuropixels probes (2017) record from hundreds of neurons at once. Ring-attractor dynamics were seen in the fly head-direction system (Seelig and Jayaraman, Nature, 2015). Neuronal avalanches were reported in cortical slices by Beggs and Plenz (2003). The 2024 Nobel Prize in Physics went to Hopfield and Hinton for foundational work on machine learning with artificial neural networks, which grew from the attractor models of chapter 5. The chapter states what is open: how far the connectome predicts function, whether the brain is critical, and how learning rules in the brain compare with those of artificial networks.

**Sources.** Dayan and Abbott, *Theoretical Neuroscience* (2001); Gerstner, Kistler, Naud and Paninski, *Neuronal Dynamics* (2014); Hertz, Krogh and Palmer, *Introduction to the Theory of Neural Computation* (1991).

**Lean.** Little support, because brain models rest on measured parameters and the statistical mechanics of the Hopfield model uses the replica method, which is not rigorous in general. Lean boxes check the energy decrease of the Hopfield network under asynchronous updates, the fixed points of the Wilson-Cowan equations in a simple case, the extinction probability of a branching process at the critical ratio, and basic graph statistics with Mathlib's `SimpleGraph`. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N10 Dynamical Systems, math3:P4 Stochastic Processes, math3:D3 Graph Theory and math3:P9 Random Matrices. It opens no volume in the catalogue.

### B13 Physics of Society and Economics

```yaml
code: B13
title: Physics of Society and Economics
slug: physics-of-society-and-economics
shelf: B
level: research
prereqs: [T6]
math3: [math3:P4]
pages: 360
physh: ["Networks", "Interdisciplinary Physics", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** Crowds, cities, markets and epidemics have many interacting parts, and statistical physics has tools for exactly such systems. You learn which physics models of society have met data, which have failed, and how to tell the difference, with real data on prices, cities, traffic and disease.

**Milestone.** Fat tails, epidemics on networks and traffic jams: models that meet data. The reader measures the tails of stock returns and of city sizes in real data, computes the epidemic threshold of a network and checks it by simulation on a real contact network, and reproduces the spontaneous traffic jam of the Sugiyama experiment (2008) with the Nagel-Schreckenberg model.

**Chapters.** 1 Power laws in society: are city sizes and incomes really power laws? Zipf, Pareto and how to fit and test a tail. 2 Cities as systems: why do bigger cities produce more per person? Urban scaling and its critics. 3 Random walks in markets: is a price a random walk? Bachelier, Brownian motion and efficient markets. 4 Fat tails and volatility: why do crashes happen more often than a Gaussian predicts? Stylised facts and their models. 5 Wealth and inequality: why is wealth so unequal? Kinetic exchange models and their limits. 6 Networks of people: how are social networks built? Small worlds, scale-free networks and communities. 7 Epidemics: how does a disease spread on a network? SIR models, the epidemic threshold and its vanishing on scale-free networks. 8 Opinions and consensus: how does a group agree? The voter model, Ising-like models and polarisation. 9 Traffic: why do jams appear from nowhere? Cellular automata, car-following models and phantom jams. 10 Crowds: why do crowds crush? The social force model and pedestrian flows. 11 Human mobility: how far do people travel? Gravity and radiation models of mobility. 12 Collective motion: how do flocks and schools move together? The Vicsek model and its data. 13 Limits and ethics: what can physics say about people? Model failure, data bias and responsible use.

**Experiments.** Group experiments: a ring of cyclists or walkers moving at a set speed on a track, filmed with a phone, which repeats the phantom-jam experiment; an evacuation through a door with and without an obstacle, timed with a group of volunteers walking. Real data: daily stock indices and economic series from FRED; the World Bank World Development Indicators; the World Inequality Database (WID); city populations from national censuses; social and contact networks from the Stanford Network Analysis Project (SNAP); road networks from OpenStreetMap; COVID-19 case data from Our World in Data.

**Simulations.** `tails`: maximum-likelihood fits of power-law tails with goodness-of-fit tests; check: recovers exponents of synthetic data and rejects power laws for lognormal data. `exchange`: kinetic wealth exchange; check: the Boltzmann-Gibbs exponential distribution for random exchange with no saving. `sir`: SIR on networks; check: the threshold ⟨k⟩/⟨k²⟩ for the transmissibility on configuration-model networks. `voter`: the voter model; check: consensus time grows linearly with N on the complete graph. `nasch`: the Nagel-Schreckenberg model; check: the fundamental diagram and spontaneous jams above a critical density. `vicsek`: the Vicsek model; check: the order-disorder transition as noise grows.

**Recent research.** The COVID-19 pandemic from 2020 put network and mobility models of epidemics into public use, and showed both their value and their limits. Urban scaling, proposed by Bettencourt and coauthors (2007), is now tested against city definitions and data from many countries. The chapter treats the field critically: Mantegna and Stanley (2000) and Castellano, Fortunato and Loreto (2009) set out the programme, and later work tests which claims survive careful statistics. The chapter states what is open: how to validate models of human behaviour, how to combine mechanistic models with large data, and what ethical rules apply to modelling people.

**Sources.** Mantegna and Stanley, *An Introduction to Econophysics* (2000); Castellano, Fortunato and Loreto, *Statistical Physics of Social Dynamics* (Reviews of Modern Physics, 2009); Newman, *Networks* (2nd edition, 2018).

**Lean.** Little support, because social systems have no exact laws to formalise. Lean boxes check what is mathematics: the stationary distribution of a kinetic exchange model with random splitting, the epidemic threshold of the mean-field SIR model, the absorbing states of the voter model on a finite graph (Mathlib's `SimpleGraph`), and the maximum-likelihood estimator of a continuous power-law exponent. Units are checked as in ../43-lean.md where they apply.

**Links.** Uses math3:P4 Stochastic Processes, math3:D18 Random Graphs, math3:C22 Mathematical Finance and math3:C21 Game Theory. It opens no volume in the catalogue.

## Coverage

The `physh` fields of shelf B cover fourteen APS PhySH disciplines. The table gives the volumes at each level; coverage.md has the full table across all shelves.

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| Interdisciplinary Physics | B1, B2, B4 | B5, B6, B7, B8, B9, B14 | B10, B11, B12, B13 |
| Physics of Living Systems | B3 | B5, B8 | B12 |
| Energy Science & Technology | B2 | B9 | |
| Fluid Dynamics | B4 | B6 | B11 |
| Polymers & Soft Matter | B3 | B8 | |
| Statistical Physics & Thermodynamics | | B7, B14 | B13 |
| Networks | | | B12, B13 |
| Nuclear Physics | | B5, B9 | |
| Atomic, Molecular & Optical | | B7 | |
| Accelerators & Beams | | B5 | |
| Quantum Information, Science & Technology | | B14 | |
| Condensed Matter, Materials & Applied Physics | | B14 | B10 |
| Nonlinear Dynamics | | | B11 |
| General Physics | B1 | | |

Shelf B is the main home of Interdisciplinary Physics: all six graduate volumes and all four research volumes name it, as coverage.md expects. Physics of Living Systems has its home here from B3 to B12, with B5 adding medical physics. Energy Science & Technology has its graduate home in B9, as coverage.md expects, and its research home in E10 Fusion Plasma Physics on shelf E; B2 holds it at year 2. Networks has its research homes in B12 (the connectome) and B13 (social networks), next to T6 and T11 on shelf T. The other disciplines have their main homes on other shelves, and shelf B adds applied chapters to them: geophysical and climate flows (Fluid Dynamics), polymers in the cell (Polymers & Soft Matter), molecular quantum chemistry (Atomic, Molecular & Optical), reactor and medical nuclear physics (Nuclear Physics), clinical beams (Accelerators & Beams), qubit hardware and limits (Quantum Information, Science & Technology), devices and Earth materials (Condensed Matter, Materials & Applied Physics) and tipping points (Nonlinear Dynamics). The degree core covered here is the applied options of a physics degree: biophysics, geophysics, medical physics, atmospheric physics and energy.

## Concept homes

| Concept, law, effect or experiment | Home |
| --- | --- |
| Magnus force on a spinning ball, physics of sport | B1 |
| Bounce of sports balls | B1 (coefficient of restitution: M1) |
| Bicycle stability | B1 |
| Cooking time scaling as size squared, heat diffusion in food | B1 |
| Microwave oven and the speed of light with chocolate | B1 |
| Boiling point and pressure, the pressure cooker | B1 |
| Rainbows from ray optics in drops (42 and 51 degrees) | B1 (supernumerary bows and caustics: F10) |
| Home weather: dew point, cloud formation | B1 |
| Crumple zones and helmets | B1 |
| Energy flows of a country, Sankey diagrams | B2 |
| Earth's radiative equilibrium temperature (255 K) | B2 |
| Greenhouse effect, layer models, logarithmic CO₂ forcing | B2 |
| Heat pumps and coefficient of performance | B2 |
| Solar resource and photovoltaic efficiency in practice | B2 (Shockley-Queisser limit: C5) |
| Betz limit | B2 |
| Energy storage and grid frequency | B2 |
| Keeling curve | B2 |
| Diffusion in cells, particle tracking of Brownian motion | B3 (Einstein relation and Perrin: T2) |
| Entropic forces, osmotic pressure, Donnan equilibrium | B3 |
| Worm-like chain and DNA stretching | B3 |
| Membrane bending energy | B3 |
| Cable equation and Hodgkin-Huxley model | B3 |
| Berg-Purcell limit, photon counting by rods | B3 |
| Morphogen gradients and biological patterns | B3 (Turing instability: M12) |
| Geoid, gravity anomalies | B4 |
| Isostasy (Airy and Pratt) | B4 |
| Earthquake magnitude, Gutenberg-Richter law | B4 |
| Earthquake location from arrival times | B4 |
| Core shadow zone, Lehmann's inner core, PREM | B4 |
| Plate tectonics, seafloor magnetic stripes | B4 |
| Cooling half-space and seafloor depth | B4 |
| Geomagnetism and reversals (geodynamo, first look) | B4 |
| Reflection seismology | B4 |
| Bragg peak and clinical depth-dose curves | B5 (passage of particles through matter in general: H1) |
| Dosimetry: absorbed dose, kerma, cavity theory | B5 |
| Linear-quadratic model and fractionation | B5 |
| Computed tomography, Radon transform, filtered back-projection | B5 |
| Ultrasound imaging and Doppler flow imaging | B5 (ultrasound physics: M6) |
| SPECT and PET, MLEM reconstruction | B5 |
| MRI: Bloch equations, T1 and T2 relaxation, k-space | B5 |
| Proton therapy and FLASH radiotherapy | B5 |
| Lapse rate and potential temperature | B6 |
| Radiative-convective equilibrium (Manabe-Wetherald) | B6 |
| Geostrophic and thermal wind balance | B6 |
| Hadley cells and the general circulation | B6 |
| Rossby waves and baroclinic instability | B6 |
| Ekman transport, Sverdrup balance, western boundary currents | B6 |
| Climate feedbacks and equilibrium climate sensitivity | B6 |
| Milankovitch cycles | B6 |
| Potential energy surfaces for reactions | B7 (Born-Oppenheimer approximation: Q4) |
| Hartree-Fock for molecules, Roothaan equations | B7 |
| Density functional theory for molecules | B7 (DFT for solids: C9) |
| Franck-Condon factors | B7 |
| Transition state theory and the Eyring equation | B7 |
| Reaction rates in solution, Kramers turnover | B7 (Kramers escape: T5) |
| Marcus theory of electron transfer | B7 |
| Molecular dynamics of liquids and solutions (applications) | B7 (method: F5) |
| Femtochemistry | B7 |
| Optical and magnetic tweezers, single-molecule FRET | B8 |
| Protein folding and energy landscapes | B8 |
| Cryo-electron microscopy and protein structure prediction | B8 |
| Single-molecule tests of the Jarzynski and Crooks relations | B8 (theory: T5) |
| Molecular motors (kinesin, myosin) | B8 |
| Biomolecular condensates | B8 |
| Noise in gene expression | B8 |
| Bacterial chemotaxis | B8 |
| Fission and the four-factor formula | B9 |
| Neutron diffusion, criticality and buckling | B9 |
| Point reactor kinetics and delayed neutrons | B9 |
| Decay heat (Way-Wigner) | B9 |
| Chernobyl and Fukushima accidents | B9 |
| Radiation protection, effective dose | B9 |
| Oklo natural reactor | B9 |
| Earth's normal modes | B10 |
| Moment tensors and focal mechanisms | B10 |
| Rate-and-state friction | B10 |
| Omori's law and the ETAS model | B10 |
| Seismic tomography | B10 |
| Inner-core anisotropy and rotation | B10 |
| Ambient-noise seismology | B10 |
| Marsquakes and InSight | B10 |
| Dynamical cores and parameterisation | B11 |
| Hasselmann's stochastic climate model | B11 |
| ENSO and the recharge oscillator | B11 |
| AMOC and the Stommel model, climate tipping points | B11 |
| TCRE and effective radiative forcing | B11 |
| Detection and attribution, optimal fingerprinting | B11 |
| CMIP and the IPCC assessment process | B11 |
| Integrate-and-fire neurons, Wilson-Cowan equations | B12 |
| Balanced networks | B12 |
| Attractor memories in neural circuits | B12 (Hopfield model: T11) |
| Ring attractors, place cells and grid cells | B12 |
| Neuronal avalanches and brain criticality | B12 |
| Connectomes (FlyWire, MICrONS) | B12 |
| Physics of EEG, MEG and fMRI signals | B12 |
| Zipf's law and Pareto tails in society | B13 |
| Urban scaling | B13 |
| Bachelier's random walk, fat tails of returns | B13 |
| Kinetic wealth exchange | B13 |
| Epidemic models fitted to data, mobility-driven spread | B13 (epidemic threshold on networks: T6) |
| Voter model and opinion dynamics | B13 |
| Nagel-Schreckenberg model, phantom traffic jams | B13 |
| Social force model of crowds | B13 |
| Gravity and radiation models of mobility | B13 |
| Collective motion of animal groups and human crowds compared with data | B13 (Vicsek model: T10) |
| Landauer's bound as a limit of computing hardware, reversible logic | B14 (Landauer's principle: T9) |
| Subthreshold swing limit of 60 mV per decade | B14 (MOSFET physics: C5) |
| Dennard scaling and its end | B14 |
| Interconnect delay and power density | B14 |
| Margolus-Levitin, Bremermann and Bekenstein limits on computation | B14 |
| Energy per bit and the Shannon limit | B14 |
| Qubit noise sources and comparison of platforms | B14 (hardware: Q13; codes: Q10) |
| Energy use of data centres and quantum computers | B14 |

Concepts recalled in shelf B with their homes elsewhere: projectile motion, drag and the Coriolis force (M1), standing waves, harmonics and the Doppler effect for sound (M2), Stokes drag, the scallop theorem and Bernoulli's principle (M5), the acoustic wave equation, the decibel, musical acoustics and ultrasound physics (M6), linear elasticity and elastic P, S, Rayleigh and Love waves (M7), tides (M9), tsunamis (M10), turbulence (M11), excitable media and the Belousov-Zhabotinsky reaction (M12), Faraday's law (E1), transistor circuits and Johnson noise (E2), Rayleigh scattering and the blue sky (E4), lasers (E6), the Debye length (E8), fusion (E10), the Clausius-Clapeyron equation (T1), the Einstein relation, Perrin's experiment and the Ising model (T2), random walks, Kramers escape and the Jarzynski and Crooks relations (T5), epidemic thresholds, self-organised criticality and the Kuramoto model (T6), Landauer's principle (T9), the Vicsek model and active matter (T10), the Hopfield model (T11), the coefficient of restitution (M1), the Turing instability (M12), caustics and supernumerary rainbows (F10), the molecular dynamics method (F5), Planck's law (Q1), the Shockley-Queisser limit and MOSFET physics (C5), spintronics (C17), DFT for solids (C9), the passage of particles through matter and nuclear decay (H1), the Born-Oppenheimer approximation and molecular spectra (Q4), quantum error correction (Q10) and qubit hardware (Q13).

## Proposed changes

Applied to the catalogue on 2026-12-17: items 1 and 2. The other items need no change.

1. **Math 3.0 prerequisites for shelf B.** The catalogue gives no `math3` field to any volume of shelf B, so the YAML blocks above carry `math3: []`, while the Links paragraphs name the Math 3.0 volumes that each volume uses. Proposal: add direct `math3` prerequisites where a volume needs a Math 3.0 volume that its physics prerequisites do not give: B3 [math3:P1], B4 [math3:N9], B5 [math3:N8], B11 [math3:C10], B13 [math3:P4], B14 [math3:P5].
2. **Add F6 Data Analysis to B10.** B10 rests on inversion and on statistics of catalogues, waveforms and tomographic models, and the chain B4, M7 does not give F6. Proposal: B10 prerequisites [B4, M7, F6].
3. **Code order of B14.** B14 The Physics of Computing is a graduate volume, but its code comes after the four research volumes B10 to B13. This file lists it under "Graduate", after B9, and keeps the Summary table in code order. No change to the catalogue.
4. **Split between B9 and E10.** B9 holds fission reactors, criticality, decay heat and radiation protection, and recalls fusion; E10 holds the plasma physics of fusion and the research home of Energy Science & Technology. The recent fusion results of NIF and the ITER schedule appear in B9 only as context. No change to the catalogue.
5. **Overlap of B14 with C5, Q10 and Q13.** B14 treats devices and qubits for their limits, not their construction: MOSFET physics stays in C5, the theory of error correction in Q10 and qubit hardware in Q13. No change to the catalogue.
6. **Split between B5 and M6.** M6 Acoustics holds the physics of ultrasound and names B5 as the home of medical imaging; B5 holds ultrasound imaging (beamforming, Doppler flow) and recalls the wave physics. No change to the catalogue.
