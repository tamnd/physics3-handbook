/* E3, chapter 9, fig:fpi-mirror. The reflectance of a quarter-wave stack against the wavelength (eq:fpi-stack,
   eq:fpi-stop-band), computed, not simulated. The stack is air | (HL)^N | glass, with H next to the air, the glass
   n_s = 1.52 and each film a quarter wave thick at lambda_0 = 550 nm (eq:fpi-layers). The reader sets the number of
   pairs N, from 0 to 15, and the indices n_H, from 1.6 to 2.6, and n_L, from 1.3 to 1.7. The films absorb nothing
   and the light comes along the normal. Each film of index n has the matrix
     [[cos p, i sin p / n], [i n sin p, cos p]],   p = (pi / 2) (lambda_0 / lambda),
   the product M of the films from the air side has the form [[a, i b], [i c, d]] with a, b, c, d real, and with
   B = a + i b n_s and C = i c + d n_s the reflectance is R = |(B - C) / (B + C)|^2 (R_stack of the calculations
   of the chapter). At lambda_0 this gives eq:fpi-stack, Y_N = n_s (n_H / n_L)^{2N} and R = ((Y_N - 1)/(Y_N + 1))^2,
   which the readout gives. The stop band of eq:fpi-stop-band, Delta nu / nu_0 = (4 / pi) arcsin(|n_H - n_L| /
   (n_H + n_L)), reaches from lambda_0 / (1 + Delta nu / 2 nu_0) to lambda_0 / (1 - Delta nu / 2 nu_0). The sentence
   says glass for N = 0, same for n_H = n_L, low for n_H < n_L, and otherwise weak, good or mirror for R at 550 nm
   below 0.92 (aluminium), below 0.99, or above.
   The picture: R from 0 to 1 against lambda from 400 to 750 nm, every half nanometre: the stop band shaded, the
   curves for N = 2 and 5 thin and grey, the curve of the reader's N thick, and aluminium dashed at 0.92. At the start
   values, N = 10, n_H = 2.35 and n_L = 1.46, Y = 20 708, R = 0.99981 and the band runs from 478 to 647 nm, as in the
   still picture e3-09-mirror, with R = 0.675 and 0.978 for 2 and 5 pairs. */
phbFigure("fpi-stack", (function () {
  var W = 400, H = 250, NS = 1.52, L0 = 550, LLO = 400, LHI = 750, AL = 0.92;
  var PX = [40, 330], PT = 40, PB = 196;               // the plot: R from 0 to 1
  var FAINT = [2, 5];
  var WORDS = {
    en: { refl: "reflectance", and: "and", band: "stop band", al: "aluminium", wl: "wavelength" },
    vi: { refl: "độ phản xạ", and: "và", band: "dải chắn", al: "nhôm", wl: "bước sóng" },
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
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) {
    return { N: Math.round(clamp(v.N, 0, 15)), nH: clamp(v.nH, 1.6, 2.6), nL: clamp(v.nL, 1.3, 1.7) };
  }

  // the exact reflectance of air | (HL)^N | glass at the wavelength lam, along the normal
  function refl(lam, N, nH, nL) {
    var p = Math.PI / 2 * L0 / lam, c = Math.cos(p), s = Math.sin(p);
    var a = 1, b = 0, cc = 0, d = 1, k, j;
    for (k = 0; k < N; k++) {
      for (j = 0; j < 2; j++) {
        var n = j === 0 ? nH : nL;
        // [[a, i b], [i cc, d]] times [[c, i s / n], [i n s, c]]
        var a2 = a * c - b * n * s, b2 = a * s / n + b * c, c2 = cc * c + d * n * s, d2 = d * c - cc * s / n;
        a = a2; b = b2; cc = c2; d = d2;
      }
    }
    var re1 = a - d * NS, im1 = b * NS - cc, re2 = a + d * NS, im2 = b * NS + cc;
    return (re1 * re1 + im1 * im1) / (re2 * re2 + im2 * im2);
  }
  function band(nH, nL) {
    var dn = 4 / Math.PI * Math.asin(Math.abs(nH - nL) / (nH + nL));
    return { dn: dn, lo: L0 / (1 + dn / 2), hi: L0 / (1 - dn / 2) };
  }

  function plot(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], k;
    function X(q) { return x0 + (x1 - x0) * (q - LLO) / (LHI - LLO); }
    function Y(y) { return PB - (PB - PT) * y; }
    function curve(N, c) {
      var p = [];
      for (k = 0; k <= 2 * (LHI - LLO); k++) {
        var q = LLO + k / 2;
        p.push(f(X(q)) + "," + f(Y(refl(q, N, v.nH, v.nL))));
      }
      return '<polyline class="' + c + '" points="' + p.join(" ") + '"/>';
    }
    // the stop band, shaded, and named above the plot when it is wide enough
    var bl = Math.max(LLO, m.lo), bh = Math.min(LHI, m.hi);
    if (bh > bl) {
      out.push('<rect class="fill-soft" x="' + f(X(bl)) + '" y="' + f(PT) + '" width="' + f(X(bh) - X(bl)) +
        '" height="' + f(PB - PT) + '"/>');
      if (X(bh) - X(bl) >= 44) out.push(tx("num", (X(bl) + X(bh)) / 2, PT - 6, w.band, "middle"));
    }
    out.push(tx("num", 10, 14, w.refl + " " + it("R")));
    // the key: thin lines for 2 and 5 pairs, a thick one for the reader's N
    out.push(ln("muted", 186, 10.5, 200, 10.5), tx("num", 204, 14, it("N") + " = " + t.num(FAINT[0], 0) + " " +
      w.and + " " + t.num(FAINT[1], 0)));
    out.push(ln("path", 270, 10.5, 284, 10.5), tx("num", 288, 14, it("N") + " = " + t.num(v.N, 0)));
    for (k = 0; k <= 5; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k / 5), x1, Y(k / 5)));
      out.push(tx("num", x0 - 4, Y(k / 5) + 3.5, t.num(k / 5, k === 0 || k === 5 ? 0 : 1), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = LLO; k <= LHI; k += 25) {
      out.push(ln("tick", X(k), PB, X(k), PB - (k % 50 ? 2.5 : 4)));
      if (k % 50 === 0) out.push(tx("num", X(k), PB + 13, t.num(k, 0), "middle"));
    }
    // text with a tspan is placed from its start (an estimate of its width), not by its end or middle
    out.push(tx("num", (x0 + x1) / 2 - (t.lang === "vi" ? 40 : 46), PB + 30, w.wl + " " + it("λ") + " (nm)"));
    FAINT.forEach(function (N) { out.push(curve(N, "muted")); });
    out.push(curve(v.N, "path"));
    out.push(ln("ref", x0, Y(AL), x1, Y(AL)), tx("num", x1 + 4, Y(AL) + 3.5, w.al));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), Y = NS * Math.pow(v.nH / v.nL, 2 * v.N), R = Math.pow((Y - 1) / (Y + 1), 2);
      var b = band(v.nH, v.nL);
      var say = v.N === 0 ? "glass" : Math.abs(v.nH - v.nL) < 1e-6 ? "same" : v.nH < v.nL ? "low"
        : R < AL ? "weak" : R < 0.99 ? "good" : "mirror";
      return { N: v.N, Y: Y, R550: R, Rm: refl(L0, v.N, v.nH, v.nL), R450: refl(450, v.N, v.nH, v.nL),
        R700: refl(700, v.N, v.nH, v.nL), dnu: b.dn, lo: b.lo, hi: b.hi, say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + plot(v, m, t, w);
    },
  };
})());
