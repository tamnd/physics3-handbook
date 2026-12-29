/* E2, chapter 7, fig:nse-quadrature. Two noises of rms values a and b, drawn over 2 ms at 48 000 samples each
   second, and their sum. The numbers are the same on every run: the sum of 12 uniform numbers less 6, from the
   generator s -> (1664525 s + 1013904223) mod 2^32 started at 12345, as figs/E2/_e2_07.lcg_gauss (the products stay
   below 2^53, so the numbers are exact). The first 97 make z1 and the next 97 make z2; z1 is scaled to a mean square
   of 1, and z2 is made to have no part along z1 and then scaled the same way. The first noise is a z1; the second is
   b (r z1 + sqrt(1 - r^2) z2), where r is the share of the second that copies the first. The rms value of the sum is
   then exactly sqrt(a^2 + b^2 + 2 r a b). The triangle on the right puts b along the bottom and a at the angle
   arccos r to it, so that the third side is the sum: a right triangle for r = 0, a straight line for r = 1. The start,
   3 and 4 uV with r = 0, is the still: 5 uV. */
phbFigure("nse-quadrature", (function () {
  var W = 400, H = 262, X0 = 46, X1 = 250, N = 97;
  var ROWS = [62, 132, 202], HALF = 30;          // the centre lines of the three traces and their half height
  var TX = 268, TY = 196, TW = 112;              // the left end of the bottom side of the triangle and its room
  var Z = (function () {
    var s = 12345, z = [], i, j, acc;
    for (i = 0; i < 2 * N; i++) {
      acc = 0.0;
      for (j = 0; j < 12; j++) {
        s = (1664525 * s + 1013904223) % 4294967296;
        acc += (s + 0.5) / 4294967296;
      }
      z.push(acc - 6.0);
    }
    var z1 = z.slice(0, N), z2 = z.slice(N), k, m11 = 0, m12 = 0, m22 = 0;
    for (k = 0; k < N; k++) { m11 += z1[k] * z1[k]; m12 += z1[k] * z2[k]; }
    for (k = 0; k < N; k++) { z2[k] -= m12 / m11 * z1[k]; m22 += z2[k] * z2[k]; }
    for (k = 0; k < N; k++) { z1[k] /= Math.sqrt(m11 / N); z2[k] /= Math.sqrt(m22 / N); }
    return [z1, z2];
  })();

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dx="1" dy="3">' + s + '</tspan><tspan dy="-3"> </tspan>'; }
  function trace(cls, vals, y0, full) {
    var pts = [], k, u;
    for (k = 0; k < N; k++) {
      u = Math.max(-full, Math.min(full, vals[k]));
      pts.push(f(X0 + (X1 - X0) * k / (N - 1)) + "," + f(y0 - HALF * u / full));
    }
    return '<polyline class="' + cls + '" fill="none" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.a, b = v.b, r = v.r;
      var s = Math.sqrt(a * a + b * b + 2 * r * a * b);
      var say = r <= 0 ? "indep" : (r >= 1 ? "copy" : "part");
      return { s: s, q: Math.sqrt(a * a + b * b), l: a + b, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, v1 = [], v2 = [], vs = [], c = Math.sqrt(Math.max(0, 1 - v.r * v.r));
      for (k = 0; k < N; k++) {
        v1.push(v.a * Z[0][k]);
        v2.push(v.b * (v.r * Z[0][k] + c * Z[1][k]));
        vs.push(v1[k] + v2[k]);
      }
      var rows = [[v1, it("v") + sub("1"), v.a, "line"], [v2, it("v") + sub("2"), v.b, "line"],
        [vs, it("v") + sub("1") + " + " + it("v") + sub("2"), m.s, "path"]];
      // one scale for the three rows, 2.6 times the largest rms value to the edge of a row
      var full = 2.6 * Math.max(v.a, v.b, m.s);
      rows.forEach(function (row, i) {
        var y0 = ROWS[i];
        out.push(ln("ref", X0, y0, X1, y0), trace(row[3], row[0], y0, full));
        out.push(tx(i === 2 ? "lab a" : "lab", X0, y0 - HALF - 4, row[1], "start"));
        out.push(tx(i === 2 ? "lab a" : "lab", X1, y0 - HALF - 4, t.num(row[2], 2) + (vi ? " µV hiệu dụng" : " µV rms"), "end"));
      });
      out.push(ln("axis", X0, H - 22, X1 + 6, H - 22));
      for (k = 0; k <= 2; k++) {
        var xk = X0 + (X1 - X0) * k / 2;
        out.push(ln("tick", xk, H - 22, xk, H - 18), tx("num", xk, H - 8, String(k)));
      }
      out.push(tx("lab", X1 + 6, H - 8, it("t") + " (ms)", "start"));
      // the triangle: b along the bottom, a at the angle arccos r, the sum from the first corner to the last
      var sc = TW / (v.a + v.b), th = Math.acos(Math.max(-1, Math.min(1, v.r)));
      var p0 = [TX, TY], p1 = [TX + sc * v.b, TY], p2 = [p1[0] + sc * v.a * Math.cos(th), TY - sc * v.a * Math.sin(th)];
      out.push(ln("line", p0[0], p0[1], p1[0], p1[1]), ln("line", p1[0], p1[1], p2[0], p2[1]));
      out.push(ln("path", p0[0], p0[1], p2[0], p2[1]));
      if (v.r <= 0) {
        out.push('<polyline class="line" fill="none" points="' + f(p1[0] - 7) + "," + f(TY) + " " + f(p1[0] - 7) +
          "," + f(TY - 7) + " " + f(p1[0]) + "," + f(TY - 7) + '"/>');
      }
      out.push(tx("num", (p0[0] + p1[0]) / 2, TY + 14, t.num(v.b, 1)));
      // the label of a beside the middle of its side, on the side away from the first corner
      var nx = Math.sin(th), ny = Math.cos(th), mx = (p1[0] + p2[0]) / 2 + 10 * nx, my = (p1[1] + p2[1]) / 2 + 10 * ny + 4;
      var an = nx > 0.5 ? "start" : "middle";
      if (an === "start" && mx > W - 24) { mx = W - 2; an = "end"; }
      out.push(tx("num", mx, my, t.num(v.a, 1), an));
      out.push(tx("lab a", (p0[0] + p2[0]) / 2 - 6, (p0[1] + p2[1]) / 2 - 8, t.num(m.s, 2), "end"));
      out.push(tx("lab", TX, 40, vi ? "Giá trị hiệu dụng" : "rms values", "start"));
      out.push(tx("lab", TX, 54, "(µV)", "start"));
      return out.join("");
    },
  };
})());
