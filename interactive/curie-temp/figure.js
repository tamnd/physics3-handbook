/* E1, chapter 9, fig:mmt-curie-temp. (a) The mean-field model of a ferromagnet: the fraction s = M/M_0 of the
   magnetization at zero temperature solves s = tanh(s T_C/T) for T < T_C, by Newton steps from s = 1 (s_of of
   figs/E1/e1-09-curie-temp.py), and is zero at T_C and above. (b) The Curie temperatures of the table of the section on
   one axis, grey, with room temperature, 293 K. The reader sets the temperature T and the Curie temperature T_C; the
   red mark is T_C, and the red dot on the curve is the state at T/T_C. At the start values, 293 K and the 1043 K of
   iron, the picture is the still picture. */
phbFigure("curie-temp", (function () {
  var W = 470, H = 196, AX0 = 44, AX1 = 214, AY0 = 150, AY1 = 22;     // (a): T/T_C from 0 to 1.4, M/M_0 from 0 to 1.1
  var TX0 = 250, TK = 0.12, TY = 96;                                     // (b): 0.12 px per kelvin, the axis at TY
  var TC = [["cobalt", "coban", 1388], ["iron", "sắt", 1043], ["nickel", "niken", 627], ["gadolinium", "gadolini", 292]];
  function ax(t) { return AX0 + (AX1 - AX0) * t / 1.4; }
  function ay(s) { return AY0 - (AY0 - AY1) * s / 1.1; }
  function tk(T) { return TX0 + TK * T; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function head(c, x, y, dx, dy) {          // an arrow head at (x, y) that points along (dx, dy), a unit vector
    return '<polygon class="' + c + '" points="' + f(x) + "," + f(y) + " " + f(x - 6 * dx - 3 * dy) + "," +
      f(y - 6 * dy + 3 * dx) + " " + f(x - 6 * dx + 3 * dy) + "," + f(y - 6 * dy - 3 * dx) + '"/>';
  }
  var TC_ = '<tspan class="it">T</tspan><tspan class="sub" dy="3">C</tspan>';

  // the root of s = tanh(s/t) with s > 0 for t = T/T_C < 1, by Newton steps from s = 1; zero for t >= 1
  function sOf(t) {
    if (t >= 1) return 0;
    if (t <= 0) return 1;
    var s = 1, k, th;
    for (k = 0; k < 200; k++) { th = Math.tanh(s / t); s -= (s - th) / (1 - (1 - th * th) / t); }
    return s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = v.T / v.Tc, s = sOf(t);
      return { T: v.T, Tc: v.Tc, t: t, s: s, say: t < 1 ? "ferro" : "para" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, q, vi = t.lang === "vi";
      // (a) the curve of the model
      [0.5, 1.0].forEach(function (s) { out.push(ln("grid", AX0, ay(s), AX1, ay(s))); });
      [0, 0.5, 1].forEach(function (s) { out.push(tx("num", AX0 - 4, ay(s) + 3.5, t.num(s, 1), "end")); });
      [0, 0.5, 1].forEach(function (x) { out.push(ln("tick", ax(x), AY0, ax(x), AY0 + 4), tx("num", ax(x), AY0 + 14, t.num(x, 1))); });
      out.push(ln("axis", AX0, AY0, AX1, AY0), ln("axis", AX0, AY0, AX0, AY1 - 6));
      out.push(tx("lab", AX0 - 10, AY1 - 10, '<tspan class="it">M</tspan>/<tspan class="it">M</tspan><tspan class="sub" dy="3">0</tspan>', "start"));
      out.push(tx("lab", AX1, AY0 + 28, '<tspan class="it">T</tspan>/' + TC_, "end"));
      var pts = [];
      for (k = 0; k <= 200; k++) { q = 0.005 + 0.995 * (1 - Math.pow(1 - k / 200, 2)); pts.push(f(ax(q)) + "," + f(ay(sOf(q)))); }
      pts.push(f(ax(1)) + "," + f(ay(0)), f(ax(1.4)) + "," + f(ay(0)));
      out.push('<polyline class="path" points="' + f(ax(0)) + "," + f(ay(1)) + " " + pts.join(" ") + '"/>');
      out.push(tx("lab", ax(0.3), ay(0.88) + 16, vi ? "sắt từ" : "ferromagnet"));
      out.push(tx("lab", ax(1.02), ay(0.12) - 4, vi ? "thuận từ" : "paramagnet", "start"));
      if (m.t <= 1.4) out.push(circ("dot-a", ax(m.t), ay(m.s), 3.6));
      else out.push(circ("dot-a", ax(1.4) - 6, ay(0), 3.6), head("fill-a", ax(1.4) + 6, ay(0), 1, 0));
      out.push(tx("lab", 6, 14, "(a)", "start"), tx("lab", 236, 14, "(b)", "start"));
      // (b) the temperature axis with the four Curie temperatures of the table, grey, and the live T_C, red; the
      // names of the table are drawn over the red line
      out.push(ln("axis", tk(0), TY, tk(1500) + 12, TY), head("fill-ink", tk(1500) + 16, TY, 1, 0));
      [0, 500, 1000, 1500].forEach(function (T) { out.push(ln("tick", tk(T), TY, tk(T), TY + 4), tx("num", tk(T), TY + 15, String(T))); });
      out.push(tx("lab", tk(1500) + 20, TY - 8, '<tspan class="it">T</tspan> (K)', "end"));
      out.push(ln("path", tk(v.Tc), TY, tk(v.Tc), 34));
      TC.forEach(function (c, i) {
        var h = 26 + 22 * (i % 2);
        out.push(ln("muted", tk(c[2]), TY, tk(c[2]), TY - h), circ("body", tk(c[2]), TY, 2.4),
          tx("lab", tk(c[2]), TY - h - 4, vi ? c[1] : c[0]));
      });
      out.push(circ("dot-a", tk(v.Tc), TY, 3.2));
      out.push(tx("lab a", tk(v.Tc), 29, TC_ + '<tspan dy="-3" dx="2">= ' + v.Tc + " K</tspan>"));
      // room temperature, grey dashed, and the live temperature T below the axis
      out.push(ln("ref", tk(293), TY + 20, tk(293), TY + 58), tx("lab", tk(293), TY + 70, vi ? "nhiệt độ phòng" : "room temperature"));
      out.push(ln("line", tk(v.T), TY + 20, tk(v.T), TY + 40), head("vel head", tk(v.T), TY + 2, 0, -1),
        ln("vel", tk(v.T), TY + 20, tk(v.T), TY + 8));
      out.push(tx("lab", tk(v.T), TY + 88, '<tspan class="it">T</tspan> = ' + v.T + " K"));
      return out.join("");
    },
  };
})());
