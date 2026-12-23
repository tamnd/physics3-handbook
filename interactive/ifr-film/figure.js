/* E3, chapter 7, fig:ifr-film. A thin film of index n and thickness d in air, lit by white light at normal
   incidence (as film_R and film_rgb in figs/E3/_e3_07.py). Its reflectance is the exact sum of all the reflections,
     R = (r1^2 + r2^2 + 2 r1 r2 cos D) / (1 + r1^2 r2^2 + 2 r1 r2 cos D),  D = 4 pi n d / lambda,
   with r1 = (1 - n)/(1 + n) and r2 = -r1. R is largest where cos D = -1, at lambda_m = 4 n d / (2m + 1).
   (a) The colour of the reflected light: an equal-power source from 380 to 780 nm in steps of 5 nm times R,
   through the CIE 1931 colour matching functions (the fit of Wyman, Sloan and Shirley 2013) and the matrix of
   sRGB, each channel divided by its value for the source, times 1/R_top with R_top = 4 r1^2 / (1 + r1^2)^2, the
   largest reflectance the film can have, then gamma encoded. (b) R(lambda) from 380 to 780 nm, with dots at the
   visible maxima. The film is black for d < 20 nm (R at 550 nm below 0.0076, against a peak of 0.0783 for soap)
   and pale once four or more maxima fall in the visible. At the start values, d = 300 nm and n = 1.333, the one
   visible maximum is at 533 nm. */
phbFigure("ifr-film", (function () {
  var W = 400, H = 250;
  var PX = [222, 384], PT = 40, PB = 196, YM = 0.25;    // the plot of (b), R from 0 to 25 %, room above the top peak (19 %) for its number
  var M = [[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]];
  var LAMS = [], CMF = [], WHITE = [0, 0, 0], k, j;
  var WORDS = {
    en: { nm: "nm", seen: "in white light" },
    vi: { nm: "nm", seen: "trong ánh sáng trắng" },
  };

  function g(x, mu, s1, s2) { var s = x < mu ? s1 : s2; return Math.exp(-0.5 * Math.pow((x - mu) / s, 2)); }
  function cie(x) {
    return [1.056 * g(x, 599.8, 37.9, 31.0) + 0.362 * g(x, 442.0, 16.0, 26.7) - 0.065 * g(x, 501.1, 20.4, 26.2),
      0.821 * g(x, 568.8, 46.9, 40.5) + 0.286 * g(x, 530.9, 16.3, 31.1),
      1.217 * g(x, 437.0, 11.8, 36.0) + 0.681 * g(x, 459.0, 26.0, 13.8)];
  }
  function toRGB(xyz) {
    return M.map(function (row) { return row[0] * xyz[0] + row[1] * xyz[1] + row[2] * xyz[2]; });
  }
  for (k = 0; k <= 80; k++) { LAMS.push(380 + 5 * k); CMF.push(cie(380 + 5 * k)); }
  (function () {
    var s = [0, 0, 0];
    CMF.forEach(function (c) { for (j = 0; j < 3; j++) s[j] += c[j]; });
    WHITE = toRGB(s);
  })();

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
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }

  function refl(lam, d, n) {
    var r1 = (1 - n) / (1 + n), r2 = -r1, c = Math.cos(4 * Math.PI * n * d / lam);
    return (r1 * r1 + r2 * r2 + 2 * r1 * r2 * c) / (1 + r1 * r1 * r2 * r2 + 2 * r1 * r2 * c);
  }
  function enc(v) {
    v = Math.min(1, Math.max(0, v));
    return v <= 0.0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - 0.055;
  }
  function colour(d, n) {
    var r = (1 - n) / (1 + n), rtop = 4 * r * r / Math.pow(1 + r * r, 2), s = [0, 0, 0];
    for (k = 0; k < LAMS.length; k++) {
      var R = refl(LAMS[k], d, n);
      for (j = 0; j < 3; j++) s[j] += CMF[k][j] * R;
    }
    var lin = toRGB(s);
    return "#" + lin.map(function (x, i) {
      var h = Math.round(255 * enc(x / rtop / WHITE[i])).toString(16).toUpperCase();
      return h.length < 2 ? "0" + h : h;
    }).join("");
  }
  // the visible maxima, lambda_m = 4 n d / (2m + 1) from 380 to 780 nm, in rising order
  function maxima(d, n) {
    var out = [], m;
    for (m = 0; 4 * n * d / (2 * m + 1) >= 380; m++) {
      var lam = 4 * n * d / (2 * m + 1);
      if (lam <= 780) out.unshift(lam);
    }
    return out;
  }
  function inputs(v) { return { d: clamp(v.d, 0, 1500), n: clamp(v.n, 1.2, 1.6) }; }

  // (a) the colour of the film
  function patch(v, m, t, w) {
    var out = [];
    out.push(tx("lab", 12, 14, "(a) " + it("d") + " = " + t.num(v.d, 0) + " " + w.nm + ",  " + it("n") + " = " +
      t.num(v.n, 3)));
    out.push('<rect x="40" y="44" width="130" height="130" style="fill:' + m.col +
      ';stroke:var(--ink-2, #404040);stroke-width:.9"/>');
    out.push(tx("lab", 105, 192, w.seen, "middle"));
    return out.join("");
  }

  // (b) R against lambda, with the visible maxima
  function plot(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], n = 200;
    function X(q) { return x0 + (x1 - x0) * (q - 380) / 400; }
    function Y(y) { return PB - (PB - PT) * y / YM; }
    for (k = 0; k <= 5; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(0.05 * k), x1, Y(0.05 * k)));
      out.push(tx("num", x0 - 4, Y(0.05 * k) + 3.5, String(5 * k), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = 400; k <= 700; k += 100) {
      out.push(ln("tick", X(k), PB, X(k), PB - 4), tx("num", X(k), PB + 13, String(k), "middle"));
    }
    out.push(tx("lab", (x0 + x1) / 2 - 18, PB + 30, it("λ") + " (" + w.nm + ")"));
    out.push(tx("lab", x0 - 30, 14, "(b) " + it("R") + " (%)"));
    var pts = [];
    for (k = 0; k <= n; k++) {
      var q = 380 + 400 * k / n;
      pts.push(f(X(q)) + "," + f(Y(refl(q, v.d, v.n))));
    }
    out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
    var peaks = maxima(v.d, v.n), Rp = 4 * Math.pow((1 - v.n) / (1 + v.n), 2) / Math.pow(1 + Math.pow((1 - v.n) / (1 + v.n), 2), 2);
    peaks.forEach(function (lam) {
      out.push('<circle class="dot-a" cx="' + f(X(lam)) + '" cy="' + f(Y(Rp)) + '" r="2.6"/>');
      // the wavelength above its dot, in the haloed class lab so that a grid line behind it is cut, and kept
      // inside the plot so that it clears the numbers of the axis
      if (peaks.length <= 3) out.push(tx("lab", Math.max(x0 + 12, Math.min(x1 - 12, X(lam))), Y(Rp) - 9, t.num(lam, 0), "middle"));
    });
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), peaks = maxima(v.d, v.n);
      var say = v.d < 20 ? "black" : !peaks.length ? "nomax" : peaks.length >= 4 ? "pale" : "coloured";
      return { nmax: peaks.length, R550: refl(550, v.d, v.n), col: colour(v.d, v.n),
        peaks: peaks.length ? peaks.map(function (x) { return Math.round(x); }).join(", ") : "none", say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + patch(v, m, t, w) +
        plot(v, m, t, w);
    },
  };
})());
