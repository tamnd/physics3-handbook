# Citation

R. C. Miller and P. Kusch, "Velocity Distributions in Potassium and Thallium Atomic Beams", *Physical Review* **99**, 1314-1321 (1955), doi `10.1103/PhysRev.99.1314`. The reference is `miller1955` in `refs/miller1955.yaml`.

The article is not free to read. The numbers here were not read from it but from a lecture that draws its two plots again as vector graphics: P. J. Grandinetti, *Chapter 3: Kinetic Theory of Gases*, page 26 of the PDF. The reference is `grandinetti2025` in `refs/grandinetti2025.yaml`.

- `extract/points.csv` has the 134 points of the two plots: runs 57, 60 and 31 in potassium, and runs 99 and 97 in thallium. `v_over_vm` is the speed over the speed at the peak of the intensity, and `intensity` is the intensity on the scale of the plots, on which the law has the peak 20.

Read for Physics 3.0, volume T1, chapter 14, from the coordinates of the markers in the PDF. The centre of a marker is good to 0.002 in the speed and 0.02 in the intensity. How well the lecture copies the markers of the article is not known.

The label of the horizontal axis in the lecture says that the unit of the speed is $(2k_\mathrm{B}T/m)^{1/2}$. That cannot be. The curve in the same plots is $20y^4e^{2(1 - y^2)}$ with its peak at $y = 1$, and in the unit of the label its peak would be at 1.41. The unit is $(4k_\mathrm{B}T/m)^{1/2}$. The plot of thallium in arXiv 1312.0166, figure 6, which shows the print of 1955, has its peak at 1 as well.
