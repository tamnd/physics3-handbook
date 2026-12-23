/* T1, chapter 13, fig:rgs-isotherms. An isotherm of the van der Waals equation for one mole, p = R T/(V - b) - a/V^2,
   with the level line of the Maxwell construction, the two equal areas, the critical isotherm (dashed) and the hill
   that the ends of the level lines trace (dotted). The level line is found in reduced units: the pressure at which the
   areas are equal, by halving the interval between the minimum and the maximum of the loop. */
phbFigure("rgs-vdw", (function () {
  var R = 8.314462618;
  var W = 380, H = 260, X0 = 48, X1 = 344, Y0 = 222, Y1 = 36, VMIN = 40, VMAX = 400, PMAX = 120;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sub(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + "</tspan>"; }

  // the reduced equation, the ends of its loop and the line of equal areas at the reduced temperature t < 1
  function red(t, v) { return 8 * t / (3 * v - 1) - 3 / (v * v); }
  function halve(g, lo, hi) {
    var up = g(hi) > 0;
    for (var k = 0; k < 60; k++) {
      var m = (lo + hi) / 2;
      if ((g(m) > 0) === up) hi = m; else lo = m;
    }
    return (lo + hi) / 2;
  }
  function level(t) {
    function slope(v) { return -24 * t / ((3 * v - 1) * (3 * v - 1)) + 6 / (v * v * v); }
    var v1 = halve(slope, 0.34, 1), v2 = halve(slope, 1, 40), e;
    function ends(p) {
      return [halve(function (v) { return red(t, v) - p; }, 0.334, v1),
        halve(function (v) { return red(t, v) - p; }, v2, 9 * t / p + 9)];
    }
    function area(p) {
      var q = ends(p);
      return 8 * t / 3 * Math.log((3 * q[1] - 1) / (3 * q[0] - 1)) + 3 / q[1] - 3 / q[0] - p * (q[1] - q[0]);
    }
    var ps = halve(area, Math.max(red(t, v1), 1e-6) * 1.000001, red(t, v2) * 0.999999);
    e = ends(ps);
    return [ps, e[0], e[1]];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.a, b = v.b * 1e-6, tc = 8 * a / (27 * R * b), pc = a / (27 * b * b) / 1e5, t = v.T / tc;
      if (t > 0.999) return { tc: tc, pc: pc, gap: 0, ps: 0, vl: 0, vg: 0, p: 0, say: t < 1.01 ? "near" : "above" };
      var q = level(t);
      return { tc: tc, pc: pc, ps: q[0] * pc, vl: 3 * v.b * q[1], vg: 3 * v.b * q[2], gap: 3 * v.b * (q[2] - q[1]),
        p: Math.round(q[0] * pc), say: 3 * v.b * q[2] < VMAX ? "below" : "wide" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = v.a, b = v.b * 1e-6;
      function sx(x) { return X0 + (X1 - X0) * (x - VMIN) / (VMAX - VMIN); }
      function sy(p) { return Y0 - (Y0 - Y1) * p / PMAX; }
      function pr(T, x) { return (R * T / (x * 1e-6 - b) - a / (x * x * 1e-12)) / 1e5; }
      function curve(c, T, from) {
        var d = "", pen = false;
        for (var x = from; x <= VMAX; x += 1) {
          var p = pr(T, x);
          if (p > PMAX || p < 0) { pen = false; continue; }
          d += (pen ? "L" : "M") + f(sx(x)) + " " + f(sy(p));
          pen = true;
        }
        return '<path class="' + c + '" d="' + d + '"/>';
      }
      if (m.ps > 0) {
        var end = Math.min(m.vg, VMAX), d = "M" + f(sx(m.vl)) + " " + f(sy(m.ps));
        for (var x = m.vl; x < end; x += 1) d += "L" + f(sx(x)) + " " + f(sy(Math.max(0, pr(v.T, x))));
        out.push('<path class="fill-soft" d="' + d + "L" + f(sx(end)) + " " + f(sy(m.ps)) + 'Z"/>');
      }
      [0, 40, 80, 120].forEach(function (p) {
        out.push(ln("grid", X0, sy(p), X1, sy(p)), tx("num", X0 - 5, sy(p) + 3.5, t.num(p, 0), "end"));
      });
      [100, 200, 300, 400].forEach(function (x) {
        out.push(ln("tick", sx(x), Y0, sx(x), Y0 + 4), tx("num", sx(x), Y0 + 15, t.num(x, 0)));
      });
      out.push(ln("axis", X0, Y0, X1 + 6, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 - 18, 12, vi ? "áp suất (bar)" : "pressure (bar)", "start"));
      out.push(tx("lab", X1 + 6, Y0 + 30, vi ? "thể tích mol (cm³/mol)" : "molar volume (cm³/mol)", "end"));
      // the hill and the critical isotherm
      var left = [], right = [];
      for (var w = 0.64; w > 0.045; w -= 0.02) {
        var q = level(1 - w * w);
        if (3 * v.b * q[1] > VMIN) left.push([3 * v.b * q[1], q[0] * m.pc]);
        if (3 * v.b * q[2] < VMAX) right.push([3 * v.b * q[2], q[0] * m.pc]);
      }
      var hill = left.concat([[3 * v.b, m.pc]], right.reverse()).filter(function (z) { return z[1] <= PMAX; });
      out.push('<path class="muted" d="' + hill.map(function (z, k) {
        return (k ? "L" : "M") + f(sx(z[0])) + " " + f(sy(z[1]));
      }).join("") + '"/>');
      var first = Math.max(VMIN, Math.ceil(v.b) + 2);
      out.push(curve("alt", m.tc, first), curve("path", v.T, first));
      if (m.pc <= PMAX) {
        out.push('<circle class="dot" cx="' + f(sx(3 * v.b)) + '" cy="' + f(sy(m.pc)) + '" r="3"/>');
      }
      if (m.ps > 0) {
        out.push(ln("line", sx(m.vl), sy(m.ps), sx(Math.min(m.vg, VMAX)), sy(m.ps)));
        out.push('<circle class="dot-a" cx="' + f(sx(m.vl)) + '" cy="' + f(sy(m.ps)) + '" r="3.6"/>');
        var far = sx(m.vl) > X0 + 25;
        out.push(tx("lab", sx(m.vl) + (far ? -4 : 7), sy(m.ps) + (far ? 16 : -9), sub("V", "l"),
          far ? "end" : "start"));
        if (m.vg < VMAX) {
          out.push('<circle class="dot-a" cx="' + f(sx(m.vg)) + '" cy="' + f(sy(m.ps)) + '" r="3.6"/>');
          out.push(tx("lab", sx(m.vg) + 2, sy(m.ps) - 9, sub("V", "g"), "start"));
        }
      }
      var top = 0;
      for (var y = first; y < VMAX; y += 1) if (pr(v.T, y) < PMAX) { top = y; break; }
      out.push(tx("lab a", sx(top) + 4, Y1 - 4, t.num(v.T, 0) + " K", "start"));
      return out.join("");
    },
  };
})());
