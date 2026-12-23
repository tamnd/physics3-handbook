/* Q1, chapter 2, fig:fst-bertozzi-beta. Two electrons with the kinetic energy K start together on Bertozzi's flight
   path of 8.4 m: one with Newton's speed v/c = sqrt(2K/(m c^2)), one with the speed of relativity,
   v/c = sqrt(1 - 1/(1 + K/(m c^2))^2), eq:fst-speed-from-k. The reader sets K and the time t; each electron is drawn
   where it is at t, and it stops at the end of the path. The clock line below marks the times of flight of both
   rules and, at the five energies of Bertozzi's runs (data/Q1/bertozzi1964), his measured time. */
phbFigure("bertozzi-speed", (function () {
  var C = 299792458, MC2 = 0.51099895069, L = 8.4;
  var RUNS = [[0.5, 32.3], [1.0, 30.8], [1.5, 29.2], [4.5, 28.4], [15.0, 28.0]];   // K (MeV) and t (ns)
  var W = 400, H = 200, X0 = 84, X1 = 374, YN = 48, YR = 96, YC = 160, TMAX = 60;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function xm(d) { return X0 + (X1 - X0) * d / L; }        // a place on the path (m)
  function xt(s) { return X0 + (X1 - X0) * s / TMAX; }     // a time on the clock line (ns)
  function run(k) {
    for (var i = 0; i < RUNS.length; i++) if (Math.abs(k - RUNS[i][0]) < 1e-6) return RUNS[i][1];
    return null;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.K / MC2, br = Math.sqrt(1 - 1 / ((1 + x) * (1 + x))), bn = Math.sqrt(2 * x);
      return { br: br, bn: bn, trel: L / (br * C) * 1e9, tnew: L / (bn * C) * 1e9,
        say: run(v.K) !== null ? "run" : (bn >= 1 ? "fast" : "slow") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k;
      [[YN, "Newton"], [YR, vi ? "tương đối tính" : "relativity"]].forEach(function (r) {
        out.push(ln("grid", X0, r[0], X1, r[0]), ln("axis", X0, r[0] - 8, X0, r[0] + 8),
          ln("axis", X1, r[0] - 8, X1, r[0] + 8), tx("lab", X0 - 8, r[0] + 4, r[1], "end"));
      });
      for (k = 0; k <= 6; k += 2) {
        out.push(ln("tick", xm(k), YR + 8, xm(k), YR + 11), tx("num", xm(k), YR + 22, String(k)));
      }
      out.push(tx("num", X1, YR + 22, t.num(8.4, 1) + " m"));
      var dn = Math.min(m.bn * C * v.t * 1e-9, L), dr = Math.min(m.br * C * v.t * 1e-9, L);
      out.push('<circle class="muted" cx="' + f(xm(dn)) + '" cy="' + YN + '" r="4.2"/>');
      out.push('<circle class="dot-a" cx="' + f(xm(dr)) + '" cy="' + YR + '" r="4.2"/>');
      out.push(tx("num", X0, YN - 14, it("v") + "/" + it("c") + " = " + t.num(m.bn, 3), "start"),
        tx("num a", X0, YR - 14, it("v") + "/" + it("c") + " = " + t.num(m.br, 4), "start"));
      // the clock line
      out.push(ln("axis", X0, YC, X1, YC));
      for (k = 0; k <= TMAX; k += 10) {
        out.push(ln("tick", xt(k), YC, xt(k), YC + 3), tx("num", xt(k), YC + 14, String(k)));
      }
      out.push(tx("lab", X1 - 30, YC + 32, it("t") + " (ns)", "start"));
      out.push(ln("muted", xt(m.tnew), YC - 10, xt(m.tnew), YC), ln("path", xt(m.trel), YC - 10, xt(m.trel), YC));
      out.push(tx("num", xt(m.tnew) - 3, YC - 13, "Newton", "end"),
        tx("num a", xt(m.trel) + 3, YC - 13, vi ? "tương đối tính" : "relativity", "start"));
      var tb = run(v.K);
      if (tb !== null) {
        out.push('<circle class="dot" cx="' + f(xt(tb)) + '" cy="' + YC + '" r="3.2"/>');
        out.push(tx("num", xt(tb), YC + 26, vi ? "đo được" : "measured"));
      }
      var xm0 = xt(v.t);
      out.push('<polygon class="fill-a" points="' + f(xm0) + "," + (YC - 1) + " " + f(xm0 - 4) + "," + (YC - 8) +
        " " + f(xm0 + 4) + "," + (YC - 8) + '"/>');
      out.push(tx("lab", 8, YC - 26, it("t") + " = " + t.num(v.t, 1) + " ns", "start"));
      return out.join("");
    },
  };
})());
