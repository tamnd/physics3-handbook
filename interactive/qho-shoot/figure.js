/* Q2, chapter 4, fig:qho-runaway. The solution of eq:qho-unitless for the energy e (in h bar omega), summed from the
   series of eq:qho-recursion. o = 0: the even chain, height 1 in the middle. o = 1: the odd chain, slope 2. */
phbFigure("qho-shoot", (function () {
  var W = 420, HT = 226, X0 = 34, X1 = 406;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function num(t, x, d) { return t.num(x, d).replace("-", "\u2212"); }
  function path(c, pts, more) {
    return '<path class="' + c + '" fill="none"' + (more || "") + ' d="M' + pts.map(function (p) {
      return f(p[0]) + " " + f(p[1]); }).join("L") + '"/>';
  }
  function frame(t, sx, sy, y0, xt, yt, name) {
    var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
    yt.forEach(function (y) {
      out.push(ln("grid", X0, sy(y), X1, sy(y)), tx("num", X0 - 6, sy(y) + 4, num(t, y, y % 1 ? 1 : 0), "end"));
    });
    out.push(ln("axis", X0, y0, X1, y0));
    xt.forEach(function (x) {
      out.push(ln("tick", sx(x), y0, sx(x), y0 + 4), tx("num", sx(x), y0 + 16, num(t, x, 0)));
    });
    out.push(tx("lab", X1, y0 + 30, name, "end"));
    return out;
  }
  var XM = 5;
  function shot(e, x, o) {
    var sum = 0, term = o ? 2 * x : 1, j = o;
    while (term !== 0 && !(j > 2 * x * x + 60)) {
      sum += term;
      term *= (2 * j + 1 - 2 * e) / ((j + 2) * (j + 1)) * x * x;
      j += 2;
    }
    return sum * Math.exp(-x * x / 2);
  }
  function near(v) { return 2 * Math.max(0, Math.round((v.e - 0.5 - v.o) / 2)) + v.o; }
  function level(v) { return Math.abs(v.e - near(v) - 0.5) < 0.004; }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var nodes = v.o ? 1 : 0, last = shot(v.e, 0.005, v.o), i, y;
      for (i = 1; i <= 1000 * XM / 5 * 2; i++) {
        if (level(v) && 0.005 * i > 4) break;
        y = shot(v.e, 0.005 * i, v.o);
        if (y * last < 0) nodes += 2;
        if (y !== 0) last = y;
      }
      return { nodes: nodes, near: near(v) + 0.5, say: level(v) ? "level" : last > 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      function sx(x) { return X0 + (X1 - X0) * (x + XM) / (2 * XM); }
      function sy(y) { return 100 - 48 * y; }
      var out = frame(t, sx, sy, 188, [-4, -2, 0, 2, 4], [-1, 0, 1], it("\u03be")), run = [], i, x, y;
      var turn = Math.sqrt(2 * v.e);
      [-turn, turn].forEach(function (a) { out.push(ln("ref", sx(a), 14, sx(a), 188)); });
      for (i = -500; i <= 500; i++) {
        x = XM * i / 500;
        y = x < 0 && v.o ? -shot(v.e, -x, 1) : shot(v.e, Math.abs(x), v.o);
        if (Math.abs(y) <= 1.75) run.push([sx(x), sy(y)]);
        else if (run.length && x < 0) run = [];
        else if (x > 0) break;
      }
      out.push(path("path", run));
      return out.join("");
    },
  };
})());
