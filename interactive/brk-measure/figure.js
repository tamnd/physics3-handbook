/* Q2, chapter 5, fig:brk-tree. A photon with the direction a meets crystals at 0, q and 0 degrees. r and s (+1 or -1)
   are the results of the first two; p1 and p2 are their chances, and p3 is the chance that the first result comes back. */
phbFigure("brk-measure", (function () {
  var W = 420, HT = 186;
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
  function sq(x) { var c = Math.cos(deg(x)); return c * c < 1e-12 ? 0 : c * c > 1 - 1e-12 ? 1 : c * c; }
  function one(v) { return v.r > 0 ? 0 : 90; }
  function two(v) { return v.s > 0 ? v.q : v.q + 90; }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var a = sq(v.a - one(v)), b = sq(two(v) - one(v)), c = sq(two(v) - one(v));
      return { p1: a, p2: b, p3: c, say: a === 0 ? "never1" : b === 0 ? "never2" : c === 1 ? "same" :
        Math.abs(c - 0.5) < 1e-9 ? "half" : "part" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], y = 84, up = sq(two(v));
      var vi = t.lang === "vi", ok = m.p1 > 0, ok2 = ok && m.p2 > 0;
      out.push(ln("ref", 8, y, 350, y));
      [[34, v.a, true], [150, one(v), ok], [266, two(v), ok2]].forEach(function (q) {
        var u = 21 * Math.cos(deg(q[1])), w = 21 * Math.sin(deg(q[1]));
        out.push('<circle class="bg" cx="' + q[0] + '" cy="' + y + '" r="24"/>');
        out.push('<circle class="ref" fill="none" cx="' + q[0] + '" cy="' + y + '" r="24"/>');
        if (q[2]) out.push(arrow("path", q[0] - u, y + w, q[0] + u, y - w));
      });
      [[92, 0], [208, v.q], [324, 0]].forEach(function (q, i) {
        var u = 12 * Math.cos(deg(q[1])), w = 12 * Math.sin(deg(q[1]));
        out.push('<rect class="fill-soft" x="' + (q[0] - 17) + '" y="' + (y - 17) + '" width="34" height="34"/>');
        out.push('<rect class="line" fill="none" x="' + (q[0] - 17) + '" y="' + (y - 17) + '" width="34" height="34"/>');
        out.push(ln("line", q[0] - u, y + w, q[0] + u, y - w), tx("num", q[0], y + 34, num(t, q[1], 0) + "\u00b0"));
        if (i < 2) {
          out.push(tx("lab", q[0], y - 42, (i ? v.s : v.r) > 0 ? "+1" : "\u22121"));
          out.push(tx("num", q[0], y - 26, i && !ok ? "\u200b" : num(t, i ? m.p2 : m.p1, 2)));
        }
      });
      [[1, up], [-1, 1 - up]].forEach(function (q, i) {
        var x = 370 + 30 * i, h = 90 * q[1];
        if (ok2) {
          out.push('<rect class="' + (q[0] === v.r ? "fill-a" : "fill-ink") + '" x="' + (x - 10) + '" y="' + f(y + 40 - h) +
            '" width="20" height="' + f(h) + '"/>');
          out.push(tx("num", x, y + 34 - h, num(t, q[1], 2)));
        }
        out.push(tx("lab", x, y + 56, q[0] > 0 ? "+1" : "\u22121"));
      });
      out.push(ln("axis", 354, y + 40, 416, y + 40));
      out.push(tx("lab", 34, 172, vi ? "lúc đầu" : "start"), tx("lab", 150, 172, vi ? "sau lần 1" : "after the first"),
        tx("lab", 266, 172, vi ? "sau lần 2" : "after the second"), tx("lab", 385, 172, vi ? "lần 3" : "third"));
      return out.join("");
    },
  };
})());
