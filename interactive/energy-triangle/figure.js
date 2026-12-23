/* Q1, chapter 2, fig:fst-triangle. The energy-momentum relation E^2 = (pc)^2 + (mc^2)^2, eq:fst-energy-momentum, as
   a right triangle with the sides pc and mc^2 and the third side E, to one scale (MeV). The reader sets pc, and a
   second control sets the rest energy to that of the electron, 0.511 MeV, or to zero. Below the triangle the side E
   is laid along the line of pc, so that the gap E - pc is seen: it shrinks as pc grows. With m = 0 the triangle
   closes to a line, E = pc. The start value pc = 1.42 MeV is the middle triangle of the still picture
   figs/Q1/q1-02-triangle.py, the electron of K = 1 MeV. */
phbFigure("energy-triangle", (function () {
  var MC2 = 0.51099895069, W = 400, H = 150, OX = 48, OY = 80, S = 52;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  var MCC = it("mc") + '<tspan class="sup" dy="-4">2</tspan><tspan dy="4">\u200b</tspan>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mc2 = v.e === 1 ? MC2 : 0, E = Math.hypot(v.pc, mc2);
      var say = v.e === 1 ? (v.pc === 0 ? "rest" : "electron") : (v.pc === 0 ? "none" : "photon");
      return { E: E, K: E - mc2, gap: E - v.pc, beta: E > 0 ? v.pc / E : 1, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var mc2 = v.e === 1 ? MC2 : 0, X = OX + S * v.pc, Y = OY - S * mc2, XE = OX + S * m.E, YE = OY + 18, k;
      var YS = OY + 42;                                         // the scale in MeV
      out.push(ln("axis", OX, YS, OX + S * 6, YS));
      for (k = 0; k <= 6; k++) {
        out.push(ln("tick", OX + S * k, YS, OX + S * k, YS + 3), tx("num", OX + S * k, YS + 14, String(k)));
      }
      out.push(tx("num", OX + S * 6 + 6, YS + 4, "MeV", "start"));
      if (m.E > 0) {
        if (mc2 > 0 && v.pc > 0) {
          out.push('<polygon class="soft" points="' + f(OX) + "," + f(OY) + " " + f(X) + "," + f(OY) + " " +
            f(OX) + "," + f(Y) + '"/>');
          out.push('<polyline class="muted" points="' + f(OX + 6) + "," + f(OY) + " " + f(OX + 6) + "," + f(OY - 6) +
            " " + f(OX) + "," + f(OY - 6) + '"/>');
          out.push(ln("line", X, OY, OX, Y));
          out.push(tx("lab", OX + S * v.pc / 2 + 4, OY - S * mc2 / 2 - 5, it("E"), "start"));
        }
        if (mc2 > 0) out.push(ln("line", OX, OY, OX, Y), tx("lab", OX - 26, OY - S * mc2 / 2 + 4, MCC, "start"));
        if (v.pc > 0) {
          out.push(ln("path", OX, OY, X, OY), tx("lab a", X + 5, OY + 4, it("pc"), "start"));
          out.push(ln("ref", X, OY, X, YE));
        }
        // the side E laid along the line of pc
        out.push(ln("line", OX, YE, XE, YE), ln("line", OX, YE - 4, OX, YE + 4), ln("line", XE, YE - 4, XE, YE + 4));
        out.push(tx("lab", XE + 5, YE + 4, it("E"), "start"));
      } else {
        out.push(tx("num", OX + 4, OY - 8, vi ? "không có hạt" : "no particle", "start"));
      }
      out.push(tx("lab", 8, 18, mc2 > 0 ? "electron, " + MCC + " = " + t.num(MC2, 3) + " MeV" : it("m") + " = 0",
        "start"));
      return out.join("");
    },
  };
})());
