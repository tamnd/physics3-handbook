/* A1, chapter 6, fig:dst-parallax-ellipse. The path of a near star against the far stars over a year, as
   figs/A1/a1-06-parallax-ellipse.py, with the shift of figs/A1/_a1_06.py (parallax_shift): the star moves towards the
   Sun by varpi times the part of the direction of the Sun across the line of sight, along the ecliptic by
   varpi sin(lambda_sun - lambda) and across it by -varpi sin(beta) cos(lambda_sun - lambda). So the path is an ellipse
   with the semi-axes varpi along the ecliptic and varpi |sin beta| across it (sec:dst-parallax). The star is at the
   ecliptic longitude lambda = 270 degrees, which the Sun passes about 21 December, as in the still; the far stars are
   taken to have no parallax. The longitude of the Sun on a day of 2027 is the low-accuracy formula of the
   Astronomical Almanac (sun_longitude of _a1_06.py, good to 0.01 degree), and the dots are the places on the 21st
   day of each month. East is on the left and the north pole of the ecliptic up. The reader sets the distance d of
   the star in parsecs, its ecliptic latitude beta and the day of 2027. The left panel is the still panel for beta: the
   path in units of varpi, whatever the distance, with the braces varpi and varpi sin beta and their values in
   arcseconds. The right panel is the same path in arcseconds, to scale, from -1.2 to 1.2 arcseconds, beside the
   dashed path of a star at 1 pc (varpi = 1 arcsecond) at the same latitude; there the path shrinks as the star moves
   away. The accent dot is the place of the star on the day of the slider. The model gives the parallax
   varpi = 1/d in arcseconds (eq:dst-parallax), the semi-axis across the ecliptic varpi |sin beta|, the distance in
   astronomical units, 206264.8 d (eq:dst-parsec), and in light-years, 3.2616 d, which is also the time its light
   takes in years. The small-angle rule d = 1/varpi is off by varpi^2/3, below 1e-10 on the whole range of the slider
   (sec:dst-parsec). At the start values, beta = 30 degrees on 21 December, the left panel is the middle panel of the
   still, and d = 1.302 pc is Proxima Centauri (ex:dst-proxima). */
phbFigure("dst-parallax", (function () {
  var W = 600, H = 340, D = Math.PI / 180;
  var C1 = 158, C2 = 462, CY = 168, U1 = 96, U2 = 100;    // the centres of the panels; px per varpi, px per arcsecond
  var LAM = 270, SPAN = 1.2;                              // the longitude of the star; the half-width of the right panel
  var PC_AU = 648000 / Math.PI;                           // au in a parsec (eq:dst-parsec)
  var AU_M = 149597870700, C_LIGHT = 299792458, JYEAR = 365.25 * 86400;
  var PC_LY = PC_AU * AU_M / (C_LIGHT * JYEAR);           // 3.2616 ly in a parsec
  var DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  var EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
    "November", "December"];
  var SHORT = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var SUP = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻" };

  // days from 2000 January 1.5 to 0 h of a date (Gregorian), as day_of of _a1_06.py
  function dayOf(y, m, d) {
    var a = Math.floor((14 - m) / 12), yy = y + 4800 - a, mm = m + 12 * a - 3;
    var jdn = d + Math.floor((153 * mm + 2) / 5) + 365 * yy + Math.floor(yy / 4) - Math.floor(yy / 100) +
      Math.floor(yy / 400) - 32045;
    return jdn - 0.5 - 2451545.0;
  }
  var JAN1 = dayOf(2027, 1, 1);
  // the ecliptic longitude of the Sun in degrees, as sun_longitude of _a1_06.py
  function sunLon(day) {
    var g = (357.528 + 0.9856003 * day) * D;
    var l = 280.460 + 0.9856474 * day + 1.915 * Math.sin(g) + 0.020 * Math.sin(2 * g);
    return ((l % 360) + 360) % 360;
  }
  // the shift (east, north) in units of varpi when the Sun is at lamSun
  function shift(lamSun, beta) {
    var d = (lamSun - LAM) * D;
    return [Math.sin(d), -Math.sin(beta * D) * Math.cos(d)];
  }
  function dayOfYear(n) { return JAN1 + n - 1; }
  function date(n) {
    var m = 0, d = n;
    while (d > DAYS[m]) { d -= DAYS[m]; m++; }
    return [d + " " + EN[m], d + " tháng " + (m + 1), m];
  }
  // a number a × 10^e with four figures, with superscript digits, for the words of the readout
  function sci(x, comma) {
    var e = Math.floor(Math.log10(x)), a = (x / Math.pow(10, e)).toFixed(3);
    if (a === "10.000") { a = "1.000"; e += 1; }
    if (comma) a = a.replace(".", ",");
    return a + " × 10" + String(e).split("").map(function (c) { return SUP[c]; }).join("");
  }

  function f(x) { return Number(x).toFixed(2); }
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
  // a brace from p to q (page points), its tip a px out on the side n (a unit vector)
  function brace(p, q, n, a) {
    var L = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / L, (q[1] - p[1]) / L];
    function P(s, k) { return f(p[0] + u[0] * s + n[0] * k) + " " + f(p[1] + u[1] * s + n[1] * k); }
    return '<path class="muted" style="stroke-width:1" d="M ' + P(0, 0) + " Q " + P(0, a) + " " + P(a, a) + " L " +
      P(L / 2 - a, a) + " Q " + P(L / 2, a) + " " + P(L / 2, 2 * a) + " Q " + P(L / 2, a) + " " + P(L / 2 + a, a) +
      " L " + P(L - a, a) + " Q " + P(L, a) + " " + P(L, 0) + '"/>';
  }
  // the closed path of a year, east to the left, through the page map (x, y) of a panel
  function pathPts(beta, sx, sy, cx) {
    var p = [];
    for (var i = 0; i <= 360; i++) {
      var s = shift(i, beta);
      p.push(f(cx - sx * s[0]) + "," + f(CY - sy * s[1]));
    }
    return p.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var plx = 1 / v.d, sb = Math.abs(Math.sin(v.beta * D)), au = PC_AU * v.d, ly = PC_LY * v.d;
      var s = shift(sunLon(dayOfYear(v.day)), v.beta), dt = date(v.day);
      var say = Math.abs(v.beta) === 90 ? "circle" : v.beta === 0 ? "line" : "ellipse";
      return {
        plx: plx, sb: sb, bs: plx * sb, au: au, ly: ly, east: plx * s[0], north: plx * s[1],
        d_en: v.d.toFixed(3), d_vi: v.d.toFixed(3).replace(".", ","), au_en: sci(au, false), au_vi: sci(au, true),
        date_en: dt[0], date_vi: dt[1], say: say,
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var beta = v.beta, sb = Math.sin(beta * D), k, cur = shift(sunLon(dayOfYear(v.day)), beta);
      function X1(e) { return C1 - U1 * e; }           // east to the left
      function Y1(n) { return CY - U1 * n; }

      // the left panel: the still panel for beta, in units of varpi
      out.push(ln("grid", X1(1.25), CY, X1(-1.25), CY), ln("grid", C1, Y1(-1.25), C1, Y1(1.25)));
      out.push('<polyline class="path" points="' + pathPts(beta, U1, U1, C1) + '"/>');
      var marks = [];
      for (k = 1; k <= 12; k++) {
        var s = shift(sunLon(dayOf(2027, k, 21)), beta);
        marks.push(s);
        out.push(circ("dot", X1(s[0]), Y1(s[1]), 3));
      }
      // the names of March, June, September and December, out from the path; on the ecliptic all below the line
      [3, 6, 9, 12].forEach(function (mo) {
        var s = marks[mo - 1], x = X1(s[0]), y = Y1(s[1]), name = vi ? "tháng " + mo : SHORT[mo - 1];
        if (beta === 0) {
          if (mo === 3 || mo === 9) out.push(tx("lab", x, y + 17, name));
          return;
        }
        if (mo === 3) out.push(tx("lab", x - 8, y + 4, name, "end"));
        // September beside its dot, below it when the brace is above the ecliptic and above it when below
        else if (mo === 9) out.push(tx("lab", x + 8, y + 4 + (Math.abs(beta) === 90 ? 0 : beta > 0 ? 12 : -12), name, "start"));
        else out.push(tx("lab", x, s[1] >= 0 ? y - 9 : y + 17, name));
      });
      if (beta === 0) out.push(tx("lab", C1, CY + 17, vi ? "tháng 6, tháng 12" : "Jun, Dec"));
      out.push(circ("muted", C1, CY, 1.2));
      // the brace varpi under the path, from the middle to the east end
      var yb = Y1(-1.42);
      out.push(ln("ref", X1(1), Y1(-1.35), X1(1), Y1(beta === 0 ? -0.3 : -0.05)));
      out.push(brace([C1, yb], [X1(1), yb], [0, 1], 4));
      out.push(tx("lab", (C1 + X1(1)) / 2, yb + 20, it("ϖ") + " = " + t.num(m.plx, 4) + "″"));
      // the brace varpi |sin beta| on the right, from the ecliptic to the top (or bottom) of the path
      if (beta !== 0 && Math.abs(beta) !== 90 && U1 * Math.abs(sb) >= 12) {
        var xb = X1(-1.14);
        out.push(ln("ref", C1, Y1(sb), X1(-1.2), Y1(sb)));
        out.push(brace([xb, Y1(sb)], [xb, CY], [1, 0], 4));
        out.push(tx("lab", xb + 12, (Y1(sb) + CY) / 2 - 2, it("ϖ") + (beta > 0 ? " sin " : " |sin ") + it("β") +
          (beta > 0 ? "" : "|"), "start"));
        out.push(tx("lab", xb + 12, (Y1(sb) + CY) / 2 + 11, "= " + t.num(m.bs, 4) + "″", "start"));
      }
      out.push(tx("lab", C1, 22, it("β") + " = " + t.num(beta, 0) + "°"));
      out.push(tx("num", C1, 38, (vi ? "theo đơn vị " : "in units of ") + it("ϖ")));
      // the east arrow
      out.push(ln("muted", X1(0.75) + 30, 58, X1(1.25) + 30, 58), '<polygon class="fill-ink" points="' +
        f(X1(1.25) + 30) + ",58 " + f(X1(1.25) + 36) + ",55 " + f(X1(1.25) + 36) + ',61"/>');
      out.push(tx("num", X1(1.25) + 24, 61, vi ? "đông" : "east", "end"));

      // the right panel: the same path in arcseconds, to scale, and the path of a star at 1 pc (dashed)
      function X2(e) { return C2 - U2 * e; }
      function Y2(n) { return CY - U2 * n; }
      [-1, -0.5, 0.5, 1].forEach(function (g) {
        out.push(ln("grid", X2(g), Y2(-SPAN), X2(g), Y2(SPAN)), ln("grid", X2(-SPAN), Y2(g), X2(SPAN), Y2(g)));
      });
      out.push(ln("grid", X2(0), Y2(-SPAN), X2(0), Y2(SPAN)), ln("grid", X2(-SPAN), CY, X2(SPAN), CY));
      out.push('<rect class="muted" x="' + f(X2(SPAN)) + '" y="' + f(Y2(SPAN)) + '" width="' + f(2 * SPAN * U2) +
        '" height="' + f(2 * SPAN * U2) + '"/>');
      [-1, -0.5, 0, 0.5, 1].forEach(function (g) {
        var lab = t.num(g, g % 1 === 0 ? 0 : 1);
        out.push(ln("tick", X2(g), Y2(-SPAN), X2(g), Y2(-SPAN) + 4), tx("num", X2(g), Y2(-SPAN) + 15, lab));
        out.push(ln("tick", X2(SPAN) + 4, Y2(g), X2(SPAN), Y2(g)), tx("num", X2(SPAN) + 7, Y2(g) + 3.5, lab, "start"));
      });
      out.push(tx("num", C2, Y2(-SPAN) + 30, (vi ? "← đông" : "← east") + " (″)"));
      out.push('<polyline class="alt" points="' + pathPts(beta, U2, U2, C2) + '"/>');
      if (beta === 0) out.push(tx("lab", X2(-1), CY - 7, "1 pc", "end"));
      else out.push(tx("lab", X2(0) + 5, Y2(Math.abs(sb)) - 6, "1 pc", "start"));
      out.push('<polyline class="path" points="' + pathPts(beta, U2 * m.plx, U2 * m.plx, C2) + '"/>');
      out.push(circ("dot-a", X2(m.east), Y2(m.north), 4));
      out.push(tx("lab", C2, 22, vi ? "theo giây cung, đúng tỉ lệ" : "in arcseconds, to scale"));
      out.push(tx("num", C2, 38, (vi ? "sao ở " : "star at ") + t.num(v.d, 3) + " pc"));

      // the place of the day in the left panel, and the date
      out.push(circ("dot-a", X1(cur[0]), Y1(cur[1]), 4.5));
      out.push(tx("lab a", X1(-1.25), 61, vi ? m.date_vi : m.date_en, "end"));
      return out.join("");
    },
  };
})());
