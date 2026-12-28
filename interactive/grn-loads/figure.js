/* F4, chapter 11, fig:grn-tents. Up to three bags on the cord of the chapter, L = 1.20 m, FT = 6.0 N, g = 9.81 m/s^2.
   Each bag of mass m at x' pulls the cord down by its tent, m g x_<(L - x_>)/(FT L), and the cord is the sum of the
   tents (eq:grn-string-response with point loads). The reader sets the place (5 to 115 cm) and the mass (0 to 100 g)
   of each bag. The cord in the accent, the tent of each bag dashed, the dips drawn four times deeper than they are,
   on the same scale across and down. The readout gives the dip under each bag and the deepest dip of the cord. At
   the start, bags of 50 g at 30 cm and 80 cm and none at 60 cm, it is panel (b) of figs/F4/f4-11-tents.py at the
   size of the cord of fig:grn-opening: 26.6 mm and 30.0 mm under the bags. */
phbFigure("grn-loads", (function () {
  var W = 400, H = 260, X0 = 30, X1 = 370, Y0 = 46, L = 1.2, FT = 6.0, G = 9.81, K = 4;
  var S = (X1 - X0) / L;                                    // px per metre, across and down

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function clamp(x, a, b, d) { x = Number(x); return isNaN(x) ? d : Math.max(a, Math.min(b, x)); }
  function bags(v) {
    var out = [], k, x, m, start = [[30, 50], [80, 50], [60, 0]];
    for (k = 1; k <= 3; k++) {
      x = clamp(v["x" + k], 5, 115, start[k - 1][0]) / 100;
      m = clamp(v["m" + k], 0, 100, start[k - 1][1]) / 1000;
      out.push({ x: x, m: m });
    }
    return out;
  }
  function tent(x, xp) { return Math.min(x, xp) * (L - Math.max(x, xp)) / L; }
  function dip(x, bs) {
    var s = 0;
    bs.forEach(function (b) { s += b.m * G * tent(x, b.x); });
    return s / FT;
  }
  function PX(x) { return X0 + S * x; }
  function PY(u) { return Y0 + K * S * u; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bs = bags(v), deep = 0, n = 0;
      bs.forEach(function (b) { deep = Math.max(deep, dip(b.x, bs)); if (b.m > 0) { n += 1; } });
      return { d1: 1000 * dip(bs[0].x, bs), d2: 1000 * dip(bs[1].x, bs), d3: 1000 * dip(bs[2].x, bs),
        deep: 1000 * deep, say: n === 0 ? "none" : (n === 1 ? "one" : "many") };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var bs = bags(v), xs = [0, L], pts;
      out.push(ln("ref", PX(0), PY(0), PX(L), PY(0)));
      out.push(ln("line", PX(0), PY(0) - 12, PX(0), PY(0) + 12), ln("line", PX(L), PY(0) - 12, PX(L), PY(0) + 12));
      [0, 0.3, 0.6, 0.9, 1.2].forEach(function (x) {
        out.push(ln("tick", PX(x), Y0 - 18, PX(x), Y0 - 14), tx("num", PX(x), Y0 - 22, tr.num(100 * x, 0)));
      });
      out.push(tx("lab", X1, Y0 - 34, '<tspan class="it">x</tspan> (cm)', "end"));
      bs.forEach(function (b) {
        if (b.m > 0) {
          out.push('<polyline class="alt" points="' + f(PX(0)) + "," + f(PY(0)) + " " + f(PX(b.x)) + "," +
            f(PY(b.m * G * tent(b.x, b.x) / FT)) + " " + f(PX(L)) + "," + f(PY(0)) + '"/>');
          xs.push(b.x);
        }
      });
      xs.sort(function (a, b) { return a - b; });
      pts = xs.map(function (x) { return f(PX(x)) + "," + f(PY(dip(x, bs))); });
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      var side = function (b) { return 6 + 8 * Math.sqrt(b.m / 0.1); };
      bs.forEach(function (b, k) {
        var y = PY(dip(b.x, bs)), s = side(b), big = s, first = true;
        if (b.m <= 0) { return; }
        out.push(ln("line", PX(b.x), y, PX(b.x), y + 5));
        out.push('<rect class="body" x="' + f(PX(b.x) - s / 2) + '" y="' + f(y + 5) + '" width="' + f(s) +
          '" height="' + f(s) + '"/>');
        // Bags at the same place share one label, under the largest of them.
        bs.forEach(function (c, j) {
          if (c.m > 0 && c.x === b.x) {
            big = Math.max(big, side(c));
            if (j < k) { first = false; }
          }
        });
        if (first) {
          out.push(tx("lab", PX(b.x), y + 5 + big + 13, tr.num(1000 * dip(b.x, bs), 1) + " mm"));
        }
      });
      out.push(tx("lab", 8, 12, tr.lang === "vi" ? "độ võng vẽ sâu gấp bốn lần" : "dips drawn four times deeper",
        "start"));
      return out.join("");
    },
  };
})());
