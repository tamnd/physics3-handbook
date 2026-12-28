/* Q2, chapter 6, fig:cmt-least. The state is a sum of two Gaussians with the spread s, a distance d apart, times
   exp(i c x^2). All lengths are in units of l, momenta in units of hbar/l. dx and dp are the exact spreads. */
phbFigure("cmt-states", (function () {
  var W = 420, HT = 232, X0 = 196, KX = 30, N = 240;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function over(v) { return Math.exp(-v.d * v.d / 8 / v.s / v.s); }
  function psi(v, x) {
    var n = 2 * v.s * Math.sqrt(2 * Math.PI) * (1 + over(v)), g = 4 * v.s * v.s;
    return (Math.exp(-Math.pow(x - v.d / 2, 2) / g) + Math.exp(-Math.pow(x + v.d / 2, 2) / g)) / Math.sqrt(n);
  }
  function mom(v, k) {
    var a = 1 / 4 / v.s / v.s, n = 2 * v.s * Math.sqrt(2 * Math.PI) * (1 + over(v)), z = a * a + v.c * v.c, re = 0, im = 0;
    [1, -1].forEach(function (e) {
      var b = e * v.d * a, r = b * b - k * k, i = -2 * b * k;
      var ex = (r * a - i * v.c) / 4 / z - v.d * v.d * a / 4, ph = (r * v.c + i * a) / 4 / z;
      re += Math.exp(ex) * Math.cos(ph); im += Math.exp(ex) * Math.sin(ph);
    });
    return (re * re + im * im) / Math.sqrt(z) / 2 / n;
  }
  function pts(fn) {
    var out = [], i, x;
    for (i = 0; i <= N; i++) { x = -6 + 12 * i / N; out.push(f(X0 + KX * x) + "," + f(fn(x))); }
    return out.join(" ");
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var e = over(v), s2 = v.s * v.s, x2 = s2 + v.d * v.d / 4 / (1 + e);
      var p2 = (1 - v.d * v.d / 4 / s2 * e / (1 + e)) / 4 / s2 + 4 * v.c * v.c * x2, q = Math.sqrt(x2 * p2);
      return { dx: Math.sqrt(x2), dp: Math.sqrt(p2), prod: q, say: v.d === 0 && v.c === 0 ? "limit" :
        q < 0.505 ? "near" : v.d === 0 ? "bend" : v.c === 0 ? "hills" : "both" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var rows = [[92, 58, function (x) { var y = psi(v, x); return y * y; }, m.dx, "x", vi ? "vị trí" : "place"],
        [200, 40, function (k) { return mom(v, k); }, m.dp, "p", vi ? "động lượng" : "momentum"]];
      rows.forEach(function (r, i) {
        var y = r[0], b = Math.min(r[3], 6) * KX;
        out.push('<polygon class="fill-soft" points="' + f(X0 - 6 * KX) + "," + y + " " +
          pts(function (x) { return y - r[1] * r[2](x); }) + " " + f(X0 + 6 * KX) + "," + y + '"/>');
        out.push('<polyline class="path" fill="none" points="' + pts(function (x) { return y - r[1] * r[2](x); }) + '"/>');
        if (!i) out.push('<polyline class="line" fill="none" points="' +
          pts(function (x) { return y - 34 * psi(v, x) * Math.cos(v.c * x * x); }) + '"/>');
        out.push(ln("axis", X0 - 6 * KX, y, X0 + 6 * KX, y));
        [-1, 1].forEach(function (e) { out.push(ln("line", X0 + e * b, y - 5, X0 + e * b, y + 5)); });
        out.push('<rect class="fill-ink" x="' + f(X0 - b) + '" y="' + (y - 1.5) + '" width="' + f(2 * b) + '" height="3"/>');
        out.push(tx("lab", X0 + 6 * KX + 9, y + 4, it(r[4])), tx("lab", 412, y - 46, r[5], "end"));
      });
      return out.join("");
    },
  };
})());
