/* B1, chapter 10, fig:col-airmass. The spectrum of the Sun above the air, ETR, from data/B1/solar-g173 averaged over
   bins of 10 nm from 350 nm to 1000 nm, and the same spectrum after the air mass m of the Sun at the height h above
   the horizon: ETR exp(-tau m), with tau = 0.1 (550 nm/lambda)^4 (eq:col-tau) and
   m = sqrt((R/H cos z)^2 + 2R/H + 1) - R/H cos z, z = 90° - h, R = 6371 km, H = 8 km (eq:col-air-mass).
   Logarithmic vertical axis from 1e-4 to 10^1.3 W/(m^2 nm), as the still picture; the curve after the air is drawn
   only where it is above 1e-4. The reader sets h; the still picture draws m = 1 and m = 40. */
phbFigure("col-sunset", (function () {
  var W = 480, H = 280, X0 = 64, X1 = 462, YT = 16, YB = 236, L0 = 350, L1 = 1020, G0 = -4, G1 = 1.3;
  var RH = 6371 / 8;
  var ETR = [0.987, 1.118, 1.143, 1.012, 1.147, 1.728, 1.731, 1.689, 1.613, 1.912, 2.035, 2.02, 2.022, 1.934, 1.958,
    1.917, 1.83, 1.868, 1.893, 1.851, 1.85, 1.834, 1.834, 1.815, 1.782, 1.753, 1.696, 1.682, 1.647, 1.605, 1.521,
    1.556, 1.511, 1.474, 1.448, 1.41, 1.368, 1.342, 1.314, 1.283, 1.268, 1.237, 1.208, 1.187, 1.147, 1.124, 1.106,
    1.071, 1.05, 1.027, 0.968, 0.969, 0.96, 0.938, 0.928, 0.906, 0.893, 0.866, 0.862, 0.828, 0.811, 0.794, 0.778,
    0.769, 0.753];                     // W/(m^2 nm) at 355, 365, ..., 995 nm
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>";
  }
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200b</tspan>'; }
  function tau(lam) { return 0.1 * Math.pow(550 / lam, 4); }
  function PX(lam) { return X0 + (X1 - X0) * (lam - L0) / (L1 - L0); }
  function PY(g) { return YB - (YB - YT) * (g - G0) / (G1 - G0); }
  function curve(c, m) {               // the spectrum after the air mass m, as polylines where it is above 1e-4
    var out = [], pts = [], k, g;
    for (k = 0; k < ETR.length; k++) {
      g = Math.log(ETR[k] * Math.exp(-tau(355 + 10 * k) * m)) / Math.LN10;
      if (g >= G0) pts.push(f(PX(355 + 10 * k)) + "," + f(PY(g)));
      else if (pts.length) { out.push(pts); pts = []; }
    }
    if (pts.length) out.push(pts);
    return out.map(function (p) { return '<polyline class="' + c + '" points="' + p.join(" ") + '"/>'; }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = RH * Math.cos((90 - v.h) * Math.PI / 180);
      var m = Math.sqrt(k * k + 2 * RH + 1) - k;
      return { m: m, g: Math.exp(-0.1 * m), rb: Math.exp((tau(450) - tau(700)) * m),
        say: (tau(450) - tau(700)) * m < Math.log(1.5) ? "high" : "sun" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, g;
      for (k = G0; k <= 1; k++) {
        out.push(ln("grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 6, PY(k) + 4, k === 0 ? "1" : k === 1 ? "10" : "10" + sup("\u2212" + (-k)), "end"));
      }
      for (k = 400; k <= 1000; k += 100) {
        out.push(ln("grid", PX(k), YT, PX(k), YB));
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4), tx("num", PX(k), YB + 16, String(k)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("num", X1, YB + 34, it("\u03bb") + " (nm)", "end"));
      out.push(tx("num", X0 + 6, YT + 10, it("E") + sub("\u03bb", " (W/(m" + sup("2") + "\u2009nm))"), "start"));
      out.push(curve("alt", 0), curve("path", m.m));
      out.push(tx("lab", PX(640), PY(0.27) - 8, vi ? "trên khí quyển" : "above the air", "start"));
      // the label of the curve after the air: to the right of where it rises through 10^-2, or below it at 560 nm
      for (k = 0; k < ETR.length; k++) {
        g = Math.log(ETR[k] * Math.exp(-tau(355 + 10 * k) * m.m)) / Math.LN10;
        if (g >= -2) break;
      }
      var lab = it("m") + " = " + t.num(m.m, 1);
      if (k > 0) out.push(tx("lab", PX(355 + 10 * k) + 8, PY(g) + 4, lab, "start"));
      else {
        g = Math.log(ETR[20] * Math.exp(-tau(555) * m.m)) / Math.LN10;
        out.push(tx("lab", PX(555), PY(g) + 22, lab, "start"));
      }
      return out.join("");
    },
  };
})());
