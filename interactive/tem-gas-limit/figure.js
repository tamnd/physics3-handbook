/* T1, chapter 1, fig:tem-gas-limit. The reading T* of a constant-volume gas thermometer in a bath at 373.15 K, filled to the
   pressure p at the triple point of water: T* = 373.15 (1 + (B(373) - B(273)) p/(R 273.16)), with the second virial
   coefficients B in cm^3/mol of figs/T1/_t1_01.py (Dymond and Smith 1980). The start value, 100 kPa, gives the last dots
   of the still program figs/T1/t1-01-gas-limit.py. */
phbFigure("tem-gas-limit", (function () {
  var GAS = [null, ["He", 11.8, 11.3], ["H₂", 13.7, 15.2], ["N₂", -10.5, 6.2], ["O₂", -22.0, -3.7], ["CO₂", -149.0, -72.0]];
  var W = 380, H = 232, GX0 = 48, GX1 = 340, YB = 192, YT = 26, BATH = 373.15;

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
  function X(p) { return GX0 + (GX1 - GX0) * p / 105; }
  function Y(T) { return YB - (YB - YT) * (T - 372.8) / 1.8; }
  function read(k, p) { return BATH * (1 + (GAS[k][2] - GAS[k][1]) * 1e-3 * p / (8.314462618 * 273.16)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = [1, 2, 3, 4, 5].map(function (k) { return read(k, v.p); });
      return { T: all[v.k - 1], dif: all[v.k - 1] - BATH, spread: Math.max.apply(null, all) - Math.min.apply(null, all), p: v.p,
        say: v.p > 50 ? "full" : v.p > 10 ? "half" : "thin" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, dy = [0, 11, 3, 9, -3, 4];
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 10));
      for (k = 0; k <= 100; k += 25) out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 15, t.num(k, 0)));
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", GX0 - 4, Y(373 + k / 2), GX0, Y(373 + k / 2)), tx("num", GX0 - 7, Y(373 + k / 2) + 3.5, t.num(373 + k / 2, 1), "end"));
      }
      out.push(tx("lab", GX0 - 6, YT - 14, it("T*") + " (K)", "start"));
      out.push(tx("lab", GX1, YB + 29, it("p") + '<tspan class="sub" dx="1.5" dy="3">tp</tspan><tspan dx="3" dy="-3">(kPa)</tspan>', "end"));
      for (k = 1; k <= 5; k++) {
        out.push(ln(v.k === k ? "path" : "muted", X(0), Y(BATH), X(100), Y(read(k, 100))));
        out.push(tx(v.k === k ? "lab a" : "lab", X(100) + 6, Y(read(k, 100)) + dy[k], GAS[k][0], "start"));
      }
      out.push(ln("ref", X(v.p), YB, X(v.p), Y(Math.max(read(5, v.p), BATH))));
      for (k = 1; k <= 5; k++) out.push(circ(v.k === k ? "dot-a" : "dot", X(v.p), Y(read(k, v.p)), v.k === k ? 4 : 2.6));
      out.push(circ("dot", X(0), Y(BATH), 3), tx("lab", X(0) + 6, Y(BATH) + 15, t.num(BATH, 2) + " K", "start"));
      return out.join("");
    },
  };
})());
