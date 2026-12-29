/* Q2, chapter 12, fig:vwk-gauss. The guesses exp(-(r/s)^q) for hydrogen, with r and s in Bohr radii. The mean energy is
   T/s^2 - V/s in units of the Rydberg energy, and T and V follow from the gamma function. e is the mean energy of the guess and
   b the lowest one with this shape q, both in eV. */
phbFigure("vwk-guess", (function () {
  var W = 440, HT = 230, ER = 13.6057, Y = 188, H = 156, X = 40, S = 160, X2 = 262, S2 = 160;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function gam(z) {
    var p = 1;
    while (z < 9) { p *= z; z += 1; }
    return Math.sqrt(2 * Math.PI / z) * Math.pow(z / Math.E, z) * (1 + 1 / (12 * z) + 1 / (288 * z * z) - 139 / (51840 * z * z * z)) / p;
  }
  function norm(q) { return gam(3 / q) / (q * Math.pow(2, 3 / q)); }
  function kin(q) { return q * gam(2 + 1 / q) / Math.pow(2, 2 + 1 / q) / norm(q); }
  function pot(q) { return 2 * gam(2 / q) / (q * Math.pow(2, 2 / q)) / norm(q); }
  function energy(q, s) { return ER * (kin(q) / (s * s) - pot(q) / s); }
  function curve(c, pts, top, bottom) {
    var out = [], run = [];
    pts.concat([null]).forEach(function (p) {
      if (p && p[1] >= top && p[1] <= bottom) { run.push(f(p[0]) + "," + f(p[1])); return; }
      if (run.length > 1) out.push('<polyline class="' + c + '" fill="none" points="' + run.join(" ") + '"/>');
      run = [];
    });
    return out.join("");
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var e = energy(v.q, v.s), b = -ER * pot(v.q) * pot(v.q) / (4 * kin(v.q)), best = 2 * kin(v.q) / pot(v.q);
      return { e: e, b: b, say: e - b < 0.05 ? (b < -13.6 ? "exact" : "best") : v.s < best ? "tight" : "wide" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var ge = H / 24, gp = H / 1.6, a = [], b = [], c = [], i, r, y;
      var k = 1 / Math.sqrt(4 * norm(v.q) * v.s * v.s * v.s);
      function ye(e) { return Y - ge * (e + 16); }
      for (i = 0; i <= 260; i++) { r = 0.4 + 2.6 * i / 260; a.push([X + S * r / 3, ye(energy(v.q, r))]); }
      for (i = 0; i <= 250; i++) {
        r = i / 50;
        b.push([X2 + S2 * r / 5, Y - gp * Math.exp(-r)]);
        c.push([X2 + S2 * r / 5, Y - gp * k * Math.exp(-Math.pow(r / v.s, v.q))]);
      }
      [-16, -8, 0, 8].forEach(function (q) {
        out.push(ln("grid", X, ye(q), X + S, ye(q)), tx("num", X - 5, ye(q) + 4, t.num(q, 0).replace("-", "\u2212"), "end"));
      });
      [0, 0.5, 1, 1.5].forEach(function (q) {
        y = Y - gp * q;
        out.push(ln("grid", X2, y, X2 + S2, y), tx("num", X2 - 5, y + 4, t.num(q, q % 1 ? 1 : 0), "end"));
      });
      out.push(curve("line", a, Y - H, Y), ln("path", X, ye(-ER), X + S, ye(-ER)));
      out.push(ln("axis", X, Y, X + S, Y), ln("axis", X, Y, X, Y - H), ln("axis", X2, Y, X2 + S2, Y), ln("axis", X2, Y, X2, Y - H));
      if (ye(m.e) >= Y - H) out.push('<circle class="fill-ink" cx="' + f(X + S * v.s / 3) + '" cy="' + f(ye(m.e)) + '" r="4"/>');
      out.push(tx("num", X + S - 2, ye(-ER) + 12, vi ? "mức đúng" : "the true level", "end"));
      out.push(curve("line", b, Y - H, Y), curve("path", c, Y - H, Y));
      [0, 1, 2, 3].forEach(function (q) { out.push(tx("num", X + S * q / 3, Y + 14, t.num(q, 0))); });
      [0, 1, 2, 3, 4, 5].forEach(function (q) { out.push(tx("num", X2 + S2 * q / 5, Y + 14, t.num(q, 0))); });
      out.push(tx("lab", X + S / 2, Y + 32, vi ? "độ dài s (bán kính Bohr)" : "length s (Bohr radii)"));
      out.push(tx("lab", X + S / 2, 14, vi ? "năng lượng trung bình (eV)" : "mean energy (eV)"));
      out.push(tx("lab", X2 + S2 / 2, Y + 32, vi ? "khoảng cách r (bán kính Bohr)" : "distance r (Bohr radii)"));
      out.push(tx("lab", X2 + S2 / 2, 14, vi ? "hàm sóng" : "wave function"));
      out.push(ln("line", X2 + 86, 60, X2 + 102, 60), tx("num", X2 + 107, 64, vi ? "đúng" : "true", "start"));
      out.push(ln("path", X2 + 86, 75, X2 + 102, 75), tx("num", X2 + 107, 79, vi ? "phỏng đoán" : "guess", "start"));
      return out.join("");
    },
  };
})());
