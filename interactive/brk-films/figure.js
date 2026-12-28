/* Q2, chapter 5, fig:brk-third. n photons behind a first film at 0 degrees meet a film at the angle a and one at the
   angle b (degrees). Each photon passes with the chance cos^2 of the turn; the random numbers have a fixed seed. */
phbFigure("brk-films", (function () {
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
  function pass(x) { var c = Math.cos(x * Math.PI / 180); return c * c < 1e-12 ? 0 : c * c; }
  function count(v) {
    var s = 20125, out = [0, 0, 0], i, u, w;
    function next() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (i = 0; i < 20; i++) next();
    for (i = 0; i < v.n; i++) {
      u = next(); w = next();
      out[u >= pass(v.a) ? 0 : w >= pass(v.b - v.a) ? 1 : 2] += 1;
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var p = pass(v.a) * pass(v.b - v.a), c = count(v);
      return { p: p, share: c[2] / v.n, say: p < 1e-9 ? "dark" : p > 1 - 1e-9 ? "all" : v.b === 90 ? "back" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = count(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var xs = [60, 160, 260], an = [0, v.a, v.b], r = 26, y = 48;
      out.push(ln("path", 8, y, 404, y));
      xs.forEach(function (x, i) {
        var u = Math.cos(an[i] * Math.PI / 180), w = Math.sin(an[i] * Math.PI / 180);
        out.push('<circle class="fill-soft" cx="' + x + '" cy="' + y + '" r="' + r + '"/>');
        out.push('<circle class="line" fill="none" cx="' + x + '" cy="' + y + '" r="' + r + '"/>');
        out.push(ln("line", x - 20 * u, y + 20 * w, x + 20 * u, y - 20 * w));
        out.push(tx("num", x, 16, num(t, an[i], 0) + "\u00b0"));
      });
      [[160, vi ? "bị chặn" : "stopped"], [260, vi ? "bị chặn" : "stopped"], [360, vi ? "đi qua" : "passed"]]
        .forEach(function (q, j) {
          var k;
          out.push(tx("lab", q[0], 96, q[1] + ": " + c[j]));
          for (k = 0; k < c[j]; k++) {
            out.push('<circle class="' + (j === 2 ? "fill-a" : "fill-ink") + '" cx="' + f(q[0] - 31.5 + 7 * (k % 10)) + '" cy="' +
              f(108 + 6 * Math.floor(k / 10)) + '" r="2"/>');
          }
        });
      return out.join("");
    },
  };
})());
