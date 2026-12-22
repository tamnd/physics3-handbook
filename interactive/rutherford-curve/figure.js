/* Q1, chapter 6, fig:rth-cross-section. The Rutherford formula eq:rth-rutherford for alpha particles (z = 2) of
   kinetic energy K on gold (Z = 79): dsigma/dOmega = (d/4)^2 / sin^4(theta/2) with d = zZe^2/(4 pi eps0 K) of
   eq:rth-closest, in b/sr (1 b = 100 fm^2), as dsdo() of figs/Q1/q1-06-cross-section.py. The plot has the same axes,
   theta from 0 to 180 degrees and a logarithmic scale from 0.1 to 1e5 b/sr. The thin curve is the still picture,
   K = 7.7 MeV, with its dots at 10, 30 and 90 degrees; the curve in colour is for the reader's K, and its dot is at
   the reader's angle. At the start values the curve in colour lies on the thin one. */
phbFigure("rutherford-curve", (function () {
  var COUL = 1.602176634e-19 / (4 * Math.PI * 8.8541878188e-12) * 1e15 / 1e6;   // MeV fm, as COUL of _q1_06.py
  var ZZ = 2 * 79, K0 = 7.7;
  var LM = 46, TOP = 26, SX = 300 / 180, SY = 30;      // px per degree and per decade
  var W = LM + 300 + 14, H = TOP + 6 * SY + 34;
  function f(x) { return Number(x).toFixed(2); }
  function px(t) { return LM + SX * t; }
  function py(lg) { return TOP + SY * (5 - lg); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function a0(K) { var d = ZZ * COUL / K; return d * d / 16 / 100; }            // b, (d/4)^2
  function dsdo(K, t) { return a0(K) / Math.pow(Math.sin(t * Math.PI / 360), 4); }
  // the curve from where it enters the plot at 1e5 b/sr to 180 degrees
  function curve(K, cls) {
    var t0 = 360 / Math.PI * Math.asin(Math.pow(a0(K) / 1e5, 0.25)), pts = [];
    for (var i = 0; i <= 400; i++) {
      var t = t0 + (180 - t0) * i / 400;
      pts.push(f(px(t)) + "," + f(py(Math.log10(dsdo(K, t)))));
    }
    return '<polyline class="' + cls + '" points="' + pts.join(" ") + '"/>';
  }
  function dot(c, K, t, r) {
    var lg = Math.log10(dsdo(K, t));
    return lg > 5 ? "" : '<circle class="' + c + '" cx="' + f(px(t)) + '" cy="' + f(py(lg)) + '" r="' + r + '"/>';
  }

  return {
    view: "0 0 " + f(W) + " " + f(H),
    model: function (v) {
      var d = ZZ * COUL / v.K;
      return { ds: dsdo(v.K, v.th), b: d / 2 / Math.tan(v.th * Math.PI / 360), ratio: (K0 / v.K) * (K0 / v.K),
        say: Math.abs(v.K - K0) < 1e-9 ? "same" : "other" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>'], k;
      var ys = [t.num(0.1, 1), "1", "10", "100"];
      for (k = 0; k <= 180; k += 30) {
        out.push(ln("grid", px(k), py(-1), px(k), py(5)), tx("num", px(k), py(-1) + 13, String(k)));
      }
      for (k = -1; k <= 5; k++) {
        out.push(ln("grid", px(0), py(k), px(180), py(k)));
        out.push(tx("num", px(0) - 4, py(k) + 3.5, k < 3 ? ys[k + 1] : "10" + '<tspan class="sup" dy="-4">' + k +
          "</tspan>", "end"));
      }
      out.push(ln("axis", px(0), py(-1), px(180), py(-1)), ln("axis", px(0), py(-1), px(0), py(5)));
      out.push(tx("lab", px(180), py(-1) + 27, it("θ") + " (°)", "end"));
      out.push(tx("lab", px(0) - 40, TOP - 10, "d" + it("σ") + "/d" + it("Ω") + " (b/sr)", "start"));
      out.push(curve(K0, "muted"), dot("dot", K0, 10, 2.4), dot("dot", K0, 30, 2.4), dot("dot", K0, 90, 2.4));
      out.push(curve(v.K, "path"), dot("dot-a", v.K, v.th, 3.4));
      out.push(tx("lab a", W - 14, TOP - 10, it("K") + " = " + t.num(v.K, 1) + " MeV", "end"));
      return out.join("");
    },
  };
})());
