/* A1, chapter 12, fig:bbg-abundances, moving: the light elements of the first minutes against the baryon density.
   The reader moves eta10 = 1e10 n_b / n_gamma from 4 to 8 and a line crosses the three panels of the Schramm plot
   of figs/A1/a1-12-abundances.py (the still figure), with the same fits (steigman2012, eqs. 16 to 18, in the form
   of kneller2004 over 4 < eta10 < 8; the helium fit taken to a neutron mean life of 878.4 s with 2e-4 per second,
   steigman2007):
     Y_p = 0.2471 + 0.0016 (eta10 - 6),  1e5 D/H = 2.60 (6 / eta10)^1.6,  1e10 Li/H = 4.82 (eta10 / 6)^2.
   Observed bands (1 sigma): Y_p = 0.2453 +- 0.0034 (aver2021), 1e5 D/H = 2.527 +- 0.030 (cooke2018),
   1e10 Li/H = 1.6 +- 0.3 (sbordone2010, as quoted by fields2020). The CMB band: Omega_b h^2 = 0.02237 +- 0.00015
   (planck2020), with eta10 = 273.754 Omega_b h^2 (fields2020, eq. A24), 6.124 +- 0.041. Helium and deuterium
   are both inside their bands only for 6.063 < eta10 < 6.153; lithium is above its band all across. */
phbFigure("bbg-abundances", (function () {
  var W = 640, H = 394;
  var ETA_PER_OMEGA = 273.754;
  var Y6 = 0.2477 + 2e-4 * (878.4 - 881.5);
  var ETA_CMB = ETA_PER_OMEGA * 0.02237, ETA_ERR = ETA_PER_OMEGA * 0.00015;
  var OBS = { Y: [0.2453, 0.0034], D: [2.527, 0.030], L: [1.6, 0.3] };
  var E0 = 4, E1 = 8, X0 = 90, X1 = 600, PH = 92, GAP = 16, TOP = 46;
  var L10 = Math.log10;
  var PANELS = [
    { key: "Y", lo: 0.238, hi: 0.2545, log: false, ticks: [0.24, 0.245, 0.25], labs: ["0.240", "0.245", "0.250"],
      name: 'Y<tspan class="sub" dy="3">p</tspan>', right: false },
    { key: "D", lo: L10(1.4), hi: L10(6), log: true, ticks: [2, 3, 4, 5], labs: ["2", "3", "4", "5"],
      name: '10<tspan class="sup" dy="-4">5</tspan><tspan dy="4"> D/H</tspan>', right: true },
    { key: "L", lo: 0, hi: 1, log: true, ticks: [1, 2, 5, 10], labs: ["1", "2", "5", "10"],
      name: '10<tspan class="sup" dy="-4">10</tspan><tspan dy="4"> </tspan>' +
        '<tspan class="sup" dy="-4">7</tspan><tspan dy="4">Li/H</tspan>',
      right: false },
  ];

  function helium(e) { return Y6 + 0.0016 * (e - 6); }
  function deuterium(e) { return 2.60 * Math.pow(6 / e, 1.6); }
  function lithium(e) { return 4.82 * Math.pow(e / 6, 2); }
  var FN = { Y: helium, D: deuterium, L: lithium };
  function inside(v, b) { return Math.abs(v - b[0]) <= b[1]; }

  function f2(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f2(x1) + '" y1="' + f2(y1) + '" x2="' + f2(x2) + '" y2="' + f2(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f2(x) + '" cy="' + f2(y) + '" r="' + f2(r) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" width="' + f2(w) + '" height="' + f2(h) + '"/>';
  }
  function num(x, d, vi) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }
  function X(e) { return X0 + (e - E0) / (E1 - E0) * (X1 - X0); }
  function top(i) { return TOP + i * (PH + GAP); }
  function Y(p, i, v) { return top(i) + PH - ((p.log ? L10(v) : v) - p.lo) / (p.hi - p.lo) * PH; }
  var CURVES = null;
  function curves() {
    if (CURVES) return CURVES;
    CURVES = PANELS.map(function (p, i) {
      var d = "";
      for (var k = 0; k <= 200; k++) {
        var e = E0 + k * (E1 - E0) / 200;
        d += (k ? "L" : "M") + f2(X(e)) + " " + f2(Y(p, i, FN[p.key](e)));
      }
      return '<path class="path" d="' + d + '"/>';
    });
    return CURVES;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = v.eta, y = helium(e), d = deuterium(e), l = lithium(e);
      var iy = inside(y, OBS.Y), id = inside(d, OBS.D), il = inside(l, OBS.L);
      function word(ok, vi) { return ok ? (vi ? "trong" : "inside") : (vi ? "ngoài" : "outside"); }
      return {
        eta: e, omega: e / ETA_PER_OMEGA, Y: y, D: d, L: l, in_Y: iy, in_D: id, in_L: il, Lx: l / OBS.L[0],
        eta_en: num(e, 2, false), eta_vi: num(e, 2, true), Y_en: num(y, 4, false), Y_vi: num(y, 4, true),
        D_en: num(d, 2, false), D_vi: num(d, 2, true), L_en: num(l, 2, false), L_vi: num(l, 2, true),
        Lx_en: num(l / OBS.L[0], 1, false), Lx_vi: num(l / OBS.L[0], 1, true),
        wY_en: word(iy, false), wY_vi: word(iy, true), wD_en: word(id, false), wD_vi: word(id, true),
        wL_en: word(il, false), wL_vi: word(il, true),
        say: iy && id && !il ? "match" : "miss",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect("bg", 0, 0, W, H)], c = curves();
      var xa = X(ETA_CMB - ETA_ERR), xb = X(ETA_CMB + ETA_ERR);
      PANELS.forEach(function (p, i) {
        var y0 = top(i), b = OBS[p.key];
        [4, 5, 6, 7, 8].forEach(function (e) { out.push(ln("grid", X(e), y0, X(e), y0 + PH)); });
        p.ticks.forEach(function (tk, k) {
          var yy = Y(p, i, tk);
          out.push(ln("grid", X0, yy, X1, yy), ln("tick", X0 - 4, yy, X0, yy),
            tx("num", X0 - 7, yy + 3.5, vi ? p.labs[k].replace(".", ",") : p.labs[k], "end"));
        });
        var hi = Y(p, i, b[0] + b[1]), lo = Y(p, i, b[0] - b[1]);
        out.push(rect("fill-grid", X0, hi, X1 - X0, Math.max(lo - hi, 1.5)));
        out.push(rect("fill-soft", xa, y0, xb - xa, PH));
        out.push(c[i]);
        out.push(rect("axis", X0, y0, X1 - X0, PH));
        [4, 5, 6, 7, 8].forEach(function (e) { out.push(ln("tick", X(e), y0 + PH, X(e), y0 + PH - 4)); });
        out.push(tx("lab", p.right ? X1 - 58 : X0 + 8, y0 + 16, p.name, "start"));
        var word = vi ? "quan sát" : "observed";
        out.push(tx("num", X1 - 8, p.key === "D" ? lo + 13 : (lo + hi) / 2 + 3.5, word, "end"));
        out.push(circ("dot-a", X(v.eta), Y(p, i, m[p.key]), 3.5));
      });
      var yb = top(2) + PH;
      [4, 5, 6, 7, 8].forEach(function (e) { out.push(tx("num", X(e), yb + 15, String(e))); });
      out.push(tx("num", X1 - 34, yb + 31, "10<tspan class=\"sup\" dy=\"-4\">10</tspan>" +
        '<tspan class="it" dy="4"> η</tspan>', "start"));
      [0.015, 0.02, 0.025].forEach(function (o) {
        var s = o.toFixed(3);
        out.push(ln("tick", X(ETA_PER_OMEGA * o), TOP, X(ETA_PER_OMEGA * o), TOP + 4),
          tx("num", X(ETA_PER_OMEGA * o), TOP - 6, vi ? s.replace(".", ",") : s));
      });
      out.push(tx("num", 24, TOP - 6, 'Ω<tspan class="sub" dy="3">b</tspan>' +
        '<tspan class="it" dy="-3">h</tspan><tspan class="sup" dy="-4">2</tspan>', "start"));
      out.push(tx("num", xb + 4, TOP + 20, "CMB", "start"));
      out.push(ln("ref", X(v.eta), TOP - 2, X(v.eta), yb + 2));
      return out.join("");
    },
  };
})());
