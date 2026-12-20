/* E1, chapter 5, fig:cap-molecules and est:cap-alignment. (a) A non-polar molecule: a nucleus in a cloud of
   electrons, with no field and in the field E. The field moves the cloud against E and the nucleus along it, by a
   shift in proportion to E: 0.12 units each at 1 MV/m, as in figs/E1/e1-05-molecules.py, where the shift is drawn
   about ten times too large. (b) Nine polar molecules at the fixed angles of the still program, with no field and in
   the field. The still program turns each angle to 0.55 of its value; here the factor is 0.55^(x/x1), where
   x = pE/(k_B T) and x1 is its value at 1 MV/m and 293 K, so the drawn turn grows with E and falls as T rises. The
   drawn turn stays a cartoon: the readout gives the real one. Water has p = 6.2e-30 C m and k_B = 1.380649e-23 J/K
   (est:cap-alignment); the mean of cos(theta) over the thermal motion is the Langevin function
   L(x) = coth(x) - 1/x, about x/3 for a small x. */
phbFigure("molecules-align", (function () {
  var P = 6.2e-30, KB = 1.380649e-23, ANGLES = [20, 160, -110, 75, -35, 200, 120, -70, 250], TURN = 0.55;
  var X1 = P * 1e6 / (KB * 293);
  var S = 34, W = 400, H = 146, XO = 28, YO = 99;         // the view of the still picture, x from -0.4 to 10.4
  function X(x) { return XO + S * x; }
  function Y(y) { return YO - S * y; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2, h, w) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    h = h || 6; w = w || 3.2;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function bold(s) { return '<tspan class="it" font-weight="700">' + s + "</tspan>"; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function wrap(a) { return ((a + 180) % 360 + 360) % 360 - 180; }
  function langevin(x) {
    return x < 1e-2 ? x / 3 - x * x * x / 45 + 2 * Math.pow(x, 5) / 945 : 1 / Math.tanh(x) - 1 / x;
  }
  // a polar molecule: the arrow of its moment at the angle a (degrees), centred at (x, y) of the drawing
  function dipole(x, y, a) {
    var L = 0.36, ux = Math.cos(a * Math.PI / 180), uy = Math.sin(a * Math.PI / 180);
    return arrow("vel", X(x - L * ux), Y(y - L * uy), X(x + L * ux), Y(y + L * uy), 5, 2.6);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var E = v.E * 1e6, x = P * E / (KB * v.T);
      return { E: v.E, T: v.T, pE: P * E * 1e24, kT: KB * v.T * 1e21, ratio: E > 0 ? KB * v.T / (P * E) : null,
        avg: langevin(x) * 1e4, say: E > 0 ? "field" : "nofield" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var vi = t.lang === "vi", nofield = vi ? "không có điện trường" : "no field", inf = vi ? "trong điện trường" : "in a field";
      var x = P * v.E * 1e6 / (KB * v.T), fac = Math.pow(TURN, x / X1), s = 0.12 * v.E;
      // (a) the non-polar molecule
      out.push(circ("soft", X(0.9), Y(0.8), S * 0.42), circ("dot-a", X(0.9), Y(0.8), 2.6));
      out.push(circ("soft", X(3.0 - s), Y(0.8), S * 0.42), circ("dot-a", X(3.0 + s), Y(0.8), 2.6));
      if (v.E > 0) {
        out.push(arrow("vel", X(2.95), Y(0.8), X(2.95 + 0.5 * v.E), Y(0.8), 5, 2.6));
        out.push(tx("lab", X(2.95 + 0.25 * v.E), Y(0.8) - 6, bold("p")));
        out.push(arrow("vel", X(2.4), Y(1.75), X(3.6), Y(1.75), 5, 2.6), tx("lab", X(3.6) + 4, Y(1.75) + 4, bold("E"), "start"));
      }
      if (!(v.E > 0)) out.push(tx("num", X(1.95), Y(-0.35) + 4, nofield));     // one name for each panel with no field
      else if (vi) {     // two lines, so that the names of (a) stay clear of each other
        out.push(tx("num", X(0.9), Y(-0.35), "không có"), tx("num", X(0.9), Y(-0.35) + 11, "điện trường"),
          tx("num", X(3.0), Y(-0.35), "trong"), tx("num", X(3.0), Y(-0.35) + 11, "điện trường"));
      } else out.push(tx("num", X(0.9), Y(-0.35) + 4, nofield), tx("num", X(3.0), Y(-0.35) + 4, inf));
      out.push(tx("lab", X(-0.3), Y(2.25) + 4, "(a)", "start"), tx("lab", X(4.6), Y(2.25) + 4, "(b)", "start"));
      // (b) the polar molecules
      var grid = [], gy = [1.4, 0.75, 0.1], gx = [0, 0.85, 1.7];
      gy.forEach(function (y) { gx.forEach(function (xx) { grid.push([xx, y]); }); });
      for (k = 0; k < 9; k++) {
        out.push(dipole(5.2 + grid[k][0], grid[k][1], ANGLES[k]));
        out.push(dipole(8.3 + grid[k][0], grid[k][1], fac * wrap(ANGLES[k])));
      }
      if (!(v.E > 0)) out.push(tx("num", X(7.6), Y(-0.6) + 4, nofield));
      else out.push(tx("num", X(6.05), Y(-0.6) + 4, nofield), tx("num", X(9.15), Y(-0.6) + 4, inf));
      if (v.E > 0) {
        out.push(arrow("vel", X(8.4), Y(2.05), X(9.9), Y(2.05), 5, 2.6), tx("lab", X(9.9) + 4, Y(2.05) + 4, bold("E"), "start"));
      }
      out.push(tx("num", X(1.95), Y(-0.75) + 12, it("E") + " = " + t.num(v.E, 1) + " MV/m, " + it("T") + " = " + t.num(v.T, 0) + " K"));
      return out.join("");
    },
  };
})());
