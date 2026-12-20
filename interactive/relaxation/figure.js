/* E1, chapter 4, fig:pot-relax-steps. Relaxation by hand on a box of 3 x 3 free nodes, as in the still picture,
   figs/E1/e1-04-relax-steps.py. The top side of the box is at 100 V, the other sides at 0 V, and the free nodes
   start at 0 V. Each Jacobi sweep replaces every free value by the mean of its four neighbours from the sweep before.
   The panels show the start, the sweeps n - 1 and n, and the solution 300/7, 1475/28, 300/7; 75/4, 25, 75/4; 50/7,
   275/28, 50/7. The shade of a cell grows with its value, as tint() of the still. At n = 2 it is the still picture. */
phbFigure("relaxation", (function () {
  var CW = 48, CH = 28, PX = [22, 222], PY = [24, 166], W = 388, H = 300;
  var TRUE = [[300 / 7, 1475 / 28, 300 / 7], [75 / 4, 25, 75 / 4], [50 / 7, 275 / 28, 50 / 7]];

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function start() {
    var g = [];
    for (var i = 0; i < 5; i++) g.push([0, 0, 0, 0, 0]);
    g[0][1] = g[0][2] = g[0][3] = 100;          // row 0 is the top side
    return g;
  }
  function jacobi(g) {
    var n = g.map(function (r) { return r.slice(); });
    for (var i = 1; i < 4; i++) for (var j = 1; j < 4; j++) n[i][j] = 0.25 * (g[i - 1][j] + g[i + 1][j] + g[i][j - 1] + g[i][j + 1]);
    return n;
  }
  function sweeps(n) {
    var g = start();
    for (var k = 0; k < n; k++) g = jacobi(g);
    return g;
  }
  function err(g) {
    var e = 0;
    for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) e = Math.max(e, Math.abs(g[i + 1][j + 1] - TRUE[i][j]));
    return e;
  }
  // the number of the still: two decimals, without the zeros at the end
  function number(v, t) { return t.num(v, 2).replace(/0+$/, "").replace(/[.,]$/, ""); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = sweeps(v.n), e = err(g);
      return { n: v.n, top: g[1][2], centre: g[2][2], err: e, say: e < 0.05 ? "close" : (e < 0.5 ? "half" : "far") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var sol = start();
      for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) sol[i + 1][j + 1] = TRUE[i][j];
      function after(k) {
        if (k === 0) return vi ? "lúc bắt đầu" : "the start";
        return vi ? "sau " + k + " lượt quét" : "after " + k + (k === 1 ? " sweep" : " sweeps");
      }
      var panels = [[start(), "(a) " + after(0), "num"], [sweeps(v.n - 1), "(b) " + after(v.n - 1), "num"],
        [sweeps(v.n), "(c) " + after(v.n), "lab a"], [sol, "(d) " + (vi ? "nghiệm" : "the solution"), "num"]];
      panels.forEach(function (p, k) {
        var x0 = PX[k % 2], y0 = PY[Math.floor(k / 2)], g = p[0];
        for (var i = 1; i < 4; i++) {
          for (var j = 1; j < 4; j++) {
            var val = g[i][j], x = x0 + (j - 1) * CW, y = y0 + (i - 1) * CH;
            out.push('<rect class="fill-a" x="' + f(x) + '" y="' + f(y) + '" width="' + CW + '" height="' + CH +
              '" fill-opacity="' + f(0.05 + 0.6 * Math.min(val, 55) / 55) + '"/>');
            out.push('<rect class="muted" x="' + f(x) + '" y="' + f(y) + '" width="' + CW + '" height="' + CH + '"/>');
            out.push(tx("num", x + CW / 2, y + CH / 2 + 3.5, number(val, t)));
          }
        }
        // the walls: the top side at 100 V, the other three at 0 V
        out.push('<path class="line" d="M' + f(x0 + 3 * CW) + " " + f(y0) + "V" + f(y0 + 3 * CH) + "H" + f(x0) + "V" + f(y0) + '"/>');
        out.push('<path class="path" d="M' + f(x0) + " " + f(y0) + "H" + f(x0 + 3 * CW) + '"/>');
        out.push(tx("num a", x0 + 1.5 * CW, y0 - 5, "100 V"));
        out.push(tx("num", x0 + 1.5 * CW, y0 + 3 * CH + 12, "0 V"));
        out.push(tx(p[2], x0 + 1.5 * CW, y0 + 3 * CH + 27, p[1]));
      });
      return out.join("");
    },
  };
})());
