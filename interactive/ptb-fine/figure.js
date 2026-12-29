/* Q2, chapter 11, fig:ptb-fine-tree. The levels of hydrogen for one n: grey the measured shifts from the levels of Chapter 8
   (NIST), red the calculated ones. a is the strength of the term of the speed and b that of the spin and the blur, 0 to 1.
   c is the largest distance of a calculated level from its measured one. All shifts are in microelectronvolts. */
phbFigure("ptb-fine", (function () {
  var W = 440, HT = 246, X0 = 66, X1 = 424, Y0 = 26, Y1 = 192, A = 724.13;
  var SET = { 1: { lo: -1000, hi: 800, tick: [-800, -400, 0, 400, 800], m: [[0, 1, -147.34]] },
    2: { lo: -160, hi: 110, tick: [-150, -100, -50, 0, 50, 100], m: [[0, 1, -52.26], [1, 1, -56.63], [1, 3, -11.27]] },
    3: { lo: -54, hi: 34, tick: [-40, -20, 0, 20], m: [[0, 1, -18.83], [1, 1, -20.13], [1, 3, -6.69], [2, 3, -6.71], [2, 5, -2.23]] } };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, w) {
    return '<line class="' + c + '"' + (w ? ' stroke-width="' + w + '"' : "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' +
      f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function shift(n, l, j2, a, b) {
    var speed = -(2 / (2 * l + 1) - 3 / (4 * n));
    var spin = !l ? 1 : j2 > 2 * l ? 1 / ((l + 1) * (2 * l + 1)) : -1 / (l * (2 * l + 1));
    return A / (n * n * n) * (a * speed + b * spin);
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var c = 0;
      SET[v.n].m.forEach(function (q) { c = Math.max(c, Math.abs(shift(v.n, q[0], q[1], v.a, v.b) - q[2])); });
      return { c: c, say: (v.n === 1 ? "one-" : "") + (!v.a && !v.b ? "none" : v.a === 1 && v.b === 1 ? "all" :
        v.a === 1 && !v.b ? "speed" : !v.a && v.b === 1 ? "spin" : "mid") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var s = SET[v.n], k = s.m.length, w = Math.min(84, (X1 - X0) / k), x0 = (X0 + X1) / 2 - w * k / 2;
      function y(e) { return Y1 - (Y1 - Y0) * (e - s.lo) / (s.hi - s.lo); }
      s.tick.forEach(function (q) {
        out.push(ln(q ? "grid" : "ref", X0, y(q), X1, y(q)));
        out.push(tx("num", X0 - 6, y(q) + 4, t.num(q, 0).replace("-", "\u2212"), "end"));
      });
      out.push(ln("axis", X0, Y0, X0, Y1));
      out.push(tx("lab", 8, 14, vi ? "độ dịch (µeV)" : "shift (µeV)", "start"));
      out.push(ln("ref", 176, 10, 200, 10, 5), tx("lab", 206, 14, vi ? "đo được" : "measured", "start"));
      out.push(ln("path", 306, 10, 330, 10, 2), tx("lab", 336, 14, vi ? "tính được" : "calculated", "start"));
      s.m.forEach(function (q, i) {
        var c = x0 + w * (i + 0.5), e = shift(v.n, q[0], q[1], v.a, v.b);
        out.push(ln("ref", c - 0.4 * w, y(q[2]), c + 0.4 * w, y(q[2]), 5), ln("path", c - 0.32 * w, y(e), c + 0.32 * w, y(e), 2));
        out.push(tx("lab", c, Y1 + 18, v.n + "spd".charAt(q[0])), tx("num", c, Y1 + 34, "j = " + q[1] + "/2"));
      });
      out.push(tx("lab", 8, Y1 + 18, vi ? "trạng thái" : "state", "start"));
      return out.join("");
    },
  };
})());
