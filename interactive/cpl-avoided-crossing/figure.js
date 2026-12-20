/* M2, chapter 4, fig:cpl-avoided-crossing. Two oscillators of the same mass with the frequencies Omega_a and Omega_b
   when the other is held, and the coupling frequency Omega_c (@eq:cpl-avoided):
   omega_pm^2 = (Omega_a^2 + Omega_b^2)/2 pm sqrt(((Omega_a^2 - Omega_b^2)/2)^2 + Omega_c^4), in units of Omega_a.
   The shape of a mode is a2/a1 = (Omega_a^2 - omega^2)/Omega_c^2. The reader sets the tuning r = Omega_b/Omega_a and
   the coupling c2 = Omega_c^2/Omega_a^2. The dashed lines are the frequencies with no coupling; the grey curves are
   the two curves of the still picture, figs/M2/m2-04-avoided-crossing.py (c2 = 0.02); the red curves are the live
   coupling, and the red dots are the two modes at the live tuning. The panel at the right draws the shape of each of
   the two modes at the live tuning as two stems, a on the left and b on the right, scaled so that the longer stem
   has one length. At the start values (r = 1, c2 = 0.02) the red curves are the curves of the still picture. */
phbFigure("cpl-avoided-crossing", (function () {
  var C2REF = 0.02;
  var W = 340, H = 244, X0 = 40, X1 = 250, Y0 = 204, Y1 = 14;    // the plot: r from 0.6 to 1.4, omega from 0.55 to 1.45
  var PX = 298, PY = [58, 166], SH = 26;                       // the panel of the shapes: centre, the two rows, stem

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(r) { return X0 + (X1 - X0) * (r - 0.6) / 0.8; }
  function Y(w) { return Y0 - (Y0 - Y1) * (w - 0.55) / 0.9; }
  function om(r, c2, sign) {
    var b2 = r * r;
    return Math.sqrt((1 + b2) / 2 + sign * Math.sqrt(Math.pow((1 - b2) / 2, 2) + c2 * c2));
  }
  // the amplitudes (a1, a2) of the mode with the frequency w, the longer one 1 in size; with no coupling each mode is
  // one oscillator by itself (both when the two are tuned the same: then any shape is a mode, and a1 = a2 is drawn)
  function shape(r, c2, w, sign) {
    var a1, a2;
    if (c2 > 0) { a1 = 1; a2 = (1 - w * w) / c2; }
    else if (Math.abs(r - 1) < 1e-9) { a1 = 1; a2 = sign < 0 ? 1 : -1; }
    else if ((r < 1) === (sign < 0)) { a1 = 0; a2 = 1; }
    else { a1 = 1; a2 = 0; }
    var s = Math.max(Math.abs(a1), Math.abs(a2));
    return [a1 / s, a2 / s];
  }
  function curve(c, c2, sign) {
    var pts = [];
    for (var k = 0; k <= 160; k++) { var r = 0.6 + 0.8 * k / 160; pts.push(f(X(r)) + "," + f(Y(om(r, c2, sign)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function name(w, s) {
    return '<tspan class="it">' + w + '</tspan><tspan class="sub" dy="3">' + s + '</tspan>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var wp = om(v.r, v.c2, 1), wm = om(v.r, v.c2, -1);
      var sp = shape(v.r, v.c2, wp, 1), sm = shape(v.r, v.c2, wm, -1);
      function share(s) { return 100 * s[0] * s[0] / (s[0] * s[0] + s[1] * s[1]); }
      var say = v.c2 === 0 ? "none" : Math.abs(v.r - 1) < 1e-9 ? "cross" : "apart";
      return { wp: wp, wm: wm, gap2: wp * wp - wm * wm, am: share(sm), ap: share(sp), c2: v.c2,
               lower: v.r < 1 ? "b" : "a", say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the axes, the ticks and their numbers
      [0.6, 0.8, 1, 1.2, 1.4].forEach(function (g) {
        out.push(ln("tick", X(g), Y0, X(g), Y0 + 3), tx("num", X(g), Y0 + 14, t.num(g, g === 1 ? 0 : 1)));
        out.push(ln("tick", X0 - 3, Y(g), X0, Y(g)), tx("num", X0 - 5, Y(g) + 3.5, t.num(g, g === 1 ? 0 : 1), "end"));
      });
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1));
      out.push(tx("lab", X1, Y0 + 28, '<tspan class="it">Ω</tspan><tspan class="sub" dy="3">b</tspan>' +
        '<tspan dy="-3">/</tspan><tspan class="it">Ω</tspan><tspan class="sub" dy="3">a</tspan>', "end"));
      out.push(tx("lab", X0 + 5, Y1 + 4, '<tspan class="it">ω</tspan>/<tspan class="it">Ω</tspan>' +
        '<tspan class="sub" dy="3">a</tspan>', "start"));
      // the frequencies with no coupling, dashed, and their names under the line of a and over the line of b
      out.push(ln("ref", X(0.6), Y(1), X(1.4), Y(1)), ln("ref", X(0.6), Y(0.6), X(1.4), Y(1.4)));
      out.push(tx("num", X(0.62), Y(1) + 13, name("Ω", "a"), "start"));
      out.push(tx("num", X(0.79), Y(0.84), name("Ω", "b"), "end"));
      // the curves of the still picture in grey, unless they are the live ones, then the live curves
      if (Math.abs(v.c2 - C2REF) > 1e-9) out.push(curve("muted", C2REF, 1), curve("muted", C2REF, -1));
      out.push(curve("path", v.c2, 1), curve("path", v.c2, -1));
      out.push(tx("lab", X1 + 6, Y(om(1.4, v.c2, 1)) + 4, name("ω", "+"), "start"));
      out.push(tx("lab", X1 + 6, Y(om(1.4, v.c2, -1)) + 4, name("ω", "−"), "start"));
      // the live tuning
      out.push(ln("ref", X(v.r), Y0, X(v.r), Y1 + 14));
      out.push('<circle class="dot-a" cx="' + f(X(v.r)) + '" cy="' + f(Y(m.wp)) + '" r="3.2"/>');
      out.push('<circle class="dot-a" cx="' + f(X(v.r)) + '" cy="' + f(Y(m.wm)) + '" r="3.2"/>');
      // the shapes of the two modes at the live tuning: a on the left, b on the right
      [[1, m.wp, "+"], [-1, m.wm, "−"]].forEach(function (q, i) {
        var s = shape(v.r, v.c2, q[1], q[0]), y = PY[i];
        out.push(tx("lab", PX, y - SH - 10, "mode " + name("ω", q[2]), "middle"));
        out.push(ln("muted", PX - 26, y, PX + 26, y));
        [[-12, s[0], "a"], [12, s[1], "b"]].forEach(function (p) {
          var yt = y - SH * p[1];
          out.push(ln("line", PX + p[0], y, PX + p[0], yt));
          out.push('<circle class="dot" cx="' + f(PX + p[0]) + '" cy="' + f(yt) + '" r="2.4"/>');
          out.push(tx("num", PX + p[0], y + SH + 12, p[2]));
        });
      });
      return out.join("");
    },
  };
})());
