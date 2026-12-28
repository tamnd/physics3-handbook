/* Q2, chapter 5, fig:brk-two-bases. The state of a photon with the direction a and a basis turned by b (degrees).
   c1 and c2 are the components of eq:brk-turn. */
phbFigure("brk-basis", (function () {
  var W = 420, HT = 236;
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
  function arrow(c, x1, y1, x2, y2) {
    var d = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), u, v;
    if (d < 7) return ln(c, x1, y1, x2, y2);
    u = (x2 - x1) / d; v = (y2 - y1) / d;
    return ln(c, x1, y1, x2 - 6 * u, y2 - 6 * v) + '<polygon class="' + (c === "path" ? "fill-a" : "fill-ink") +
      ' head" points="' + [[x2, y2], [x2 - 9 * u - 3.5 * v, y2 - 9 * v + 3.5 * u], [x2 - 9 * u + 3.5 * v, y2 - 9 * v - 3.5 * u]]
      .map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }
  function deg(a) { return a * Math.PI / 180; }
  function clean(x) { return Math.abs(x) < 1e-12 ? 0 : x; }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var p = clean(Math.cos(deg(v.a - v.b))), q = clean(Math.sin(deg(v.a - v.b)));
      return { c1: p, c2: q, p1: p * p, say: p === 0 || q === 0 ? "sure" : Math.abs(p * p - 0.5) < 1e-9 ? "equal" :
        p < 0 || q < 0 ? "minus" : "both" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], X = 120, Y = 118, R = 84;
      var e = [[Math.cos(deg(v.b)), Math.sin(deg(v.b))], [-Math.sin(deg(v.b)), Math.cos(deg(v.b))]], c = [m.c1, m.c2];
      var tip = [Math.cos(deg(v.a)), Math.sin(deg(v.a))];
      function P(p, r) { return [X + r * p[0], Y - r * p[1]]; }
      out.push('<circle class="ref" fill="none" cx="' + X + '" cy="' + Y + '" r="' + R + '"/>');
      out.push(ln("grid", X - 100, Y, X + 100, Y), ln("grid", X, Y - 100, X, Y + 100));
      e.forEach(function (d, i) {
        var a = P(d, -98), b = P(d, 98), s = P(d, R * c[i]), z = P(tip, R), n = P(d, 109);
        out.push(ln("axis", a[0], a[1], b[0], b[1]), tx("num", n[0], n[1] + 4, String(i + 1)));
        out.push(ln("ref", z[0], z[1], s[0], s[1]));
        out.push('<line class="line" stroke-width="4" x1="' + X + '" y1="' + Y + '" x2="' + f(s[0]) + '" y2="' + f(s[1]) + '"/>');
        out.push('<circle class="fill-ink" cx="' + f(s[0]) + '" cy="' + f(s[1]) + '" r="3.5"/>');
      });
      out.push(arrow("path", X, Y, P(tip, R)[0], P(tip, R)[1]));
      [0, 1].forEach(function (i) {
        var x = 296 + 62 * i, h = 78 * c[i];
        out.push('<rect class="fill-a" x="' + (x - 15) + '" y="' + f(h > 0 ? Y - h : Y) + '" width="30" height="' + f(Math.abs(h)) + '"/>');
        out.push(tx("num", x, h >= 0 ? Y - h - 7 : Y - h + 15, num(t, c[i], 2)), tx("num", x, h >= 0 ? Y + 15 : Y - 7, String(i + 1)));
      });
      out.push(ln("axis", 262, Y, 392, Y));
      return out.join("");
    },
  };
})());
