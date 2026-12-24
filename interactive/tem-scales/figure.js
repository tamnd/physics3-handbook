/* T1, chapter 1, fig:tem-scales-disagree. The reading of a two-point scale, 100 (X(t) - X(0))/(X(100) - X(0)), less the reading of
   the gas thermometer, for four properties X: the resistance of a platinum sensor (IEC 60751), the voltage of a type K
   thermocouple (NIST Monograph 175), and the resistance of a thermistor with beta = 3950 K and its logarithm. The laws
   and the panels are those of the still program figs/T1/t1-01-scales-disagree.py and of figs/T1/_t1_01.py. */
phbFigure("tem-scales", (function () {
  var W = 380, H = 224, YB = 184, YT = 30, AX = 38, AW = 130, BX = 220, BW = 146;
  var KC = [-0.0176004136860, 0.0389212049750, 0.185587700320e-04, -0.994575928740e-07, 0.318409457190e-09, -0.560728448890e-12,
    0.560750590590e-15, -0.320207200030e-18, 0.971511471520e-22, -0.121047212750e-25];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the points of the curve y(x) from x = a to x = b, on the scales X and Y
  function curve(c, y, a, b, X, Y) {
    var pts = [], k, x;
    for (k = 0; k <= 100; k++) { x = a + (b - a) * k / 100; pts.push(f(X(x)) + "," + f(Y(y(x)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function lnR(t) { return 3950 * (1 / (t + 273.15) - 1 / 298.15); }
  var PROP = [null, function (t) { return 1 + 3.9083e-3 * t - 5.775e-7 * t * t; }, function (t) {
    var s = 0, k;
    for (k = 9; k >= 0; k--) s = s * t + KC[k];
    return s + 0.1185976 * Math.exp(-0.0001183432 * (t - 126.9686) * (t - 126.9686));
  }, function (t) { return Math.exp(lnR(t)); }, lnR];
  function off(k, t) { return 100 * (PROP[k](t) - PROP[k](0)) / (PROP[k](100) - PROP[k](0)) - t; }
  function XA(t) { return AX + AW * t / 100; }
  function YA(d) { return YB - (YB - YT) * (d + 0.8) / 1.4; }
  function XB(t) { return BX + BW * t / 100; }
  function YL(d) { return YB - (YB - YT) * (d + 5) / 60; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = off(v.k, v.t), end = v.t === 0 || v.t === 100;
      return { read: v.t + d, d: end ? 0 : d, t: v.t, size: Math.abs(d), say: end ? "fixed" : d > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push(ln("axis", AX, YB, AX + AW, YB), ln("axis", AX, YB, AX, YT - 8), ln("axis", BX, YB, BX + BW, YB), ln("axis", BX, YB, BX, YT - 8));
      for (k = 0; k <= 100; k += 50) {
        out.push(ln("tick", XA(k), YB, XA(k), YB + 4), tx("num", XA(k), YB + 15, t.num(k, 0)));
        out.push(ln("tick", XB(k), YB, XB(k), YB + 4), tx("num", XB(k), YB + 15, t.num(k, 0)));
      }
      [-0.8, -0.4, 0, 0.4].forEach(function (d) { out.push(ln("tick", AX - 4, YA(d), AX, YA(d)), tx("num", AX - 6, YA(d) + 3.5, t.num(d, 1), "end")); });
      [0, 20, 40].forEach(function (d) { out.push(ln("tick", BX - 4, YL(d), BX, YL(d)), tx("num", BX - 6, YL(d) + 3.5, t.num(d, 0), "end")); });
      out.push(ln("grid", XA(0), YA(0), XA(100), YA(0)), ln("grid", XB(0), YL(0), XB(100), YL(0)));
      for (k = 1; k <= 4; k++) {
        out.push(curve(v.k === k ? "path" : "line", off.bind(null, k), 0, 100, k < 3 ? XA : XB, k < 3 ? YA : YL));
      }
      out.push(tx("lab", AX - 6, YT - 14, vi ? "độ lệch (K)" : "difference (K)", "start"), tx("lab", BX - 6, YT - 14, vi ? "độ lệch (K)" : "difference (K)", "start"));
      out.push(tx("lab", AX + AW, YB + 28, it("θ") + " (°C)", "end"), tx("lab", BX + BW, YB + 28, it("θ") + " (°C)", "end"));
      out.push(tx(v.k === 1 ? "lab a" : "lab", XA(50), YA(off(1, 50)) - 8, vi ? "bạch kim" : "platinum"));
      out.push(tx(v.k === 2 ? "lab a" : "lab", XA(42), YA(off(2, 42)) - 14, vi ? "loại K" : "type K"));
      out.push(tx(v.k === 3 ? "lab a" : "lab", XB(66), YL(off(3, 66)) - 6, it("R"), "start"));
      out.push(tx(v.k === 4 ? "lab a" : "lab", XB(50), YL(off(4, 50)) - 9, "ln " + it("R")));
      out.push(circ("dot-a", (v.k < 3 ? XA : XB)(v.t), (v.k < 3 ? YA : YL)(m.d), 4));
      return out.join("");
    },
  };
})());
