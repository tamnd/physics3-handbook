/* E3, chapter 9, fig:fpi-cavity-modes. The longitudinal modes of a helium-neon laser under the gain curve of neon
   (eq:fpi-modes, ex:fpi-hene-modes), computed, not simulated. The laser runs at lambda = 632.8 nm
   (nu_0 = c / lambda = 473.77 THz). The modes are nu_m = m c / (2 L), spaced by c / (2 L). The gain curve is a
   Gaussian centred at nu_0, with the peak 1 and the full width 1.5 GHz at half height,
     g(x) = exp(-4 ln 2 (x / 1.5 GHz)^2),   x = nu - nu_0,
   and the loss is the line at 0.5, so the gain is above the loss for |x| < 0.75 GHz; a mode runs there.
   The reader sets the length L of the cavity, from 5 to 60 cm, and a fine move dL of one mirror, from 0 to 0.63 um
   (two spacings). A convenience of the model: at dL = 0 one mode sits at the centre of the line, for every L. A mode
   keeps its number m as the length changes, so a move dL shifts every mode down by s = dL / (lambda / 2) spacings,
   and the modes sit at x = (k - s) c / (2 L) for whole numbers k. The readout gives the spacing c / (2 L), the number
   of modes that run, the round trip time 2 L / c, the number m = 2 (L + dL) / lambda, rounded, of the mode nearest the
   centre, and the slide s of the comb. The sentence says one or few (with the mirror at rest), or none, one or few
   (with the mirror moved).
   The picture: the gain against nu - nu_0 from -2 to 2 GHz, the loss dashed at 0.5, the modes as vertical lines,
   those that run in the accent colour up to the gain curve, the others short and grey, and the spacing c / (2 L)
   marked above the plot. At the start values, L = 30.0 cm and dL = 0, the modes are 499.7 MHz apart, at 0, +-0.50
   and +-1.00 GHz, and the three in the middle run, as in the still picture e3-09-cavity-modes (b). */
phbFigure("fpi-cavity", (function () {
  var W = 400, H = 250, C = 299792458, LAM = 632.8e-9, FW = 1.5, LOSS = 0.5, XM = 2;
  var PX = [40, 340], PT = 40, PB = 196, YM = 1.2;      // the plot: offset from -2 to 2 GHz, gain from 0 to 1.2
  var WORDS = {
    en: { gain: "gain", curve: "gain curve", loss: "loss" },
    vi: { gain: "độ khuếch đại", curve: "đường cong khuếch đại", loss: "độ hao hụt" },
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
  function inputs(v) { return { L: clamp(v.L, 5, 60), dL: clamp(v.dL, 0, 0.63) }; }
  // the gain at the offset x (GHz) from the centre of the line
  function gain(x) { return Math.exp(-4 * Math.LN2 * Math.pow(x / FW, 2)); }
  // the offsets (GHz) of the modes from lo to hi, for the spacing fs (GHz) and the slide s
  function modes(fs, s, lo, hi) {
    var out = [], k;
    for (k = Math.ceil(lo / fs + s); fs * (k - s) <= hi; k++) out.push(fs * (k - s));
    return out;
  }
  function head(x, y, ux, uy) {
    var bx = x - ux * 5, by = y - uy * 5;
    return '<polygon class="fill-ink head" points="' + f(x) + "," + f(y) + " " + f(bx - uy * 2.2) + "," +
      f(by + ux * 2.2) + " " + f(bx + uy * 2.2) + "," + f(by - ux * 2.2) + '"/>';
  }

  function plot(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], k, fs = m.fs / 1000;
    function X(q) { return x0 + (x1 - x0) * (q + XM) / (2 * XM); }
    function Y(y) { return PB - (PB - PT) * y / YM; }
    out.push(tx("num", 10, 14, w.gain));
    out.push(tx("num", x1 - 52, 14, it("L") + " = " + t.num(v.L, 1) + " cm"));
    for (k = 0; k <= 2; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k / 2), x1, Y(k / 2)));
      out.push(tx("num", x0 - 4, Y(k / 2) + 3.5, t.num(k / 2, k === 1 ? 1 : 0), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = -4; k <= 4; k++) {
      out.push(ln("tick", X(k / 2), PB, X(k / 2), PB - (k % 2 ? 2.5 : 4)));
      if (k % 2 === 0) out.push(tx("num", X(k / 2), PB + 13, t.num(k / 2, 0), "middle"));
    }
    // text with a tspan is placed from its start (an estimate of its width), not by its end or middle
    out.push(tx("num", (x0 + x1) / 2 - 28, PB + 30, it("ν") + " − " + sym("ν", "0") + " (GHz)"));
    // the gain curve, named on its left flank, and the loss
    var p = [];
    for (k = 0; k <= 400; k++) {
      var q = -XM + 2 * XM * k / 400;
      p.push(f(X(q)) + "," + f(Y(gain(q))));
    }
    out.push('<polyline class="line" points="' + p.join(" ") + '"/>');
    out.push(tx("lab", X(-0.32), Y(0.98), w.curve, "end"));
    out.push(ln("ref", x0, Y(LOSS), x1, Y(LOSS)), tx("num", x1 + 4, Y(LOSS) + 3.5, w.loss));
    // the modes: those that run up to the gain curve in the accent colour, the others short and grey
    var all = modes(fs, m.shift, -XM, XM), best = null;
    all.forEach(function (x) {
      if (gain(x) > LOSS) {
        out.push(ln("path", X(x), Y(0), X(x), Y(gain(x))));
        out.push('<circle class="dot-a" cx="' + f(X(x)) + '" cy="' + f(Y(gain(x))) + '" r="2.5"/>');
        if (best === null || Math.abs(x) < Math.abs(best)) best = x;
      } else {
        out.push(ln("muted", X(x), Y(0), X(x), Y(0.25), ' style="stroke-width:1.4"'));
      }
    });
    // the spacing c / (2 L), between the running mode nearest the centre and a neighbour inside the plot
    if (best !== null) {
      var nb = best + fs <= XM ? best + fs : best - fs >= -XM ? best - fs : null;
      if (nb !== null && Math.abs(X(nb) - X(best)) >= 16) {
        var xa = X(Math.min(best, nb)), xb = X(Math.max(best, nb)), yd = Y(1.1);
        out.push(ln("line", xa + 4, yd, xb - 4, yd, ' style="stroke-width:.9"'), head(xa, yd, -1, 0), head(xb, yd, 1, 0));
        out.push(ln("grid", xa, yd + 3, xa, Y(1.02)), ln("grid", xb, yd + 3, xb, Y(1.02)));
        out.push(tx("num", (xa + xb) / 2 - 12, yd - 5, it("c") + "/2" + it("L")));
      }
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), L = v.L / 100, dL = v.dL * 1e-6, fs = C / (2 * L), s = dL / (LAM / 2);
      var run = modes(fs / 1e9, s, -0.75, 0.75).filter(function (x) { return gain(x) > LOSS; });
      var near = modes(fs / 1e9, s, -fs / 1e9, fs / 1e9).reduce(function (a, x) {
        return Math.abs(x) < Math.abs(a) ? x : a;
      }, Infinity);
      var n = run.length, moved = v.dL >= 0.0005;
      var say = (n === 0 ? "none" : n === 1 ? "one" : "few") + (moved ? "-moved" : "");
      return { fs: fs / 1e6, n: n, trt: 2 * L / C * 1e9, m: Math.round(2 * (L + dL) / LAM), shift: s,
        near: near * 1000, dLnm: Math.round(v.dL * 1000), say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + plot(v, m, t, w);
    },
  };
})());
