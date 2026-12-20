# packet

A Gaussian wave packet, u = e^{-x^2/(2 sigma^2)} e^{i k0 x} at t = 0, moves through a medium with the dispersion relation omega(k). Each Fourier component moves as e^{i (k x - omega(k) t)}. The program takes the discrete Fourier transform of the packet on a periodic grid, turns the phase of each component by omega(k) t and transforms back, with a radix-2 FFT in plain Go. So the motion is exact to round-off for any omega(k), with no time step. The displacement is Re u, and the envelope is |u|. It is the simulation `packet` of M2, Chapter 10.

The four media are scaled to the units k0 = 1 and omega(k0) = 1. The wavelength and the period of the carrier are both 2 pi, and the phase velocity omega/k at k0 is 1 in each medium:

| Medium | omega(k) | group velocity at k0 | d^2 omega/dk^2 at k0 |
| --- | --- | --- | --- |
| `line` (no dispersion) | k | 1 | 0 |
| `lattice` (beads with spacing a = pi/2, so k0 a = pi/2) | sqrt(2) sin(k a/2), cut-off at k = 2 | pi/4 = 0.7854 | -0.6169 |
| `stiff` (a stiff string) | k sqrt((1 + k^2)/2) | 1.5 | 1.25 |
| `water` (deep water waves) | sqrt(k) | 0.5 | -0.25 |

The program tracks the centre <x> and the rms width of |u|^2, the peak of |u|, and the speed of the crest at the peak. It compares them with two exact results that hold for any omega(k) when the packet starts with no chirp: <x>(t) = t <v_g>, and width^2(t) = width^2(0) + t^2 Var(v_g). Here the mean and the variance of the group velocity v_g = d omega/dk are taken over the spectrum |U(k)|^2 of the packet. It also compares the width with the Gaussian formula for a quadratic omega(k), (sigma/sqrt(2)) sqrt(1 + (omega'' t/sigma^2)^2).

## Run

```sh
cd sims
go run ./M2/packet -out M2/packet/out
```

Flags: `-sigma` (the width of the Gaussian, 10, about 1.6 wavelengths), `-t` (the end time, 200, about 32 periods), `-frames` (the intervals between the snapshots, 4), `-n` (the grid points, a power of 2, 4096), `-dx` (the grid step, 0.25) and `-out` (the output folder). The grid goes from -n dx/4 to 3 n dx/4.

## Output

- `dispersion.csv`: omega, the phase velocity omega/k and the group velocity d omega/dk of each medium for k from 0.02 to 2.
- `snapshots.csv`: Re u and |u| near the packet at t = 0, 50, 100, 150 and 200 in each medium.
- `track.csv`: for t from 0 to 200 in steps of 2, the centre and the width with their exact values, the width from the Gaussian formula, the peak, and the speed of the crest at the peak.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The centre and the width agree with the exact results to 1e-12 and 1e-11 in each medium.
- The speeds, in units of the phase velocity at k0:

  | Medium | v_g(k0) | <v_g> | centre | peak | crest |
  | --- | --- | --- | --- | --- | --- |
  | line | 1 | 1 | 1.000000 | 1.000000 | 1.0000 |
  | lattice | 0.785398 | 0.784188 | 0.784188 | 0.785897 | 0.9966 |
  | stiff | 1.5 | 1.500945 | 1.500945 | 1.498624 | 1.0047 |
  | water | 0.5 | 0.500948 | 0.500948 | 0.501109 | 0.9942 |

  The envelope moves at the group velocity and the crests at the phase velocity. In deep water the crests move at twice the speed of the envelope, so they appear at its back, move through it and vanish at its front. In the stiff string they move from the front to the back. The centre moves at the mean of v_g over the spectrum, which differs from v_g(k0) by up to 0.2 per cent here, because v_g is not a straight line in k.
- The widths (rms of |u|^2, 7.071 at t = 0):

  | Medium | at t = 200 | exact | quadratic formula |
  | --- | --- | --- | --- |
  | line | 7.0711 | 7.0711 | 7.0711 |
  | lattice | 11.2242 | 11.2242 | 11.2295 |
  | stiff | 19.0104 | 19.0104 | 19.0394 |
  | water | 7.9256 | 7.9256 | 7.9057 |

  Without dispersion the packet keeps its shape. In the other media it spreads, faster where |omega''| is larger, and the Gaussian formula with omega'' at k0 is within 0.3 per cent of the exact width.

## Tests

- The FFT agrees with the direct sum to 1e-12, and the inverse gives back the data.
- omega(1) = 1 in each medium, and the group velocity and the curvature agree with finite differences of omega.
- Without dispersion the packet moves by t with its shape kept, to 1e-10.
- The centre and the width agree with t <v_g> and sqrt(width0^2 + t^2 Var(v_g)) to 1e-8 at t = 50 and 200 in each medium, and the width at t = 0 is sigma/sqrt(2).
- For a quadratic omega(k) the width follows the Gaussian formula to 1e-8.
- With sigma = 20 the peak moves at v_g(k0) and a crest at the phase velocity to 0.01 in each medium.
- The command writes the files and refuses a grid that is not a power of 2, a zero width, a grid too short for the run, and too few track steps for the frames.
