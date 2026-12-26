/* T1, chapter 1, fig:tem-absolute-zero. The pressure of a gas at a fixed volume against the Celsius temperature:
   p = p0 (1 + theta/273.15), with p0 the pressure in melting ice that the reader sets by the filling. The line is solid
   from 0 to 100 °C, the range of the measurements, and dashed below. The fillings of 40 and 120 kPa stay as thin lines,
   so that at the start value, 80 kPa, the picture is that of the still program figs/T1/t1-01-absolute-zero.py. */
phbFigure("tem-zero", (function () {
  var T0 = 273.15, XLO = -300, XHI = 110, PHI = 175;
  var W = 380, H = 232, GX0 = 40, GX1 = 362, YB = 192, YT = 26;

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
  function X(a) { return GX0 + (GX1 - GX0) * (a - XLO) / (XHI - XLO); }
  function Y(p) { return YB - (YB - YT) * p / PHI; }
  function P(p0, a) { return p0 * (1 + a / T0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { p: P(v.p0, v.th), slope: v.p0 / T0, zero: -v.p0 / (v.p0 / T0), th: v.th,
        say: v.th >= 0 ? "measured" : v.th > -272 ? "below" : "zero" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = -300; k <= 100; k += 100) {
        out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      }
      for (k = 0; k <= 150; k += 50) {
        out.push(ln("tick", GX0 - 4, Y(k), GX0, Y(k)), tx("num", GX0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("p") + " (kPa)", "start"), tx("lab", GX1, YB + 29, it("θ") + " (°C)", "end"));
      [40, 120].forEach(function (p) {
        out.push(ln("alt", X(-T0), Y(0), X(0), Y(p)), ln("muted", X(0), Y(p), X(100), Y(P(p, 100))));
      });
      out.push(ln("force", X(0), Y(v.p0), X(100), Y(P(v.p0, 100))));
      out.push('<line class="path" stroke-dasharray="6 4" x1="' + f(X(-T0)) + '" y1="' + f(Y(0)) + '" x2="' + f(X(0)) +
        '" y2="' + f(Y(v.p0)) + '"/>');
      out.push(ln("ref", X(v.th), YB, X(v.th), Y(m.p)), ln("ref", GX0, Y(m.p), X(v.th), Y(m.p)));
      out.push(circ("dot", X(-T0), Y(0), 3), circ("dot-a", X(v.th), Y(m.p), 4));
      out.push(tx("lab", X(-T0) - 14, Y(0) - 34, t.num(-T0, 2) + " °C", "start"), ln("ref", X(-T0), Y(0) - 4, X(-T0), Y(0) - 30));
      return out.join("");
    },
  };
})());
