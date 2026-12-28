/* E3, chapter 11, fig:fop-abbe. Abbe's microscope: a grating of equal bars, its orders, the cone that the objective
   takes in, and the image that the accepted orders make. Computed, not simulated.
   The grating: t = 1 for |x'| < d/4 (modulo d), green light of 550 nm, in air (n = 1). Light enters at sin theta_0,
   and the order m leaves at sin theta_m = sin theta_0 + m lambda/d; only the orders with |sin theta_m| < 1 exist (the
   others are not drawn). The objective accepts |sin theta_m| <= NA. The amplitudes are those of the bars, c_0 = 1/2 and
   c_m = sin(pi m/2)/(pi m), so the even orders other than 0 carry no light.
   Top: the grating, the cone of half-angle alpha = asin(NA) shaded, the light coming in, and the orders as arrows at
   their true angles, inside the cone in the accent colour, outside grey and dashed, each labelled with m.
   Bottom: the image irradiance across 3 periods, I(x) = |sum over the accepted m of c_m e^{-i 2 pi m x/d}|^2 (the tilt
   multiplies every order by the same phase, which drops out), with the bars of the object faint behind (t = 1 drawn
   at I = 1). With all the orders the sum gives t itself.
   Inputs: NA from 0.10 to 0.95, the period d from 0.30 to 2.00 um, and the tilt of the light sin theta_0 from -0.95 to
   0, held at -NA at most, so that order 0 always enters (at -NA it enters at the very edge of the cone: oblique light).
   Readouts: the number of accepted orders; d_min = lambda/(NA + |sin theta_0|), the finest period whose orders 0 and 1
   both enter, which is lambda/NA for axial light (eq:fop-abbe-axial) and lambda/(2 NA) at the edge
   (eq:fop-abbe-oblique); and the tilt in use. The bars show when at least two orders enter (order 0 and a first one).
   At the start: NA = 0.65, d = 1.00 um, axial light: the orders 0 and +-1 enter (sin theta = +-0.55), d_min = 846 nm,
   and the image shows soft bars, as panel (a) of the still figure e3-11-abbe. */
phbFigure("fop-abbe", (function () {
  "use strict";
  var W = 400, H = 318;
  var LAM = 0.55, LAMNM = 550;                 // um, nm
  var GXc = 200, GYc = 140, R = 100, RIN = 34;  // the grating on the screen, the length of the orders and of the light
  var X0 = 50, X1 = 370, YB = 284, YS = 60;     // the image: x/d from -1.5 to 1.5, I = 0 at YB, YS units per 1
  var NS = 241;
  var WORDS = {
    en: { top: "(a) the grating, its orders and the cone of the objective", bot: "(b) the image across three periods",
      grating: "grating", light: "light", cone: "cone of the objective", yes: "the bars show",
      no: "no bars: plain light" },
    vi: { top: "(a) cách tử, các bậc và nón ánh sáng của vật kính", bot: "(b) ảnh qua ba chu kì",
      grating: "cách tử", light: "ánh sáng", cone: "nón ánh sáng của vật kính", yes: "các vạch hiện ra",
      no: "không có vạch: ánh sáng đều" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function mn(s) { return String(s).replace(/-/g, "\u2212"); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function sym(a, k) {
    return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function r2(x) { return Math.round(100 * x) / 100 + 0; }   // + 0 turns -0 into 0
  function inputs(v) {
    return { NA: r2(clamp(v.NA, 0.1, 0.95)), d: r2(clamp(v.d, 0.3, 2)), s: r2(clamp(v.s, -0.95, 0)) };
  }
  function cm(m) { return m === 0 ? 0.5 : m % 2 ? Math.sin(Math.PI * m / 2) / (Math.PI * m) : 0; }

  function model(v0) {
    var v = inputs(v0), s0 = Math.max(v.s, -v.NA), g = LAM / v.d, m;
    var orders = [], acc = [], K = 0, even = false;
    for (m = -12; m <= 12; m++) {
      var sm = s0 + m * g;
      if (Math.abs(sm) >= 1) continue;
      var inn = Math.abs(sm) <= v.NA + 1e-12;
      orders.push({ m: m, s: sm, inn: inn });
      if (inn) {
        acc.push(m);
        if (m % 2) K = Math.max(K, Math.abs(m)); else if (m) even = true;
      }
    }
    // the image across 3 periods, x/d from -1.5 to 1.5
    var I = new Float64Array(NS), top = 0;
    for (var i = 0; i < NS; i++) {
      var x = -1.5 + 3 * i / (NS - 1), er = 0, ei = 0;
      for (var q = 0; q < acc.length; q++) {
        var c = cm(acc[q]), u = 2 * Math.PI * acc[q] * x;
        er += c * Math.cos(u); ei -= c * Math.sin(u);
      }
      I[i] = er * er + ei * ei;
      if (I[i] > top) top = I[i];
    }
    var n = acc.length, bars = n >= 2;
    var say = n === 1 ? "plain" : s0 !== 0 && g > v.NA ? "oblique" : K >= 3 ? "sharp" : even ? "even" : "bars";
    return { NA: v.NA, d: v.d, s: v.s, s0: s0, n: n, bars: bars, dmin: LAMNM / (v.NA + Math.abs(s0)), s1: s0 + g,
      sm1: s0 - g, alpha: Math.asin(v.NA) * 180 / Math.PI, top: top, orders: orders, I: I, say: say };
  }

  function draw(v0, m, t) {
    var v = inputs(v0), w = WORDS[t.lang] || WORDS.en, out = [], k;
    function num(x, d) { return mn(t.num(x, d)); }
    function arrow(x1, y1, x2, y2, lc, hc, extra) {
      var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy), ux = dx / L, uy = dy / L, hl = 6, hw = 2.8;
      var bx = x2 - hl * ux, by = y2 - hl * uy;
      return ln(lc, x1, y1, bx, by, extra) + '<polygon class="' + hc + '" points="' + f(x2) + "," + f(y2) + " " +
        f(bx - hw * uy) + "," + f(by + hw * ux) + " " + f(bx + hw * uy) + "," + f(by - hw * ux) + '"/>';
    }
    out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
    out.push(tx("num", 10, 14, w.top));
    // the cone of the objective
    var a = Math.asin(v.NA), rc = R + 2;
    out.push('<path class="fill-soft" d="M' + GXc + " " + GYc + "L" + f(GXc - rc * Math.sin(a)) + " " + f(GYc - rc * Math.cos(a)) +
      "A" + rc + " " + rc + " 0 0 1 " + f(GXc + rc * Math.sin(a)) + " " + f(GYc - rc * Math.cos(a)) + 'Z"/>');
    out.push(ln("ref", GXc, GYc, GXc - rc * Math.sin(a), GYc - rc * Math.cos(a)),
      ln("ref", GXc, GYc, GXc + rc * Math.sin(a), GYc - rc * Math.cos(a)));
    out.push(tx("num", W - 10, 30, w.cone + ": " + it("\u03b1") + " = " + num(m.alpha, 1) + "\u00b0", "end"));
    // the light coming in, along the direction of order 0
    var s0 = m.s0, c0 = Math.sqrt(1 - s0 * s0);
    out.push(arrow(GXc - RIN * s0, GYc + RIN * c0, GXc, GYc, "vel", "vel head"));
    out.push(tx("num", GXc + 40, GYc + 32, w.light + ": sin " + sym("\u03b8", "0") + " = " + num(s0, 2)));
    // the grating: a line with its bars
    out.push(ln("line", GXc - 30, GYc, GXc + 30, GYc));
    for (k = -3; k <= 2; k++) out.push(ln("line", GXc + 10 * k + 2.5, GYc + 2.5, GXc + 10 * k + 7.5, GYc + 2.5, ' style="stroke-width:3"'));
    out.push(tx("num", GXc - 36, GYc + 14, w.grating + ", " + it("d") + " = " + num(v.d, 2) + " \u00b5m", "end"));
    // the orders
    for (k = 0; k < m.orders.length; k++) {
      var o = m.orders[k], co = Math.sqrt(1 - o.s * o.s);
      var tx2 = GXc + R * o.s, ty2 = GYc - R * co;
      out.push(o.inn ? arrow(GXc, GYc, tx2, ty2, "force", "fill-a head") : arrow(GXc, GYc, tx2, ty2, "alt", "fill-ink head"));
      out.push(tx(o.inn ? "num a" : "num", GXc + (R + 9) * o.s, GYc - (R + 9) * co + 3.5, num(o.m, 0), "middle"));
    }
    // (b) the image
    out.push(tx("num", 10, 196, w.bot), tx(m.bars ? "num a" : "num", X1, 196, m.bars ? w.yes : w.no, "end"));
    function PXx(x) { return X0 + (x + 1.5) / 3 * (X1 - X0); }
    function PYy(y) { return YB - YS * y; }
    for (k = -1; k <= 1; k++) {
      out.push('<rect class="fill-grid" x="' + f(PXx(k - 0.25)) + '" y="' + f(PYy(1)) + '" width="' + f(PXx(0.25) - PXx(-0.25)) +
        '" height="' + f(YS) + '"/>');
    }
    var pts = [];
    for (k = 0; k < NS; k++) pts.push(f(PXx(-1.5 + 3 * k / (NS - 1))) + " " + f(PYy(Math.min(m.I[k], 1.3))));
    out.push('<path class="path" d="M' + pts.join("L") + '"/>');
    out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, PYy(1.3)));
    for (k = -3; k <= 3; k++) {
      out.push(ln("axis", PXx(k / 2), YB, PXx(k / 2), YB + 3));
      if (k % 2 === 0) out.push(tx("num", PXx(k / 2), YB + 13, num(k / 2, 0), "middle"));
    }
    for (k = 0; k <= 2; k++) {
      out.push(ln("axis", X0 - 3, PYy(k / 2), X0, PYy(k / 2)), tx("num", X0 - 5, PYy(k / 2) + 3.5, num(k / 2, 1), "end"));
    }
    out.push(tx("num", (X0 + X1) / 2, YB + 27, it("x") + "/" + it("d"), "middle"));
    out.push(tx("num", X0 + 6, PYy(1.3) + 6, it("I")));
    return out.join("");
  }

  return { view: "0 0 " + W + " " + H, model: model, draw: draw };
})());
