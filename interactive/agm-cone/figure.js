/* Q2, chapter 7, fig:agm-tilt. A state with the numbers l and m has a sharp component along z. The component along x is
   measured n times, each time in a new system in the same state. The chances come from the turn by a quarter turn, the
   results from a fixed list of random numbers, so the same settings always give the same picture. */
phbFigure("agm-cone", (function () {
  var W = 420, HT = 226, CX = 96, CY = 112, R = 88, X0 = 236, X1 = 408, YB = 184, YT = 44;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, more) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' + (more || "") + "/>";
  }
  function tx(x, y, s, a) {
    return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(k) { return String(k).replace("-", "\u2212"); }
  function fact(n) { var p = 1; while (n > 1) p *= n--; return p; }
  function times(p, s) {
    var q = p.concat([0]), i;
    for (i = 0; i < p.length; i++) q[i + 1] += s * p[i];
    return q;
  }
  function rung(v) { return Math.max(-v.l, Math.min(v.l, v.m)); }
  function chances(l, m) {
    var p = [1], i, out = [];
    for (i = 0; i < l + m; i++) p = times(p, 1);
    for (i = 0; i < l - m; i++) p = times(p, -1);
    for (i = -l; i <= l; i++) {
      out.push(p[l - i] * p[l - i] * fact(l + i) * fact(l - i) / (fact(l + m) * fact(l - m) * Math.pow(4, l)));
    }
    return out;
  }
  function results(v) {
    var p = chances(v.l, rung(v)), c = p.map(function () { return 0; }), s = 20261 + 977 * v.l + 131 * (rung(v) + 6), i, k, u;
    for (i = 0; i < v.n; i++) {
      s = (s * 48271) % 2147483647;
      u = s / 2147483647;
      for (k = 0; k < p.length - 1 && u >= p[k]; k++) u -= p[k];
      c[k]++;
    }
    return c;
  }
  function arrow(x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), a = (x2 - x1) / d, b = (y2 - y1) / d;
    var p = [[x2, y2], [x2 - 9 * a + 4 * b, y2 - 9 * b - 4 * a], [x2 - 9 * a - 4 * b, y2 - 9 * b + 4 * a]];
    return ln("path", x1, y1, x2 - 7 * a, y2 - 7 * b) + '<polygon class="fill-a head" points="' +
      p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var c = results(v), a = 0, b = 0, m = rung(v);
      c.forEach(function (n, i) { a += n * (i - v.l) / v.n; b += n * Math.pow(i - v.l, 2) / v.n; });
      return {
        length: Math.sqrt(v.l * (v.l + 1)), mean: Math.abs(a) < 0.005 ? 0 : a, spread: Math.sqrt(Math.max(0, b - a * a)),
        say: v.l === 0 ? "none" : m !== v.m ? "outside" : Math.abs(m) === v.l ? "top" : m === 0 ? "flat" : "middle",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var k = rung(v), s = R / Math.max(m.length, 1), p = chances(v.l, k), c = results(v), i, x, y, r;
      out.push('<circle class="grid" fill="none" cx="' + CX + '" cy="' + CY + '" r="' + f(m.length * s) + '"/>');
      out.push(ln("axis", CX, CY + R + 8, CX, CY - R - 8), tx(CX + 8, CY - R - 8, it("z"), "start"));
      for (i = -v.l; i <= v.l; i++) {
        out.push(ln("tick", CX - 5, CY - i * s, CX + 5, CY - i * s));
        if (v.l < 4 || (i - v.l) % 2 === 0) out.push(tx(CX - 9, CY - i * s + 4, minus(i), "end"));
      }
      if (v.l > 0) {
        r = Math.sqrt(m.length * m.length - k * k) * s;
        y = CY - k * s;
        out.push('<ellipse class="ref" fill="none" stroke-dasharray="4 3" cx="' + CX + '" cy="' + f(y) + '" rx="' + f(r) + '" ry="' + f(0.22 * r) + '"/>');
        out.push(arrow(CX, CY, CX + r, y));
      } else out.push('<circle class="fill-a" cx="' + CX + '" cy="' + CY + '" r="3.5"/>');
      var top = Math.max.apply(null, p.concat(c.map(function (n) { return n / v.n; }))), full = top > 0.62 ? 1 : top > 0.31 ? 0.6 : 0.3;
      var w = (X1 - X0) / (2 * v.l + 1), h = (YB - YT) / full;
      for (i = 0; i < 3; i++) {
        y = YB - i * (YB - YT) / 2;
        out.push(ln("grid", X0, y, X1, y), tx(X0 - 6, y + 4, i ? t.num(i * full / 2, full === 1 ? 1 : i === 1 && full === 0.3 ? 2 : 1) : "0", "end"));
      }
      for (i = -v.l; i <= v.l; i++) {
        x = X0 + (i + v.l + 0.5) * w;
        y = YB - h * c[i + v.l] / v.n;
        if (c[i + v.l]) out.push('<rect class="fill-soft" x="' + f(x - 0.36 * w) + '" y="' + f(y) + '" width="' + f(0.72 * w) + '" height="' + f(YB - y) + '"/>');
        y = YB - h * p[i + v.l];
        out.push(ln("path", x - 0.42 * w, y, x + 0.42 * w, y), tx(x, YB + 14, minus(i)));
      }
      out.push(ln("axis", X0, YB, X1, YB));
      out.push(tx((X0 + X1) / 2, YB + 31, it("L") + '<tspan class="it" dy="3" font-size="8">x</tspan><tspan dy="-3"> / </tspan>' + it("ħ")));
      out.push('<rect class="fill-soft" x="238" y="15" width="12" height="10"/>', tx(254, 24, vi ? "kết quả đo" : "results", "start"));
      out.push(ln("path", 324, 20, 338, 20), tx(343, 24, vi ? "xác suất" : "chance", "start"));
      return out.join("");
    },
  };
})());
