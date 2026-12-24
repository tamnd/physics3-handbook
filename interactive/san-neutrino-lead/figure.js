/* F1, chapter 12, fig:san-bounds (sec:san-size, lab:san-neutrino-speed). The part eps = (v - c)/c on a log axis from
   10^-10 to 10^-4, as figs/F1/f1-12-bounds.py, with a second axis under it: the time eps T by which a neutrino would
   arrive before the light of SN 1987A, T = 5.10e12 s from 49.59 kpc (pietrzynski2019). The reader moves a marker
   along the axis. The region where the lead is more than the 3.04 h from the first neutrino of IMB (7:35:41.374 UT,
   fiorillo2023) to the photographs (23.443 February, kunkel1987) is shaded: it is ruled out (eq:san-lab-light). The
   dot in the accent is the first claim of OPERA, 2.48e-5 (opera2011). The constants are those of figs/F1/_f1_12.py. */
phbFigure("san-neutrino-lead", (function () {
  var W = 400, H = 210, X0 = 30, X1 = 370, LO = -10, HI = -4, YA = 120, YB = 172, TOP = 34;
  var PC = 3.0856775814913673e16, C = 299792458, T = 49.59e3 * PC / C;
  var DT = (0.443 * 24 - (7 + 35 / 60 + 41.374 / 3600)) * 3600, OPERA = 2.48e-5;
  var LEAD = [[3600, "1 h", "1 gi\u1edd"], [86400, "1 day", "1 ng\u00e0y"], [7 * 86400, "1 week", "1 tu\u1ea7n"],
    [365.25 * 86400, "1 year", "1 n\u0103m"], [3652.5 * 86400, "10 years", "10 n\u0103m"]];
  function f(x) { return Number(x).toFixed(2); }
  function X(lg) { return X0 + (X1 - X0) * (lg - LO) / (HI - LO); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lead = Math.pow(10, v.lg) * T;
      return { h: lead / 3600, d: lead / 86400,
        say: Math.abs(v.lg - Math.log10(OPERA)) < 0.03 ? "opera" : lead > DT ? "ruled" : "allowed" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, xb = X(Math.log10(DT / T)), xo = X(Math.log10(OPERA)), xm = X(v.lg);
      out.push('<rect class="fill-soft" x="' + f(xb) + '" y="' + TOP + '" width="' + f(X1 - xb) + '" height="' +
        (YA - TOP) + '"/>');
      out.push(ln("line", xb, TOP, xb, YB));
      out.push(tx("lab", xb + 5, TOP + 12, en ? "SN 1987A bound" : "gi\u1edbi h\u1ea1n t\u1eeb SN 1987A", "start"));
      out.push(tx("lab a", X1 - 4, TOP + 28, en ? "ruled out" : "b\u1ecb lo\u1ea1i tr\u1eeb", "end"));
      for (k = LO; k <= HI; k++) {
        out.push(ln("tick", X(k), YA, X(k), YA + 4));
        out.push(tx("num", X(k), YA + 16, "10" + sup("\u2212" + String(-k))));
      }
      out.push(ln("axis", X0, YA, X1 + 10, YA));
      out.push(tx("lab", X0, YA - 6, "|<tspan class=\"it\">v</tspan> \u2212 <tspan class=\"it\">c</tspan>|/<tspan class=\"it\">c</tspan>", "start"));
      LEAD.forEach(function (d) {
        var x = X(Math.log10(d[0] / T));
        out.push(ln("tick", x, YB, x, YB + 4));
        out.push(tx("num", x, YB + 16, en ? d[1] : d[2]));
      });
      out.push(ln("axis", X0, YB, X1 + 10, YB));
      out.push(tx("lab", xb + 5, YB - 6, en ? "lead over the light" : "\u0111i tr\u01b0\u1edbc \u00e1nh s\u00e1ng", "start"));
      out.push('<circle class="dot-a" cx="' + f(xo) + '" cy="' + (YA - 30) + '" r="4"/>');
      out.push(tx("lab", xo - 8, YA - 26, "OPERA 2011", "end"));
      // the marker, its value and its lead
      out.push(ln("path", xm, TOP + 18, xm, YB));
      out.push('<polygon class="fill-a" points="' + f(xm) + "," + YB + " " + f(xm - 5) + "," + (YB + 8) + " " +
        f(xm + 5) + "," + (YB + 8) + '"/>');
      var p = Math.floor(v.lg + 1e-9), a = Math.pow(10, v.lg - p), s = a.toFixed(1);
      if (s === "10.0") { s = "1.0"; p += 1; }
      var lead = m.h < 48 ? (en ? m.h.toFixed(1) : m.h.toFixed(1).replace(".", ",")) + (en ? " h" : " gi\u1edd")
        : m.d < 730 ? Math.round(m.d) + (en ? " days" : " ng\u00e0y")
          : (en ? (m.d / 365.25).toFixed(1) : (m.d / 365.25).toFixed(1).replace(".", ",")) + (en ? " years" : " n\u0103m");
      var right = xm < 240;
      out.push(tx("lab a", xm + (right ? 6 : -6), 18, (en ? s : s.replace(".", ",")) + " \u00d7 10" +
        sup("\u2212" + String(-p)) + ", " + lead, right ? "start" : "end"));
      return out.join("");
    },
  };
})());
