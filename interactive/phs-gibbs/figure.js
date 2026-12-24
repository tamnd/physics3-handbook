/* T1, chapter 12, fig:phs-gibbs. The chemical potential of liquid water and of its vapour against the temperature, at the
   pressure p (sec:phs-equilibrium). MU holds the chemical potential on the line of saturation, M (h_l - T s_l), from the
   rows of data/T1/nist-webbook-fluids/extract/water-saturation.csv each 5 K from 323.15 K to 403.15 K [@lemmon2026];
   between them it is read on a straight line, within 1.3 J/mol of the rows each kelvin. The liquid is drawn on the
   line, since the pressure moves it by less than 2 J/mol here. The vapour, an ideal gas, lies above or below the line
   by R T ln(p/p_s(T)) (eq:phs-mu-gas), with p_s from the equation of Wagner and Pruss [@wagner2002]. So the two cross
   where p_s(T) = p, found by halving. The faint line is the vapour at 101.325 kPa, the start value, where they cross
   at 99.97 °C; at 33.7 kPa they cross at 71.79 °C, and the vapour has moved by -3.16 kJ/mol, as in the text. */
phbFigure("phs-gibbs", (function () {
  var R = 8.314462618, TC = 647.096, PC = 22.064e6, P0 = 101.325;
  var A = [-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502], E = [1, 1.5, 3, 3.5, 4, 7.5];
  var MU = [-326.008, -392.116, -464.15, -541.679, -624.821, -713.779, -807.771, -907.015, -1011.767, -1121.356,
    -1236.058, -1355.863, -1480.733, -1611.045, -1745.389, -1885.19, -2028.681];
  var W = 380, H = 240, X0 = 52, X1 = 356, Y0 = 206, Y1 = 26, TLO = 50, THI = 130, MLO = -10, MHI = 6;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ps(t) {
    var th = 1 - t / TC, s = 0;
    for (var k = 0; k < 6; k++) s += A[k] * Math.pow(th, E[k]);
    return PC * Math.exp(TC / t * s);
  }
  function invert(g, p) {
    var lo = 250, hi = 650;
    for (var k = 0; k < 60; k++) {
      var m = (lo + hi) / 2;
      if (g(m) < p) lo = m; else hi = m;
    }
    return (lo + hi) / 2;
  }
  // the chemical potential on the line, J/mol, on a straight line between the rows
  function musat(t) {
    var x = (t - 323.15) / 5, k = Math.max(0, Math.min(15, Math.floor(x)));
    return MU[k] + (x - k) * (MU[k + 1] - MU[k]);
  }
  // the vapour at p kPa, kJ/mol
  function vap(t, p) { return (musat(t) + R * t * Math.log(p * 1000 / ps(t))) / 1000; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = invert(ps, v.p * 1000);
      return { tb: t - 273.15, dmu: R * t * Math.log(v.p / P0) / 1000, mu: musat(t) / 1000, say: "cross" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function sx(c) { return X0 + (X1 - X0) * (c - TLO) / (THI - TLO); }
      function sy(u) { return Y0 - (Y0 - Y1) * (u - MLO) / (MHI - MLO); }
      // a path of u(c) each degree, lifted where it leaves the frame and cut at its edge
      function curve(c, g) {
        var d = "", up = true, c0 = TLO, u0 = g(TLO);
        function edge(ca, ua, cb, ub) {
          var lim = ub > MHI || ua > MHI ? MHI : MLO, s = (lim - ua) / (ub - ua);
          return [ca + s * (cb - ca), lim];
        }
        for (var k = 0; k <= THI - TLO; k++) {
          var c1 = TLO + k, u1 = g(c1), in1 = u1 >= MLO && u1 <= MHI, in0 = u0 >= MLO && u0 <= MHI;
          if (k > 0 && in0 !== in1) {
            var e = in1 ? edge(c1, u1, c0, u0) : edge(c0, u0, c1, u1);
            d += (in1 ? "M" : "L") + f(sx(e[0])) + " " + f(sy(e[1]));
            up = !in1;
          }
          if (in1) { d += (up ? "M" : "L") + f(sx(c1)) + " " + f(sy(u1)); up = false; }
          c0 = c1; u0 = u1;
        }
        return d ? '<path class="' + c + '" d="' + d + '"/>' : "";
      }
      [-10, -5, 0, 5].forEach(function (u) {
        out.push(ln("grid", X0, sy(u), X1, sy(u)), tx("num", X0 - 6, sy(u) + 3.5, t.num(u, 0), "end"));
      });
      [50, 70, 90, 110, 130].forEach(function (c) {
        out.push(ln("grid", sx(c), Y0, sx(c), Y1), tx("num", sx(c), Y0 + 15, t.num(c, 0)));
      });
      out.push(ln("axis", X0, Y0, X1 + 6, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 + 6, Y1 - 12, it("μ") + " (kJ/mol)", "start"));
      out.push(tx("lab", X1 + 6, Y0 + 28, it("θ") + " (°C)", "end"));
      out.push(curve("ref", function (c) { return vap(c + 273.15, P0); }));
      out.push(curve("line", function (c) { return musat(c + 273.15) / 1000; }));
      out.push(curve("alt", function (c) { return vap(c + 273.15, v.p); }));
      out.push(tx("lab", sx(128), sy(-1.0), vi ? "lỏng" : "liquid", "end"));
      out.push(tx("lab", sx(128), sy(Math.max(vap(401.15, v.p) - 1.0, -9.4)), vi ? "hơi" : "vapour", "end"));
      out.push(ln("ref", sx(m.tb), Y0, sx(m.tb), sy(m.mu)));
      out.push('<circle class="dot-a" cx="' + f(sx(m.tb)) + '" cy="' + f(sy(m.mu)) + '" r="4"/>');
      return out.join("");
    },
  };
})());
