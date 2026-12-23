/* F2, chapter 7, fig:cov-matrix. The uncertainty matrix of the lengths ell and d of the pendulum of Chapter 5 and the
   ellipse of their errors, computed from a formula: V11 = u(ell)^2, V22 = u(d)^2 and V12 = r u(ell) u(d), in mm^2.
   (a) The matrix as a grid of two by two cells; in each a square of area in proportion to |V_ij| / max V (accent when
   positive, grey when negative). (b) The ellipse x = u(ell) cos t, y = u(d) (r cos t + sqrt(1 - r^2) sin t) on axes
   from -3 to 3 mm, with dashed lines of constant L = ell + d at x + y = +-u(L), u(L) = sqrt(V11 + V22 + 2 V12); the
   ellipse touches both. u_c(g)^2 = REST + 1e-6 (c_ell^2 V11 + 2 c_ell c_d V12 + c_d^2 V22) in m^2/s^4, where REST is
   the sum of the other five squared terms of Chapter 5 and c_ell, c_d are the sensitivity coefficients of
   figs/F2/_f2_07.py. At the start the figure is the still picture figs/F2/f2-07-matrix.py. */
phbFigure("uncertainty-matrix", (function () {
  var W = 400, H = 240;
  var CL = 12.161323743598018, CD = 12.161323752479802, REST = 7.672788605645608e-05;   // s^-2, m^2/s^4
  var GX = 30, GY = 44, CS = 66;                    // panel (a): the grid's corner and cell size
  var PX = 290, PY = 124, S = 28;                   // panel (b): the centre and px per mm, -3..3 mm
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
  function uc(a, b, c) { return Math.sqrt(Math.max(0, REST + 1e-6 * (CL * CL * a + 2 * CL * CD * b + CD * CD * c))); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.max(-1, Math.min(1, v.r)), a = Math.max(0, v.uell), b = Math.max(0, v.ud);
      var v11 = a * a, v22 = b * b, v12 = r * a * b, u0 = uc(v11, 0, v22), u = uc(v11, v12, v22);
      return {
        r: r, uell: a, ud: b, v11: v11, v12: v12, v22: v22,
        uL: Math.sqrt(Math.max(0, v11 + v22 + 2 * v12)), ucg: u, ucg0: u0, rise: u0 > 0 ? 100 * (u / u0 - 1) : 0,
        say: a === 0 || b === 0 ? "one" : Math.abs(r) === 1 ? "line" : r === 0 ? "zero" : r > 0 ? "positive" :
          "negative",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, ii, jj, p = [];
      // (a) the matrix
      out.push(tx("lab", 8, 14, (vi ? "(a) Ma trận " : "(a) The matrix ") + it("V") + ", mm²", "start"));
      var big = Math.max(m.v11, m.v22, Math.abs(m.v12)), V = [[m.v11, m.v12], [m.v12, m.v22]], nm = [it("ℓ"), it("d")];
      for (ii = 0; ii < 2; ii++) {
        out.push(tx("num", GX + CS * ii + CS / 2, GY - 6, nm[ii]), tx("num", GX - 8, GY + CS * ii + CS / 2 + 3, nm[ii], "end"));
        for (jj = 0; jj < 2; jj++) {
          var x = GX + CS * jj, y = GY + CS * ii, q = big > 0 ? Math.sqrt(Math.abs(V[ii][jj]) / big) : 0, s = (CS - 6) * q;
          out.push(rect("muted", x, y, CS, CS));
          out.push(rect(V[ii][jj] >= 0 ? "fill-a" : "fill-soft", x + CS / 2 - s / 2, y + CS / 2 - s / 2, s, s));
          out.push(tx("lab", x + CS / 2, y + CS / 2 + 4, t.num(V[ii][jj], 3)));
        }
      }
      out.push(tx("num", GX, GY + 2 * CS + 18, it("r") + " = " + t.num(m.r, 4), "start"));
      out.push(tx("num", GX, GY + 2 * CS + 34, it("u") + "(" + it("L") + ") = " + t.num(m.uL, 3) + " mm", "start"));
      out.push(tx("lab a", GX, GY + 2 * CS + 52, it("u") + sb("c") + "(" + it("g") + ") = " + t.num(m.ucg, 6) +
        " m/s²", "start"));
      // (b) the ellipse of the errors, mm
      var x0 = PX - 3 * S, x1 = PX + 3 * S, y0 = PY + 3 * S, y1 = PY - 3 * S;
      out.push(tx("lab", x0 - 18, 14, vi ? "(b) Elip của sai số, mm" : "(b) The ellipse of the errors, mm", "start"));
      out.push(rect("muted", x0, y1, x1 - x0, y0 - y1), ln("grid", x0, PY, x1, PY), ln("grid", PX, y0, PX, y1));
      [-3, 0, 3].forEach(function (k) {
        out.push(ln("tick", PX + k * S, y0, PX + k * S, y0 + 4), tx("num", PX + k * S, y0 + 14, t.num(k, 0)));
        out.push(ln("tick", x0 - 4, PY - k * S, x0, PY - k * S), tx("num", x0 - 6, PY - k * S + 3, t.num(k, 0), "end"));
      });
      out.push(tx("num", x1, y0 + 26, (vi ? "sai số của " : "error of ") + it("ℓ"), "end"));
      out.push(tx("num", x0, y1 - 6, (vi ? "sai số của " : "error of ") + it("d"), "start"));
      [m.uL, -m.uL].forEach(function (c) {         // x + y = c inside the box
        var xa = Math.max(-3, c - 3), xb = Math.min(3, c + 3);
        if (xa <= xb) out.push(ln("ref", PX + S * xa, PY - S * (c - xa), PX + S * xb, PY - S * (c - xb)));
      });
      var c = Math.sqrt(Math.max(0, 1 - m.r * m.r));
      for (i = 0; i <= 120; i++) {
        var a = 2 * Math.PI * i / 120;
        p.push((i ? "L" : "M") + f(PX + S * m.uell * Math.cos(a)) + "," +
          f(PY - S * m.ud * (m.r * Math.cos(a) + c * Math.sin(a))));
      }
      out.push('<path class="path" d="' + p.join(" ") + '"/>');
      var lx = PX + S * (m.uL - 3) + 16, lab = it("L") + " + " + it("u") + "(" + it("L") + ")";   // by the upper line
      out.push(lx <= x1 - 52 ? tx("num", lx, y1 + 11, lab, "start") : tx("num", x1 - 4, PY - S * (m.uL - 3) + 14, lab, "end"));
      return out.join("");
    },
  };
})());
