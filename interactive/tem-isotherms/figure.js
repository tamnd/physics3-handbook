/* T1, chapter 1, fig:tem-isotherms. A gas, p V = n R T with n R = 1 J/K, and a rubber band, F = k T (x - 1/x^2) with
   k = 0.01 N/K and x its length over the length with no load, as in the still program figs/T1/t1-01-isotherms.py. One
   thermometer labels both: its reading picks one isotherm of each body, and every state of one is in equilibrium with
   every state of the other (sec:tem-zeroth-law). The start values are the two dots of the still figure. */
phbFigure("tem-isotherms", (function () {
  var T0 = 273.15, READ = [0, 20, 40, 60, 80], W = 380, H = 224, YB = 184, YT = 30, AX = 36, AW = 132, BX = 222, BW = 128;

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
  function gas(V, r) { return (r + T0) / V; }
  function band(x, r) { return 0.01 * (r + T0) * (x - 1 / (x * x)); }
  function XA(V) { return AX + AW * V / 3.2; }
  function YA(p) { return YB - (YB - YT) * p / 800; }
  function XB(x) { return BX + BW * (x - 1) / 2.2; }
  function YL(F) { return YB - (YB - YT) * F / 12; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { p: gas(v.V, v.r), F: band(v.x, v.r), r: v.r, say: v.r > 40 ? "warmer" : v.r < 40 ? "colder" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push(ln("axis", AX, YB, AX + AW, YB), ln("axis", AX, YB, AX, YT - 8), ln("axis", BX, YB, BX + BW, YB), ln("axis", BX, YB, BX, YT - 8));
      for (k = 0; k <= 3; k++) out.push(ln("tick", XA(k), YB, XA(k), YB + 4), tx("num", XA(k), YB + 15, t.num(k, 0)));
      for (k = 0; k <= 800; k += 200) out.push(ln("tick", AX - 4, YA(k), AX, YA(k)), tx("num", AX - 6, YA(k) + 3.5, t.num(k, 0), "end"));
      for (k = 1; k <= 3; k++) out.push(ln("tick", XB(k), YB, XB(k), YB + 4), tx("num", XB(k), YB + 15, t.num(k, 0)));
      for (k = 0; k <= 12; k += 4) out.push(ln("tick", BX - 4, YL(k), BX, YL(k)), tx("num", BX - 6, YL(k) + 3.5, t.num(k, 0), "end"));
      out.push(tx("lab", AX - 6, YT - 14, it("p") + " (kPa)", "start"), tx("lab", AX + AW, YB + 28, it("V") + " (L)", "end"));
      out.push(tx("lab", BX - 6, YT - 14, it("F") + " (N)", "start"), tx("lab", BX + BW, YB + 28, it("L") + "/" + it("L") +
        '<tspan class="sub" dy="3">0</tspan>', "end"));
      READ.forEach(function (r) {
        out.push(curve("muted", function (V) { return gas(V, r); }, 0.45, 3, XA, YA), curve("muted", function (x) { return band(x, r); }, 1, 3, XB, YL));
      });
      out.push(curve("path", function (V) { return gas(V, v.r); }, 0.45, 3, XA, YA), curve("path", function (x) { return band(x, v.r); }, 1, 3, XB, YL));
      out.push(tx("lab a", XB(3) + 5, YL(band(3, v.r)) + 4, t.num(v.r, 0), "start"));
      out.push(tx("lab a", XA(1.25), YA(gas(0.75, v.r)) - 2, t.num(v.r, 0), "start"));
      out.push(circ("dot", XA(v.V), YA(m.p), 3.6), circ("dot", XB(v.x), YL(m.F), 3.6));
      out.push(tx("lab", AX + AW, YT + 4, vi ? "chất khí" : "gas", "end"), tx("lab", BX + 10, YT + 4, vi ? "dây chun" : "rubber band", "start"));
      return out.join("");
    },
  };
})());
