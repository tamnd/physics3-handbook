/* Q2, chapter 1, fig:wfn-flow. The density of a free Gaussian packet of an electron (1.0 eV, width 1 nm at the start)
   at the time t of the reader, with the marks at 3 nm and at x2. P is the probability between the marks and j1, j2 are
   the currents there, j = rho (v + (x - v t) s^2 t/(tau^2 sigma^2)), eq:wfn-current-phase for this packet. net =
   j1 - j2 is the change of P in a femtosecond, eq:wfn-continuity. Same numbers as figs/Q2/_q2_01b.py. */
phbFigure("wfn-current", (function () {
  var HM = 1.054571817e-34 / 9.1093837139e-31 * 1e3;                                // hbar/m in nm^2/fs
  var K0 = Math.sqrt(2 * 9.1093837139e-31 * 1.602176634e-19) / 1.054571817e-34 * 1e-9, V = HM * K0, TAU = 2 / HM;
  var W = 400, H = 230, X0 = 20, X1 = 380, Y0 = 190, Y1 = 34, A = -3, B = 15, TOP = 0.45, M1 = 3;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function head(c, x2, y2, ux, uy) {
    var h = 7, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arrow(c, hc, x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux, uy;
    if (n < 8) return n < 1 ? "" : ln(c, x1, y1, x2, y2);
    ux = (x2 - x1) / n; uy = (y2 - y1) / n;
    return ln(c, x1, y1, x2 - 6 * ux, y2 - 6 * uy) + head(hc, x2, y2, ux, uy);
  }

  function sig(t) { return Math.sqrt(1 + t * t / (TAU * TAU)); }
  function rho(x, t) {
    var z = (x - V * t) / sig(t);
    return Math.exp(-z * z / 2) / (sig(t) * Math.sqrt(2 * Math.PI));
  }
  function cur(x, t) { return rho(x, t) * (V + (x - V * t) * t / (TAU * TAU * sig(t) * sig(t))); }
  function area(a, b, t) {                                                          // Simpson, 200 steps
    var n = 200, h = (b - a) / n, s = rho(a, t) + rho(b, t);
    for (var k = 1; k < n; k++) s += (k % 2 ? 4 : 2) * rho(a + k * h, t);
    return s * h / 3;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = area(M1, v.x2, v.t), a = cur(M1, v.t), b = cur(v.x2, v.t), d = a - b;
      return { p: p, j1: a, j2: b, net: d,
        say: a < 0.005 && b < 0.005 ? (p < 0.5 ? "none" : "inside") : d > 0.01 ? "in" : d < -0.01 ? "out" : "even" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x, d;
      function sx(q) { return X0 + (X1 - X0) * (q - A) / (B - A); }
      function sy(q) { return Y0 - (Y0 - Y1) * q / TOP; }
      d = "M" + f(sx(M1)) + " " + f(Y0);
      for (x = M1; x < v.x2 + 1e-9; x += 0.05) d += "L" + f(sx(x)) + " " + f(sy(rho(x, v.t)));
      out.push('<path class="soft" d="' + d + "L" + f(sx(v.x2)) + " " + f(Y0) + 'Z"/>');
      [0, 3, 6, 9, 12].forEach(function (q) {
        out.push(ln("tick", sx(q), Y0, sx(q), Y0 + 4), tx("num", sx(q), Y0 + 16, t.num(q, 0)));
      });
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), tx("lab", X1 + 8, Y0 + 30, it("x") + " (nm)", "end"));
      d = "";
      for (x = A; x <= B + 1e-9; x += 0.1) d += (d ? "L" : "M") + f(sx(x)) + " " + f(sy(rho(x, v.t)));
      out.push('<path class="path" d="' + d + '"/>');
      [[M1, m.j1, "end", -5], [v.x2, m.j2, "start", 5]].forEach(function (q, k) {
        out.push(ln("ref", sx(q[0]), Y0, sx(q[0]), Y1 - 8));
        out.push(tx("lab", sx(q[0]) + q[3], Y1 - 12, it("j") + '<tspan class="sub" dx="1.5" dy="3">' + (k + 1) + "</tspan>",
          q[2]));
        if (q[1] > 0.005) out.push(arrow("line", "fill-ink head", sx(q[0]), Y1 + 2, sx(q[0]) + 260 * q[1], Y1 + 2));
      });
      return out.join("");
    },
  };
})());
