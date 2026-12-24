/* F4, chapter 10, fig:bsl-can. The can of ex:bsl-can heating in a retort, by eq:bsl-cylinder-heat with thirty modes:
   T = 121 - 51 sum 2/(j J_1(j)) J_0(j r/a) exp(-j^2 D t/a^2) in degrees C, with a = 3.7 cm, D = 1.5e-7 m^2/s, so
   that a^2/D = 9127 s. J_0 and J_1 are Bessel's integral on 256 steps and the zeros j = j_{0,k} are found by a scan
   in steps of 0.05 and bisection, as in figs/F4/_f4_10.py. The reader sets the time t from 1 to 100 min. (a) T
   across the can, r from -3.7 to 3.7 cm, at the time t (accent), with dots at the centre and halfway out, r = a/2.
   (b) T at the centre against t from 0 to 100 min (accent), at t = 0 the start, 70 degrees C, where thirty modes are
   not enough, the first mode alone (dashed, from 62 degrees C up), and a dot at the time t. A dotted line at 121
   degrees C in both panels. The readout gives T at the centre and halfway out. At the start, t = 69 min, panel (b)
   is the still picture figs/F4/f4-10-can.py and panel (a) its last curve: the centre at 115.1 degrees C, which it
   passes at 68.7 min. */
phbFigure("bsl-can", (function () {
  var W = 400, H = 230;
  var AX0 = 46, AX1 = 186, AT = 26, AB = 186;               // (a) r from -3.7 to 3.7 cm, T from 60 to 125
  var BX0 = 246, BX1 = 388, BT = 26, BB = 186;              // (b) t from 0 to 100 min, T from 60 to 125
  var TAUS = 0.037 * 0.037 / 1.5e-7, T0 = 70, TR = 121, NM = 30, NP = 120;

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function get(v, k, a, b, d) { var x = Number(v[k]); return clamp(isNaN(x) ? d : x, a, b); }
  var ST = 256, SN = [], i, k;
  for (i = 0; i < ST; i++) { SN.push(Math.sin(2 * Math.PI * i / ST)); }
  function jn(n, x) {
    var s = 0, q;
    for (q = 0; q < ST; q++) { s += Math.cos(n * 2 * Math.PI * q / ST - x * SN[q]); }
    return s / ST;
  }
  // the first NM zeros of J_0, their coefficients 2/(j J_1(j)), and J_0(j s) on NP + 1 points s from 0 to 1
  var Z = [], CF = [], BASIS = [], HALF = [];
  (function () {
    var x = 0.5, y = jn(0, x), x1, y1, a, b, c, ya, yc, q;
    while (Z.length < NM) {
      x1 = x + 0.05; y1 = jn(0, x1);
      if (y * y1 < 0) {
        a = x; b = x1; ya = y;
        for (q = 0; q < 60; q++) {
          c = 0.5 * (a + b); yc = jn(0, c);
          if ((yc < 0) === (ya < 0)) { a = c; ya = yc; } else { b = c; }
        }
        Z.push(0.5 * (a + b));
      }
      x = x1; y = y1;
    }
  })();
  for (k = 0; k < NM; k++) {
    CF.push(2 / (Z[k] * jn(1, Z[k])));
    HALF.push(jn(0, Z[k] / 2));
    BASIS.push([]);
    for (i = 0; i <= NP; i++) { BASIS[k].push(jn(0, Z[k] * i / NP)); }
  }
  function decay(k, t) { return Math.exp(-Z[k] * Z[k] * t * 60 / TAUS); }
  function centre(t) {
    var s = 0, q;
    for (q = 0; q < NM; q++) { s += CF[q] * decay(q, t); }
    return TR - (TR - T0) * s;
  }
  function half(t) {
    var s = 0, q;
    for (q = 0; q < NM; q++) { s += CF[q] * HALF[q] * decay(q, t); }
    return TR - (TR - T0) * s;
  }
  function AXr(r) { return AX0 + (AX1 - AX0) * (r + 3.7) / 7.4; }
  function AY(T) { return AB - (AB - AT) * (T - 60) / 65; }
  function BXt(t) { return BX0 + (BX1 - BX0) * t / 100; }
  function BY(T) { return BB - (BB - BT) * (T - 60) / 65; }
  function frame(out, x0, x1, top, bot, ticks, X, unit, tr) {
    out.push(ln("axis", x0, bot, x1 + 6, bot), ln("axis", x0, bot, x0, top - 6));
    ticks.forEach(function (t) {
      out.push(ln("tick", X(t), bot, X(t), bot - 4), tx("num", X(t), bot + 13, String(t).replace("-", "−").replace(".", tr.lang === "vi" ? "," : ".")));
    });
    [60, 80, 100, 120].forEach(function (T) {
      out.push(ln("tick", x0, AY(T), x0 + 4, AY(T)), tx("num", x0 - 4, AY(T) + 3.5, String(T), "end"));
    });
    out.push(ln("ref", x0, AY(TR), x1, AY(TR)));
    out.push(tx("num", x0 + 6, top - 10, it("T") + " (°C)", "start"));
    out.push(tx("num", x1 + 6, bot + 27, unit, "end"));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = get(v, "t", 1, 100, 69), c = centre(t);
      return { centre: c, half: half(t), say: t < 4 ? "early" : (c < 115 ? "heating" : "done") };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var t = get(v, "t", 1, 100, 69), pts = [], q, s, T, e, one = [];
      // (a) across the can
      frame(out, AX0, AX1, AT, AB, [-3.7, 0, 3.7], AXr, it("r") + " (cm)", tr);
      e = []; for (q = 0; q < NM; q++) { e.push(CF[q] * decay(q, t)); }
      for (i = -NP; i <= NP; i++) {
        s = 0;
        for (q = 0; q < NM; q++) { s += e[q] * BASIS[q][Math.abs(i)]; }
        pts.push(f(AXr(3.7 * i / NP)) + "," + f(AY(TR - (TR - T0) * s)));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(AXr(0)) + '" cy="' + f(AY(m.centre)) + '" r="3"/>');
      out.push('<circle class="body" cx="' + f(AXr(1.85)) + '" cy="' + f(AY(m.half)) + '" r="3"/>');
      // (b) the centre against time
      frame(out, BX0, BX1, BT, BB, [0, 25, 50, 75, 100], BXt, it("t") + " (min)", tr);
      pts = [];
      for (i = 0; i <= 200; i++) {
        s = i / 2; pts.push(f(BXt(s)) + "," + f(BY(i === 0 ? T0 : centre(s))));
        T = TR - (TR - T0) * CF[0] * decay(0, s);
        if (T >= 62) { one.push(f(BXt(s)) + "," + f(BY(T))); }
      }
      out.push('<polyline class="alt" points="' + one.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("ref", BXt(t), BB, BXt(t), BY(m.centre)));
      out.push('<circle class="dot-a" cx="' + f(BXt(t)) + '" cy="' + f(BY(m.centre)) + '" r="3"/>');
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 40, 14, "(b)", "start"));
      return out.join("");
    },
  };
})());
