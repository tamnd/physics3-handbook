# biot-savart

The law of Biot and Savart gives the magnetic field of a steady current I along a wire as the sum of mu0 I/(4 pi) dl x (r - p)/|r - p|^3 over the pieces dl of the wire at the points p. The program cuts each wire into short pieces and adds their fields (the midpoint rule). It is the simulation `biot-savart` of E1, Chapter 8, for the field of a loop, of a solenoid and of a Helmholtz pair. mu0 is the CODATA 2018 value, 1.25663706212e-6 T m/A.

The program checks the sum in three ways:

- A circular loop of radius R = 10 cm with I = 1 A, in 720 pieces. On the axis the sum is exact for any number of pieces, and it agrees with mu0 I R^2/(2 (R^2 + z^2)^{3/2}). Off the axis it agrees with the exact field from the complete elliptic integrals K and E, computed by the arithmetic-geometric mean. For a closed smooth loop the midpoint rule converges faster than any power of the number of pieces, except close to the wire.
- A solenoid of 200 turns on a radius of 2 cm and a length of 20 cm (n = 1000 turns per metre), as one helix in 90 pieces in each turn. On the axis it agrees with the current sheet, (mu0 n I/2)(cos a1 + cos a2); off the axis it agrees with a stack of 200 loops from the elliptic integrals.
- A Helmholtz pair: two loops of radius R = 10 cm with the same current, a distance R apart. The field at the centre is (4/5)^{3/2} mu0 I/R, and the first three derivatives along the axis are zero there, so that B/B0 = 1 - (144/125)(z/R)^4 on the axis and 1 - (54/125)(r/R)^4 in the midplane, to the next order. The program finds the region in which |B| is within 1 per cent and 0.1 per cent of B0, and scans the spacing d of the two loops from 0.6 R to 1.4 R.

## Run

```sh
cd sims
go run ./E1/biot-savart -out E1/biot-savart/out
```

Flags: `-i` (the current, 1 A), `-r` (the radius of the loop and of the pair, 0.1 m), `-n` (the pieces in each loop, 720), `-sr`, `-sl` and `-st` (the radius, the length and the turns of the solenoid, 0.02 m, 0.2 m and 200), `-sn` (the pieces in each turn of the solenoid, 90), `-grid` (the map points in each loop radius, 20) and `-out` (the output folder).

## Output

- `loop-axis.csv` (`z,bz,bz_exact`) and `loop-map.csv` (`r,z,br,bz,br_exact,bz_exact`, for r from 0 to 2 R and z from -2 R to 2 R, without the point on the wire).
- `solenoid-axis.csv` (`z,bz,bx,by,bz_sheet`, z from -1.5 L to 1.5 L) and `solenoid-map.csv` (`r,z,br,bz,br_loops,bz_loops`, r from 0 to 0.8 R).
- `helmholtz-axis.csv` (`z,bz,bz_exact,dev`, with dev = B/B0 - 1) and `helmholtz-map.csv` (`r,z,br,bz,dev`, with dev = |B|/B0 - 1, for r from 0 to 0.8 R and z from -0.8 R to 0.8 R).
- `spacing.csv`: for d from 0.6 R to 1.4 R, the field at the centre, R^2 B''(0)/B0 on the axis (the curvature), and the half-length on the axis in which B stays within 1 per cent and 0.1 per cent of B0.
- `convergence.csv`: the error of the sum against the pieces in each turn, for the loop at (R/2, 0.3 R) and at (0.9 R, 0), close to the wire, and for the centre of the solenoid.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The loop: B = mu0 I/(2R) = 6.28319 uT at the centre. On the axis the sum agrees with the formula to 1.8e-14, and on the map with the elliptic integrals to 6.7e-14 of the centre field. At (R/2, 0.3 R) the error falls from 0.12 with 4 pieces to 6e-11 with 32 and to round-off with 64; at 0.1 R from the wire it needs 256 pieces for 2e-11.
- The solenoid: B = 1.232234 mT at the centre, the same as the current sheet, mu0 n I L/(2 sqrt(R^2 + L^2/4)), and 0.9806 of mu0 n I = 1.256637 mT, the value for an infinite solenoid. At the ends of the winding B = 0.6252 mT, 0.507 of the centre value (one half for a long solenoid). B on the axis stays within 1 per cent of the centre value for |z| < 37.9 mm, against L/2 = 100 mm. The helix agrees with the sheet on the axis to 5.5e-9 of mu0 n I, and with the stack of loops to 1.3e-5 of mu0 n I for r < R/2 and |z| < 0.35 L, and to 2.3e-4 at the ends of the winding, where a helix and a stack of loops differ. The error at the centre falls as 1/N^2 with the pieces N in each turn (the ends of the helix).
- The Helmholtz pair: B0 = 8.99176 uT, the same as (4/5)^{3/2} mu0 I/R; the curvature on the axis is -1.0e-7 (zero), and the fourth-order coefficient is 1.1514, against 144/125 = 1.152 from the series. |B| is within 1 per cent of B0 for |z| < 0.314 R on the axis (the series gives 0.305 R) and for r < 0.378 R in the midplane (0.390 R), and at 55 per cent of the map points with r and |z| up to R/2. Within 0.1 per cent: |z| < 0.173 R and r < 0.217 R, 21 per cent of these points. For R = 10 cm the field is within 1 per cent of B0 in a region about 6.3 cm long and 7.6 cm wide.
- The spacing: a spacing less than R gives a maximum of B at the centre (negative curvature), and a spacing more than R gives a minimum there. The 1 per cent half-length on the axis grows from 0.111 R at d = 0.6 R to 0.314 R at d = R. With a dip of 1 per cent at the centre the region is longer: at d = 1.116 R the field rises to B0 (1 + 0.01) between the centre and each loop and stays within 1 per cent for |z| < 0.503 R. For 0.1 per cent the best spacing is 1.036 R, with |z| < 0.272 R.

## Tests

- K and E against reference values for k = 0, sqrt(2)/2 and 0.99, to 1e-13.
- The loop: the centre field mu0 I/(2R) and the axis formula to 1e-12, the field off the axis against the elliptic integrals to 1e-10 at five points, and the dipole field mu0 I R^2/(2 z^3) at z = 100 R.
- The solenoid: the helix against the current sheet on the axis and against the stack of loops off the axis to 1e-4 of mu0 n I, and the centre field 0.9806 mu0 n I.
- The Helmholtz pair: B0 against (4/5)^{3/2} mu0 I/R to 1e-13, the curvature zero to 1e-6, the 1 per cent half-length within 0.01 R of the series value, the best spacing for 1 per cent between 1.05 R and 1.2 R, and the sign of the curvature at d = 0.8 R and 1.2 R.
- The command writes the files and refuses fewer than 8 pieces in each loop.
