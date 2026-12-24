/* Chapter 13, fig:rpt-gravity. A measured value of g against the normal gravity of the WGS 84 ellipsoid. The sliders
   set the latitude phi, the height h above the ellipsoid, the measured g and its standard uncertainty u_c. The model
   is gamma_0 = gamma_e (1 + k sin^2 phi)/sqrt(1 - e^2 sin^2 phi) (eq:rpt-somigliana) and, to second order in h,
   gamma = gamma_0 - (2 gamma_0/a)(1 + f + m - 2 f sin^2 phi) h + (3 gamma_0/a^2) h^2 (eq:rpt-gamma-h), as gamma0()
   and gamma_h() in figs/F2/_f2_13b.py. Then zeta = (g - gamma)/sqrt(u_c^2 + u_d^2) with u_d = 0.00048 m/s^2
   (eq:rpt-zeta-model). The figure draws gamma against the latitude at the chosen height (solid), gamma_0 on the
   ellipsoid (dashed), the band g +- 2u_c, and the place as a dot on the curve. */
phbFigure("rpt-gravity", (function () {
  var W = 400, H = 300, XL = 56, XR = 360, YT = 46, YB = 206, Y0 = 9.76, Y1 = 9.86;
  var GE = 9.7803253359, KS = 0.00193185265241, E2 = 6.69437999014e-3, A = 6378137.0, FE = 1 / 298.257223563,
    ME = 0.00344978650684, UD = 0.00048;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function gamma0(phi) {
    var s = Math.sin(phi * Math.PI / 180), s2 = s * s;
    return GE * (1 + KS * s2) / Math.sqrt(1 - E2 * s2);
  }
  function gammaH(phi, h) {
    var s = Math.sin(phi * Math.PI / 180), s2 = s * s, g0 = gamma0(phi);
    return g0 - 2 * g0 / A * (1 + FE + ME - 2 * FE * s2) * h + 3 * g0 / (A * A) * h * h;
  }
  function X(p) { return XL + p / 90 * (XR - XL); }
  function Y(y) { return YB - (clamp(y, Y0, Y1) - Y0) / (Y1 - Y0) * (YB - YT); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var phi = clamp(v.phi, 0, 90), h = clamp(v.h, 0, 3000), g = clamp(v.g, 9.76, 9.86), u = clamp(v.u, 0.0005, 0.05);
      var g0 = gamma0(phi), gam = gammaH(phi, h), zeta = (g - gam) / Math.sqrt(u * u + UD * UD);
      return { phi: phi, h: h, g: g, u: u, g0: g0, gam: gam, gap: g - gam, zeta: zeta,
        say: Math.abs(zeta) <= 2 ? "agree" : "differ" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, p, cv = [], c0 = [], lo = Y(m.g - 2 * m.u), hi = Y(m.g + 2 * m.u);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, (vi ? "Trọng lực chuẩn theo vĩ độ, và " : "Normal gravity against latitude, and ") +
        it("g") + " ± 2" + it("u") + sub("c"), "start"));
      out.push('<rect class="fill-soft" x="' + f(XL) + '" y="' + f(hi) + '" width="' + f(XR - XL) + '" height="' +
        f(Math.max(lo - hi, 0.5)) + '"/>');
      out.push(ln("line", XL, Y(m.g), XR, Y(m.g)));
      for (i = 0; i <= 180; i++) {
        p = 90 * i / 180;
        cv.push(f(X(p)) + "," + f(Y(gammaH(p, m.h))));
        c0.push(f(X(p)) + "," + f(Y(gamma0(p))));
      }
      if (m.h > 0) out.push('<polyline class="ref" points="' + c0.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + cv.join(" ") + '"/>');
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT));
      for (i = 0; i <= 90; i += 30) {
        out.push(ln("tick", X(i), YB, X(i), YB + 4), tx("num", X(i), YB + 15, t.num(i, 0)));
      }
      for (i = 0; i <= 5; i++) {
        p = Y0 + 0.02 * i;
        out.push(ln("tick", XL - 4, Y(p), XL, Y(p)), tx("num", XL - 6, Y(p) + 4, t.num(p, 2), "end"));
      }
      out.push(tx("lab", XR + 6, YB + 4, it("φ") + " (°)", "start"));
      out.push(tx("lab", XL, YT - 11, it("γ") + " (m/s²)", "middle"));
      out.push(ln("line", X(m.phi), YB, X(m.phi), Y(m.gam)));
      out.push('<circle class="dot" cx="' + f(X(m.phi)) + '" cy="' + f(Y(m.gam)) + '" r="3"/>');
      out.push(tx("num", 8, 236, it("φ") + " = " + t.num(m.phi, 2) + "°,  " + it("h") + " = " + t.num(m.h, 0) +
        " m,  " + it("γ") + " = " + t.num(m.gam, 6) + " m/s²", "start"));
      out.push(tx("num", 8, 254, it("g") + " = " + t.num(m.g, 5) + " m/s²,  " + it("u") + sub("c") + " = " +
        t.num(m.u, 6) + " m/s²", "start"));
      out.push(tx("num", 8, 272, it("g") + " − " + it("γ") + " = " + t.num(m.gap, 6) + " m/s²,  " + it("ζ") + " = " +
        t.num(m.zeta, 2) + (Math.abs(m.zeta) <= 2 ? (vi ? ", tương thích" : ", compatible") :
        (vi ? ", không tương thích" : ", not compatible")), "start"));
      return out.join("");
    },
  };
})());
