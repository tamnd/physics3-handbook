/* M1, chapter 7, fig:elastic-1d-solution. Body 1 of mass m1 hits body 2 of mass m2 at rest in an elastic collision.
   eq:elastic-at-rest gives the velocities after it in units of the first velocity of body 1: v1f/v1i = (1 - q)/(1 + q)
   and v2f/v1i = 2/(1 + q), with q = m2/m1, the functions v1() and v2() of figs/M1/m1-07-elastic-1d-solution.py. The
   plot gives both against q on a log scale from 0.01 to 100, as the still picture does, with the points of the masses
   that the reader sets. dp and dk are the changes of the momentum and of the kinetic energy (for v1i = 1), both 0. The
   words over the plot say what body 1 does; the line of the point stops under them. */
phbFigure("elastic-1d-solution", (function () {
  var W = 360, H = 200, L = 46, R = 294, T = 26, B = 170, ULO = -2.3, UHI = 2, VLO = -1.2, VHI = 2.15;
  function X(u) { return L + (R - L) * (u - ULO) / (UHI - ULO); }
  function Y(v) { return B - (B - T) * (v - VLO) / (VHI - VLO); }
  function v1(q) { return (1 - q) / (1 + q); }
  function v2(q) { return 2 / (1 + q); }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function sym(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + "</tspan>"; }
  function curve(fn) {
    var p = [];
    for (var k = 0; k <= 120; k++) { var u = ULO + (UHI - ULO) * k / 120; p.push(f(X(u)) + "," + f(Y(fn(Math.pow(10, u))))); }
    return p.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = v.m2 / v.m1, a = v1(q), b = v2(q);
      return { q: q, v1: a, v2: b, v1m: Math.abs(a), dp: v.m1 * a + v.m2 * b - v.m1,
        dk: v.m1 * a * a + v.m2 * b * b - v.m1, say: Math.abs(q - 1) < 1e-9 ? "stop" : q < 1 ? "on" : "back" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      // the grid and the axes
      for (k = -1; k <= 2; k += 0.5) {
        out.push(ln(k === 0 ? "axis" : "grid", L, Y(k), R, Y(k)));
        out.push(tx("num", L - 5, Y(k) + 3.5, t.num(k, 1).replace("-", "\u2212"), "end"));
      }
      out.push(ln("axis", L, B, R, B), ln("axis", L, B, L, T - 2));
      var names = ["0,01", "0,1", "1", "10", "100"];
      for (k = -2; k <= 2; k++) {
        out.push(ln("tick", X(k), B, X(k), B + 3), tx("num", X(k), B + 13, vi ? names[k + 2] : names[k + 2].replace(",", ".")));
      }
      out.push(tx("lab", R, B + 27, '<tspan class="it">m</tspan><tspan class="sub" dy="3">2</tspan><tspan dy="-3">/</tspan>' +
        '<tspan class="it">m</tspan><tspan class="sub" dy="3">1</tspan>', "end"));
      out.push(tx("lab", 6, 12, sym("v", "f") + '<tspan dy="-3">/</tspan>' + sym("v", "1i"), "start"));
      // what body 1 does, over the plot
      out.push(tx("num", X(-1.15), 14, vi ? "đi tiếp" : "goes on"), tx("num", X(0), 14, vi ? "dừng" : "stops"));
      out.push(tx("num", X(1.2), 14, vi ? "bật lại" : "bounces back"));
      // the two curves, with their names past the right end
      out.push('<polyline class="line" points="' + curve(v1) + '"/>', '<polyline class="path" points="' + curve(v2) + '"/>');
      out.push(tx("lab a", R + 8, Y(v2(100)) + 4, vi ? "vật 2" : "body 2", "start"));
      out.push(tx("lab", R + 8, Y(v1(100)) + 4, vi ? "vật 1" : "body 1", "start"));
      // the masses that the reader sets
      var xq = X(Math.log10(m.q));
      out.push(ln("muted", xq, B, xq, T - 2));
      out.push(circ("dot", xq, Y(m.v1), 3.2), circ("dot-a", xq, Y(m.v2), 3.6));
      return out.join("");
    },
  };
})());
