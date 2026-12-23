/* E3, chapter 1, fig:lit-rays-or-waves. The light of a 650 nm beam on a wall L = 2.0 m behind a slit of width a,
   across the wall, scaled to its own highest point, with the edges of the geometric shadow of the slit dashed, as in
   each panel of the still picture, figs/E3/e3-01-rays-or-waves.py. The irradiance is the Fresnel integral over the
   slit, I = ((C(w2) - C(w1))^2 + (S(w2) - S(w1))^2)/2 with w = sqrt(2/(lambda L)) (xi - x) at the two edges xi =
   -a/2 and a/2, relative to the open beam; C and S are integrated once, by the trapezoid rule on 200 000 steps up to
   w = 10 as in figs/E3/_e3_01.py, with their asymptotic forms beyond. The scale of the wall follows the still picture:
   +-8 mm while the pattern fits, a/2 + 2 lambda L/a <= 8 mm, then +-80 mm, then +-800 mm. Under the graph, the same
   light as a strip on the wall, and a scale of the slit width from 10 micrometres to 10 mm (logarithmic) with the
   widths of the three panels of the still picture, 5, 0.5 and 0.05 mm. The reader sets lg(a/1 mm); at the start,
   a = 5.00 mm, the graph is panel (a); at 0.5 mm it is panel (b) and at 0.05 mm panel (c), with a central band
   2 lambda L/a = 52 mm wide. */
phbFigure("lit-rays-or-waves", (function () {
  var LAM = 650e-9, L = 2.0, W = 380, H = 200, NP = 800;
  var GX0 = 34, GX1 = 362, GY0 = 124, GY1 = 18, IM = 1.15;            // the graph
  var SY = 138, SHH = 14;                                               // the strip of light
  var LX0 = 96, LX1 = 352, LY = 182;                                    // the scale of the slit width, 0.01 to 10 mm
  var WORDS = { en: { slit: "slit width", wall: "the wall" }, vi: { slit: "bề rộng khe", wall: "bức tường" } };
  var TN = 200000, TM = 10, TC = null, TS = null;

  function table() {
    var h = TM / TN, k, c0 = 1, s0 = 0, c1, s1, u;
    TC = new Float64Array(TN + 1);
    TS = new Float64Array(TN + 1);
    for (k = 1; k <= TN; k++) {
      u = Math.PI * (k * h) * (k * h) / 2;
      c1 = Math.cos(u);
      s1 = Math.sin(u);
      TC[k] = TC[k - 1] + h * (c0 + c1) / 2;
      TS[k] = TS[k - 1] + h * (s0 + s1) / 2;
      c0 = c1;
      s0 = s1;
    }
  }
  // the Fresnel integrals C(w) and S(w)
  function fresnel(w) {
    if (!TC) table();
    var a = Math.abs(w), sg = w < 0 ? -1 : 1, c, s;
    if (a < TM) {
      var p = a / TM * TN, k = Math.floor(p), r = p - k;
      c = TC[k] + r * (TC[k + 1] - TC[k]);
      s = TS[k] + r * (TS[k + 1] - TS[k]);
    } else {
      var u = Math.PI * a * a / 2, fa = 1 / (Math.PI * a), ga = 1 / (Math.PI * Math.PI * a * a * a);
      c = 0.5 + fa * Math.sin(u) - ga * Math.cos(u);
      s = 0.5 - fa * Math.cos(u) - ga * Math.sin(u);
    }
    return [sg * c, sg * s];
  }
  // the irradiance at x (m) behind a slit of width a (m), relative to the open beam
  function slit(x, a) {
    var k = Math.sqrt(2 / (LAM * L)), p = fresnel(k * (-a / 2 - x)), q = fresnel(k * (a / 2 - x));
    return ((q[0] - p[0]) * (q[0] - p[0]) + (q[1] - p[1]) * (q[1] - p[1])) / 2;
  }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function LX(amm) { return LX0 + (LX1 - LX0) * (Math.log(amm) / Math.LN10 + 2) / 3; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.pow(10, v.la), am = a * 1e-3, sp = LAM * L / am * 1e3;
      var half = a / 2 + 2 * sp <= 8 ? 8 : a / 2 + 2 * sp <= 80 ? 80 : 800;
      var nf = am * am / (LAM * L);
      return { a: a, nf: nf, spread: sp, band: 2 * sp, ratio: Math.round(2 * sp / a), half: half,
        say: nf >= 1 ? "rays" : nf >= 0.05 ? "wider" : "band" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, x, hf = m.half, am = m.a * 1e-3, xs = [], is = [], top = 0;
      function X(xmm) { return (GX0 + GX1) / 2 + (GX1 - GX0) / 2 * xmm / hf; }
      function Y(i) { return GY0 - (GY0 - GY1) * i / IM; }
      for (k = 0; k <= NP; k++) {
        x = -hf + 2 * hf * k / NP;
        xs.push(x);
        is.push(slit(x * 1e-3, am));
        top = Math.max(top, is[k]);
      }
      // the graph: axes, ticks, the light scaled to its highest point, the edges of the geometric shadow
      out.push(ln("grid", GX0, Y(1), GX1, Y(1)));
      out.push(ln("axis", GX0, GY0, GX1, GY0), ln("axis", GX0, GY0, GX0, GY1 - 6));
      for (k = -2; k <= 2; k++) {
        out.push(ln("tick", X(k * hf / 2), GY0, X(k * hf / 2), GY0 + 3));
        out.push(tx("num", X(k * hf / 2), GY0 + 13, t.num(k * hf / 2, 0)));
      }
      out.push(ln("tick", GX0 - 3, Y(1), GX0, Y(1)), tx("num", GX0 - 5, Y(1) + 3.5, "1", "end"));
      out.push(tx("num", GX0 - 5, GY0 + 3.5, "0", "end"));
      out.push(tx("lab", GX0 + 5, GY1 - 6, '<tspan class="it">I</tspan>', "start"));
      out.push(tx("lab", GX1, GY1 - 6, '<tspan class="it">x</tspan> (mm)', "end"));
      for (k = -1; k <= 1; k += 2) out.push(ln("ref", X(k * m.a / 2), GY0, X(k * m.a / 2), Y(1.1)));
      var pts = [];
      for (k = 0; k <= NP; k++) pts.push(f(X(xs[k])) + "," + f(Y(is[k] / top)));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the strip: the same light on the wall
      out.push('<rect class="fill-ink" x="' + GX0 + '" y="' + SY + '" width="' + (GX1 - GX0) + '" height="' + SHH + '"/>');
      for (k = 0; k < NP; k += 2) {
        var o = Math.min(1, (is[k] + is[k + 1] + is[k + 2]) / (3 * top));
        if (o > 0.01) out.push('<rect class="fill-a" x="' + f(X(xs[k])) + '" y="' + SY + '" width="' +
          f(X(xs[k + 2]) - X(xs[k]) + 0.4) + '" height="' + SHH + '" fill-opacity="' + o.toFixed(3) + '"/>');
      }
      out.push(tx("num", GX1, SY + SHH + 10, w.wall, "end"));
      // the scale of the slit width, with the widths of the still picture and the width of the reader
      out.push(tx("lab", LX0 - 10, LY + 4, w.slit, "end"));
      out.push(ln("axis", LX0, LY, LX1, LY));
      var marks = [[0.01, t.num(0.01, 2)], [0.1, t.num(0.1, 1)], [1, "1"], [10, "10 mm"]];
      for (k = 0; k < marks.length; k++) {
        out.push(ln("tick", LX(marks[k][0]), LY - 3, LX(marks[k][0]), LY + 3));
        out.push(tx("num", LX(marks[k][0]), LY + 14, marks[k][1]));
      }
      var still = [[5, "(a)"], [0.5, "(b)"], [0.05, "(c)"]];
      for (k = 0; k < 3; k++) {
        out.push('<circle class="dot" cx="' + f(LX(still[k][0])) + '" cy="' + LY + '" r="2.2"/>');
        out.push(tx("num", LX(still[k][0]), LY - 7, still[k][1]));
      }
      out.push('<circle class="line" cx="' + f(LX(m.a)) + '" cy="' + LY + '" r="5"/>');
      return out.join("");
    },
  };
})());
