/* M2, chapter 11, fig:wsp-lab-trace. The phone A of lab:wsp-doppler-swing moves on a horizontal circle and plays the
   tone f = 4000.6 Hz; the phone L records it at the distance D from the axis, at the height of the circle. The model
   of the curve of the still picture, figs/M2/m2-11-lab-trace.py: run 2, the period T = 1.46 s from the count, the
   speed u_D = v (f'max - f'min)/(f'max + f'min) from the means of the readings, 4074.8 Hz and 3929.4 Hz, the radius
   r = u_D T/(2 pi), v = 340 m/s, and the phone at the angle 2 pi t_e/T - 2.3 at the time t_e when it sends the sound.
   The sound heard at the time t left at t_e with t_e + |AL|/v = t (Newton's method). L hears f v/(v - u_r), with u_r
   the part of the velocity along the line from A to L. The extremes come from the two points where the line from L
   touches the circle, at the angles -+ arccos(r/D), and the sound from both takes the same time to arrive; so the fall
   from f'max to f'min takes T arccos(r/D)/pi, while A passes the near side, and the rise takes the rest of T. The
   reader sets D and the time t. Above: the circle from above, A where it sent the sound that L hears at t, its
   velocity, and the line of sight. Below: f' against t, with the dashed levels of f'max, f'min and f, named in the
   right margin, and the period T between two maxima. At D = 4.0 m the curve is that of the still picture (its dots
   are simulated readings, which this figure leaves out). */
phbFigure("wsp-swing-doppler", (function () {
  var F = 4000.6, V = 340, T = 1.46, FMX = 4074.8, FMN = 3929.4, PH = -2.3, TS = 4.4;
  var UD = V * (FMX - FMN) / (FMX + FMN), R = UD * T / (2 * Math.PI), WW = 2 * Math.PI / T;
  var W = 340, H = 300, CXT = 40, CYT = 58, KT = 26;            // the view from above: 26 px per metre
  var X0 = 40, XS = 58, YB = 280, YS = 0.7, FB = 3900;            // the graph: 58 px per second, 0.7 px per hertz

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function head(c, x, y, ux, uy) {
    return '<polygon class="' + c + '" points="' + f(x) + "," + f(y) + " " + f(x - 7 * ux - 3 * uy) + "," +
      f(y - 7 * uy + 3 * ux) + " " + f(x - 7 * ux + 3 * uy) + "," + f(y - 7 * uy - 3 * ux) + '"/>';
  }
  // the phone at the time te, and what L at (d, 0) hears from it: [x, y, distance, u_r]
  function at(te, d) {
    var a = WW * te + PH, x = R * Math.cos(a), y = R * Math.sin(a), dist = Math.hypot(d - x, y);
    var vx = -R * WW * Math.sin(a), vy = R * WW * Math.cos(a);
    return [x, y, dist, (vx * (d - x) - vy * y) / dist];
  }
  // the time te when the sound heard at t left the phone: te + dist/v = t
  function emit(t, d) {
    var te = t - d / V;
    for (var k = 0; k < 8; k++) {
      var p = at(te, d);
      te -= (te + p[2] / V - t) / (1 - p[3] / V);
    }
    return te;
  }
  function heard(t, d) { return F * V / (V - at(emit(t, d), d)[3]); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = v.D, fall = T * Math.acos(R / d) / Math.PI, te = emit(v.t, d), p = at(te, d);
      // the first largest frequency: sent when the phone is at the angle -arccos(r/D), heard sqrt(D^2 - r^2)/v later
      var t1 = ((-Math.acos(R / d) - PH) / WW) % T + Math.sqrt(d * d - R * R) / V;
      if (t1 < 0) t1 += T;
      return { D: d, fnow: F * V / (V - p[3]), fall: fall, rise: T - fall, t1: t1, ud: UD, r: R,
        fmax: F * V / (V - UD), fmin: F * V / (V + UD), say: p[3] >= 0 ? "toward" : "away" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = v.D, k;
      // from above: the circle, the two lines from L that touch it, L, and the distance D
      var rp = R * KT, lx = CXT + d * KT, ca = Math.acos(R / d);
      out.push('<circle class="muted" cx="' + f(CXT) + '" cy="' + f(CYT) + '" r="' + f(rp) + '"/>');
      out.push('<circle class="dot" cx="' + f(CXT) + '" cy="' + f(CYT) + '" r="1.6"/>');
      [1, -1].forEach(function (s) {
        out.push(ln("muted", lx, CYT, CXT + rp * Math.cos(ca), CYT - s * rp * Math.sin(ca), ' stroke-dasharray="3 3"'));
      });
      var yd = CYT + rp + 12;
      out.push(ln("tick", CXT, yd - 3, CXT, yd + 3), ln("tick", lx, yd - 3, lx, yd + 3), ln("tick", CXT, yd, lx, yd));
      out.push(tx("lab", (CXT + lx) / 2, yd + 13, it("D") + " = " + t.num(d, 1) + " m"));
      // the phone where it sent the sound heard at t, its velocity, and the line of sight to L
      var te = emit(v.t, d), a = WW * te + PH, px = CXT + rp * Math.cos(a), py = CYT - rp * Math.sin(a);
      var ux = -Math.sin(a), uy = -Math.cos(a);
      out.push(ln("ref", px, py, lx, CYT));
      out.push(ln("force", px, py, px + 14 * ux, py + 14 * uy), head("force", px + 20 * ux, py + 20 * uy, ux, uy));
      out.push('<circle class="dot-a" cx="' + f(px) + '" cy="' + f(py) + '" r="3.2"/>');
      // its name outside the circle, or inside it where the line of sight to L leaves the circle
      var rl = Math.cos(a) > 0.85 ? rp - 10 : rp + 11;
      out.push(tx("lab a", CXT + rl * Math.cos(a), CYT - rl * Math.sin(a) + 4, "A"));
      out.push('<circle class="dot" cx="' + f(lx) + '" cy="' + f(CYT) + '" r="3"/>');
      out.push(tx("lab", lx, CYT - 8, "L"));
      // the graph of f' against t
      function X(s) { return X0 + XS * s; }
      function Y(q) { return YB - YS * (q - FB); }
      for (k = 0; k <= 4; k++) out.push(ln("tick", X(k), YB, X(k), YB + 4), tx("num", X(k), YB + 14, String(k)));
      for (k = 3900; k <= 4100; k += 50) {
        out.push(ln("tick", X0 - 4, Y(k), X0, Y(k)), tx("num", X0 - 6, Y(k) + 3.5, String(k), "end"));
      }
      out.push(ln("axis", X0, YB, X(TS), YB), ln("axis", X0, YB, X0, Y(4100)));
      out.push(tx("lab", X0 + 4, Y(4100) - 6, it("f") + "′ (Hz)", "start"));
      out.push(tx("lab", W - 2, YB + 14, it("t") + " (s)", "end"));
      [[m.fmax, it("f") + "′" + sub("max")], [m.fmin, it("f") + "′" + sub("min")], [F, it("f")]].forEach(function (e) {
        out.push(ln("ref", X0, Y(e[0]), X(TS), Y(e[0])), tx("num", X(TS) + 4, Y(e[0]) + 3.5, e[1], "start"));
      });
      var pts = [];
      for (k = 0; k <= 440; k++) pts.push(f(X(TS * k / 440)) + "," + f(Y(heard(TS * k / 440, d))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // one period, between the first two maxima
      var ya = Y(4088), xa = X(m.t1), xb = X(m.t1 + T);
      out.push(ln("line", xa + 6, ya, xb - 6, ya, ' stroke-width="1"'));
      out.push(head("fill-ink", xa, ya, -1, 0), head("fill-ink", xb, ya, 1, 0));
      out.push(tx("lab", (xa + xb) / 2, ya - 4, it("T")));
      // the time t, and what L hears then
      out.push(ln("muted", X(v.t), YB, X(v.t), Y(4080)));
      out.push('<circle class="dot-a" cx="' + f(X(v.t)) + '" cy="' + f(Y(m.fnow)) + '" r="3.2"/>');
      return out.join("");
    },
  };
})());
