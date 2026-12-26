/* T1, chapter 3, fig:hwk-four-processes. Four quasi-static processes of a monatomic ideal gas from 1.0 L and 300 kPa: at
   a fixed volume down to 100 kPa, and at a fixed pressure, at a fixed temperature and with no heat out to 3.0 L. The work
   on the gas is eq:hwk-work, U = 3/2 p V, and Q follows from the first law. At the start value of the second slider the
   gas is at the end of its path, as in the still program figs/T1/t1-03-four-processes.py. The bars give the energies in joules. */
phbFigure("hwk-four-processes", (function () {
  var V0 = 1, P0 = 300, G = 5 / 3, W = 380, H = 232, GX0 = 40, GX1 = 212, YB = 192, YT = 26;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the points of the curve y(x) from x = a to x = b, on the scales X and Y
  function curve(c, y, a, b, X, Y) {
    var pts = [], k, x;
    for (k = 0; k <= 100; k++) { x = a + (b - a) * k / 100; pts.push(f(X(x)) + "," + f(Y(y(x)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  // the bars of the work, the heat and the change of U, on a scale of J joules for each pixel
  function bars(m, t, x0, y0, J) {
    var out = [ln("axis", x0, y0, x0 + 106, y0)];
    [[m.W, it("W")], [m.Q, it("Q")], [m.dU, "Δ" + it("U")]].forEach(function (b, k) {
      var x = x0 + 5 + 35 * k, h = Math.abs(b[0]) / J, up = b[0] > 0;
      out.push(rect(k === 2 ? "fill-a" : "fill-ink", x + 3, up ? y0 - h : y0, 20, h));
      out.push(tx("num", x + 13, up ? y0 - h - 4 : y0 + h + 11, t.num(b[0], 0)));
      out.push(tx("lab", x + 13, up ? y0 + 13 : y0 - 5, b[1]));
    });
    return out.join("");
  }
  function X(a) { return GX0 + (GX1 - GX0) * a / 3.5; }
  function Y(p) { return YB - (YB - YT) * p / 350; }
  var PATH = [null, null, function () { return P0; }, function (V) { return P0 * V0 / V; },
    function (V) { return P0 * Math.pow(V0 / V, G); }];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.s / 100, V = v.k === 1 ? V0 : V0 + 2 * s, p = v.k === 1 ? P0 - 200 * s : PATH[v.k](V);
      var dU = v.k === 3 ? 0 : 1.5 * (p * V - P0 * V0);
      var w = v.k === 1 ? 0 : v.k === 2 ? -P0 * (V - V0) : v.k === 3 ? -P0 * V0 * Math.log(V / V0) : dU;
      return { V: V, p: p, W: w, Q: v.k === 4 ? 0 : dU - w, dU: dU, out: Math.round(Math.abs(w)), lost: Math.round(Math.abs(dU)),
        say: v.s === 0 ? "start" : ["", "volume", "pressure", "temperature", "no-heat"][v.k] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts = [], V;
      var names = vi ? ["đẳng tích", "đẳng áp", "đẳng nhiệt", "đoạn nhiệt"] : ["isochoric", "isobaric", "isothermal", "adiabatic"];
      if (v.k > 1 && v.s > 0) {
        for (k = 0; k <= 60; k++) { V = V0 + (m.V - V0) * k / 60; pts.push(f(X(V)) + "," + f(Y(PATH[v.k](V)))); }
        out.push('<polygon class="fill-soft" points="' + f(X(V0)) + "," + f(YB) + " " + pts.join(" ") + " " + f(X(m.V)) + "," + f(YB) + '"/>');
      }
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 1)));
        out.push(ln("tick", GX0 - 4, Y(100 * k), GX0, Y(100 * k)), tx("num", GX0 - 7, Y(100 * k) + 3.5, t.num(100 * k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("p") + " (kPa)", "start"), tx("lab", GX1, YB + 29, it("V") + " (L)", "end"));
      out.push(ln(v.k === 1 ? "path" : "muted", X(V0), Y(P0), X(V0), Y(100)));
      for (k = 2; k <= 4; k++) out.push(curve(v.k === k ? "path" : "muted", PATH[k], V0, 3, X, Y));
      out.push(tx(v.k === 1 ? "lab a" : "lab", X(V0) + 2, Y(100) + 16, names[0]));
      for (k = 2; k <= 4; k++) out.push(tx(v.k === k ? "lab a" : "lab", X(3) + 5, Y(PATH[k](3)) + 4, names[k - 1], "start"));
      out.push(circ("dot", X(V0), Y(P0), 3), circ("dot-a", X(m.V), Y(m.p), 4));
      out.push(tx("lab", 318, YT - 14, "J"), bars(m, t, 266, 146, 15.5));
      return out.join("");
    },
  };
})());
