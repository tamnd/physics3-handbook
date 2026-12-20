/* M1, chapter 4, fig:fall-with-drag. A fall from rest with quadratic drag: v(t) = v_t tanh(g t / v_t) with
   v_t = sqrt(2 m g / (rho C_D A)), rho = 1.204 kg/m^3 and g = 9.81 m/s^2, the functions filter_vt() and tanh_v() of
   figs/M1/_m1_04.py. The time to fall a height h is (v_t/g) arcosh(exp(g h / v_t^2)), fall_time() there. The grey
   curves are the stacks of 1, 2 and 4 filters of 1.0 g with C_D A = 135 cm^2 of the still picture,
   figs/M1/m1-04-fall-with-drag.py; the dashed line is free fall. The names of the curves sit in the margin right of
   the plot, at the height of each terminal speed, pushed at least 12 px apart, so they stay clear for every value. */
phbFigure("fall-with-drag", (function () {
  var G = 9.81, RHO = 1.204, NS = [1, 2, 4];
  var W = 360, H = 214, X0 = 40, X1 = 282, Y0 = 182, KV = 50, TMAX = 1, VMAX = 3;
  function X(t) { return X0 + (X1 - X0) * t / TMAX; }
  function Y(v) { return Y0 - KV * v; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function vt(m, cda) { return Math.sqrt(2 * m * 1e-3 * G / (RHO * cda * 1e-4)); }   // m in g, C_D A in cm^2
  function curve(c, u) {
    var pts = [];
    for (var k = 0; k <= 100; k++) pts.push(f(X(k * TMAX / 100)) + "," + f(Y(u * Math.tanh(G * k * TMAX / 100 / u))));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = vt(v.m, v.cda);
      return { vt: u, tau: u / G, t96: 2 * u / G, t2: u / G * Math.acosh(Math.exp(G * 2 / (u * u))), say: "fall" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      for (k = 1; k <= 6; k++) {
        out.push(ln("grid", X0, Y(k / 2), X1, Y(k / 2)), tx("num", X0 - 4, Y(k / 2) + 3.5, t.num(k / 2, 1), "end"));
      }
      out.push(tx("num", X0 - 4, Y0 + 3.5, "0", "end"));
      for (k = 1; k <= 5; k++) out.push(tx("num", X(k / 5), Y0 + 13, t.num(k / 5, 1)));
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y(VMAX + 0.1)));
      out.push(tx("lab", X0 - 26, 14, '<tspan class="it">v</tspan> (m/s)', "start"));
      out.push(tx("lab", X1, Y0 + 27, '<tspan class="it">t</tspan> (s)', "end"));
      // free fall, v = g t, to the top of the plot
      out.push(ln("alt", X(0), Y(0), X(VMAX / G), Y(VMAX)));
      out.push(tx("num", X(VMAX / G) + 5, Y(VMAX) + 8, vi ? "rơi tự do" : "free fall", "start"));
      // the stacks of the still picture, and the live curve with its terminal speed
      var names = [], same = -1;
      NS.forEach(function (n, i) {
        var u = vt(n, 135), word = vi ? n + " giấy lọc" : n === 1 ? "1 filter" : n + " filters";
        if (Math.abs(u - m.vt) < 1e-9) { same = i; names.push([Y(u), word, "lab a"]); return; }
        out.push(curve("muted", u));
        names.push([Y(u), word, "num"]);
      });
      // the line of v_t; near the top it stops short of the name of free fall
      out.push(ln("ref", X0, Y(m.vt), Y(m.vt) < Y(VMAX) + 12 ? X(VMAX / G) - 2 : X1, Y(m.vt)));
      out.push(curve("path", m.vt));
      if (same < 0) names.push([Y(m.vt), '<tspan class="it">v</tspan><tspan class="sub it" dy="3">t</tspan>', "lab a"]);
      names.sort(function (a, b) { return a[0] - b[0]; });
      for (k = 1; k < names.length; k++) names[k][0] = Math.max(names[k][0], names[k - 1][0] + 12);
      if (names[names.length - 1][0] > Y0 - 2) names[names.length - 1][0] = Y0 - 2;
      for (k = names.length - 2; k >= 0; k--) names[k][0] = Math.min(names[k][0], names[k + 1][0] - 12);
      names.forEach(function (q) { out.push(tx(q[2], X1 + 5, q[0] + 3.5, q[1], "start")); });
      return out.join("");
    },
  };
})());
