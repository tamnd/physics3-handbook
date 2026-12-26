/* E3, chapter 8, fig:coh-finite-source. The fringes of two pinholes lit by a strip source (der:coh-strip,
   eq:coh-strip), computed, not simulated. The reader sets the angular width theta_s of the source as s = d theta_s /
   lambda, from 0 to 2.5, and the number N of points of the strip drawn thin, from 3 to 9. A point at the angle alpha
   shifts its fringes by the fraction d alpha / lambda of a fringe, so with the place on the screen in fringe spacings,
   Y = y d / (lambda L), its fringes are I / I_0 = 1 + cos(2 pi (Y + a)), with the shift a = d alpha / lambda and
   I_0 the mean irradiance of one point (der:coh-strip). The N points sit at the middles of N equal parts of the
   strip, a_k = s ((k + 1/2)/N - 1/2) for k = 0 to N - 1, so their shifts spread evenly over the range s. The sum is
   the mean over the whole strip
   (the continuous strip, not the N points):
     I / I_0 = 1 + g cos(2 pi Y),   g = sin u / u,   u = pi s,
   and the visibility is V = |g| (eq:coh-strip); g < 0 means that the bright and dark fringes have swapped. The
   sentence says "strong" for V >= 0.5 (s up to about 0.60), "fading" for 0.05 <= V < 0.5 with s < 1, "gone" for
   V < 0.05 (near the zeros s = 1 and s = 2), "reversed" for g <= -0.05 and "back" for g >= 0.05 with s > 1.
   (a) I / I_0 against Y from -2 to 2: the fringes of the N points drawn thin and grey, the sum over the strip thick,
   and its levels 1 + V and 1 - V dashed. (b) V = |sin u / u| against s from 0 to 2.5, with grey lines at the zeros
   s = 1 and s = 2, a dot at the reader's s and the value of V. At the start values, s = 0.25 and N = 5, V = 0.900;
   s = 1 (the coherence width, d = lambda / theta_s) gives V = 0, as the five points of the still picture
   e3-08-finite-source cover a whole fringe. */
phbFigure("coh-source-size", (function () {
  var W = 400, H = 250, SM = 2.5, YM = 2;
  var PA = [30, 214], PB2 = [254, 384], PT = 40, PB = 196;   // the plots of (a) and (b)
  var WORDS = {
    en: { fr: "fringes", pts: "points", sum: "sum over the strip", pos: "position on the screen", vis: "visibility" },
    vi: { fr: "vân", pts: "điểm", sum: "tổng trên cả dải", pos: "vị trí trên màn", vis: "độ rõ của vân" },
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
  function inputs(v) { return { s: clamp(v.s, 0, SM), n: Math.round(clamp(v.n, 3, 9)) }; }
  // sin u / u with u = pi s, the factor of the fringes of the whole strip
  function sinc(s) { var u = Math.PI * s; return u === 0 ? 1 : Math.sin(u) / u; }

  // (a) the fringes of N points of the strip, and the sum over the strip
  function fringes(v, m, t, w) {
    var out = [], x0 = PA[0], x1 = PA[1], k, j, n = 480;
    function X(q) { return x0 + (x1 - x0) * (q + 2) / 4; }
    function Y(y) { return PB - (PB - PT) * y / YM; }
    out.push(tx("num", 10, 14, "(a) " + w.fr + " " + it("I") + "/" + sym("I", "0")));
    // the key: a thin line for the points, a thick one for the sum
    out.push(ln("muted", x0, 24.5, x0 + 14, 24.5), tx("num", x0 + 18, 28, t.num(v.n, 0) + " " + w.pts));
    out.push(ln("path", x0 + 74, 24.5, x0 + 88, 24.5), tx("num", x0 + 92, 28, w.sum));
    for (k = 0; k <= YM; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k), x1, Y(k)));
      out.push(tx("num", x0 - 4, Y(k) + 3.5, t.num(k, 0), "end"));
    }
    out.push(ln("ref", x0, Y(1 + m.V), x1, Y(1 + m.V)), ln("ref", x0, Y(1 - m.V), x1, Y(1 - m.V)));
    for (j = 0; j < v.n; j++) {
      var a = v.s * ((j + 0.5) / v.n - 0.5), pj = [];
      for (k = 0; k <= n; k++) {
        var q = -2 + 4 * k / n;
        pj.push(f(X(q)) + "," + f(Y(1 + Math.cos(2 * Math.PI * (q + a)))));
      }
      out.push('<polyline class="muted" points="' + pj.join(" ") + '"/>');
    }
    var ps = [];
    for (k = 0; k <= n; k++) {
      var p = -2 + 4 * k / n;
      ps.push(f(X(p)) + "," + f(Y(1 + m.g * Math.cos(2 * Math.PI * p))));
    }
    out.push('<polyline class="path" points="' + ps.join(" ") + '"/>');
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = -4; k <= 4; k++) {
      out.push(ln("tick", X(k / 2), PB, X(k / 2), PB - (k % 2 ? 2.5 : 4)));
      if (k % 2 === 0) out.push(tx("num", X(k / 2), PB + 13, t.num(k / 2, 0), "middle"));
    }
    // text with a tspan is placed from its start (an estimate of its width), not by its end or middle
    out.push(tx("num", (x0 + x1) / 2 - (t.lang === "vi" ? 49 : 64), PB + 30,
      w.pos + " " + it("yd") + "/" + it("λL")));
    return out.join("");
  }

  // (b) the visibility against the angular width
  function plot(v, m, t, w) {
    var out = [], x0 = PB2[0], x1 = PB2[1], k, n = 500;
    function X(q) { return x0 + (x1 - x0) * q / SM; }
    function Y(y) { return PB - (PB - PT) * y; }
    out.push(tx("num", x0 - 30, 14, "(b) " + w.vis + " " + it("V")));
    out.push(tx("num", x1 - 46, 28, it("V") + " = " + t.num(m.V, 2)));
    for (k = 1; k <= 2; k++) out.push(ln("grid", X(k), PT, X(k), PB));
    for (k = 0; k <= 2; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k / 2), x1, Y(k / 2)));
      out.push(tx("num", x0 - 4, Y(k / 2) + 3.5, t.num(k / 2, k === 1 ? 1 : 0), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = 0; k <= 5; k++) {
      out.push(ln("tick", X(k / 2), PB, X(k / 2), PB - (k % 2 ? 2.5 : 4)));
      if (k % 2 === 0) out.push(tx("num", X(k / 2), PB + 13, t.num(k / 2, 0), "middle"));
    }
    out.push(tx("num", (x0 + x1) / 2 - 15, PB + 30, it("d") + sym("θ", "s") + "/" + it("λ")));
    var pv = [];
    for (k = 0; k <= n; k++) {
      var q = SM * k / n;
      pv.push(f(X(q)) + "," + f(Y(Math.abs(sinc(q)))));
    }
    out.push('<polyline class="path" points="' + pv.join(" ") + '"/>');
    out.push('<circle class="dot-a" cx="' + f(X(v.s)) + '" cy="' + f(Y(m.V)) + '" r="3.5"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), g = sinc(v.s), V = Math.abs(g);
      var say = V < 0.05 ? "gone" : v.s <= 1 ? (V >= 0.5 ? "strong" : "fading") : g < 0 ? "reversed" : "back";
      return { s: v.s, u: Math.PI * v.s, g: g, V: V, say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + fringes(v, m, t, w) +
        plot(v, m, t, w);
    },
  };
})());
