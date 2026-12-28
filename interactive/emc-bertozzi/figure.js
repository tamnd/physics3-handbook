/* R1, chapter 8, fig:emc-bertozzi. The speed of an electron of kinetic energy K against K on a log scale from 0.05 to
   20 MeV, as panel (a) of figs/R1/r1-08-bertozzi.py: eq:emc-beta-k, solid, Newton's sqrt(2K/mc^2), dashed and cut at
   u/c = 1.25, the line u = c, dotted, and the five runs of Bertozzi [bertozzi1964] (data/Q1/bertozzi1964), with
   u/c = L/(ct) over L = 8.4 m. The reader sets log10(K/MeV); two dots mark the electron on both curves. Below, the
   times of flight over L, and a track of 8.4 m that shows where the electron is when the light reaches the end:
   (1 - u/c) L behind it. The start value is the electron of 1 MeV of ex:emc-electron-mev. */
phbFigure("emc-bertozzi", (function () {
  var W = 460, H = 310, MC2 = 0.51099895, L = 8.4, C = 299792458;
  var X0 = 50, X1 = 430, LK0 = -1.3, LK1 = 1.3, Y0 = 170, YS = 115.2, TOP = 1.25;
  var RUNS = [[0.5, 3.23], [1.0, 3.08], [1.5, 2.92], [4.5, 2.84], [15, 2.80]];   // K in MeV, t in 1e-8 s
  var TX0 = 50, TX1 = 410, TY = 286;                                          // the track of 8.4 m
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '" fill="none" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); })
      .join(" ") + '"' + (extra || "") + "/>";
  }
  function gx(lk) { return X0 + (X1 - X0) * (lk - LK0) / (LK1 - LK0); }
  function gy(b) { return Y0 - YS * b; }
  function beta(K) { return Math.sqrt(K * (K + 2 * MC2)) / (K + MC2); }
  function betaN(K) { return Math.sqrt(2 * K / MC2); }
  var DASH = ' stroke-dasharray="5 3"', DOT = ' stroke-dasharray="1.5 2.5"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var K = Math.pow(10, v.lk), b = beta(K), bn = betaN(K);
      var say = K < 0.5 * MC2 ? "slow" : (b >= 0.99 ? "near" : "over");
      return { K: K, beta: b, betaN: bn, t: L / (b * C) * 1e8, tN: L / (bn * C) * 1e8, gap: (1 - b) * L,
        gamma: (K + MC2) / MC2, say: say };
    },
    draw: function (v, m, t) {
      var out = [], k, vi = t.lang === "vi", lk;
      var n = function (x, d) { return t.num(x, d); };    // every number here is positive
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the axes, the ticks and the names
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, gy(TOP)));
      [[0.1, 1], [0.2, 1], [0.5, 1], [1, 0], [2, 0], [5, 0], [10, 0], [20, 0]].forEach(function (q) {
        var x = gx(Math.log10(q[0]));
        out.push(ln("tick", x, Y0, x, Y0 + 4), tx("num", x, Y0 + 14, n(q[0], q[1])));
      });
      [[0, 0], [0.5, 1], [1, 0]].forEach(function (q) {
        out.push(ln("tick", X0 - 4, gy(q[0]), X0, gy(q[0])), tx("num", X0 - 7, gy(q[0]) + 3.5, n(q[0], q[1]), "end"));
      });
      out.push(tx("lab", X1, Y0 + 29, it("K") + " (MeV)", "end"), tx("lab", X0 - 4, gy(TOP) - 8, it("u") + "/" + it("c"), "start"));
      // the line u = c, the two curves and the runs
      out.push(ln("muted", X0, gy(1), X1, gy(1), DOT), tx("lab", X0 + 6, gy(1) - 5, it("u") + " = " + it("c"), "start"));
      var ein = [], nw = [], lkTop = Math.log10(0.5 * TOP * TOP * MC2);
      for (k = 0; k <= 104; k++) {
        lk = LK0 + (LK1 - LK0) * k / 104; ein.push([gx(lk), gy(beta(Math.pow(10, lk)))]);
        lk = LK0 + (lkTop - LK0) * k / 104; nw.push([gx(lk), gy(betaN(Math.pow(10, lk)))]);
      }
      out.push(poly("path a", ein), poly("muted", nw, DASH));
      RUNS.forEach(function (r) {
        out.push('<circle class="dot" cx="' + f(gx(Math.log10(r[0]))) + '" cy="' + f(gy(L / (C * r[1] * 1e-8))) + '" r="2.4"/>');
      });
      out.push(tx("lab", gx(Math.log10(0.22)), gy(1.12), "Newton", "end"), tx("lab a", gx(Math.log10(5)), gy(0.86), "Einstein"));
      // the electron on both curves
      out.push('<circle class="dot-a" cx="' + f(gx(v.lk)) + '" cy="' + f(gy(m.beta)) + '" r="3.2"/>');
      if (m.betaN <= TOP) {
        out.push('<circle class="dot" cx="' + f(gx(v.lk)) + '" cy="' + f(gy(m.betaN)) + '" r="3.2"/>');
      }
      // the numbers: the speeds and the times of flight over 8.4 m
      var e8 = " \u00d7 10" + sup("\u22128") + " s", c2 = 250;
      out.push(tx("lab a", X0, 217, it("K") + " = " + n(m.K, m.K < 1 ? 3 : 2) + " MeV", "start"));
      out.push(tx("lab", c2, 217, (vi ? "ánh sáng: " : "light: ") + it("t") + " = " + n(L / C * 1e8, 3) + e8, "start"));
      out.push(tx("lab", X0, 235, "Einstein: " + it("u") + "/" + it("c") + " = " + n(m.beta, 5), "start"));
      out.push(tx("lab", c2, 235, it("t") + " = " + n(m.t, 3) + e8, "start"));
      out.push(tx("lab", X0, 253, "Newton: " + it("u") + "/" + it("c") + " = " + n(m.betaN, 3), "start"));
      out.push(tx("lab", c2, 253, it("t") + " = " + n(m.tN, 3) + e8, "start"));
      // the track: where the electron is when the light reaches the end
      out.push(ln("axis", TX0, TY, TX1, TY), ln("tick", TX0, TY - 4, TX0, TY + 4), ln("tick", TX1, TY - 4, TX1, TY + 4));
      out.push(tx("num", TX0 - 7, TY + 3.5, "0", "end"), tx("num", TX1 + 7, TY + 3.5, n(L, 1) + " m", "start"));
      out.push('<circle class="dot" cx="' + f(TX1) + '" cy="' + f(TY) + '" r="3.2"/>');
      out.push('<circle class="dot-a" cx="' + f(TX0 + (TX1 - TX0) * m.beta) + '" cy="' + f(TY) + '" r="3.2"/>');
      var xe = TX0 + (TX1 - TX0) * m.beta;
      out.push(tx("num", TX1, TY + 16, vi ? "ánh sáng" : "light"), tx("num", Math.min(xe + 24, TX1 - 32), TY + 16, "electron", "end"));
      out.push(tx("lab", (TX0 + TX1) / 2, TY - 11, vi ? "Khi ánh sáng tới đích, electron còn cách đích " + n(m.gap, 3) + " m" :
        "When the light reaches the end, the electron is " + n(m.gap, 3) + " m behind"));
      return out.join("");
    },
  };
})());
