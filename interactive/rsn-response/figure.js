/* M2, chapter 3, fig:rsn-amplitude. The steady state of the driven oscillator x'' + gamma x' + omega0^2 x =
   (F0/m) cos(omega t), with Q = omega0/gamma and u = omega/omega0 (@eq:rsn-scaled):
   A/(F0/k) = 1/sqrt((1 - u^2)^2 + (u/Q)^2) and the lag tan(delta) = (u/Q)/(1 - u^2), from 0 to 180 degrees.
   The peak is at u = sqrt(1 - 1/2Q^2), of height Q/sqrt(1 - 1/4Q^2) (@eq:rsn-peak). The grey curves are the five of
   the still picture, figs/M2/m2-03-amplitude.py (Q = 1, 2, 5, 10 and 30, on a logarithmic scale), with their lags
   below (figs/M2/m2-03-lag.py); at the start values, u = 1 and Q = 5, the red curve is the thick one of the still
   picture. A dashed line marks the drive frequency in both plots. The small complex plane on the right turns the
   drive arrow F and the response arrow x: x lags F by delta, and its length is A over the height of the peak. The
   names of the curves sit in the right margin at the height Q, where each curve passes at omega0. */
phbFigure("rsn-response", (function () {
  var QS = [1, 2, 5, 10, 30];
  var W = 340, H = 266, X0 = 36, XS = 78;          // u from 0 to 3 over 234 px
  var AT = 22, AB = 150, LT = 172, LB = 230;        // the amplitude plot and the lag plot, top and bottom
  var LO = -1, HI = Math.log(50) / Math.LN10;       // the amplitude from 0.1 to 50, on a logarithmic scale
  var CX = 306, CY = 201, R = 26;                   // the complex plane

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L, h = 5.5;
    var bx = x2 - h * ux, by = y2 - h * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 2.6 * uy) + "," + f(by + 2.6 * ux) + " " + f(bx + 2.6 * uy) + "," + f(by - 2.6 * ux) + '"/>';
  }
  function amp(u, q) { return 1 / Math.sqrt((1 - u * u) * (1 - u * u) + (u / q) * (u / q)); }
  function lag(u, q) { return Math.atan2(u / q, 1 - u * u) * 180 / Math.PI; }
  function X(u) { return X0 + XS * u; }
  function YA(a) { return AB - (AB - AT) * (Math.log(a) / Math.LN10 - LO) / (HI - LO); }
  function YL(d) { return LB - (LB - LT) * d / 180; }
  // the values of u of a curve: coarse far from resonance, fine near it
  var US = [];
  (function () {
    var u;
    for (u = 0; u < 0.9; u += 0.01) US.push(u);
    for (u = 0.9; u < 1.1; u += 0.001) US.push(u);
    for (u = 1.1; u <= 3.0001; u += 0.02) US.push(u);
  })();
  function curves(c, q) {
    var pa = [], pl = [];
    US.forEach(function (u) {
      pa.push(f(X(u)) + "," + f(YA(amp(u, q))));
      pl.push(f(X(u)) + "," + f(YL(lag(u, q))));
    });
    return '<polyline class="' + c + '" points="' + pa.join(" ") + '"/><polyline class="' + c + '" points="' +
      pl.join(" ") + '"/>';
  }
  function name(q) { return '<tspan class="it">Q</tspan> = ' + q; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = amp(v.u, v.Q), d = lag(v.u, v.Q);
      return { A: a, d: d, up: Math.sqrt(1 - 1 / (2 * v.Q * v.Q)), Ap: v.Q / Math.sqrt(1 - 1 / (4 * v.Q * v.Q)),
               say: d < 45 ? "stiff" : d <= 135 ? "drag" : "mass" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the grids, the axes and the numbers
      for (k = 1; k <= 6; k++) {
        out.push(ln("grid", X(k / 2), AT, X(k / 2), AB), ln("grid", X(k / 2), LT, X(k / 2), LB));
        out.push(tx("num", X(k / 2), LB + 12, t.num(k / 2, k % 2 ? 1 : 0)));
      }
      out.push(tx("num", X(0), LB + 12, "0"));
      [[0.1, 1], [1, 0], [10, 0]].forEach(function (p) {
        if (p[0] !== 0.1) out.push(ln("grid", X(0), YA(p[0]), X(3), YA(p[0])));
        out.push(tx("num", X0 - 4, YA(p[0]) + 3.5, t.num(p[0], p[1]), "end"));
      });
      out.push(ln("grid", X(0), YL(90), X(3), YL(90)));
      [0, 90, 180].forEach(function (d) { out.push(tx("num", X0 - 4, YL(d) + 3.5, String(d), "end")); });
      out.push(ln("axis", X(0), AB, X(3), AB), ln("axis", X(0), AB, X(0), AT));
      out.push(ln("axis", X(0), LB, X(3), LB), ln("axis", X(0), LB, X(0), LT));
      out.push(tx("lab", X0 + 4, 13, '<tspan class="it">A</tspan>/(<tspan class="it">F</tspan><tspan class="sub" ' +
        'dy="3">0</tspan><tspan dy="-3" dx="1">/</tspan><tspan class="it">k</tspan>)', "start"));
      out.push(tx("lab", X0 + 4, LT - 5, '<tspan class="it">δ</tspan> (°)', "start"));
      out.push(tx("lab", X(3), LB + 28, '<tspan class="it">ω</tspan>/<tspan class="it">ω</tspan>' +
        '<tspan class="sub" dy="3">0</tspan>', "end"));
      // the line (omega0/omega)^2 that every curve follows far above resonance
      var asy = [];
      for (k = 0; k <= 28; k++) { var ua = 1.6 + 1.4 * k / 28; asy.push(f(X(ua)) + "," + f(YA(1 / (ua * ua - 1)))); }
      out.push('<polyline class="ref" points="' + asy.join(" ") + '"/>');
      out.push(tx("num", X(2.2), YA(1 / (2.2 * 2.2 - 1)) - 9, "(<tspan class=\"it\">ω</tspan><tspan class=\"sub\" " +
        'dy="3">0</tspan><tspan dy="-3">/</tspan><tspan class="it">ω</tspan>)<tspan class="sup" dy="-4">2</tspan>',
        "start"));
      // the grey family, its dots at omega0 (hollow) and at the peaks, and its names in the right margin
      var refs = QS.filter(function (q) { return q !== v.Q; }), yLive = YA(v.Q);
      refs.forEach(function (q) {
        out.push(curves("muted", q));
        out.push(dot("muted", X(1), YA(q), 1.8));
        out.push(dot("fill-ink", X(Math.sqrt(1 - 1 / (2 * q * q))), YA(q / Math.sqrt(1 - 1 / (4 * q * q))), 1.6));
        if (Math.abs(YA(q) - yLive) >= 11) out.push(tx("num", X(3) + 6, YA(q) + 3.5, name(q), "start"));
      });
      // the live curve, its dots, its name, and the drive frequency in both plots
      out.push(curves("path", v.Q));
      out.push(dot("soft", X(1), YA(v.Q), 2.2), dot("dot-a", X(m.up), YA(m.Ap), 2.2));
      out.push(tx("lab a", X(3) + 6, yLive + 4, name(v.Q), "start"));
      out.push(ln("ref", X(v.u), AT, X(v.u), AB), ln("ref", X(v.u), LT, X(v.u), LB));
      out.push(dot("dot-a", X(v.u), YA(m.A), 3.4), dot("dot-a", X(v.u), YL(m.d), 3.4));
      // the complex plane: the drive F along the real axis, the response x behind it by delta
      out.push(ln("axis", CX - R - 5, CY, CX + R + 5, CY), '<circle class="muted" cx="' + CX + '" cy="' + CY +
        '" r="' + R + '"/>');
      out.push(arrow("vel", CX, CY, CX + R, CY), tx("lab", CX + R - 2, CY - 6, '<tspan class="it">F</tspan>'));
      var L = R * m.A / Math.max(m.Ap, 1), c = Math.cos(m.d * Math.PI / 180), s = Math.sin(m.d * Math.PI / 180);
      if (L > 7) out.push(arrow("force", CX, CY, CX + L * c, CY + L * s));
      else out.push(dot("dot-a", CX + L * c, CY + L * s, 2));
      var lx = CX + (L + 9) * c, ly = CY + (L + 9) * s + 4;
      if (Math.abs(s) < 0.35) ly = CY + 14;            // near the real axis the name goes under it
      out.push(tx("lab a", lx, ly, '<tspan class="it">x</tspan>'));
      return out.join("");
    },
  };
})());
