/* M1, chapter 6, fig:small-oscillation-parabola. The well U(x) = U0 (s^3 - 3 s) of ex:cubic-equilibria, with s = x/b,
   U0 = 1 J, b = 1 m and m = 0.50 kg, and the parabola P(x) = U(x0) + 1/2 U''(x0) (x - x0)^2 that fits its bottom at
   x0 = 1 m, with U(x0) = -2 J and U''(x0) = 6 J/m^2, as in figs/M1/m1-06-small-oscillation-parabola.py. The reader
   sets the amplitude A of the motion in the parabola, so E = -2 J + 1/2 (6 J/m^2) A^2, and moves the time t. Both
   bodies start at rest at their right turning points. In the parabola x = x0 + A cos(omega t), omega = sqrt(U''/m).
   In the well the turning points are the roots 2 cos(phi0) and 2 cos(phi0 + 4 pi/3) of s^3 - 3 s = E/U0, with
   phi0 = arccos(E/2U0)/3, and the third root x3 < -1 m gives E - U = U0 (x - x1)(x2 - x)(x - x3). With
   x = x1 + h (1 - cos phi), h = (x2 - x1)/2, the time is dt = dphi / sqrt(2 U0 (x - x3)/m), with no singular points;
   the period is twice the integral from phi = 0 to pi, by the midpoint rule with 400 steps, and the same steps give
   the place at the time t. At the start values, A = 1 m, the energy is E_b = 1 J of the still picture. */
phbFigure("small-oscillation-parabola", (function () {
  var U0 = 1, M = 0.5, XE = 1, UE = -2, U2 = 6, N = 400;
  var W = 360, H = 236, L = 30, R = 310, T = 12, B = 186;   // the plot: x from -2.2 to 2.6 m, U from -2.6 to 3 J
  var RW = 206, RP = 224;                                    // the rows of the two bodies under the plot
  function X(x) { return L + (R - L) * (x + 2.2) / 4.8; }
  function Y(u) { return B - (B - T) * (u + 2.6) / 5.6; }
  function U(x) { return U0 * (x * x * x - 3 * x); }
  function P(x) { return UE + 0.5 * U2 * (x - XE) * (x - XE); }
  // the turning points of the well and the time table of its motion, for the energy E
  function well(E) {
    var p0 = Math.acos(E / (2 * U0)) / 3, x2 = 2 * Math.cos(p0), x1 = 2 * Math.cos(p0 + 4 * Math.PI / 3);
    var x3 = 2 * Math.cos(p0 + 2 * Math.PI / 3), h = (x2 - x1) / 2, d = Math.PI / N, ts = [0];
    // ts[k] is the time from x2 (phi = pi) to phi = pi - k d
    for (var k = 0; k < N; k++) {
      var x = x1 + h * (1 - Math.cos(Math.PI - (k + 0.5) * d));
      ts.push(ts[k] + d / Math.sqrt(2 * U0 * (x - x3) / M));
    }
    return { x1: x1, x2: x2, h: h, ts: ts, T: 2 * ts[N] };
  }
  // the place in the well at the time t, from the table, with the phase phi between the steps by straight lines
  function place(w, t) {
    var tt = t % w.T, back = tt > w.T / 2;
    if (back) tt = w.T - tt;
    var lo = 0, hi = N;
    while (hi - lo > 1) { var mid = (lo + hi) >> 1; if (w.ts[mid] <= tt) lo = mid; else hi = mid; }
    var fr = (tt - w.ts[lo]) / (w.ts[hi] - w.ts[lo]), phi = Math.PI - (lo + fr) * Math.PI / N;
    return w.x1 + w.h * (1 - Math.cos(phi));
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function curve(fn, a, b, extra) {
    var pts = [];
    for (var k = 0; k <= 300; k++) {
      var x = a + (b - a) * k / 300, u = fn(x);
      if (u >= -2.6 && u <= 3) pts.push(f(X(x)) + "," + f(Y(u)));
    }
    return '<polyline points="' + pts.join(" ") + '" ' + extra + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var E = UE + 0.5 * U2 * v.A * v.A, w = well(E), om = Math.sqrt(U2 / M), tp = 2 * Math.PI / om;
      var dp = 100 * (w.T / tp - 1);
      return { E: E, x1: w.x1, x2: w.x2, p1: XE - v.A, p2: XE + v.A, wl: XE - v.A - w.x1, wr: XE + v.A - w.x2,
        om: om, tp: tp, tw: w.T, dp: dp, dpr: Math.round(dp), xw: place(w, v.t),
        xp: XE + v.A * Math.cos(om * v.t), say: dp < 1 ? "near" : dp < 3 ? "close" : "apart" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      // the x axis through U = 0 and the U axis at the left edge, with the numbers of the still picture; the name of
      // the x axis goes past the column of the name E, so the line E never meets it
      var oy = Y(0), gaps = [];
      for (k = -2; k <= 2; k++) {
        if (k === 0) continue;
        out.push(ln("tick", L - 3, Y(k), L, Y(k)), tx("num", L - 5, Y(k) + 3.5, t.num(k, 0).replace("-", "\u2212"), "end"));
        if (k === -2) continue;
        out.push(ln("tick", X(k), oy, X(k), oy + 3), tx("num", X(k), oy + 13, t.num(k, 0).replace("-", "\u2212")));
        gaps.push([X(k) - 7, X(k) + 7]);
      }
      out.push(ln("axis", L, oy, R, oy), ln("axis", L, B, L, T - 2));
      out.push(tx("lab", R + 18, oy + 4, '<tspan class="it">x</tspan> (m)', "start"), tx("lab", L + 6, T + 2, '<tspan class="it">U</tspan> (J)', "start"));
      // the well and the parabola, dashed, with their names over the hill and at the top of the parabola, where the
      // line E (at most 1.97 J) does not reach
      out.push(curve(U, -2, 2.6, 'class="line"'));
      out.push(curve(P, -0.5, 2.5, 'class="path" stroke-dasharray="5 3"'));
      out.push(tx("lab", X(-1), Y(2) - 8, vi ? "hố thế" : "well"));
      out.push(tx("lab a", X(2.29) + 6, Y(P(2.29)) + 4, vi ? "parabol" : "parabola", "start"));
      // the energy line, broken where it would cross the numbers under the x axis, and the turning points: the well
      // filled, the parabola hollow
      var ye = Y(m.E), x0 = L;
      if (Math.abs(ye - (oy + 9)) < 9) {
        gaps.sort(function (a, b) { return a[0] - b[0]; });
        gaps.forEach(function (g) { out.push(ln("ref", x0, ye, g[0], ye)); x0 = g[1]; });
      }
      out.push(ln("ref", x0, ye, R, ye), tx("lab", R + 4, ye + 4, '<tspan class="it">E</tspan>', "start"));
      out.push(circ("dot", X(m.x1), ye, 2.6), circ("dot", X(m.x2), ye, 2.6));
      out.push(circ("bg path", X(m.p1), ye, 2.8), circ("bg path", X(m.p2), ye, 2.8));
      out.push(circ("dot", X(XE), Y(UE), 2.2));
      out.push(tx("lab", X(XE), Y(UE) + 15, '<tspan class="it">x</tspan><tspan class="sub" dy="3">0</tspan>'));
      // the two bodies at the time t, side by side in two rows under the plot, each between its turning points
      var rx0 = X(-1.1);
      [[RW, m.x1, m.x2, m.xw, "line", "body", vi ? "hố thế" : "well", "lab"],
       [RP, m.p1, m.p2, m.xp, "path", "soft", vi ? "parabol" : "parabola", "lab a"]].forEach(function (r) {
        out.push(ln("grid", rx0, r[0], R, r[0]), tx(r[7], rx0 - 6, r[0] + 4, r[6], "end"));
        out.push(ln(r[4], X(r[1]), r[0] - 5, X(r[1]), r[0] + 5), ln(r[4], X(r[2]), r[0] - 5, X(r[2]), r[0] + 5));
        out.push(circ(r[5], X(r[3]), r[0], 4.5));
      });
      return out.join("");
    },
  };
})());
