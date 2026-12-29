/* Q2, chapter 9, fig:spn-rows. Atoms that have passed a first filter along z meet one, two or three more filters with any angles.
   Below each filter lie the atoms that it has stopped, and at the right the atoms that have passed all of them. The newest atom is
   red. One seeded generator (mulberry32, seed 1922) gives three numbers to each atom, so the same settings always give the same
   picture. An atom passes a filter if its number is below the square of the cosine of half of the angle to the filter before. */
phbFigure("spn-filters", (function () {
  var W = 420, HT = 236, Y = 58, S = 20, FLOOR = 214, MOST = 200, ATOMS = [];
  (function () {
    var a = 1922, i;
    function rnd() {
      var t;
      a = (a + 0x6D2B79F5) | 0;
      t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    }
    for (i = 0; i < MOST; i++) ATOMS.push([rnd(), rnd(), rnd()]);
  })();
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(x, y, s) { return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle">' + s + "</text>"; }
  function angles(v) { return [0, v.a, v.b, v.c].slice(0, v.k + 1); }
  function step(p, q) { return Math.pow(Math.cos((q - p) * Math.PI / 360), 2); }
  function share(g) {
    var p = 1, i;
    for (i = 1; i < g.length; i++) p *= step(g[i - 1], g[i]);
    return p;
  }
  function end(g, i) {
    var j;
    for (j = 1; j < g.length; j++) if (ATOMS[i][j - 1] >= step(g[j - 1], g[j])) return j;
    return g.length;
  }
  function tip(x, y, t, r) {
    var u = Math.sin(t), w = -Math.cos(t), a = x + r * u, b = y + r * w;
    return ln("line", x - r * u, y - r * w, a - 5 * u, b - 5 * w) + '<path class="fill-ink head" d="M' + f(a) + " " + f(b) + "L" +
      f(a - 8 * u - 3.4 * w) + " " + f(b - 8 * w + 3.4 * u) + "L" + f(a - 8 * u + 3.4 * w) + " " + f(b - 8 * w - 3.4 * u) + 'Z"/>';
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var g = angles(v), p = share(g), straight = step(0, g[g.length - 1]), n = 0, i, say;
      for (i = 0; i < v.n; i++) if (end(g, i) === g.length) n++;
      if (p < 1e-9) say = "none";
      else if (v.k === 1) say = "one";
      else say = p > straight + 1e-9 ? "more" : p < straight - 1e-9 ? "less" : "same";
      return { share: 100 * p, count: n, say: say };
    },
    draw: function (v) {
      var g = angles(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], pile = [0, 0, 0, 0, 0], X = [], i, j, x, y, q;
      for (i = 0; i <= 4; i++) X.push(42 + 84 * i);
      X[g.length] = 42 + 84 * g.length;
      out.push(ln("line", 4, Y, X[0] - S, Y));
      for (i = 0; i < g.length; i++) {
        out.push(ln("line", X[i] + S, Y, X[i + 1] - S, Y));
        out.push('<rect class="fill-soft" x="' + f(X[i] - S) + '" y="' + f(Y - S) + '" width="' + 2 * S + '" height="' + 2 * S + '"/>');
        out.push('<rect class="line" fill="none" x="' + f(X[i] - S) + '" y="' + f(Y - S) + '" width="' + 2 * S + '" height="' + 2 * S + '"/>');
        out.push(tip(X[i], Y, g[i] * Math.PI / 180, 15), tx(X[i], Y - S - 7, g[i] + "\u00b0"));
      }
      for (i = 1; i <= g.length; i++) out.push(ln("axis", X[i] - 24, FLOOR, X[i] + 24, FLOOR));
      for (i = 0; i < v.n; i++) {
        j = end(g, i); q = pile[j]++;
        x = X[j] - 20 + 5 * (q % 9); y = FLOOR - 4 - 5 * Math.floor(q / 9);
        out.push('<circle class="' + (i === v.n - 1 ? "fill-a" : "fill-ink") + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + (i === v.n - 1 ? 3 : 1.7) + '"/>');
      }
      for (i = 1; i <= g.length; i++) out.push(tx(X[i], HT - 6, pile[i]));
      return out.join("");
    },
  };
})());
