/* F1, chapter 3, fig:dim-unit-chain. The chain of ex:dim-70-mph, as figs/F1/f1-03-unit-chain.py: a speed times
   fractions that equal 1 gives the speed in m/s. Each unit that appears above and below the line is struck through
   in the accent. The reader sets the number and its unit: the mile per hour (1 mile = 1609.344 m), the kilometre per
   hour, the foot per second (1 ft = 0.3048 m) or the knot, one nautical mile (1852 m) per hour, all exact in SI
   units (sec Units outside the SI). The readouts give the speed in m/s and the factor of one unit in m/s. At the
   start values, 70 mile/h, the graph is the still picture. */
phbFigure("dim-unit-chain", (function () {
  var W = 380, H = 104, CY = 46, CW = 6.2, GAP = 20;
  // the units: the name of the length and of the time, the metres in one length unit, the seconds in one time unit
  var UNITS = [["mile", "h", 1609.344, 3600], ["km", "h", 1000, 3600], ["ft", "s", 0.3048, 1], ["nmi", "h", 1852, 3600]];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function wid(s) { return s.length * CW; }
  // the decimals that an exact factor needs
  function dec(x) {
    var d = 0;
    while (d < 6 && Math.abs(Math.round(x * Math.pow(10, d)) - x * Math.pow(10, d)) > 1e-6) d++;
    return d;
  }
  // one line of a fraction: a number (or none) and a unit, centred at x, the unit struck through if it cancels
  function part(out, x, y, num, unit, struck) {
    var w = (num ? wid(num) + 4 : 0) + wid(unit), x0 = x - w / 2;
    if (num) out.push(tx("lab", x0, y, num, "start"));
    var xu = x0 + (num ? wid(num) + 4 : 0);
    out.push(tx("lab", xu, y, unit, "start"));
    if (struck) out.push(ln("path", xu - 1, y + 1, xu + wid(unit) + 1, y - 9, ' style="stroke-width:1.2"'));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = UNITS[v.unit], fac = u[2] / u[3];
      return { res: v.v * fac, fac: fac, say: ["mph", "kmh", "fts", "knot"][v.unit] };
    },
    draw: function (v, m, t) {
      var u = UNITS[v.unit], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the fractions: [number on top, unit on top, number below, unit below, struck top, struck below, equals 1]
      var fr = [[t.num(v.v, 0), u[0], "", u[1], u[0] !== "m", u[1] !== "s", false]];
      if (u[0] !== "m") fr.push([t.num(u[2], dec(u[2])), "m", "1", u[0], false, true, true]);
      if (u[1] !== "s") fr.push(["1", u[1], t.num(u[3], 0), "s", true, false, true]);
      var res = [t.num(m.res, 2), "m", "", "s", false, false, false];
      var all = fr.concat([res]), widths = all.map(function (q) {
        return Math.max((q[0] ? wid(q[0]) + 4 : 0) + wid(q[1]), (q[2] ? wid(q[2]) + 4 : 0) + wid(q[3])) + 10;
      });
      var total = widths.reduce(function (a, b) { return a + b; }, 0) + GAP * (all.length - 1), x = (W - total) / 2;
      all.forEach(function (q, i) {
        var cx = x + widths[i] / 2;
        out.push(ln("line", x, CY, x + widths[i], CY));
        part(out, cx, CY - 6, q[0], q[1], q[4]);
        part(out, cx, CY + 15, q[2], q[3], q[5]);
        if (q[6]) out.push(tx("muted", cx, CY + 36, "= 1"));
        x += widths[i];
        if (i < all.length - 1) out.push(tx("lab", x + GAP / 2, CY + 4, i === all.length - 2 ? "=" : "×"));
        x += GAP;
      });
      return out.join("");
    },
  };
})());
