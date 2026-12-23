/* F1, chapter 9, fig:pwl-koch. Four steps of the Koch curve in two rows, as figs/F1/f1-09-koch.py: at each step every
   segment is cut in three, and the middle third is replaced by two sides of an equilateral triangle. The reader sets
   the last step k shown, from 3 to 6, and the four curves are the steps k - 3 to k. Step j has 4^j segments of length
   3^-j, so its length is (4/3)^j of the first segment. At the start value, k = 3, the picture is the still picture
   with the steps 0 to 3. */
phbFigure("pwl-koch", (function () {
  var W = 400, H = 196, CW = 170, GAP = 36, L0 = 12, ROW = [86, 176], S3 = Math.sqrt(3) / 2;

  function koch(k) {
    var pts = [[0, 0], [1, 0]], j, i;
    for (j = 0; j < k; j++) {
      var out = [pts[0]];
      for (i = 0; i + 1 < pts.length; i++) {
        var a = pts[i], b = pts[i + 1], dx = (b[0] - a[0]) / 3, dy = (b[1] - a[1]) / 3;
        var p = [a[0] + dx, a[1] + dy], q = [a[0] + 2 * dx, a[1] + 2 * dy];
        out.push(p, [p[0] + dx / 2 - dy * S3, p[1] + dy / 2 + dx * S3], q, b);
      }
      pts = out;
    }
    return pts;
  }
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function frac(j) { return j === 0 ? "1" : String(Math.pow(4, j)) + "/" + String(Math.pow(3, j)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.k);
      return { k: k, n: Math.pow(4, k), d: Math.pow(3, k), L: Math.pow(4 / 3, k), say: "grow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (var p = 0; p < 4; p++) {
        var j = m.k - 3 + p, ox = L0 + (p % 2) * (CW + GAP), oy = ROW[p >> 1] - 18;
        var pts = koch(j).map(function (q) { return f(ox + q[0] * CW) + "," + f(oy - q[1] * CW); });
        out.push('<polyline class="line" style="stroke-width:1" points="' + pts.join(" ") + '"/>');
        out.push(tx("lab", ox + CW / 2, oy + 16, it("k") + " = " + j + (vi ? ", độ dài " : ", length ") + frac(j)));
      }
      return out.join("");
    },
  };
})());
