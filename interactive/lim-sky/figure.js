/* E3, chapter 13, fig:lim-sky. The colours of the sky overhead and of the disc of the Sun in a model of clean air,
   computed, not simulated, as in figs/E3/_e3_13d.py: one scattering, eq:lim-zenith L = S (1 + sin^2 h) tau e^-tau (1 -
   e^-((m - 1) tau)) / ((m - 1) tau) (the last factor 1 for (m - 1) tau < 1e-9), and the disc of the Sun S e^-(tau m).
   tau = 2.15e29 x 1.05 x sigma, sigma = (32 pi^3 / 3) (n - 1)^2 / (N^2 lambda^4) with N = 2.547e25 m^-3 and n - 1 of
   Edlen at 15 C, (n - 1) 1e8 = 8342.13 + 2406030 / (130 - s^2) + 15997 / (38.9 - s^2), s = 1000 / lambda in 1/um
   (eq:lim-rayleigh-air, der:lim-air). The air mass of Kasten and Young, m = 1 / (sin h + 0.50572 (h +
   6.07995)^-1.6364). S is a black body at 5772 K. No ozone, dust or multiple scattering. The reader sets the height h
   of the Sun, 0 to 90 degrees. The colour of a spectrum: X, Y, Z summed over 380 to 780 nm in steps of 5 nm with the
   CIE 1931 functions of Wyman, Sloan and Shirley (2013), the matrix to linear sRGB, each channel divided by its value
   for the Sun above the air (sunlight is white), scaled so that the largest channel is 1 (the same brightness in the
   sense of HSB), negative channels clipped to 0, gamma encoded. (a) The spectrum of the sky overhead at h (solid, the
   accent) and at 5 degrees (dashed, fixed, named in a legend above the plot), each scaled to 1 at its top, from 380 to
   780 nm on a grid of 1 nm. (b) Two rows of squares, the sky overhead (upper) and the Sun (lower), for h = 90, 60, 45,
   30, 20, 10, 5, 2 and 0 degrees, and over them a pair of squares edged in the accent with the colours at h, at its
   place between the columns. The readout: m, the shares e^-(tau m) of the sunlight at 450 and 700 nm that reach the
   ground, the top of the spectrum of the sky (nm, on the grid of 1 nm), and the brightness Y of the sky overhead
   relative to its value with the Sun at 90 degrees. The sentence: high for h >= 20, low for 4 <= h < 20, horizon below
   4. At the start value h = 60 the plots are the still figure e3-13-sky, with the marker on the column of 60
   degrees. */
phbFigure("lim-sky", (function () {
  "use strict";
  var W = 520, H = 236;
  var AX0 = 46, AX1 = 250, AB = 186, AT = 46;              // (a): 380 to 780 nm, 0 to 1
  var BX0 = 284, PITCH = 26, SQ = 21, SKY_Y = 70, SUN_Y = 120;
  var HS = [90, 60, 45, 30, 20, 10, 5, 2, 0];
  var N_MOL = 2.547e25, COLUMN = 2.15e29, KING = 1.05, T_SUN = 5772;
  var C2 = 6.62607015e-34 * 2.99792458e8 / 1.380649e-23;
  var M = [[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]];
  var WORDS = {
    en: { a: "(a) spectrum of the sky overhead", b: "(b) colours", sky: "sky overhead", sun: "Sun" },
    vi: { a: "(a) phổ của bầu trời trên đỉnh đầu", b: "(b) màu", sky: "bầu trời trên đỉnh đầu", sun: "Mặt Trời" },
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
  function rect(x, y, s, fill, stroke, sw) {
    return '<rect x="' + f(x) + '" y="' + f(y) + '" width="' + f(s) + '" height="' + f(s) + '" style="fill:' + fill +
      ";stroke:" + stroke + ";stroke-width:" + sw + '"/>';
  }

  // the model, as _e3_13d
  function edlen(nm) {
    var s2 = (1000 / nm) * (1000 / nm);
    return (8342.13 + 2406030 / (130 - s2) + 15997 / (38.9 - s2)) * 1e-8;
  }
  function tau(nm) {
    var lam = nm * 1e-9, e = edlen(nm);
    return COLUMN * KING * (32 * Math.pow(Math.PI, 3) / 3 * e * e / (N_MOL * N_MOL * Math.pow(lam, 4)));
  }
  function airmass(h) {
    return 1 / (Math.sin(h * Math.PI / 180) + 0.50572 * Math.pow(h + 6.07995, -1.6364));
  }
  function sun(nm) {
    var lam = nm * 1e-9;
    return 1 / (Math.pow(lam, 5) * (Math.exp(C2 / (lam * T_SUN)) - 1)) * 1e-30;
  }
  function zenith(nm, h, m) {
    var t = tau(nm), x = (m - 1) * t, s = Math.sin(h * Math.PI / 180);
    var last = x > 1e-9 ? -Math.expm1(-x) / x : 1;
    return sun(nm) * (1 + s * s) * t * Math.exp(-t) * last;
  }
  function disc(nm, m) { return sun(nm) * Math.exp(-tau(nm) * m); }
  function cie(nm) {
    function g(mu, s1, s2) { var u = (nm - mu) / (nm < mu ? s1 : s2); return Math.exp(-0.5 * u * u); }
    return [1.056 * g(599.8, 37.9, 31.0) + 0.362 * g(442.0, 16.0, 26.7) - 0.065 * g(501.1, 20.4, 26.2),
      0.821 * g(568.8, 46.9, 40.5) + 0.286 * g(530.9, 16.3, 31.1),
      1.217 * g(437.0, 11.8, 36.0) + 0.681 * g(459.0, 26.0, 13.8)];
  }
  var LAMS = [], CMF = [], k;
  for (k = 0; k <= 80; k++) { LAMS.push(380 + 5 * k); CMF.push(cie(380 + 5 * k)); }
  function xyz(fn) {
    var X = 0, Y = 0, Z = 0, i, s;
    for (i = 0; i < LAMS.length; i++) {
      s = fn(LAMS[i]);
      X += CMF[i][0] * s; Y += CMF[i][1] * s; Z += CMF[i][2] * s;
    }
    return [X, Y, Z];
  }
  function lin(fn) {
    var c = xyz(fn);
    return M.map(function (r) { return r[0] * c[0] + r[1] * c[1] + r[2] * c[2]; });
  }
  var SUNL = lin(sun);
  function colour(fn) {
    var v = lin(fn).map(function (a, i) { return a / SUNL[i]; }), top = Math.max(v[0], v[1], v[2]);
    return v.map(function (a) { return a / top; });
  }
  function enc(v) {
    v = Math.min(1, Math.max(0, v));
    return v <= 0.0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - 0.055;
  }
  function hex(c) {
    return "#" + c.map(function (v) {
      var s = Math.floor(255 * enc(v) + 0.5).toString(16).toUpperCase();
      return s.length < 2 ? "0" + s : s;
    }).join("");
  }
  var M90 = airmass(90);
  var Y90 = xyz(function (nm) { return zenith(nm, 90, M90); })[1];
  function spectrum(h) {               // the sky overhead on the grid of 1 nm, scaled to 1 at its top
    var m = airmass(h), ys = [], top = -1, peak = 380, j, v;
    for (j = 0; j <= 400; j++) {
      v = zenith(380 + j, h, m);
      ys.push(v);
      if (v > top) { top = v; peak = 380 + j; }
    }
    return { ys: ys.map(function (y) { return y / top; }), peak: peak };
  }
  function colours(h) {
    var m = airmass(h);
    return { sky: hex(colour(function (nm) { return zenith(nm, h, m); })),
      sun: hex(colour(function (nm) { return disc(nm, m); })) };
  }
  var S5 = spectrum(5).ys;
  var STRIP = HS.map(colours);
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }

  function model(v0) {
    var h = clamp(v0.h, 0, 90), m = airmass(h), sp = spectrum(h), c = colours(h);
    var y = xyz(function (nm) { return zenith(nm, h, m); })[1] / Y90;
    return { h: h, m: m, t450: Math.exp(-tau(450) * m), t700: Math.exp(-tau(700) * m), peak: sp.peak, bright: y,
      sky: c.sky, sun: c.sun, say: h >= 20 ? "high" : (h >= 4 ? "low" : "horizon") };
  }

  function draw(v0, m, t) {
    var w = WORDS[t.lang] || WORDS.en, out = [], j;
    function num(x, d) { return t.num(x, d).replace("-", "\u2212"); }
    function X(nm) { return AX0 + (AX1 - AX0) * (nm - 380) / 400; }
    function Y(y) { return AB - (AB - AT) * y; }
    out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
    // (a)
    out.push(tx("num", 10, 16, w.a + ",  " + it("h") + " = " + num(m.h, 1) + "°"));
    out.push(ln("axis", AX0, AB, AX1 + 6, AB), ln("axis", AX0, AB, AX0, AT - 10));
    [400, 500, 600, 700].forEach(function (nm) {
      out.push(ln("tick", X(nm), AB, X(nm), AB + 3), tx("num", X(nm), AB + 14, num(nm, 0), "middle"));
    });
    [0, 0.5, 1].forEach(function (y) {
      out.push(ln("tick", AX0 - 3, Y(y), AX0, Y(y)), tx("num", AX0 - 6, Y(y) + 3.5, num(y, y === 0.5 ? 1 : 0), "end"));
    });
    out.push(tx("num", AX0 + 6, AT - 6, it("L")), tx("num", AX1 - 30, AB + 30, it("λ") + " (nm)"));
    var sp = spectrum(m.h).ys, p5 = [], ph = [];
    for (j = 0; j <= 400; j += 2) {
      p5.push(f(X(380 + j)) + "," + f(Y(S5[j])));
      ph.push(f(X(380 + j)) + "," + f(Y(sp[j])));
    }
    out.push('<polyline class="alt" points="' + p5.join(" ") + '"/>');
    out.push('<polyline class="path" style="stroke-width:1.2" points="' + ph.join(" ") + '"/>');
    // the legend, above the plot: the dashed curve is the Sun at 5 degrees, the solid one at h (in the title)
    out.push(ln("alt", AX1 - 64, AT - 16, AX1 - 46, AT - 16), tx("num", AX1 - 42, AT - 12.5, it("h") + " = 5°"));
    // (b)
    out.push(tx("num", BX0, 16, w.b));
    var xr = BX0 + PITCH * HS.length - (PITCH - SQ);
    out.push(tx("num", (BX0 + xr) / 2, SKY_Y - 8, w.sky, "middle"));
    out.push(tx("num", (BX0 + xr) / 2, SUN_Y - 8, w.sun, "middle"));
    HS.forEach(function (h, i) {
      var x = BX0 + PITCH * i;
      out.push(rect(x, SKY_Y, SQ, STRIP[i].sky, "var(--ink-3, #6b6b6b)", 0.6));
      out.push(rect(x, SUN_Y, SQ, STRIP[i].sun, "var(--ink-3, #6b6b6b)", 0.6));
      out.push(ln("tick", x + SQ / 2, SUN_Y + SQ, x + SQ / 2, SUN_Y + SQ + 3));
      out.push(tx("num", x + SQ / 2, SUN_Y + SQ + 15, num(h, 0) + "°", "middle"));
    });
    out.push(tx("num", (BX0 + xr) / 2, SUN_Y + SQ + 32, it("h"), "middle"));
    // the marker: the colours at h, at its place between the columns
    var q = 0;
    for (j = 0; j < HS.length - 1; j++) {
      if (m.h <= HS[j] && m.h >= HS[j + 1]) { q = j + (HS[j] - m.h) / (HS[j] - HS[j + 1]); break; }
    }
    var xm = BX0 + PITCH * q - 2, acc = "var(--accent, #a1381b)";
    out.push(rect(xm, SKY_Y - 2, SQ + 4, m.sky, acc, 1.4), rect(xm, SUN_Y - 2, SQ + 4, m.sun, acc, 1.4));
    return out.join("");
  }

  return { view: "0 0 " + W + " " + H, model: model, draw: draw };
})());
