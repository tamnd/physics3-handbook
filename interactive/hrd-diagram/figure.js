/* A1, chapter 8, fig:hrd-radius-lines. Luminosity against effective temperature, both on log scales, with the
   temperature growing to the left, as figs/A1/a1-08-radius-lines.py with the numbers of figs/A1/_a1_08.py: the frame
   log T from log 50 000 to log 2200 and log L from -4.5 to 6.2, the lines of equal radius from 0.001 to 1000 R_sun by
   eq:hrd-radius, the mean dwarfs of Pecaut and Mamajek (2013) from O3 V to M8 V (DWARFS of _a1_08), and the Sun,
   Sirius A and B, Rigel and Betelgeuse. The reader places one more star by its temperature and its luminosity, on
   log scales. The model gives its radius R/R_sun = sqrt(L/L_sun) (T_sun/T)^2 with T_sun = 5772 K, the line of that
   radius (dashed), its colour (the Planck curve times the fit of Wyman, Sloan and Shirley to the CIE 1931 functions,
   as blackbody_colour of _a1_05.py, the hue and not the brightness), its spectrum by Planck's law with the peak at
   b/T, and its place against the main sequence: log L of the mean dwarfs at the same temperature, linear in log T
   between the rows of DWARFS. Within 0.5 in log L of that line the star is on the main sequence; above it, a giant,
   or a supergiant from 100 R_sun; below it, a white dwarf under 0.05 R_sun and from 4000 K, and otherwise a star
   below the main sequence. The temperature is rounded to 1 K. At the start values, the Sun (5772 K, 1 L_sun), the
   figure is the still with the Sun marked. */
phbFigure("hrd-diagram", (function () {
  var W = 640, H = 360;
  var X0 = 66, X1 = 420, YT = 24, Y0 = 312;                // the plot (px)
  var XA = Math.log10(50000), XB = Math.log10(2200), YA = -4.5, YB = 6.2;
  var T_SUN = 5772, R_SUN = 6.957e8, R_EARTH = 6.371e6, AU = 149597870700;
  var PH = 6.62607015e-34, PC = 299792458.0, KB = 1.380649e-23, BW = 2.897771955e-3;
  var RADII = [0.001, 0.01, 0.1, 1, 10, 100, 1000];
  // Pecaut and Mamajek (2013), the mean dwarfs: T_eff (K) and log10 L/L_sun (DWARFS of _a1_08)
  var DW = [[44900, 5.82], [41400, 5.54], [37100, 5.18], [33300, 4.82], [31400, 4.65], [26000, 4.13], [20600, 3.43],
    [17000, 2.99], [15700, 2.77], [12300, 2.19], [10700, 1.86], [9700, 1.58], [8800, 1.38], [8100, 1.09], [7760, 1.00],
    [7220, 0.86], [6820, 0.71], [6550, 0.56], [6180, 0.29], [5930, 0.13], [5770, 0.01], [5660, -0.05], [5480, -0.17],
    [5270, -0.34], [5100, -0.43], [4830, -0.55], [4440, -0.76], [4100, -1.00], [3850, -1.16], [3660, -1.39],
    [3560, -1.54], [3430, -1.79], [3210, -2.14], [3060, -2.52], [2810, -2.98], [2680, -3.19], [2570, -3.28]];
  // the named stars of the still: T_eff (K), L/L_sun, the side of the label
  var STARS = [["Sun", "Mặt Trời", 5772, 1, "bl"], ["Sirius A", "Sirius A", 9845, 24.74, "ar"],
    ["Sirius B", "Sirius B", 25369, 0.02448, "r"], ["Rigel", "Rigel", 12000, Math.pow(10, 5.34), "r"],
    ["Betelgeuse", "Betelgeuse", 3650, 1.0547e5, "l"]];

  function radius(L, T) { return Math.sqrt(L) * Math.pow(T_SUN / T, 2); }
  // log10 L/L_sun of the mean dwarfs at log10 T, linear in log T between the rows
  function msLogL(lt) {
    for (var i = 0; i < DW.length - 1; i++) {
      var a = Math.log10(DW[i + 1][0]), b = Math.log10(DW[i][0]);
      if (lt >= a && lt <= b) return DW[i + 1][1] + (DW[i][1] - DW[i + 1][1]) * (lt - a) / (b - a);
    }
    return lt > Math.log10(DW[0][0]) ? DW[0][1] : DW[DW.length - 1][1];
  }
  function planck(lm, T) {
    var x = PH * PC / (lm * KB * T);
    if (x > 700) return 0;
    return 2 * PH * PC * PC / Math.pow(lm, 5) / Math.expm1(x);
  }
  function hex2(v) { var s = Math.round(255 * Math.min(1, Math.max(0, v))).toString(16).toUpperCase(); return s.length < 2 ? "0" + s : s; }
  // the colour of a wavelength (_a1_05.spectrum_colour)
  function wlColour(x) {
    var r, g, b;
    if (x < 440) { r = (440 - x) / 60; g = 0; b = 1; }
    else if (x < 490) { r = 0; g = (x - 440) / 50; b = 1; }
    else if (x < 510) { r = 0; g = 1; b = (510 - x) / 20; }
    else if (x < 580) { r = (x - 510) / 70; g = 1; b = 0; }
    else if (x < 645) { r = 1; g = (645 - x) / 65; b = 0; }
    else { r = 1; g = 0; b = 0; }
    var k = x < 420 ? 0.3 + 0.7 * (x - 380) / 40 : x > 700 ? 0.3 + 0.7 * (750 - x) / 50 : 1;
    return "#" + hex2(r * k) + hex2(g * k) + hex2(b * k);
  }
  // the colour of a black body (_a1_05.blackbody_colour)
  function gs(x, mu, s1, s2) { var d = (x - mu) / (x < mu ? s1 : s2); return Math.exp(-0.5 * d * d); }
  function bodyColour(T) {
    var X = 0, Y = 0, Z = 0;
    for (var nm = 380; nm <= 780; nm += 2) {
      var p = planck(nm * 1e-9, T);
      X += p * (1.056 * gs(nm, 599.8, 37.9, 31.0) + 0.362 * gs(nm, 442.0, 16.0, 26.7) - 0.065 * gs(nm, 501.1, 20.4, 26.2));
      Y += p * (0.821 * gs(nm, 568.8, 46.9, 40.5) + 0.286 * gs(nm, 530.9, 16.3, 31.1));
      Z += p * (1.217 * gs(nm, 437.0, 11.8, 36.0) + 0.681 * gs(nm, 459.0, 26.0, 13.8));
    }
    var rgb = [3.2406 * X - 1.5372 * Y - 0.4986 * Z, -0.9689 * X + 1.8758 * Y + 0.0415 * Z,
      0.0557 * X - 0.2040 * Y + 1.0570 * Z].map(function (v) { return Math.max(0, v); });
    var top = Math.max(rgb[0], rgb[1], rgb[2]);
    return "#" + rgb.map(function (v) {
      v = v / top;
      v = v <= 0.0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - 0.055;
      return hex2(v);
    }).join("");
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function sup(s, after) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">' + (after || "\u200b") + "</tspan>"; }
  // a whole number with a space between the groups of three digits from 10 000 up, as the text
  function grp(s) {
    var p = s.split(".");
    if (Math.abs(Number(s)) >= 1e4) p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, " ");
    return p.join(".");
  }
  // three significant figures, with the decimal mark of the language
  function sig(x, vi) {
    var s = x.toPrecision(3);
    if (s.indexOf("e") >= 0) s = String(Number(s));
    s = grp(s);
    return vi ? s.replace(".", ",") : s;
  }
  var SUN = '<tspan class="sub" dy="3">☉</tspan><tspan dy="-3">\u200b</tspan>';

  function X(lt) { return X0 + (X1 - X0) * (lt - XA) / (XB - XA); }
  function Y(ll) { return Y0 - (Y0 - YT) * (ll - YA) / (YB - YA); }
  // the two ends in the frame of the line of radius r (R_sun): log L = 2 log r + 4 (log T - log T_sun)
  function clip(r) {
    var a = 2 * Math.log10(r) - 4 * Math.log10(T_SUN), pts = [];
    [XA, XB].forEach(function (x) { var y = a + 4 * x; if (y >= YA && y <= YB) pts.push([x, y]); });
    [YA, YB].forEach(function (y) { var x = (y - a) / 4; if (x >= XB && x <= XA) pts.push([x, y]); });
    pts.sort(function (p, q) { return q[0] - p[0]; });
    return pts.slice(0, 2);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = Math.round(Math.pow(10, v.lt)), L = Math.pow(10, v.lL), lt = Math.log10(T);
      var R = radius(L, T), lms = msLogL(lt), Rms = radius(Math.pow(10, lms), T), dex = v.lL - lms;
      var say = Math.abs(dex) <= 0.5 ? "ms" : dex > 0 ? (R >= 100 ? "supergiant" : "giant") : (R < 0.05 && T >= 4000 ? "wd" : "below");
      var RE = R * R_SUN / R_EARTH, au = R * R_SUN / AU;
      return {
        T: T, L: L, R: R, lam: BW / T * 1e9, lms: lms, Rms: Rms, k: R / Rms, RE: RE, au: au, col: bodyColour(T),
        T_en: grp(String(T)), T_vi: grp(String(T)), L_en: sig(L, false), L_vi: sig(L, true),
        R_en: sig(R, false), R_vi: sig(R, true), Rms_en: sig(Rms, false), Rms_vi: sig(Rms, true),
        k_en: sig(R / Rms, false), k_vi: sig(R / Rms, true), RE_en: sig(RE, false), RE_vi: sig(RE, true),
        au_en: sig(au, false), au_vi: sig(au, true), say: say,
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, k;
      function rlab(r) { var s = String(r); return (vi ? s.replace(".", ",") : s) + " " + it("R") + SUN; }

      // the frame, the ticks and the labels
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, YT), ln("axis", X1, Y0, X1, YT), ln("axis", X0, YT, X1, YT));
      [[40000, "40 000"], [20000, "20 000"], [10000, "10 000"], [5000, "5000"], [3000, "3000"]].forEach(function (p) {
        var x = X(Math.log10(p[0]));
        out.push(ln("tick", x, Y0, x, Y0 + 4), tx("num", x, Y0 + 15, p[1]));
      });
      [-4, -2, 0, 2, 4, 6].forEach(function (e) {
        out.push(ln("tick", X0 - 4, Y(e), X0, Y(e)),
          tx("num", X0 - 7, Y(e) + 3.5, e === 0 ? "1" : "10" + sup(e < 0 ? "−" + (-e) : String(e)), "end"));
      });
      out.push(tx("lab", (X0 + X1) / 2, Y0 + 32, it("T") + sub("eff") + " (K)"));
      out.push(tx("lab", 16, (YT + Y0) / 2, it("L") + "/" + it("L") + SUN, "middle", ' transform="rotate(-90 16 ' + f((YT + Y0) / 2) + ')"'));

      // the lines of equal radius, grey, with their labels at the low end
      RADII.forEach(function (r) {
        var e = clip(r), lo = e[0][1] < e[1][1] ? e[0] : e[1];
        out.push(ln("muted", X(e[0][0]), Y(e[0][1]), X(e[1][0]), Y(e[1][1])));
        if (Math.abs(lo[0] - XB) < 1e-9) out.push(tx("num", X(lo[0]) + 4, Y(lo[1]) + 3.5, rlab(r), "start"));
        else out.push(tx("num", X(lo[0]) + 3, Y(lo[1]) - 4, rlab(r), "start"));
      });
      // the line of the radius of the star, dashed
      var lr = Math.log10(m.R), a = 2 * lr - 4 * Math.log10(T_SUN), pts = [];
      [XA, XB].forEach(function (x) { var y = a + 4 * x; if (y >= YA && y <= YB) pts.push([x, y]); });
      [YA, YB].forEach(function (y) { var x = (y - a) / 4; if (x >= XB && x <= XA) pts.push([x, y]); });
      if (pts.length >= 2) {
        pts.sort(function (p, q) { return q[0] - p[0]; });
        out.push(ln("path", X(pts[0][0]), Y(pts[0][1]), X(pts[1][0]), Y(pts[1][1]), ' style="stroke-width:1.3;stroke-dasharray:6 4"'));
      }

      // the main sequence of the mean dwarfs
      var ms = DW.map(function (d) { return f(X(Math.log10(d[0]))) + "," + f(Y(d[1])); });
      out.push('<polyline class="line" style="stroke-width:1.1" points="' + ms.join(" ") + '"/>');
      DW.forEach(function (d) { out.push('<circle class="dot" cx="' + f(X(Math.log10(d[0]))) + '" cy="' + f(Y(d[1])) + '" r="1.5"/>'); });
      out.push(tx("lab", X(Math.log10(12500)) - 4, Y(1.75) + 4, vi ? "dãy chính" : "main sequence", "end"));

      // the named stars
      STARS.forEach(function (s) {
        var x = X(Math.log10(s[2])), y = Y(Math.log10(s[3])), name = vi ? s[1] : s[0];
        out.push('<circle class="dot" cx="' + f(x) + '" cy="' + f(y) + '" r="2.4"/>');
        if (s[4] === "bl") out.push(tx("lab", x - 4, y + 13, name, "end"));
        else if (s[4] === "ar") out.push(tx("lab", x + 4, y - 6, name, "start"));
        else if (s[4] === "r") out.push(tx("lab", x + 6, y + 4, name, "start"));
        else out.push(tx("lab", x - 6, y + 4, name, "end"));
      });

      // the star of the reader, in its colour
      var xs = X(Math.log10(m.T)), ys = Y(v.lL);
      out.push('<circle cx="' + f(xs) + '" cy="' + f(ys) + '" r="6" fill="' + m.col + '" stroke="#a1381b" stroke-width="2"/>');

      // the panel: the colour of the star, its spectrum and its radius
      var cx = 532;
      out.push(tx("lab", cx, 24, vi ? "màu của ngôi sao" : "colour of the star"));
      out.push('<circle cx="' + cx + '" cy="62" r="26" fill="' + m.col + '" stroke="#404040" stroke-width="0.8"/>');
      out.push(tx("lab", cx, 106, it("T") + sub("eff") + " = " + m.T_en + " K"));
      // the spectrum: Planck's law from 20 to 2000 nm, divided by its largest value there
      var SX0 = 462, SX1 = 602, SY0 = 214, SYT = 140, top = 0, sp = [];
      for (i = 0; i <= 198; i++) { k = planck((20 + 10 * i) * 1e-9, m.T); sp.push(k); top = Math.max(top, k); }
      function SX(nm) { return SX0 + (SX1 - SX0) * nm / 2000; }
      for (k = 400; k < 700; k += 4) {
        out.push('<rect x="' + f(SX(k)) + '" y="' + f(SY0 - 5) + '" width="' + f(SX(k + 4.6) - SX(k)) + '" height="5" fill="' +
          wlColour(k + 2) + '" stroke="none"/>');
      }
      out.push('<polyline class="path" style="stroke-width:1.5" points="' + sp.map(function (p, j) {
        return f(SX(20 + 10 * j)) + "," + f(SY0 - (SY0 - SYT) * p / top);
      }).join(" ") + '"/>');
      out.push(ln("axis", SX0, SY0, SX1, SY0), ln("axis", SX0, SY0, SX0, SYT - 4));
      [0, 1000, 2000].forEach(function (nm) { out.push(ln("tick", SX(nm), SY0, SX(nm), SY0 + 3), tx("num", SX(nm), SY0 + 13, String(nm))); });
      out.push(tx("num", (SX0 + SX1) / 2, SY0 + 25, it("λ") + " (nm)"));
      out.push(tx("lab", SX0, SYT - 10, vi ? "phổ" : "spectrum", "start"));
      if (m.lam <= 2000) out.push(ln("ref", SX(m.lam), SY0, SX(m.lam), SYT));
      out.push(tx("lab", cx, 262, it("R") + " = " + (vi ? m.R_vi : m.R_en) + " " + it("R") + SUN));
      out.push(tx("lab", cx, 280, it("L") + " = " + (vi ? m.L_vi : m.L_en) + " " + it("L") + SUN));
      out.push(ln("path", 486, 302, 512, 302, ' style="stroke-width:1.3;stroke-dasharray:6 4"'),
        tx("num", 518, 305, vi ? "cùng bán kính" : "same radius", "start"));
      return out.join("");
    },
  };
})());
