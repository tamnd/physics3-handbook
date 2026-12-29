/* Q2, chapter 12, fig:vwk-close. The WKB waves from both ends of the valley U = |x|^k, in units with hbar^2/2m = 1. The phase between
   the turning points is a = 2 E^(1/k + 1/2) I(k) in units of pi, with I(k) the integral of sqrt(1 - t^k) from 0 to 1. A level needs
   a + 1/2 to be a whole number n. For k = 2 the levels are 1, 3, 5 and so on. */
phbFigure("vwk-phase", (function () {
  var W = 440, HT = 244, PI = Math.PI, C = 220, S = 190, N = 160, MAX = 8;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  /* the integral of sqrt(1 - t^k) from 0 to sin(w), with t = sin(w) so that the end is smooth */
  function part(k, w) {
    var i, h = w / N, sum = 0, q, z;
    for (i = 0; i < N; i++) { q = (i + 0.5) * h; z = Math.sin(q); sum += Math.sqrt(1 - Math.pow(z, k)) * Math.cos(q); }
    return sum * h;
  }
  function half(v) { return Math.pow(v.e, 1 / v.k + 0.5); }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var a = 2 * half(v) * part(v.k, PI / 2) / PI, n = a + 0.5, d = Math.abs(n - Math.round(n));
      return { a: a, n: n, say: d < 0.02 ? "level" : d < 0.12 ? "near" : "off" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var a = Math.pow(v.e, 1 / v.k), u = S / Math.pow(MAX, 1 / v.k), B = 96, G = 76 / MAX, M = 178, A = 24;
      var sign = Math.round(m.n) % 2 ? 1 : -1, left = [], right = [], hill = [], i, w, x, q, y, tick = v.k === 1 ? 4 : 1;
      for (i = -80; i <= 80; i++) { x = i / 80 * S / u; hill.push(f(C + u * x) + "," + f(B - G * Math.pow(Math.abs(x), v.k))); }
      out.push('<polyline class="line" fill="none" points="' + hill.join(" ") + '"/>');
      out.push(ln("path", C - u * a, B - G * v.e, C + u * a, B - G * v.e));
      out.push(ln("axis", C - S, B, C + S, B), ln("axis", C - S, M, C + S, M));
      out.push(tx("lab", C - S, 14, vi ? "thung lũng và năng lượng" : "the valley and the energy", "start"));
      [-1, 1].forEach(function (z) {
        out.push('<line class="ref" stroke-dasharray="3 3" x1="' + f(C + z * u * a) + '" y1="' + f(B - G * v.e) + '" x2="' +
          f(C + z * u * a) + '" y2="' + (M + 42) + '"/>');
      });
      for (i = 0; i <= 300; i++) {
        w = -1.17 + 1.57 * i / 300; x = Math.sin(w);
        q = half(v) * (part(v.k, PI / 2) + (w < 0 ? -1 : 1) * part(v.k, Math.abs(w)));
        y = A * Math.sin(q + PI / 4) / Math.pow(1 - Math.pow(Math.abs(x), v.k), 0.25);
        left.push(f(C + u * a * x) + "," + f(M - y));
        right.push(f(C - u * a * x) + "," + f(M - sign * y));
      }
      out.push('<polyline class="path" fill="none" points="' + right.join(" ") + '"/>');
      out.push('<polyline class="line" fill="none" points="' + left.join(" ") + '"/>');
      for (i = -8; i <= 8; i += tick) {
        if (Math.abs(i) * u <= S) out.push(ln("tick", C + u * i, M - 3, C + u * i, M + 3), tx("num", C + u * i, M + 56, t.num(i, 0).replace("-", "\u2212")));
      }
      out.push(tx("lab", C + S + 10, M + 4, "x"));
      return out.join("");
    },
  };
})());
