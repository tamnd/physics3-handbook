/* A1, chapter 2, fig:ems-aristarchus-ratio. The ratio d_sun/d_M = 1/cos E (eq:ems-aristarchus) against the
   elongation E at half Moon, from 80 to 90 degrees, on a log scale from 1 to 1000, as
   figs/A1/a1-02-aristarchus-ratio.py. The marks of the still stay: the value of Aristarchus (87 degrees, 19.1) and the
   true value (89.853 degrees, 390), each with a dashed line down to the E axis. The top scale gives the hours from the
   true half Moon at the motion of the Moon against the Sun, 12.19 degrees a day: E = 89.853 + 12.19 t/24. The curve
   runs from 80 to 89.9 degrees as in the still, and further, to the top of the graph, when the reader goes there.
   Above the graph is the right triangle of figs/A1/a1-02-aristarchus.py: the Earth, the half Moon straight above it
   and the Sun level with the Moon, the right angle at the Moon and the angles at the Earth (E) and at the Sun
   (90 - E) drawn true. While the Sun fits in the drawing (E up to 87.05 degrees) it is at its true distance in units
   of d_M; beyond, the two lines to the Sun run at their true angles to a break and the Sun is drawn after it, as in
   panel (b) of that still, with "not to scale". The sizes of the bodies are never to scale. The reader sets E and an
   error dE of it. The shaded band is E - dE to E + dE, and the accent bar on the ratio axis is the range of the ratio
   over the band, 1/cos(E - dE) to 1/cos(E + dE), with no upper end once E + dE reaches 90 degrees. The model gives
   the ratio, the angle at the Sun, the time from the true half Moon, the two ends of the range, and the time that dE
   is of the motion of the Moon, dE/12.19 days (exr:ems-aristarchus-error). At the start values, E = 87 degrees and
   dE = 0.1 degrees, the current point sits on the mark of Aristarchus and the graph is the still picture. */
phbFigure("ems-aristarchus", (function () {
  var W = 600, H = 392, D = Math.PI / 180;
  var E_A = 87, E_T = 89.853, RATE = 12.19;                 // degrees; degrees a day
  // the triangle: the Earth at (EX, EY), the Moon DM above it, the Sun on the level of the Moon at most at SXMAX
  var EX = 58, EY = 76, DM = 26, MY = EY - DM, SXMAX = 560, XBRK = 440, SXB = 560;
  // the graph
  var GL = 62, GR = 548, GT = 150, GB = 364, E0 = 80, E1 = 90, ECURVE = 89.9;
  var E1000 = Math.acos(1 / 1000) / D;                      // where the ratio reaches the top of the graph, 1000

  function f(x) { return Number(x).toFixed(2); }
  function X(e) { return GL + (GR - GL) * (e - E0) / (E1 - E0); }
  function Y(r) { return GB - (GB - GT) * Math.log10(r) / 3; }
  function ratio(e) { return 1 / Math.cos(e * D); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, rest) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (rest || "\u200b") + "</tspan>"; }
  function subIt(s) { return '<tspan class="sub it" dy="3">' + s + "</tspan>"; }
  // an angle in degrees with at most three decimals and no trailing zeros, with the decimal mark of the language
  function deg(x, vi) { var s = String(Number(x.toFixed(3))); return vi ? s.replace(".", ",") : s; }
  // an arc of radius r about (cx, cy) from the angle a0 to a1 (degrees, counterclockwise from +x, y up)
  function arc(c, cx, cy, r, a0, a1) {
    var p = [], n = 24;
    for (var j = 0; j <= n; j++) {
      var a = (a0 + (a1 - a0) * j / n) * D;
      p.push(f(cx + r * Math.cos(a)) + "," + f(cy - r * Math.sin(a)));
    }
    return '<polyline class="' + c + '" points="' + p.join(" ") + '"/>';
  }
  // a body lit from the right (the Sun): a grey disc with its right half white and an ink edge
  function body(x, y, r) {
    return circ("fill-grid", x, y, r) +
      '<path class="bg" d="M ' + f(x) + " " + f(y - r) + " A " + f(r) + " " + f(r) + " 0 0 1 " + f(x) + " " + f(y + r) +
      ' Z"/>' + '<circle class="line" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '" style="stroke-width:1"/>';
  }
  function sun(x, y) {
    var s = circ("sun", x, y, 8.5);
    for (var k = 0; k < 8; k++) {
      var a = k * 45 * D;
      s += ln("force", x + 11 * Math.cos(a), y - 11 * Math.sin(a), x + 15 * Math.cos(a), y - 15 * Math.sin(a),
        ' style="stroke-width:1.2"');
    }
    return s;
  }
  // the mark of a break across a level line at (x, y): two short slanted strokes
  function brk(x, y) {
    return ln("line", x - 5, y + 4, x - 1, y - 4, ' style="stroke-width:1.2"') +
      ln("line", x + 1, y + 4, x + 5, y - 4, ' style="stroke-width:1.2"');
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var E = v.E, dE = v.dE, hi = E + dE;
      return {
        E: E, dE: dE, R: ratio(E), aS: 90 - E, t: (E - E_T) / RATE * 24,
        Rlo: ratio(E - dE), Rhi: hi < 90 - 1e-9 ? ratio(hi) : null, tmin: dE / RATE * 1440,
        E_en: deg(E, false), E_vi: deg(E, true), dE_en: deg(dE, false), dE_vi: deg(dE, true),
        say: hi < 90 - 1e-9 ? "closed" : "open",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", E = v.E, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, tE = Math.tan(E * D), full = EX + DM * tE <= SXMAX;

      // the triangle Earth, Moon, Sun
      var SX = full ? EX + DM * tE : SXB, yb = EY - (XBRK - EX) / tE;
      if (full) {
        out.push(ln("line", EX, EY, SX, MY), ln("line", EX, MY, SX, MY));
        // the angle at the Sun, 90 - E, between the lines to the Moon and to the Earth
        var ra = Math.min(50, 0.35 * (SX - EX));
        out.push(arc("muted", SX, MY, ra, 180, 180 + (90 - E)));
        out.push(tx("lab", SX - ra - 6, MY - 6, deg(90 - E, vi) + "°", "end"));
      } else {
        out.push(ln("line", EX, EY, XBRK - 4, yb + 4 / tE), ln("line", EX, MY, XBRK - 4, MY));
        out.push(ln("line", XBRK + 4, yb - 4 / tE, SX, MY), ln("line", XBRK + 4, MY, SX, MY));
        out.push(brk(XBRK, yb), brk(XBRK, MY));
      }
      out.push(ln("line", EX, EY, EX, MY));
      // the right angle at the Moon and the angle E at the Earth
      out.push('<polyline class="muted" points="' + f(EX) + "," + f(MY + 6) + " " + f(EX + 6) + "," + f(MY + 6) + " " +
        f(EX + 6) + "," + f(MY) + '"/>');
      out.push(arc("muted", EX, EY, 16, 90, 90 - E));
      out.push(tx("lab it", EX + 23 * Math.cos(42 * D), EY - 23 * Math.sin(42 * D) + 3.8, "E"));
      out.push(body(EX, EY, 6), body(EX, MY, 4.5), sun(SX, MY));
      out.push(tx("lab", EX, MY - 10, vi ? "Mặt Trăng" : "Moon"), tx("lab", EX, EY + 18, vi ? "Trái Đất" : "Earth"));
      out.push(tx("lab", SX, MY - 20, vi ? "Mặt Trời" : "Sun"));
      out.push(tx("lab it", EX - 10, (EY + MY) / 2 + 3.8, "d" + subIt("M"), "end"));
      var xd = EX + 0.42 * ((full ? SX : XBRK) - EX), yd = EY - (xd - EX) / tE;
      out.push(tx("lab it", xd, yd + 15, "d" + sub("⊙")));
      out.push(tx("num", SXMAX + 10, EY + 18, full ? (vi ? "kích thước không theo tỉ lệ" : "sizes not to scale") :
        (vi ? "không theo tỉ lệ" : "not to scale"), "end"));

      // the graph: the band E - dE to E + dE, the grid, the axes and the scales
      var b0 = Math.max(E0, E - v.dE), b1 = Math.min(E1, E + v.dE);
      if (b1 > b0) {
        out.push('<rect class="fill-soft" x="' + f(X(b0)) + '" y="' + f(GT) + '" width="' + f(X(b1) - X(b0)) +
          '" height="' + f(GB - GT) + '"/>');
      }
      for (k = 82; k <= 88; k += 2) out.push(ln("grid", X(k), GT, X(k), GB));
      out.push(ln("grid", GL, Y(10), GR, Y(10)), ln("grid", GL, Y(100), GR, Y(100)));
      out.push(ln("axis", GL, GB, GR + 12, GB), ln("axis", GL, GB, GL, GT - 10), ln("axis", GL, GT, X(E1), GT));
      for (k = 80; k <= 90; k += 2) out.push(ln("tick", X(k), GB, X(k), GB + 4), tx("num", X(k), GB + 15, String(k)));
      for (k = 0; k <= 3; k++) {
        out.push(ln("tick", GL - 4, Y(Math.pow(10, k)), GL, Y(Math.pow(10, k))),
          tx("num", GL - 7, Y(Math.pow(10, k)) + 3.5, String(Math.pow(10, k)), "end"));
        if (k < 3) for (var j = 2; j <= 9; j++) out.push(ln("tick", GL - 2, Y(j * Math.pow(10, k)), GL, Y(j * Math.pow(10, k))));
      }
      out.push(tx("lab", GR + 20, GB + 4, it("E") + " (°)", "start"));
      out.push(tx("lab it", GL + 6, GT - 8, "d" + sub("⊙", "/") + it("d") + subIt("M"), "start"));
      [-15, -10, -5, 0].forEach(function (h) {
        var x = X(E_T + RATE * h / 24);
        out.push(ln("tick", x, GT - 4, x, GT), tx("num", x, GT - 7, t.num(h, 0)));
      });
      out.push(tx("num", X(85.5), GT - 22, vi ? "số giờ tính từ lúc trăng bán nguyệt thật" : "hours from the true half Moon"));

      // the curve: 80 to 89.9 degrees as in the still, and on to the band or the point when they go further
      var eEnd = Math.min(E1000, Math.max(ECURVE, E, E + v.dE)), pts = [], n = 400;
      for (k = 0; k <= n; k++) {
        var e = E0 + (eEnd - E0) * k / n;
        pts.push(f(X(e)) + "," + f(Y(ratio(e))));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');

      // the marks of the still: Aristarchus and the true value
      [[E_A, vi ? "Aristarchus, 19,1" : "Aristarchus, 19.1", -6, -8], [E_T, vi ? "giá trị thật, 390" : "true value, 390", -8, -8]]
        .forEach(function (mk) {
          var x = X(mk[0]), y = Y(ratio(mk[0]));
          out.push(ln("ref", x, GB, x, y), circ("dot", x, y, 3));
          out.push(tx("lab", x + mk[2], y + mk[3], mk[1], "end"));
        });

      // the range of the ratio over the band, on the ratio axis, and the ends of the band on the curve
      var yLo = Math.max(GT, Y(m.Rlo)), yHi = m.Rhi === null ? GT : Math.max(GT, Y(m.Rhi));
      if (yLo > yHi) out.push(ln("path", GL + 1.5, yLo, GL + 1.5, yHi, ' style="stroke-width:3"'));
      if (m.Rhi === null || m.Rhi > 1000) {
        out.push('<polygon class="fill-a" points="' + f(GL + 1.5) + "," + f(GT - 7) + " " + f(GL - 2.5) + "," + f(GT) + " " +
          f(GL + 5.5) + "," + f(GT) + '"/>');
      }
      [[E - v.dE, m.Rlo], [E + v.dE, m.Rhi]].forEach(function (q) {
        if (q[1] !== null && q[0] >= E0 && q[1] <= 1000) out.push(circ("dot-a", X(q[0]), Y(q[1]), 2));
      });
      // the current point, with lines to both axes; above 1000 a mark at the top edge of the graph
      var xc = X(E);
      if (m.R <= 1000) {
        var yc = Y(m.R);
        out.push(ln("ref", GL, yc, xc, yc), ln("ref", xc, GB, xc, yc), circ("dot-a", xc, yc, 4.2));
      } else {
        out.push(ln("ref", xc, GB, xc, GT), '<polygon class="fill-a" points="' + f(xc) + "," + f(GT + 1) + " " +
          f(xc - 4.5) + "," + f(GT + 9) + " " + f(xc + 4.5) + "," + f(GT + 9) + '"/>');
      }
      return out.join("");
    },
  };
})());
