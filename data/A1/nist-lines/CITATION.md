# How to cite the data

A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, NIST Atomic Spectra Database (version 5), National Institute of Standards and Technology, Gaithersburg, MD, https://physics.nist.gov/asd. Read on 22 December 2026: the lines of He I, Na I, Mg I, Ca II and Fe I from 380 nm to 700 nm, wavelengths in air.

The database gives each observed wavelength with its uncertainty where the source of the measurement gives one, and the Ritz wavelength that it computes from the energy levels. The relative intensities are a rough guide to the strength of the lines in the source of each measurement; they are on a different scale in each spectrum, they are not calibrated, and the intensities in a lamp or a star differ from them.

`extract/fraunhofer.csv` names the dark lines of the solar spectrum by the letters that go back to J. Fraunhofer, Denkschriften der Königlichen Akademie der Wissenschaften zu München 5, 193 (1817), with the later names E2, b1, b2, b4 and D3. The hydrogen lines C (H-alpha), F (H-beta) and h (H-delta) are in `data/Q1/nist-h-lines`.

In the book: `refs/kramida2026.yaml`. Used in A1, Chapter 5 (the lines of the elements, the Fraunhofer lines of the Sun and the lines of a sodium lamp).
