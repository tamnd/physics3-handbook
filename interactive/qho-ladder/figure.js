/* Q2, chapter 4, fig:qho-ladder. The function (xi psi_n - w psi_n') / sqrt 2 for the state n. w = 1 is the step up of
   eq:qho-ladder, w = -1 the step down, and w = 0 multiplies by x alone. */
phbFigure("qho-ladder", (function () {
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
  function state(n, x) {
    var a = 0, b = Math.pow(Math.PI, -0.25) * Math.exp(-x * x / 2), j, c;
    for (j = 0; j < n; j++) {
      c = Math.sqrt(2 / (j + 1)) * x * b - Math.sqrt(j / (j + 1)) * a;
      a = b; b = c;
    }
    return b;
  }
  function up(v) { return (1 + v.w) / 2 * Math.sqrt(v.n + 1); }
  function down(v) { return (1 - v.w) / 2 * Math.sqrt(v.n); }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var a = up(v), b = down(v);
      return { up: a, down: b, say: a < 1e-9 && b < 1e-9 ? "nothing" : b < 1e-9 && v.n > 0 ? "up" : a < 1e-9 ? "down" :
        v.n === 0 ? "ground" : Math.abs(v.w) < 1e-9 ? "place" : "mix" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", old = [], now = [], i, x, a = up(v), b = down(v);
      function sx(x) { return X0 + (X1 - X0) * (x + 5.5) / 11; }
      function sy(y) { return 104 - 44 * y; }
      var out = frame(t, sx, sy, 188, [-4, -2, 0, 2, 4], [-1, 0, 1], it("\u03be"));
      for (i = 0; i <= 440; i++) {
        x = -5.5 + i / 40;
        old.push([sx(x), sy(state(v.n, x))]);
        now.push([sx(x), sy(a * state(v.n + 1, x) + (v.n ? b * state(v.n - 1, x) : 0))]);
      }
      out.push(path("line", old, ' stroke-dasharray="5 4"'), path("path", now));
      out.push(tx("lab", X0 + 4, 16, vi ? "đường đứt nét: trước; đường liền: sau" : "dashed: before, solid: after", "start"));
      return out.join("");
    },
  };
})());
