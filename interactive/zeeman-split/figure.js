/* Q1, chapter 10, fig:stg-zeeman-levels. The normal Zeeman effect of the red line of cadmium, 643.847 nm
   (kramida2026). In the field B the levels l = 2 and l = 1 split into sublevels E = E0 + m_l mu_B B
   (eq:stg-zeeman-levels). The nine jumps with m_l changing by 0 or +-1 give three photon energies, mu_B B apart, and
   three lines with Delta f = mu_B B/h (eq:stg-zeeman-df) and Delta lambda = lambda^2 Delta f/c (eq:stg-zeeman-dl).
   On the left the spacing of the sublevels is drawn 11 px per tesla; on the right the spacing of the lines is drawn
   28 px per tesla, far larger than to scale. The start value, 1 T, is the field of exr:stg-cadmium. The constants
   are the CODATA 2022 values, with mu_B = 5.7883817982e-5 eV/T as in the text. */
phbFigure("zeeman-split", (function () {
  var MUB = 5.7883817982e-5, HEV = 4.135667696e-15, C = 299792458, LAM = 643.847e-9;
  var W = 420, H = 240, UP = 82, LOW = 180, SL = 11, X0 = 92, XE = 232, SP = 28, CX = 335, AY = 222;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>"; }
  function head(c, x2, y2, ux, uy) {
    var h = 6, w = 2.8, bx = x2 - ux * h, by = y2 - uy * h;
    return '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function down(c, x, y1, y2) { return ln(c, x, y1, x, y2 - 5) + head("fill-a head", x, y2, 0, 1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var de = MUB * v.B, df = de / HEV, dl = LAM * LAM * df / C;
      return { de: de * 1e6, df: df / 1e9, dl: dl * 1e12, ppm: dl / LAM * 1e6, say: v.B > 0 ? "split" : "zero" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = SL * v.B, k, d, i;
      // the levels without a field, on the left
      [[UP, "2"], [LOW, "1"]].forEach(function (L) {
        out.push(ln("line", 34, L[0], 64, L[0]), tx("lab", 30, L[0] + 4, it("l") + " = " + L[1], "end"));
      });
      out.push(tx("num", 47, 16, vi ? "không có" : "no field"));
      if (vi) out.push(tx("num", 47, 28, "từ trường"));
      out.push(tx("num", (X0 + XE) / 2, 16, (vi ? "trong từ trường " : "in the field ") + it("B")));
      // the sublevels, with the change of m_l marked by the arrows
      for (k = -2; k <= 2; k++) {
        out.push(ln("muted", 64, UP, X0, UP - k * s), ln("line", X0, UP - k * s, XE, UP - k * s));
      }
      for (k = -1; k <= 1; k++) {
        out.push(ln("muted", 64, LOW, X0, LOW - k * s), ln("line", X0, LOW - k * s, XE, LOW - k * s));
      }
      if (s >= 8.8) {
        for (k = -2; k <= 2; k++) out.push(tx("num", XE + 4, UP - k * s + 3, t.num(k, 0), "start"));
        for (k = -1; k <= 1; k++) out.push(tx("num", XE + 4, LOW - k * s + 3, t.num(k, 0), "start"));
        out.push(tx("lab", XE + 4, UP - 2 * s - 10, it("m") + sub("l"), "start"));
      }
      // nine arrows: for d = +1, 0, -1 (upper m_l minus lower m_l), one for each lower sublevel
      [1, 0, -1].forEach(function (dd, g) {
        for (i = 0; i < 3; i++) {
          var ml = i - 1, mu = ml + dd, x = X0 + 14 + g * 44 + i * 9;
          out.push(down(dd === 0 ? "path" : "alt", x, UP - mu * s, LOW - ml * s));
        }
      });
      // the spectrum on the right: three lines, d = +1 at the shorter wavelength
      out.push(ln("axis", 262, AY, 404, AY) + head("fill-ink head", 410, AY, 1, 0));
      out.push(tx("lab", 410, AY - 8, it("λ"), "end"));
      [[1, "+1"], [0, "0"], [-1, "−1"]].forEach(function (L) {
        var x = CX - L[0] * SP * v.B;
        out.push(ln("path", x, AY, x, AY - 74));
        if (SP * v.B >= 12 || L[0] === 0) out.push(tx("num", x, AY + 13, L[1]));
      });
      out.push(tx("num", CX, AY - 84, t.num(LAM * 1e9, 3) + " nm"));
      out.push(tx("lab a", 262, 40, it("Δλ") + " = " + t.num(m.dl, 2) + " pm", "start"));
      out.push(tx("lab", 262, 56, it("Δf") + " = " + t.num(m.df, 2) + " GHz", "start"));
      return out.join("");
    },
  };
})());
