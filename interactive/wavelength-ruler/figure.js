/* Q1, chapter 11, fig:dbw-wavelength-momentum. De Broglie's wavelength lambda = h/(m v) (eq:dbw-de-broglie) on a
   logarithmic ruler. You pick a body (1 an electron, 2 a neutron, 3 a molecule of C60 of 720.66 u, as in
   sec:dbw-neutrons-molecules, 4 a baseball of 0.145 kg, as in sec:dbw-de-broglie) and its speed, as log10 of v in
   m/s from 0 to 7. The ruler runs from 1e-40 m to 1 m, 9.5 px per power of ten, beside the size of a nucleus, about
   1e-14 m, the spacing of atoms, about 1e-10 m, and green light, 5e-7 m. The formula is the slow one: at 1e7 m/s an
   electron has v/c = 0.033 and the wavelength is 0.06 percent too long. The figure calls a wavelength seen when it is
   at least 5e-14 m, about the wavelength of the molecules of 25 000 u of fein2019. The constants are the CODATA 2022
   values: h = 6.62607015e-34 J s, m_e = 9.1093837139e-31 kg, m_n = 1.67492750056e-27 kg, u = 1.66053906892e-27 kg. */
phbFigure("wavelength-ruler", (function () {
  var H6 = 6.62607015e-34, MASS = [0, 9.1093837139e-31, 1.67492750056e-27, 720.66 * 1.66053906892e-27, 0.145];
  var W = 420, H = 200, X0 = 20, X1 = 400, LO = -40, HI = 0, Y = 120;
  var NAME = { en: ["", "electron", "neutron", "C60 molecule", "baseball"],
    vi: ["", "electron", "neutron", "phân tử C60", "quả bóng chày"] };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200b</tspan>'; }
  function X(e) { return X0 + (e - LO) / (HI - LO) * (X1 - X0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var speed = Math.pow(10, v.lg), lam = H6 / (MASS[v.kind] * speed);
      return { v: speed, lam: lam, lgl: Math.log10(lam), say: lam >= 5e-14 ? "seen" : "hidden" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var e, ex = Math.floor(m.lgl), man = m.lam / Math.pow(10, ex), xl = X(m.lgl);
      if (man >= 9.995) { man /= 10; ex += 1; }
      // the ruler, with a tick at every power of ten and numbers at every tenth power
      out.push(ln("axis", X0, Y, X1, Y));
      for (e = LO; e <= HI; e += 1) {
        out.push(ln("axis", X(e), Y, X(e), Y + (e % 10 === 0 ? 7 : 3)));
        if (e % 10 === 0) out.push(tx("num", X(e), Y + 22, "10" + sup(t.num(e, 0))));
      }
      out.push(tx("num", X1, Y + 40, vi ? "bước sóng (m)" : "wavelength (m)", "end"));
      // the wavelength of the body
      out.push(ln("path", xl, 40, xl, Y - 7) + '<polygon class="fill-a head" points="' + f(xl) + "," + f(Y - 1) +
        " " + f(xl - 3) + "," + f(Y - 8) + " " + f(xl + 3) + "," + f(Y - 8) + '"/>');
      // the sizes to compare with, over the arrow: the white edge of the letters keeps the names clear of it
      [[-14, vi ? "hạt nhân" : "nucleus", 74], [-10, vi ? "nguyên tử" : "atoms", 92], [Math.log10(5e-7),
        vi ? "ánh sáng lục" : "green light", 74]].forEach(function (s) {
        out.push(ln("line", X(s[0]), s[2] + 4, X(s[0]), Y), tx("lab", X(s[0]), s[2], s[1]));
      });
      out.push(tx("lab a", Math.min(Math.max(xl, 110), 310), 32, NAME[vi ? "vi" : "en"][v.kind] + ": " + it("λ") +
        " = " + t.num(man, 2) + " × 10" + sup(t.num(ex, 0)) + " m"));
      out.push(tx("lab", X0, 180, it("v") + " = " + t.num(m.v, m.v < 10 ? 2 : 0) + " m/s", "start"));
      return out.join("");
    },
  };
})());
