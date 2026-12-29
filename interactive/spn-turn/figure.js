/* Q2, chapter 9, fig:spn-paths. Single neutrons in a perfect crystal with a magnet on one of the two paths. The magnet turns the spin
   by 360 degrees for each 3.5 mT, and detector 1 gets the share (1 + cos of half of the angle) / 2. One seeded generator (mulberry32,
   seed 1975) gives one number to each neutron, so the same settings always give the same picture. A neutron goes to detector 1 if its
   number is below the share. At the lower left the two parts are added as hands, for a spin along the field, and a
   grey line stands for the sum. */
phbFigure("spn-turn", (function () {
  var W = 420, HT = 236, MOST = 300, Y = 66, ONE = 3.5, U = [];
  (function () {
    var a = 1975, i, t;
    for (i = 0; i < MOST; i++) {
      a = (a + 0x6D2B79F5) | 0;
      t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      U.push(((t ^ (t >>> 14)) >>> 0) / 4294967296);
    }
  })();
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(x, y, s) { return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle">' + s + "</text>"; }
  function arrow(line, fill, x1, y1, x2, y2) {
    var x = x2 - x1, y = y2 - y1, d = Math.sqrt(x * x + y * y), s = 8;
    if (d < 9) return ln(line, x1, y1, x2, y2);
    x /= d; y /= d;
    return ln(line, x1, y1, x2 - 5 * x, y2 - 5 * y) + '<path class="' + fill + ' head" d="M' + f(x2) + " " + f(y2) + "L" +
      f(x2 - s * x - 0.42 * s * y) + " " + f(y2 - s * y + 0.42 * s * x) + "L" + f(x2 - s * x + 0.42 * s * y) + " " + f(y2 - s * y - 0.42 * s * x) + 'Z"/>';
  }
  function share(v) { return (1 + Math.cos(Math.PI * v.b / ONE)) / 2; }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var p = share(v), n = 0, i, k = Math.round(v.b / ONE), say = "run";
      for (i = 0; i < v.n; i++) if (U[i] < p) n++;
      if (v.b === 0) say = "none";
      else if (Math.abs(v.b - k * ONE) < 0.051 && k > 0) say = k % 2 ? "odd" : "even";
      return { angle: 360 * v.b / ONE, share: 100 * p, first: n, second: v.n - n, say: say };
    },
    draw: function (v) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], X = [46, 116, 186], i, j, q, p = share(v), pile = [0, 0], h, x, y;
      out.push(arrow("line", "fill-ink", 6, Y + 22, X[0] - 4, Y + 1));
      for (i = 0; i < 2; i++) {
        q = i ? 1 : -1;
        out.push(ln(i ? "line" : "path", X[0] + 4, Y + q * 2, X[1] - 4, Y + q * 33), ln(i ? "line" : "path", X[1] + 4, Y + q * 33, X[2] - 4, Y + q * 2));
        out.push(arrow("line", "fill-ink", X[2] + 4, Y + q * 2, X[2] + 40, Y + q * 20));
        out.push('<circle class="ref" fill="none" cx="' + (X[2] + 52) + '" cy="' + f(Y + q * 26) + '" r="10"/>', tx(X[2] + 52, Y + q * 26 + 4, i ? "2" : "1"));
      }
      out.push('<rect class="fill-soft" x="70" y="' + (Y - 28) + '" width="24" height="22"/>', '<rect class="line" fill="none" x="70" y="' + (Y - 28) + '" width="24" height="22"/>');
      out.push(tx(82, Y - 38, "B"));
      for (i = 0; i < 3; i++) out.push('<rect class="fill-soft" x="' + (X[i] - 4) + '" y="' + (Y - 48) + '" width="8" height="96"/>', '<rect class="line" fill="none" x="' + (X[i] - 4) + '" y="' + (Y - 48) + '" width="8" height="96"/>');
      h = Math.PI * v.b / ONE; x = 74; y = 178;
      out.push('<circle class="ref" fill="none" cx="' + (x + 42) + '" cy="' + y + '" r="42"/>');
      out.push(ln("ref", x, y, x + 42 + 42 * Math.cos(h), y + 42 * Math.sin(h)));
      out.push(arrow("line", "fill-ink", x, y, x + 42, y), arrow("path", "fill-a", x + 42, y, x + 42 + 42 * Math.cos(h), y + 42 * Math.sin(h)));
      for (i = 0; i < v.n; i++) {
        j = U[i] < p ? 0 : 1; q = pile[j]++;
        out.push('<circle class="' + (i === v.n - 1 ? "fill-a" : "fill-ink") + '" cx="' + f(268 + 5.4 * (q % 27)) + '" cy="' + f(28 + 112 * j + 5.4 * Math.floor(q / 27)) + '" r="' + (i === v.n - 1 ? 3 : 1.7) + '"/>');
      }
      for (j = 0; j < 2; j++) out.push(tx(262, 18 + 112 * j, j + 1), ln("ref", 262, 22 + 112 * j, 412, 22 + 112 * j), tx(396, 18 + 112 * j, pile[j]));
      return out.join("");
    },
  };
})());
