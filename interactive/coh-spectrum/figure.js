/* E3, chapter 8, fig:coh-spectrum-visibility. A spectrum and the visibility of its fringes (eq:coh-many-colours,
   tbl:coh-tau-c, eq:coh-doublet), computed, not simulated. The light has the mean wavelength lambda = 550 nm and one
   line, or two equal lines centred at lambda - dl/2 and lambda + dl/2 (dl = the spacing delta lambda, 0 for one line).
   Each line is a Gaussian in the wavenumber sigma = 1/lambda with the width Delta sigma_w = Dl / lambda^2 at half
   height (Dl = the width Delta lambda), and the lines are Delta sigma_s = dl / lambda^2 apart. These two relations
   hold for small widths, Dl and dl much less than lambda (at most 20 nm against 550 nm here), and drawn against the
   wavelength each line is then a Gaussian of width Dl at half height. Two equal beams with the path difference x
   give fringes of the visibility (tbl:coh-tau-c with Delta nu tau = Delta sigma x, times the beats of eq:coh-doublet)
     V = |gamma(x)| = exp(-(pi Delta sigma_w x)^2 / (4 ln 2)) |cos(pi Delta sigma_s x)|.
   The coherence length of one line is l_c = 0.664 lambda^2 / Dl (Gaussian, tbl:coh-tau-c), 20.086 um for 10 nm; r is
   x / l_c; for two lines the visibility first vanishes at x_z = lambda^2 / (2 dl), 15.125 um for 10 nm. The sentence
   says one line or two lines, and seen for V >= 0.05 or gone for V < 0.05.
   (a) The spectrum against the wavelength from 500 to 600 nm, scaled so that its largest value is 1: the sum of the
   lines, each line drawn in grey when there are two, the width Dl marked at half height of the first line and the
   spacing dl above the peaks. (b) V against x from 0 to 200 um, with a dot at the reader's x, the Gaussian envelope
   of one line dashed when there are two lines, and a grey line at l_c when it lies on the axis. At the start values,
   Dl = 10 nm, dl = 0 and x = 0, (b) is the Gaussian curve of the still picture e3-08-spectrum-visibility (b), with
   the axis rescaled from the delay in units of 1/Delta nu to x in um: 1/Delta sigma_w = lambda^2 / Dl = 30.25 um, so
   0 to 200 um is 0 to 6.61 of those units. */
phbFigure("coh-spectrum", (function () {
  var W = 400, H = 250, L = 550, LN2 = Math.log(2), XM = 200;
  var PA = [26, 182], PB2 = [228, 384], PT = 40, PB = 196;   // the plots of (a) and (b)
  var WORDS = {
    en: { spec: "spectrum", vis: "visibility", nm: "nm", um: "µm" },
    vi: { spec: "phổ", vis: "độ rõ của vân", nm: "nm", um: "µm" },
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
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) { return { dw: clamp(v.dw, 0.1, 20), ds: clamp(v.ds, 0, 20), x: clamp(v.x, 0, XM) }; }
  function line(lam, c, dw) { return Math.exp(-4 * LN2 * (lam - c) * (lam - c) / (dw * dw)); }
  // the Gaussian envelope of one line and the visibility, at the path difference x (um)
  function env(x, dw) { var sw = dw / (L * L) * 1000; return Math.exp(-Math.pow(Math.PI * sw * x, 2) / (4 * LN2)); }
  function vis(x, dw, ds) { var ss = ds / (L * L) * 1000; return env(x, dw) * Math.abs(Math.cos(Math.PI * ss * x)); }

  // (a) the spectrum
  function spectrum(v, t, w) {
    var out = [], x0 = PA[0], x1 = PA[1], k, c1 = L - v.ds / 2, c2 = L + v.ds / 2, two = v.ds > 0;
    function X(q) { return x0 + (x1 - x0) * (q - 500) / 100; }
    function Y(y) { return PB - (PB - PT) * y / 1.1; }
    out.push(tx("lab", 10, 14, "(a) " + w.spec + " " + it("s")));
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = 500; k <= 600; k += 25) {
      out.push(ln("tick", X(k), PB, X(k), PB - (k % 50 ? 2.5 : 4)));
      if (k % 50 === 0) out.push(tx("num", X(k), PB + 13, t.num(k, 0), "middle"));
    }
    // text with a tspan is placed from its start (an estimate of its width), not by its end or middle
    out.push(tx("lab", (x0 + x1) / 2 - 16, PB + 30, it("λ") + " (" + w.nm + ")"));
    // the samples: an even grid, and a fine one over each line, so that a narrow line keeps its peak
    var qs = [], cs = two ? [c1, c2] : [L];
    for (k = 0; k <= 400; k++) qs.push(500 + k / 4);
    cs.forEach(function (c) { for (k = -60; k <= 60; k++) qs.push(c + 3 * v.dw * k / 60); });
    qs = qs.filter(function (q) { return q >= 500 && q <= 600; }).sort(function (a, b) { return a - b; });
    function s(q) { return two ? line(q, c1, v.dw) + line(q, c2, v.dw) : line(q, L, v.dw); }
    var top = 0;
    qs.forEach(function (q) { top = Math.max(top, s(q)); });
    if (two) {
      [c1, c2].forEach(function (c) {
        out.push('<polyline class="muted" points="' + qs.map(function (q) {
          return f(X(q)) + "," + f(Y(line(q, c, v.dw) / top));
        }).join(" ") + '"/>');
      });
    }
    out.push('<polyline class="path" points="' + qs.map(function (q) {
      return f(X(q)) + "," + f(Y(s(q) / top));
    }).join(" ") + '"/>');
    // the width at half height of the first line
    var yh = Y(0.5 / top), xa = X(c1 - v.dw / 2), xb = X(c1 + v.dw / 2);
    out.push(ln("ref", xa, yh, xb, yh));
    // its name: inside the line under the mark when the line is wide enough, else to the left of the mark, where a
    // narrow line has already fallen far below half height
    if (xb - xa >= 18) out.push(tx("lab", (xa + xb) / 2 - 7.5, yh + 13, "Δ" + it("λ")));
    else out.push(tx("lab", xa - 23, yh + 4, "Δ" + it("λ")));
    // the spacing of the lines, above the peaks
    if (two && X(c2) - X(c1) >= 3) {
      out.push(ln("tick", X(c1), PT - 2, X(c2), PT - 2), ln("tick", X(c1), PT - 5, X(c1), PT + 1),
        ln("tick", X(c2), PT - 5, X(c2), PT + 1));
      out.push(tx("lab", (X(c1) + X(c2)) / 2 - 6.5, PT - 8, "δ" + it("λ")));
    }
    return out.join("");
  }

  // (b) the visibility against the path difference
  function plot(v, m, t, w) {
    var out = [], x0 = PB2[0], x1 = PB2[1], k, n = 1000;
    function X(q) { return x0 + (x1 - x0) * q / XM; }
    function Y(y) { return PB - (PB - PT) * y; }
    out.push(tx("lab", x0 - 30, 14, "(b) " + w.vis + " " + it("V")));
    if (m.lc <= XM) {
      out.push(ln("grid", X(m.lc), PT, X(m.lc), PB));
      out.push(tx("lab", X(m.lc) - 5, PT - 6, sym("ℓ", "c")));
    }
    for (k = 0; k <= 2; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k / 2), x1, Y(k / 2)));
      out.push(tx("num", x0 - 4, Y(k / 2) + 3.5, t.num(k / 2, k === 1 ? 1 : 0), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = 0; k <= XM; k += 50) {
      out.push(ln("tick", X(k), PB, X(k), PB - 4), tx("num", X(k), PB + 13, t.num(k, 0), "middle"));
    }
    out.push(tx("lab", (x0 + x1) / 2 - 15, PB + 30, it("x") + " (" + w.um + ")"));
    var pe = [], pv = [];
    for (k = 0; k <= n; k++) {
      var q = XM * k / n;
      pe.push(f(X(q)) + "," + f(Y(env(q, v.dw))));
      pv.push(f(X(q)) + "," + f(Y(vis(q, v.dw, v.ds))));
    }
    if (v.ds > 0) out.push('<polyline class="alt" points="' + pe.join(" ") + '"/>');
    out.push('<polyline class="path" points="' + pv.join(" ") + '"/>');
    out.push('<circle class="dot-a" cx="' + f(X(v.x)) + '" cy="' + f(Y(m.V)) + '" r="3.5"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), V = vis(v.x, v.dw, v.ds), lc = 0.664 * L * L / v.dw / 1000;
      var say = (v.ds > 0 ? "two-" : "one-") + (V >= 0.05 ? "seen" : "gone");
      return { V: V, lc: lc, xz: v.ds > 0 ? L * L / (2 * v.ds) / 1000 : null, r: v.x / lc, say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + spectrum(v, t, w) +
        plot(v, m, t, w);
    },
  };
})());
