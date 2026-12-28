/* Q2, chapter 4, fig:qho-coherent. A Gaussian on a spring, let go at the distance d (in x_0). s is its spread at the
   start in units of the spread of the lowest state, t the time in periods; eq:qho-coherent and eq:qho-breathing. */
phbFigure("qho-coherent", (function () {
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
  function wide(v) {
    var c = Math.cos(2 * Math.PI * v.t), s = Math.sin(2 * Math.PI * v.t);
    return Math.sqrt(v.s * v.s * c * c + s * s / (v.s * v.s));
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var same = Math.abs(v.s - 1) < 1e-9;
      return { x: Math.round(1e12 * v.d * Math.cos(2 * Math.PI * v.t)) / 1e12 + 0, dx: wide(v) / Math.SQRT2,
        n: v.d * v.d / 2 + (v.s * v.s + 1 / (v.s * v.s) - 2) / 4,
        say: same ? (v.d < 1e-9 ? "rest" : "swings") : v.d < 1e-9 ? "breathes" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", w = wide(v), hill = [], bowl = [], i, x;
      function sx(x) { return X0 + (X1 - X0) * (x + 9) / 18; }
      function sy(y) { return 188 - 140 * y; }
      var out = frame(t, sx, sy, 188, [-8, -4, 0, 4, 8], [0, 0.5, 1], it("x") + "/" + it("x") + "\u2080");
      for (i = 0; i <= 360; i++) {
        x = -9 + i / 20;
        hill.push([sx(x), sy(Math.exp(-Math.pow((x - m.x) / w, 2)) / (Math.sqrt(Math.PI) * w))]);
        bowl.push([sx(x), sy(x * x / 70)]);
      }
      out.push(path("ref", bowl), path("path", hill));
      out.push('<circle class="fill-ink" cx="' + f(sx(m.x)) + '" cy="' + f(sy(m.x * m.x / 70)) + '" r="4"/>');
      out.push(tx("lab", X0 + 4, 16, vi ? "mật độ" : "density", "start"));
      return out.join("");
    },
  };
})());
