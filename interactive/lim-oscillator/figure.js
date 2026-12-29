/* E3, chapter 13, fig:lim-complex-index. A dense material with one Lorentz resonance, computed, not simulated:
   chi = omega_p^2 / (omega_0^2 - omega^2 + i gamma omega) (eq:lim-chi), with waves as e^{i omega t}, so that
   chi = chi' - i chi'' (eq:lim-chi-parts), and the complex index n - i kappa = sqrt(1 + chi) (eq:lim-complex-index).
   Everything is in units of omega_0: the reader sets p = omega_p / omega_0 (0.10 to 1.50), g = gamma / omega_0 (0.01
   to 0.50) and the place w = omega / omega_0 of a marker (0 to 2), each by its slider.
   With d = 1 - w^2 and D = d^2 + g^2 w^2: chi' = p^2 d / D and chi'' = p^2 g w / D. Then, by eq:lim-dense,
   n = sqrt((|1 + chi| + 1 + chi') / 2), and kappa = chi'' / (2 n) from eq:lim-n-kappa (2 n kappa = chi''), which
   keeps its digits where kappa is small. n > 0 at every w for g > 0, since 1 + chi' > 0 at w = 0, where chi'' = 0.
   R = ((n - 1)^2 + kappa^2) / ((n + 1)^2 + kappa^2), the reflectance at normal incidence from air. The band edge of
   the lossless model is sqrt(1 + p^2) (fig:lim-n-squared). The slope dn/dw at the marker is a central difference
   over w +- 0.0005 (one sided at the ends of the range).
   The sentence says band where 1 + chi' < 0 (the band of reflection), anomalous where dn/dw < 0 (n falls as the
   frequency rises), normal below the resonance (w < 1), above elsewhere (n below 1 and rising).
   (a) n (solid) and kappa (dashed) against w from 0 to 2, from 0 to 3 on the page: a curve breaks where it crosses 3
   and comes back where it falls below 3, and the readouts give the values above. (b) R from 0 to 1. Both are
   sampled at 801 points, 0.0025 in w. A thin line marks n = 1, and the marker is an upright line through both
   plots with a dot on each curve (none for a value above 3).
   At the start values, p = 0.6, g = 0.1, the plots are the still figure e3-13-complex-index. */
phbFigure("lim-oscillator", (function () {
  "use strict";
  var W = 400, H = 312;
  var PX0 = 40, PX1 = 388, SX = (PX1 - PX0) / 2;           // w from 0 to 2
  var AB = 150, AT = 28, AY = (AB - AT) / 3;                // (a): 0 to 3
  var BB = 280, BT = 190, BY = BB - BT;                     // (b): 0 to 1
  var WORDS = {
    en: { a: "(a) index and extinction index", b: "(b) reflectance" },
    vi: { a: "(a) chiết suất và hệ số tắt", b: "(b) độ phản xạ" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function sym(a, k) {
    return it(a) + '<tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) {
    return { p: Math.round(100 * clamp(v.p, 0.1, 1.5)) / 100, g: Math.round(100 * clamp(v.g, 0.01, 0.5)) / 100,
      w: clamp(v.w, 0, 2) };
  }
  // n, kappa, chi', chi'' at w
  function index(p, g, w) {
    var d = 1 - w * w, D = d * d + g * g * w * w, c1 = p * p * d / D, c2 = p * p * g * w / D, a = 1 + c1;
    var n = Math.sqrt((Math.sqrt(a * a + c2 * c2) + a) / 2);
    return { n: n, k: c2 / (2 * n), c1: c1, c2: c2 };
  }
  function refl(n, k) { return ((n - 1) * (n - 1) + k * k) / ((n + 1) * (n + 1) + k * k); }

  function model(v0) {
    var v = inputs(v0), p = v.p, g = v.g, w = v.w, s = index(p, g, w);
    var h = 0.0005, wa = Math.max(0, w - h), wb = Math.min(2, w + h);
    var dn = (index(p, g, wb).n - index(p, g, wa).n) / (wb - wa), say;
    if (1 + s.c1 < 0) say = "band";
    else if (dn < 0) say = "anomalous";
    else if (w < 1) say = "normal";
    else say = "above";
    var edge = Math.sqrt(1 + p * p);
    return { p: p, g: g, w: w, n: s.n, k: s.k, chi1: s.c1, chi2: s.c2, R: refl(s.n, s.k), edge: edge,
      edgeE: edge.toFixed(2), edgeV: edge.toFixed(2).replace(".", ","), dn: dn, say: say };
  }

  function draw(v0, m, t) {
    var w = WORDS[t.lang] || WORDS.en, out = [], k, j;
    function num(x, d) { return t.num(x, d).replace("-", "\u2212"); }
    function X(u) { return PX0 + SX * u; }
    function YA(y) { return AB - AY * Math.min(y, 3); }
    function YB(y) { return BB - BY * y; }
    out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
    out.push(tx("num", 10, 16, w.a + ",  " + sym("ω", "p") + "/" + sym("ω", "0") + " = " + num(m.p, 2) + ",  " +
      it("γ") + "/" + sym("ω", "0") + " = " + num(m.g, 2)));
    out.push(tx("num", 10, BT - 12, w.b));
    // the axes
    for (k = 0; k <= 3; k++) {
      out.push(tx("num", PX0 - 8, YA(k) + 3.5, num(k, 0), "end"));
      if (k > 0) out.push(ln(k === 1 ? "ref" : "grid", PX0, YA(k), PX1, YA(k)));
    }
    for (k = 0; k <= 2; k++) {
      out.push(tx("num", PX0 - 8, YB(k / 2) + 3.5, num(k / 2, k === 1 ? 1 : 0), "end"));
      if (k > 0) out.push(ln("grid", PX0, YB(k / 2), PX1, YB(k / 2)));
    }
    out.push(ln("axis", PX0, AB, PX1, AB), ln("axis", PX0, AB, PX0, AT - 4));
    out.push(ln("axis", PX0, BB, PX1, BB), ln("axis", PX0, BB, PX0, BT - 4));
    for (k = 0; k <= 4; k++) {
      out.push(ln("tick", X(k / 2), AB, X(k / 2), AB + 3), ln("tick", X(k / 2), BB, X(k / 2), BB + 3));
      out.push(tx("num", X(k / 2), BB + 13, num(k / 2, k % 2 ? 1 : 0), "middle"));
    }
    out.push(tx("num", PX1 - 40, BB + 28, it("ω") + "/" + sym("ω", "0")));
    // the legend of (a)
    out.push(ln("path", 300, 42, 318, 42, ' style="stroke-width:1.2"'), tx("num", 322, 45.5, it("n")));
    out.push(ln("alt", 340, 42, 358, 42), tx("num", 362, 45.5, it("κ")));
    // the curves; n and kappa break where they leave the top of plot (a), at 3
    var us = [], ns = [], ks = [], pr = [];
    for (j = 0; j <= 800; j++) {
      var u = j / 400, s = index(m.p, m.g, u);
      us.push(u); ns.push(s.n); ks.push(s.k);
      pr.push(f(X(u)) + "," + f(YB(refl(s.n, s.k))));
    }
    function pieces(ys, cls) {
      var run = [], i, q;
      function flush() {
        if (run.length > 1) out.push('<polyline class="' + cls + '" points="' + run.join(" ") + '"/>');
        run = [];
      }
      for (i = 0; i < ys.length; i++) {
        if (ys[i] <= 3) {
          if (i > 0 && ys[i - 1] > 3) {
            q = (ys[i - 1] - 3) / (ys[i - 1] - ys[i]);
            run.push(f(X(us[i - 1] + q * (us[i] - us[i - 1]))) + "," + f(YA(3)));
          }
          run.push(f(X(us[i])) + "," + f(YA(ys[i])));
        } else if (i > 0 && ys[i - 1] <= 3) {
          q = (3 - ys[i - 1]) / (ys[i] - ys[i - 1]);
          run.push(f(X(us[i - 1] + q * (us[i] - us[i - 1]))) + "," + f(YA(3)));
          flush();
        }
      }
      flush();
    }
    pieces(ks, "alt");
    pieces(ns, 'path" style="stroke-width:1.2');
    out.push('<polyline class="path" style="stroke-width:1.2" points="' + pr.join(" ") + '"/>');
    // the marker
    var xm = X(m.w);
    out.push(ln("ref", xm, AT - 2, xm, AB), ln("ref", xm, BT - 2, xm, BB));
    if (m.n <= 3) out.push('<circle class="dot-a" cx="' + f(xm) + '" cy="' + f(YA(m.n)) + '" r="3"/>');
    if (m.k <= 3) out.push('<circle class="dot" cx="' + f(xm) + '" cy="' + f(YA(m.k)) + '" r="2.6"/>');
    out.push('<circle class="dot-a" cx="' + f(xm) + '" cy="' + f(YB(m.R)) + '" r="3"/>');
    return out.join("");
  }

  return { view: "0 0 " + W + " " + H, model: model, draw: draw };
})());
