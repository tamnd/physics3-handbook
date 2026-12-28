/* M3, chapter 3, fig:act-grid. The throw of ex:act-grid-throw: a ball of 0.15 kg thrown straight up and caught after
   T = 1.0 s, on a grid of N = 10 steps of 0.1 s. The stationary grid path lies on q = (g/2) t (T - t). The reader
   lifts the point k by delta and then relaxes the path for a number of sweeps; each sweep visits k = 1 to 9 in turn
   and puts q_k = (q_{k-1} + q_{k+1})/2 + g Dt^2/2, the place where S_d is stationary with its neighbours held. The
   figure gives the discrete action of eq:act-discrete-action, its rise above the stationary value (m delta^2/Dt
   before any sweep) and the largest distance of the grid path from the parabola. The plot shows the parabola
   (dashed), the lifted path before the sweeps (grey, once there are sweeps) and the grid path now. */
phbFigure("act-grid", (function () {
  var G = 9.81, M = 0.15, T = 1.0, N = 10, DT = T / N, STILL = 5e-5;
  var W = 360, H = 200, X0 = 40, X1 = 340, YT = 22, YB = 160, QMIN = -0.5, QMAX = 2.0;
  function PX(t) { return X0 + (X1 - X0) * t / T; }
  function PY(q) { return YB - (YB - YT) * (q - QMIN) / (QMAX - QMIN); }
  function grid() {
    var q = [], j;
    for (j = 0; j <= N; j++) q.push(0.5 * G * (j * DT) * (T - j * DT));
    return q;
  }
  function action(q) {
    var s = 0, j, v;
    for (j = 0; j < N; j++) {
      v = (q[j + 1] - q[j]) / DT;
      s += DT * (0.5 * M * v * v - 0.5 * M * G * (q[j] + q[j + 1]));
    }
    return s;
  }
  var GRID = grid(), S_STAT = action(GRID);
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, q) {
    var p = [], j;
    for (j = 0; j <= N; j++) p.push(f(PX(j * DT)) + "," + f(PY(q[j])));
    return '<polyline class="' + c + '" points="' + p.join(" ") + '"/>';
  }
  function lifted(v) { var q = GRID.slice(); q[v.k] += v.d; return q; }
  function relaxed(v) {
    var q = lifted(v), i, j;
    for (i = 0; i < v.n; i++) {
      for (j = 1; j < N; j++) q[j] = 0.5 * (q[j - 1] + q[j + 1]) + 0.5 * G * DT * DT;
    }
    return q;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = relaxed(v), S = action(q), err = 0, j;
      for (j = 0; j <= N; j++) err = Math.max(err, Math.abs(q[j] - GRID[j]));
      var say = err < STILL ? "stationary" : v.n === 0 ? "lifted" : "relaxing";
      return { S: S, rise: S - S_STAT, err: err, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s;
      for (k = 0; k <= 4; k++) {
        s = k / 2;
        out.push(ln(k === 0 ? "ref" : "grid", X0, PY(s), X1, PY(s)));
        out.push(tx("num", X0 - 4, PY(s) + 3.5, t.num(s, k % 2 ? 1 : 0), "end"));
      }
      for (k = 0; k <= 4; k++) {
        s = k / 4;
        out.push(ln("tick", PX(s), YB, PX(s), YB + 4));
        out.push(tx("num", PX(s), YB + 14, t.num(s, k % 2 ? 2 : k === 2 ? 1 : 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("num", X0 + 4, YT - 8, it("q") + " (m)", "start"));
      out.push(tx("num", X1, YB + 27, it("t") + " (s)", "end"));
      // the smooth parabola, the lifted path before the sweeps, and the grid path now
      var p = [];
      for (k = 0; k <= 100; k++) { s = k / 100; p.push(f(PX(s)) + "," + f(PY(0.5 * G * s * (T - s)))); }
      out.push('<polyline class="alt" points="' + p.join(" ") + '"/>');
      var q = relaxed(v), j;
      if (v.n > 0 && v.d !== 0) out.push(poly("muted", lifted(v)));
      out.push(poly("line", q));
      for (j = 0; j <= N; j++) out.push(circ(j === v.k ? "dot-a" : "dot", PX(j * DT), PY(q[j]), j === v.k ? 3.2 : 2.2));
      out.push(tx("num", X1, YT - 8, it("k") + " = " + t.num(v.k, 0) + ", " + t.num(v.n, 0) +
        (t.lang === "vi" ? " lượt quét" : v.n === 1 ? " sweep" : " sweeps"), "end"));
      return out.join("");
    },
  };
})());
