/* M1, chapter 1, fig:secant-to-tangent. A ball falls from rest: d = g t^2 / 2 with g = 9.81 m/s^2. P is the point at
   t = 0.30 s and Q the point at t = 0.30 s + dt. The secant PQ has the slope (d(t + dt) - d(t)) / dt = g (t + dt/2);
   at dt = 0 it is the tangent, with the slope g t = 2.943 m/s. The still picture, figs/M1/m1-01-secant-to-tangent.py,
   draws the secants for dt = 0.15, 0.10 and 0.05 s (grey here) and the tangent. */
phbFigure("secant-to-tangent", (function () {
  var G = 9.81, T0 = 0.3, DTS = [0.15, 0.1, 0.05];
  var W = 320, H = 205, L = 44, R = 308, B = 176, TOP = 12, T1 = 0.1, T2 = 0.5, DMAX = 1.15;

  function f(x) { return Number(x).toFixed(2); }
  function X(t) { return L + (t - T1) / (T2 - T1) * (R - L); }
  function Y(d) { return B - d / DMAX * (B - TOP); }
  function d(t) { return G * t * t / 2; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }

  // the line through P with this slope from ta to tb, cut to the box of the plot
  function line(c, slope, ta, tb) {
    var d0 = d(T0);
    ta = Math.max(ta, T1, T0 - d0 / slope);
    tb = Math.min(tb, T2, T0 + (DMAX - d0) / slope);
    return ln(c, X(ta), Y(d0 + (ta - T0) * slope), X(tb), Y(d0 + (tb - T0) * slope));
  }

  function frame(t) {
    var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
    [0.2, 0.3, 0.4].forEach(function (s) { out.push(ln("grid", X(s), B, X(s), TOP)); });
    [0.25, 0.5, 0.75, 1].forEach(function (m) {
      out.push(ln("grid", L, Y(m), R, Y(m)));
      out.push(tx("num", L - 5, Y(m) + 3.5, t.num(m, 2), "end"));
    });
    [0.1, 0.2, 0.3, 0.4].forEach(function (s) { out.push(tx("num", X(s), B + 14, t.num(s, 1), "middle")); });
    out.push(ln("axis", L, B, R + 6, B), ln("axis", L, B, L, TOP - 4));
    out.push(tx("num", R + 6, B - 6, '<tspan class="it">t</tspan> (s)', "end"));
    out.push(tx("num", L + 6, TOP + 4, '<tspan class="it">d</tspan> (m)'));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var slope = G * (T0 + v.dt / 2), tan = G * T0;
      return { dt: v.dt, slope: slope, v: tan, gap: slope - tan, say: v.dt > 0 ? "secant" : "tangent" };
    },
    draw: function (v, m, t) {
      var out = [frame(t)], pts = [];
      for (var i = 0; i <= 60; i++) {
        var s = 0.1 + 0.38 * i / 60;
        pts.push(f(X(s)) + "," + f(Y(d(s))));
      }
      DTS.forEach(function (h) {
        out.push(line("muted", G * (T0 + h / 2), T0 - 0.12, T0 + h + 0.04));
        out.push(dot("muted", X(T0 + h), Y(d(T0 + h)), 2));
      });
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(line("path", m.v, T0 - 0.15, T2));
      if (m.dt > 0) {
        out.push(line("line", m.slope, T0 - 0.12, T0 + m.dt + 0.04));
        out.push(dot("dot", X(T0 + m.dt), Y(d(T0 + m.dt)), 3));
        out.push(tx("lab", X(T0 + m.dt) + 6, Y(d(T0 + m.dt)) + 12, '<tspan class="it">Q</tspan>'));
      }
      out.push(dot("dot-a", X(T0), Y(d(T0)), 3.4));
      out.push(tx("lab", X(T0) - 7, Y(d(T0)) - 6, '<tspan class="it">P</tspan>', "end"));
      return out.join("");
    },
  };
})());
