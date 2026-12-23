/* Q1, chapter 3, fig:bbr-firas-fit. The 43 points of the COBE FIRAS monopole spectrum (data/Q1/cobe-firas, Fixsen
   and others 1996, Table 4: wavenumber in 1/cm, radiance in MJy/sr and its standard uncertainty in kJy/sr), compared
   with Planck's law at the temperature T = 2.725 K + d that the reader sets. Left: the residuals over their
   standard uncertainties against frequency; a residual beyond the axis is drawn as a triangle at its edge. Right:
   chi^2 against d, as in figs/Q1/q1-03-firas-fit.py, with the reader's chi^2 as a dot. The best temperature is
   found as in that program, by two steps of the linearized least squares from 2.725 K. */
phbFigure("firas-fit", (function () {
  var H = 6.62607015e-34, C = 299792458.0, K_B = 1.380649e-23, MJY = 1e-20;
  var RAW = [
    [2.27, 200.723, 14], [2.72, 249.508, 19], [3.18, 293.024, 25], [3.63, 327.770, 23], [4.08, 354.081, 22],
    [4.54, 372.079, 21], [4.99, 381.493, 18], [5.45, 383.478, 18], [5.90, 378.901, 16], [6.35, 368.833, 14],
    [6.81, 354.063, 13], [7.26, 336.278, 12], [7.71, 316.076, 11], [8.17, 293.924, 10], [8.62, 271.432, 11],
    [9.08, 248.239, 12], [9.53, 225.940, 14], [9.98, 204.327, 16], [10.44, 183.262, 18], [10.89, 163.830, 22],
    [11.34, 145.750, 22], [11.80, 128.835, 23], [12.25, 113.568, 23], [12.71, 99.451, 23], [13.16, 87.036, 22],
    [13.61, 75.876, 21], [14.07, 65.766, 20], [14.52, 57.008, 19], [14.97, 49.223, 19], [15.43, 42.267, 19],
    [15.88, 36.352, 21], [16.34, 31.062, 23], [16.79, 26.580, 26], [17.24, 22.644, 28], [17.70, 19.255, 30],
    [18.15, 16.391, 32], [18.61, 13.811, 33], [19.06, 11.716, 35], [19.51, 9.921, 41], [19.97, 8.364, 55],
    [20.42, 7.087, 88], [20.87, 5.801, 155], [21.33, 4.523, 282]];
  var PTS = RAW.map(function (r) {
    var g = r[0] * 100 * C / 1e9;
    return [g * 1e9, r[1] * MJY, (r[2] / 1000) * MJY, g];
  });
  function bnu(nu, t) {
    var x = H * nu / (K_B * t);
    return x > 700 ? 0 : 2 * H * Math.pow(nu, 3) / Math.pow(C, 2) / Math.expm1(x);
  }
  function chi2(t) {
    return PTS.reduce(function (a, p) { var z = (p[1] - bnu(p[0], t)) / p[2]; return a + z * z; }, 0);
  }
  var TB = 2.725, k, A;
  for (k = 0; k < 2; k++) {
    var J = PTS.map(function (p) {
      var x = H * p[0] / (K_B * TB);
      return bnu(p[0], TB) * x * Math.exp(x) / Math.expm1(x) / TB;
    });
    A = 0;
    var num = 0;
    PTS.forEach(function (p, i) { A += J[i] * J[i] / (p[2] * p[2]); });
    var t0 = TB;
    PTS.forEach(function (p, i) { num += J[i] * (p[1] - bnu(p[0], t0)) / (p[2] * p[2]); });
    TB += num / A;
  }
  var CMIN = chi2(TB), DB = (TB - 2.725) * 1e6;
  var W = 400, HT = 232, TOP = 22, BOT = 192;
  var L = { x0: 44, x1: 186, a: 0, b: 700, y0: -3, y1: 3 }, R = { x0: 256, x1: 392, a: -10, b: 40, y0: 43, y1: 56 };
  function f(x) { return Number(x).toFixed(2); }
  function px(P, v) { return P.x0 + (P.x1 - P.x0) * (v - P.a) / (P.b - P.a); }
  function py(P, v) { return BOT - (BOT - TOP) * (v - P.y0) / (P.y1 - P.y0); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function frame(P, xt, yt, xl, yl, dg) {
    var o = [ln("axis", P.x0, BOT, P.x1, BOT), ln("axis", P.x0, BOT, P.x0, TOP)];
    xt.forEach(function (v) {
      o.push(ln("tick", px(P, v), BOT, px(P, v), BOT + 3), tx("num", px(P, v), BOT + 13, dg(v)));
    });
    yt.forEach(function (v) {
      o.push(ln("tick", P.x0 - 3, py(P, v), P.x0, py(P, v)), tx("num", P.x0 - 5, py(P, v) + 3.5, dg(v), "end"));
    });
    o.push(tx("lab", P.x1, BOT + 27, xl, "end"), tx("lab", P.x0 - 4, TOP - 9, yl, "start"));
    return o;
  }
  function zs(t) { return PTS.map(function (p) { return [p[3], (p[1] - bnu(p[0], t)) / p[2]]; }); }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var t = 2.725 + v.d * 1e-6, c = chi2(t);
      var n1 = zs(t).filter(function (q) { return Math.abs(q[1]) < 1; }).length;
      return { T: t, chi2: c, dchi: c - CMIN, n1: n1, say: c - CMIN <= 1 ? "inside" : "outside" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var n0 = function (q) { return t.num(q, 0); };
      out.push('<rect class="fill-soft" x="' + f(L.x0) + '" y="' + f(py(L, 1)) + '" width="' + f(L.x1 - L.x0) +
        '" height="' + f(py(L, -1) - py(L, 1)) + '"/>');
      out = out.concat(frame(L, [0, 200, 400, 600], [-3, -2, -1, 0, 1, 2, 3], it("ν") + " (GHz)",
        "(" + it("I") + " − " + it("B") + '<tspan class="sub" dy="3">ν</tspan><tspan dy="-3">)/</tspan>' +
          it("σ"), n0));
      out.push(ln("muted", L.x0, py(L, 0), L.x1, py(L, 0)));
      zs(m.T).forEach(function (q) {
        var x = px(L, q[0]), y;
        if (q[1] > L.y1 || q[1] < L.y0) {
          var s = q[1] > L.y1 ? 1 : -1;
          y = py(L, q[1] > L.y1 ? L.y1 : L.y0);
          out.push('<polygon class="dot-a" points="' + f(x) + "," + f(y) + " " + f(x - 3.5) + "," + f(y + 6 * s) +
            " " + f(x + 3.5) + "," + f(y + 6 * s) + '"/>');
        } else {
          out.push('<circle class="dot" cx="' + f(x) + '" cy="' + f(py(L, q[1])) + '" r="2"/>');
        }
      });
      out = out.concat(frame(R, [-10, 0, 10, 20, 30, 40], [44, 48, 52, 56],
        it("T") + " − " + t.num(2.725, 3) + " K (µK)", it("χ") + '<tspan class="sup" dy="-4">2</tspan>', n0));
      var pts = [], d;
      for (k = 0; k <= 100; k++) {
        d = -10 + 50 * k / 100;
        pts.push(f(px(R, d)) + "," + f(py(R, chi2(2.725 + d * 1e-6))));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      var y1 = f(py(R, CMIN + 1));
      out.push('<line class="ref" stroke-dasharray="1.5 2.5" x1="' + f(R.x0) + '" y1="' + y1 + '" x2="' + f(R.x1) +
        '" y2="' + y1 + '"/>');
      out.push('<circle class="dot" cx="' + f(px(R, DB)) + '" cy="' + f(py(R, CMIN)) + '" r="2.4"/>',
        tx("num", px(R, DB), py(R, CMIN) + 13, t.num(CMIN, 1)));
      out.push('<circle class="dot-a" cx="' + f(px(R, v.d)) + '" cy="' + f(py(R, m.chi2)) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());
