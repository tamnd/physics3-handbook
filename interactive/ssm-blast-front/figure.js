/* F1, chapter 10, fig:ssm-blast-end. The radius of the front of a blast of 16.6 kt against the time on log axes, as
   figs/F1/f1-10-blast-end.py: the law of the strong blast R = xi_0 (E t^2/rho_0)^(1/5) with xi_0 = 1.0328 and
   E = 16.574 kt (figs/F1/_f1_10.py, E_KT), Taylor's radii (data/F1/taylor-trinity), R_0 = (E/p_0)^(1/3) dotted, and a
   front at the speed of sound c_s = 343 m/s from the time T_CS where the law gives U = (2/5) R/t = c_s. The reader
   sets the time through log10(t/1 s). A ring marks the front: on the law before T_CS and on the line of sound after.
   The model gives R, the speed U, the pressure behind the front by the jump of a strong shock,
   p_2 = 2 rho_0 U^2/(gamma + 1) with gamma = 1.4 (eq:ssm-jump), over p_0, and R/R_0. At the start value, 10^-1.6 s
   = 25 ms, the graph is the still picture with the ring near Taylor's point (25 ms, 130 m). */
phbFigure("ssm-blast-front", (function () {
  var W = 420, H = 236, X0 = 52, X1 = 404, YT = 20, YB = 192, KT = 4.184e12, RHO0 = 1.2, P0 = 1e5, CS = 343;
  var XI0 = 1.0327856662568848, E = 16.573826800309845 * KT, XA = -4, XB = Math.log(3) / Math.LN10, YA = 1;
  var YB10 = Math.log(2000) / Math.LN10;
  var R0 = Math.pow(E / P0, 1 / 3), TCS = Math.pow(0.4 * XI0 * Math.pow(E / RHO0, 0.2) / CS, 5 / 3);
  // t (s), R (m): data/F1/taylor-trinity
  var DATA = [[1e-4, 11.1], [2.4e-4, 19.9], [3.8e-4, 25.4], [5.2e-4, 28.8], [6.6e-4, 31.9], [8e-4, 34.2],
    [9.4e-4, 36.3], [1.08e-3, 38.9], [1.22e-3, 41], [1.36e-3, 42.8], [1.5e-3, 44.4], [1.65e-3, 46], [1.79e-3, 46.9],
    [1.93e-3, 48.7], [3.26e-3, 59], [3.53e-3, 61.1], [3.8e-3, 62.9], [4.07e-3, 64.3], [4.34e-3, 65.6],
    [4.61e-3, 67.3], [0.015, 106.5], [0.025, 130], [0.034, 145], [0.053, 175], [0.062, 185]];
  function law(t) { return XI0 * Math.pow(E * t * t / RHO0, 0.2); }
  var RCS = law(TCS);
  function sound(t) { return RCS + CS * (t - TCS); }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function f(x) { return Number(x).toFixed(2); }
  function X(t) { return X0 + (X1 - X0) * (lg(t) - XA) / (XB - XA); }
  function Y(r) { return YB - (YB - YT) * (lg(r) - YA) / (YB10 - YA); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor, style) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = Math.pow(10, v.lt), before = t < TCS, R = before ? law(t) : sound(t), U = before ? 0.4 * R / t : CS;
      var p = 2 * RHO0 * U * U / 2.4 / P0;
      return { t: t * 1e3, R: R, U: U, p: p, rr: R / R0, say: !before ? "sound" : p >= 10 ? "strong" : "weak" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [1e-4, 1e-3, 1e-2, 1e-1, 1].forEach(function (x, i) {
        out.push(ln("grid", X(x), YB, X(x), YT), ln("tick", X(x), YB, X(x), YB + 4));
        out.push(tx("num", X(x), YB + 15, t.num(x, Math.max(0, 4 - i))));
      });
      [10, 100, 1000].forEach(function (y) {
        out.push(ln("grid", X0, Y(y), X1, Y(y)), ln("tick", X0 - 4, Y(y), X0, Y(y)));
        out.push(tx("num", X0 - 7, Y(y) + 3.5, String(y), "end"));
      });
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT));
      out.push(tx("lab", X1, YB + 31, it("t") + " (s)", "end"), tx("lab", X0 + 4, YT - 8, it("R") + " (m)", "start"));
      out.push(ln("path", X(1e-4), Y(law(1e-4)), X(3), Y(law(3)), "stroke-width:1.2"));
      var pts = [];
      for (var i = 0; i <= 60; i++) {
        var ti = TCS * Math.pow(3 / TCS, i / 60);
        pts.push(f(X(ti)) + "," + f(Y(sound(ti))));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '" style="stroke-width:1;stroke-dasharray:4 3"/>');
      out.push('<circle class="body" cx="' + f(X(TCS)) + '" cy="' + f(Y(RCS)) + '" r="2.6" style="stroke-width:1"/>');
      out.push(ln("muted", X0, Y(R0), X1, Y(R0), "stroke-dasharray:1.2 2;stroke-linecap:round"));
      DATA.forEach(function (p) {
        out.push('<circle class="dot" cx="' + f(X(p[0])) + '" cy="' + f(Y(p[1])) + '" r="2"/>');
      });
      out.push(tx("lab a", X(0.3) + 5, Y(law(0.3)) + 15, en ? "strong blast" : "vụ nổ mạnh", "start"));
      out.push(tx("lab", X(2) - 5, Y(sound(2)) - 8, en ? "speed of sound" : "tốc độ âm thanh", "end"));
      out.push(tx("lab", X0 + 4, Y(R0) + 14, it("R") + sub("0"), "start", "fill:var(--ink-3,#6b6b6b)"));
      // the front of the reader
      out.push('<circle class="path" cx="' + f(X(m.t / 1e3)) + '" cy="' + f(Y(m.R)) + '" r="5"' +
        ' style="stroke-width:1.5"/>');
      return out.join("");
    },
  };
})());
