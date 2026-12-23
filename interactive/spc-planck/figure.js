/* A1, chapter 5, fig:spc-planck-linear. The power that one square metre of a black body sends out per nanometre of
   wavelength, pi B_lambda (eq:spc-planck), against the wavelength from 0 to 2000 nm on linear axes, in
   MW m^-2 nm^-1, as figs/A1/a1-05-planck-linear.py with the physics of figs/A1/_a1_05.py: the constants h, c, k_B,
   sigma and b of _a1_05.py, pi B_lambda at max(lambda, 20 nm), the curve from 40 nm, and the visible band, 400 to
   700 nm, a strip of colour along the axis in the colours of spectrum_colour. The reader sets the temperature T. The
   curve of T is the accent line, with the area under it shaded up to 2000 nm, and the dot marks its peak at
   lambda_max = b/T (eq:spc-wien). The three curves of the still, 3000, 5800 and 10 000 K, stay as thin grey lines.
   The model gives lambda_max, the height of the peak, sigma T^4 (eq:spc-stefan) in MW/m^2, the share of sigma T^4
   between 400 and 700 nm by strips of 1 nm at their middles (as exr:spc-stefan-program), the height of the peak
   over that of 3000 K, and the colour of the body: blackbody_colour of _a1_05.py, the Planck curve times the fit
   of Wyman, Sloan and Shirley to the CIE 1931 functions from 380 to 780 nm, into sRGB with the largest channel set
   to 1. It shows the hue, not the brightness. The vertical scale is the 0 to 1.4 of the still as long as the curve
   fits; above about 10 400 K it grows to hold the peak. Below about 5200 K the curve is a thin line near the axis,
   as the caption says, so a dashed copy times a power of ten shows its shape. Below 1449 K the peak lies beyond
   2000 nm and a label at the right end gives it. The start value 5800 K is the middle curve of the still: its peak
   at 500 nm with the height 0.0845 of the program. */
phbFigure("spc-planck", (function () {
  var W = 600, H = 300;
  var X0 = 62, X1 = 460, Y0 = 262, YT = 36;               // the plot: 0 to 2000 nm, 0 to ymax (px)
  var PH = 6.62607015e-34, PC = 299792458.0, KB = 1.380649e-23, SIGMA = 5.670374419e-8, BW = 2.897771955e-3;
  var U = 1e15;                                           // W m^-2 m^-1 in one MW m^-2 nm^-1
  var STILL = [3000, 5800, 10000];

  // Planck's law (_a1_05.planck) and pi B_lambda in MW m^-2 nm^-1 at max(nm, 20) (the pib of the still)
  function planck(lm, T) {
    var x = PH * PC / (lm * KB * T);
    if (x > 700) return 0;
    return 2 * PH * PC * PC / Math.pow(lm, 5) / Math.expm1(x);
  }
  function pib(nm, T) { return Math.PI * planck(Math.max(nm, 20) * 1e-9, T) / U; }
  function peakNm(T) { return BW / T * 1e9; }
  // the share of sigma T^4 from 400 to 700 nm, strips of 1 nm at their middles
  function visShare(T) {
    var s = 0;
    for (var i = 0; i < 300; i++) s += Math.PI * planck((400.5 + i) * 1e-9, T) * 1e-9;
    return s / (SIGMA * Math.pow(T, 4));
  }
  // the colour of a wavelength (_a1_05.spectrum_colour)
  function hex2(v) { var s = Math.round(255 * Math.min(1, Math.max(0, v))).toString(16).toUpperCase(); return s.length < 2 ? "0" + s : s; }
  function wlColour(x) {
    if (x < 380 || x > 750) return "#9CA3AF";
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
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function sup(s, after) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">' + (after || "\u200b") + "</tspan>"; }
  // a whole number with a space between the groups of three digits from 10 000 up, as the text
  function grp(x) { var s = String(Math.round(x)); return x >= 1e4 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, " ") : s; }
  // three significant figures, with the decimal mark of the language
  function sig(x, vi) {
    var s = x.toPrecision(3);
    if (s.indexOf("e") >= 0) s = String(Number(s));
    return vi ? s.replace(".", ",") : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = v.T, lam = peakNm(T), pk = pib(lam, T), M = SIGMA * Math.pow(T, 4) / 1e6;
      return {
        lam: lam, pk: pk, M: M, vis: visShare(T), r3000: pk / pib(peakNm(3000), 3000), col: bodyColour(T),
        T_en: grp(T), T_vi: grp(T),
        say: lam > 700 ? "ir" : lam < 400 ? "uv" : "vis",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var T = v.T, i, k;
      var vmax = pib(Math.min(m.lam, 2000), T);            // the highest point of the curve on the plot
      var ymax = vmax <= 1.3 ? 1.4 : Math.ceil(vmax * 1.08 / 0.2) * 0.2;
      var mag = vmax < 0.05 ? Math.pow(10, Math.floor(Math.log10(1.2 / vmax))) : 1;
      function X(nm) { return X0 + (X1 - X0) * nm / 2000; }
      function Y(y) { return Y0 - (Y0 - YT) * y / ymax; }
      function pts(T, s) {
        var p = [];
        for (var j = 0; j <= 490; j++) { var nm = 40 + 4 * j; p.push(f(X(nm)) + "," + f(Y(s * pib(nm, T)))); }
        return p;
      }

      // the grid, the axes, the ticks
      var ys = ymax > 2 ? 1 : 0.5;
      for (k = ys; k <= ymax + 1e-9; k += ys) out.push(ln("grid", X0, Y(k), X1, Y(k)));
      for (k = 500; k <= 2000; k += 500) out.push(ln("grid", X(k), Y0, X(k), YT));
      // the area under the curve of T, up to 2000 nm
      var cur = pts(T, 1);
      out.push('<polygon class="fill-soft" points="' + f(X(40)) + "," + f(Y0) + " " + cur.join(" ") + " " + f(X(2000)) +
        "," + f(Y0) + '"/>');
      out.push(ln("axis", X0, Y0, X1 + 6, Y0), ln("axis", X0, Y0, X0, YT - 8));
      for (k = 0; k <= 2000; k += 500) out.push(ln("tick", X(k), Y0, X(k), Y0 + 4), tx("num", X(k), Y0 + 15, String(k)));
      for (k = 0; k <= ymax + 1e-9; k += ys) {
        out.push(ln("tick", X0 - 4, Y(k), X0, Y(k)), tx("num", X0 - 7, Y(k) + 3.5, t.num(k, ys < 1 && k % 1 ? 1 : 0), "end"));
      }
      out.push(tx("lab", X1 + 10, Y0 + 4, it("λ") + " (nm)", "start"));
      out.push(tx("lab", X0 - 6, YT - 14, it("π") + it("B") + sub(it("λ")) + " (MW m" + sup("−2") + " nm" + sup("−1", ")"), "start"));
      // the visible band, 400 to 700 nm, a strip of colour on the axis
      for (k = 400; k < 700; k += 2) {
        out.push('<rect x="' + f(X(k)) + '" y="' + f(Y0 - 8) + '" width="' + f(X(k + 2.7) - X(k)) + '" height="8" fill="' +
          wlColour(k + 1) + '" stroke="none"/>');
      }
      out.push('<rect class="muted" x="' + f(X(400)) + '" y="' + f(Y0 - 8) + '" width="' + f(X(700) - X(400)) + '" height="8"/>');

      // the three curves of the still
      STILL.forEach(function (Ts) { out.push('<polyline class="muted" points="' + pts(Ts, 1).join(" ") + '"/>'); });
      // the curve of T, and its copy times mag when it lies close to the axis
      out.push('<polyline class="path" points="' + cur.join(" ") + '"/>');
      var py = m.pk, inside = m.lam <= 2000;
      if (mag > 1) {
        out.push('<polyline class="path" style="stroke-width:1.4;stroke-dasharray:5 3" points="' + pts(T, mag).join(" ") + '"/>');
        py = mag * m.pk;
      }
      // the peak at b/T, or a label at the right end when it lies beyond 2000 nm
      var lamS = m.lam < 1000 ? t.num(m.lam, 0) + " nm" : t.num(m.lam / 1000, 2) + " µm";
      var lmax = it("λ") + sub("max") + " = " + lamS;
      if (inside) {
        var xp = X(m.lam), yp = Y(py);
        if (mag > 1) out.push(ln("ref", xp, Y0, xp, yp));
        out.push('<circle class="dot-a" cx="' + f(xp) + '" cy="' + f(yp) + '" r="3.2"/>');
        if (yp < YT + 20) out.push(tx("lab", xp + 9, yp + 4, lmax, "start"));
        else if (xp > 400) out.push(tx("lab", xp + 6, yp - 9, lmax, "end"));
        else out.push(tx("lab", xp, yp - 9, lmax));
      } else {
        out.push(tx("lab", X1 + 10, Y0 - 22, "→ " + lmax, "start"));
      }

      // the legend: the curve of T, its copy, and the curves of the still
      var kx = X(1250), ky = YT + 8;
      out.push(ln("path", kx, ky, kx + 26, ky), tx("lab", kx + 32, ky + 4, it("T") + " = " + m.T_en + " K", "start"));
      out.push(ln("muted", kx, ky + 16, kx + 26, ky + 16), tx("lab", kx + 32, ky + 20, "3000, 5800, 10 000 K", "start"));
      if (mag > 1) {
        out.push(ln("path", kx, ky + 32, kx + 26, ky + 32, ' style="stroke-width:1.4;stroke-dasharray:5 3"'),
          tx("lab", kx + 32, ky + 36, it("T") + " = " + m.T_en + " K × " + grp(mag), "start"));
      }

      // the colour of the body, and the area
      var cx = 535;
      out.push(tx("lab", cx, 26, vi ? "màu của vật" : "colour of the body"));
      out.push('<circle cx="' + cx + '" cy="74" r="30" fill="' + m.col + '" stroke="#404040" stroke-width="0.8"/>');
      out.push(tx("lab", cx, 124, it("T") + " = " + m.T_en + " K"));
      out.push('<rect class="fill-soft" x="' + (cx - 52) + '" y="146" width="12" height="10"/>',
        '<rect class="muted" x="' + (cx - 52) + '" y="146" width="12" height="10"/>');
      out.push(tx("lab", cx - 34, 155, (vi ? "diện tích" : "area") + " = " + it("σT") + sup("4"), "start"));
      out.push(tx("lab", cx, 173, "= " + sig(m.M, vi) + " MW m" + sup("−2")));
      out.push(tx("lab", cx, 200, vi ? "phần từ 400 đến 700 nm" : "share 400 to 700 nm"));
      out.push(tx("lab", cx, 216, t.num(m.vis, 3)));
      return out.join("");
    },
  };
})());
