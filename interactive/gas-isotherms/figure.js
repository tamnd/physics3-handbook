/* T1, chapter 2, fig:gas-isotherms. The isotherms p = R T/V of one mole of an ideal gas at 200, 300 and 400 K, with p in
   kPa and V in litres (eq:gas-ideal-law), and beside them a cylinder whose piston stands at the volume V. The reader
   moves the piston and sets the temperature. At the start values, 300 K and 24.9 L, the point is that of the still
   program figs/T1/t1-02-isotherms.py, at 100 kPa. */
phbFigure("gas-isotherms", (function () {
  var R = 8.314462618, VHI = 30, PHI = 360;
  var W = 380, H = 232, GX0 = 136, GX1 = 330, YB = 192, YT = 26;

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
  function X(a) { return GX0 + (GX1 - GX0) * a / VHI; }
  function Y(p) { return YB - (YB - YT) * p / PHI; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pv = R * v.T;
      return { p: pv / v.V, pv: pv, V: v.V, T: v.T, say: v.T === 300 ? "start" : v.T > 300 ? "warm" : "cold" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, top = YB - 4.6 * v.V;
      // the cylinder with the gas and the piston, 4.6 pixels for a litre
      out.push(rect("fill-soft", 30, top, 50, YB - top), rect("body", 30, top - 8, 50, 8));
      out.push('<path class="line" d="M30 ' + (YT + 6) + "V" + YB + "H80V" + (YT + 6) + '"/>');
      out.push(ln("line", 55, top - 8, 55, top - 22), ln("line", 44, top - 22, 66, top - 22));
      out.push(tx("lab", 55, YB + 15, t.num(v.V, 1) + " L"), tx("lab a", 55, YB + 29, t.num(m.p, 0) + " kPa"));
      out.push(ln("axis", GX0, YB, GX1 + 6, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= VHI; k += 10) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      }
      for (k = 0; k <= 300; k += 100) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("p") + " (kPa)", "start"), tx("lab", GX1, YB + 29, it("V") + " (L)", "end"));
      [200, 300, 400].forEach(function (T) {
        if (T !== v.T) out.push(curve("muted", function (V) { return R * T / V; }, R * T / 350, VHI, X, Y));
        if (Math.abs(T - v.T) >= 40 || T === v.T) {
          out.push(tx(T === v.T ? "lab a" : "lab", GX1 + 7, Y(R * T / VHI) + 4, T + " K", "start"));
        }
      });
      if (v.T % 100) out.push(tx("lab a", GX1 + 7, Y(m.pv / VHI) + 4, v.T + " K", "start"));
      out.push(curve("path", function (V) { return m.pv / V; }, m.pv / 350, VHI, X, Y));
      out.push(ln("ref", X(v.V), YB, X(v.V), Y(m.p)), ln("ref", GX0, Y(m.p), X(v.V), Y(m.p)));
      out.push(circ("dot", X(v.V), Y(m.p), 3.6));
      return out.join("");
    },
  };
})());
