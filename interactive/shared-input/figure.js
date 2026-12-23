/* F2, chapter 7, fig:cov-shared-input. Two lengths read with one tape, computed from a formula, not simulated. The
   reader sets the tolerance +-a of the tape, which gives the scale factor k the standard uncertainty u(k) = a/sqrt(3),
   and the reading error u of each length. (a) For L_1 = 1.200 m and L_2 = 0.800 m, the shared part L_i u(k) along the
   bottom of a right triangle, the independent part u up its side and u(L_i) as the long side; the scale is fixed at
   40 px per mm; under it r (eq:cov-r); the covariance L_1 L_2 u^2(k) (eq:cov-shared) is a readout. (b) Fixed:
   the diameter D = 21.21 mm and the thickness H = 1.95 mm of a coin on one caliper (ex:cov-caliper), each with the
   shared part u_0 = 0.02/sqrt 3 = 0.0115 mm and the reading part 0.005/sqrt 3 = 0.0029 mm, so the two triangles are the
   same; the shared part is 0.054 percent of D and 0.59 percent of H. At a = 0.2 percent and u = 0.3 mm the figure is
   the still picture figs/F2/f2-07-shared-input.py: 1.3856 and 0.9238 mm, u = 1.4177 and 0.9713 mm, r = 0.930. */
phbFigure("shared-input", (function () {
  var W = 400, H = 240, L1 = 1200, L2 = 800;      // mm
  var OX = 46, K = 40;                            // the right angles of the triangles, px per mm
  var C0 = 0.02 / Math.sqrt(3), CR = 0.005 / Math.sqrt(3), UC = Math.hypot(C0, CR);   // (b) the caliper, mm
  var BX = 262, KC = 90 / C0;                    // (b): the right angles, px per mm
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(Math.max(0, w)) + '" height="' +
      f(Math.max(0, h)) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.max(0, v.a), ur = Math.max(0, v.ur), uk = a / 100 / Math.sqrt(3);
      var s1 = L1 * uk, s2 = L2 * uk, u1 = Math.sqrt(s1 * s1 + ur * ur), u2 = Math.sqrt(s2 * s2 + ur * ur);
      var cov = s1 * s2, r = u1 > 0 && u2 > 0 ? Math.min(1, cov / (u1 * u2)) : 0;
      var share1 = u1 > 0 ? 100 * s1 * s1 / (u1 * u1) : 0, share2 = u2 > 0 ? 100 * s2 * s2 / (u2 * u2) : 0;
      var say = u1 === 0 ? "zero" : a === 0 ? "independent" : ur === 0 ? "one" : r >= 0.5 ? "shared" : "apart";
      return { s1: s1, s2: s2, u1: u1, u2: u2, cov: cov, r: r, share1: share1, share2: share2, ur: ur, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(tx("lab", 8, 16, "(a) " + (vi ? "Hai chiều dài, một thước dây" : "Two lengths, one tape"), "start"));
      [[1, m.s1, 96, "1,200 m", "1.200 m"], [2, m.s2, 190, "0,800 m", "0.800 m"]].forEach(function (row) {
        var a = K * row[1], b = K * m.ur, y = row[2], u = row[0] === 1 ? m.u1 : m.u2;
        out.push(tx("lab", 8, y - 62, it("L") + sb(String(row[0])) + " = " + (vi ? row[3] : row[4]), "start"));
        if (a > 0) out.push(ln("path", OX, y, OX + a, y));
        if (b > 0) out.push(ln("line", OX, y, OX, y - b));
        if (a > 0 && b > 0) {
          out.push(ln("alt", OX + a, y, OX, y - b));
          out.push('<path class="muted" d="M' + f(OX + 5) + "," + f(y) + " L" + f(OX + 5) + "," + f(y - 5) + " L" +
            f(OX) + "," + f(y - 5) + '"/>');
        }
        out.push(tx("num", OX + Math.max(a, 60) / 2, y + 14, (vi ? "chung " : "shared ") + t.num(row[1], 4), "middle"));
        if (b > 0) out.push(tx("num", OX - 4, y - b / 2 + 4, t.num(m.ur, 2), "end"));
        if (u > 0) out.push(tx("num", OX + 3, y - b - 5, it("u") + " = " + t.num(u, 4), "start"));
      });
      out.push(ln("axis", OX, 222, OX + K, 222), ln("tick", OX, 218, OX, 226), ln("tick", OX + K, 218, OX + K, 226));
      out.push(tx("num", OX + K + 6, 226, "1 mm", "start"));
      out.push(tx("lab a", OX + K + 50, 226, it("r") + " = " + t.num(m.r, 3), "start"));
      // (b) the coin on one caliper, fixed: the same triangle for D and H
      out.push(tx("lab", BX - 14, 16, "(b) " + (vi ? "Một thước cặp, cố định" : "One caliper, fixed"),
        "start"));
      [["D", 96, "21,21 mm", "21.21 mm", C0 / 21.21, 3], ["H", 190, "1,95 mm", "1.95 mm", C0 / 1.95, 2]].forEach(function (row) {
        var a = KC * C0, b = KC * CR, y = row[1];
        out.push(tx("lab", BX - 14, y - 62, it(row[0]) + " = " + (vi ? row[2] : row[3]), "start"));
        out.push(ln("path", BX, y, BX + a, y), ln("line", BX, y, BX, y - b), ln("alt", BX + a, y, BX, y - b));
        out.push('<path class="muted" d="M' + f(BX + 5) + "," + f(y) + " L" + f(BX + 5) + "," + f(y - 5) + " L" +
          f(BX) + "," + f(y - 5) + '"/>');
        out.push(tx("num", BX + a / 2, y + 14, (vi ? "chung " : "shared ") + t.num(C0, 4), "middle"));
        out.push(tx("num", BX - 4, y - b / 2 + 4, t.num(CR, 4), "end"));
        out.push(tx("num", BX + 3, y - b - 5, it("u") + " = " + t.num(UC, 4), "start"));
        out.push(tx("num", BX - 14, y - 48, (vi ? "phần chung: " : "shared part: ") + t.num(100 * row[4], row[5]) +
          " % " + (vi ? "của " : "of ") + it(row[0]), "start"));
      });
      return out.join("");
    },
  };
})());
