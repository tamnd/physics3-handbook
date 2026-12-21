/* M1, chapter 12, fig:effective-potential. The effective potential energy U_eff(r) = L^2/(2 m r^2) - G M m / r of
   figs/M1/m1-12-effective-potential.py, in the units G M m = 1 and m = 1, so U_eff = L^2/(2 r^2) - 1/r, with the least
   value E_min = -1/(2 L^2) at r0 = L^2. The reader sets L and the energy E. The turning points solve
   E r^2 + r - L^2/2 = 0, and the orbit is the conic r = p/(1 + e cos theta) with p = L^2 and e = sqrt(1 + 2 E L^2).
   Left: U_eff, its two parts (dashed), the bottom E_min and the line E. Right: the orbit around the centre, 20 px for
   each unit of r. An energy below E_min has no orbit: the line stays at E_min. The still picture has L = 1 and the
   levels 0.3, 0, -0.3 and -1/2; the start values are L = 1 and E = -0.3, its ellipse. */
phbFigure("effective-potential", (function () {
  var W = 360, H = 200, L0 = 30, R0 = 200, T = 14, B = 186, RMAX = 5.2, ULO = -1.1, UHI = 0.8;
  var FX = 296, FY = 92, S = 20, BOX = [214, 4, 356, 180];

  function X(r) { return L0 + r / RMAX * (R0 - L0); }
  function Y(u) { return B - (u - ULO) / (UHI - ULO) * (B - T); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200a</tspan>'; }
  // a function of r drawn from r0 to RMAX, only where it is inside the plot
  function graph(fn, r0, cls) {
    var pts = [];
    for (var i = 0; i <= 400; i++) {
      var r = r0 + (RMAX - r0) * i / 400, u = fn(r);
      if (u <= UHI && u >= ULO) { pts.push(f(X(r)) + "," + f(Y(u))); }
    }
    return '<polyline class="' + cls + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var L2 = v.L * v.L, emin = -1 / (2 * L2), E = Math.max(v.E, emin);
      var m = { L: v.L, E: E, eb: Math.abs(E), eminb: -emin, r0: L2 };
      m.ecc = Math.sqrt(Math.max(0, 1 + 2 * E * L2));
      m.rp = L2 / (1 + m.ecc);
      m.ra = null;
      if (v.E <= emin) { m.ecc = 0; m.rp = m.ra = L2; m.say = v.E < emin ? "floor" : "circle"; return m; }
      if (Math.abs(E) < 1e-9) { m.ecc = 1; m.rp = L2 / 2; m.say = "parabola"; return m; }
      if (E > 0) { m.say = "hyperbola"; return m; }
      m.ra = L2 / (1 - m.ecc);
      m.say = "ellipse";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], L2 = v.L * v.L;
      var ue = function (r) { return L2 / (2 * r * r) - 1 / r; };
      out.push(ln("axis", L0, Y(0), R0 + 4, Y(0)), ln("axis", L0, B, L0, T - 6));
      out.push(tx("lab", R0 + 6, Y(0) + 4, it("r"), "start"));
      out.push(tx("lab", L0 + 5, T - 2, it("U"), "start"));
      out.push(graph(function (r) { return L2 / (2 * r * r); }, 0.2, "alt"));
      out.push(graph(function (r) { return -1 / r; }, 1.02, "alt"));   // stops above the bottom, clear of r_a
      out.push(graph(ue, 0.2, "path"));
      // the labels of the two parts and of the sum, off the curves at every L
      var rb = v.L / Math.sqrt(1.2);
      out.push(tx("lab", X(rb) + 6, Y(0.6) + 4, it("L") + sup("2") + "/2" + it("mr") + sup("2"), "start"));
      out.push(tx("lab", X(1.25) + 5, Y(-0.8) + 12, "\u2212" + it("GMm") + "/" + it("r"), "start"));
      out.push(tx("lab a", X(4.2), Y(ue(4.2)) - 7, it("U") + sub("eff")));
      // the bottom of the well, at r0 = L^2
      var r0 = L2, emin = -1 / (2 * L2);
      out.push(ln("ref", X(r0), Y(emin), X(r0), Y(0)));
      out.push('<circle class="dot" cx="' + f(X(r0)) + '" cy="' + f(Y(emin)) + '" r="2.4"/>');
      out.push(tx("num", X(r0), Y(0) - 4, it("r") + sub("0")));
      // the line E over the allowed range of r, with its turning points
      var ye = Y(m.E), rEnd = m.ra === null ? RMAX : Math.min(m.ra, RMAX);
      out.push(ln("vel", X(m.rp), ye, X(rEnd), ye));
      if (m.ra !== null && m.ra < RMAX) { out.push(ln("ref", X(m.ra), ye, X(RMAX), ye)); }
      out.push(tx("lab", X(RMAX) + 4, ye + 4, it("E"), "start"));
      // the names under the line: r_p to the left of its dot when there is room before the U axis, else to the
      // right of it; when r_a is close as well, both names centred under their dots, apart
      var xp = X(m.rp), xa = m.ra === null ? null : X(m.ra), near = xa !== null && xa - xp < 30;
      var pp = xp - 16 >= L0 + 2 ? [xp - 4, "end"] : near ? [Math.max(xp - 5, L0 + 8), "middle"] : [xp + 6, "start"];
      [[m.rp, "p"].concat(pp), [m.ra, "a"].concat(near ? [xa + 7, "middle"] : [xa + 4, "start"])].forEach(function (q) {
        if (q[0] !== null && q[0] <= RMAX && m.say !== "circle" && m.say !== "floor") {
          out.push('<circle class="dot-a" cx="' + f(X(q[0])) + '" cy="' + f(ye) + '" r="3"/>');
          out.push(tx("lab", q[2], ye + 14, it("r") + sub(q[1]), q[3]));
        }
      });
      // the orbit, the periapsis to the right of the centre, in runs of points inside its box
      out.push('<rect class="muted" x="' + BOX[0] + '" y="' + BOX[1] + '" width="' + (BOX[2] - BOX[0]) + '" height="' +
        (BOX[3] - BOX[1]) + '"/>');
      var runs = [[]], n = 720, lim = m.ecc < 1 ? Math.PI : Math.acos(-1 / m.ecc) - 1e-4;
      for (var i = 0; i <= n; i++) {
        var th = -lim + 2 * lim * i / n, r = L2 / (1 + m.ecc * Math.cos(th));
        var x = FX + S * r * Math.cos(th), y = FY - S * r * Math.sin(th);
        if (r > 0 && x >= BOX[0] && x <= BOX[2] && y >= BOX[1] && y <= BOX[3]) {
          runs[runs.length - 1].push(f(x) + "," + f(y));
        } else if (runs[runs.length - 1].length) { runs.push([]); }
      }
      runs.forEach(function (p) {
        if (p.length > 1) { out.push('<polyline class="path" points="' + p.join(" ") + '"/>'); }
      });
      out.push('<circle class="dot" cx="' + FX + '" cy="' + FY + '" r="3.2"/>');
      out.push('<circle class="dot-a" cx="' + f(FX + S * m.rp) + '" cy="' + FY + '" r="3"/>');
      out.push(tx("num", (BOX[0] + BOX[2]) / 2, BOX[3] + 14, t.lang === "vi" ? "quỹ đạo" : "the orbit"));
      return out.join("");
    },
  };
})());
