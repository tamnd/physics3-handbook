/* M1, chapter 5, fig:shell-bursts. A shell fired at 40 m/s at 60 degrees: vx = 20 m/s, vy = 34.64 m/s, in the air
   for T = 2 vy/g = 7.06 s, with the range R = 2 vx (vy/g) = 141.2 m, as shell_parts() of figs/M1/_m1_05.py with
   g = 9.81 m/s^2. At t_b it bursts. Piece 1, with the share k of the mass, loses its horizontal speed and keeps its
   vertical speed, so it moves on a vertical line; piece 2 keeps the vertical speed and takes all the horizontal
   momentum, so its horizontal speed is vx/(1 - k). Both pieces land at T, and their centre of mass goes on along the
   parabola of the shell and lands at R. As in the still picture, the drawing has the same scale across and up, and it
   shows the two pieces and their centre of mass at 0.4 and 0.75 of the time from the burst to the landing. */
phbFigure("shell-bursts", (function () {
  var G = 9.81, VX = 40 * Math.cos(Math.PI / 3), VY = 40 * Math.sin(Math.PI / 3), T = 2 * VY / G, R = VX * T;
  var W = 360, H = 134, X0 = 22, GY = 104, S = 1.05, XMAX = 300;   // S: px for 1 m, across and up
  function X(x) { return X0 + S * x; }
  function Y(y) { return GY - S * y; }
  function yat(s) { return VY * s - G * s * s / 2; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function poly(c, fx, s0, s1) {   // the path (fx(s), y(s)) for s from s0 to s1
    var pts = [];
    for (var i = 0; i <= 60; i++) { var s = s0 + (s1 - s0) * i / 60; pts.push(f(X(fx(s))) + "," + f(Y(yat(s)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var xa = VX * v.tb, vb = VX / (1 - v.k), xb = xa + vb * (T - v.tb);
      var say = Math.abs(v.tb - T / 2) < 0.03 ? "top" : v.tb < T / 2 ? "up" : "down";
      return { xa: xa, xb: xb, xc: v.k * xa + (1 - v.k) * xb, hb: yat(v.tb), vb: vb, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, tb = v.tb;
      // the ground, with the scale of x
      out.push(ln("axis", X(0), GY, X(XMAX), GY));
      for (k = 0; k <= XMAX; k += 50) {
        out.push(ln("tick", X(k), GY, X(k), GY + 4), tx("num", X(k), GY + 14, String(k)));
      }
      out.push(tx("num", X(XMAX), GY + 26, '<tspan class="it">x</tspan> (m)', "end"));
      // the shell up to the burst, and the dashed rest of its parabola: the path of the centre of mass
      out.push(poly("line", function (s) { return VX * s; }, 0, tb));
      out.push(poly("ref", function (s) { return VX * s; }, tb, T));
      // piece 1 on its vertical line, up to the top if it bursts on the way up; piece 2 on its parabola
      out.push(ln("path", X(m.xa), Y(tb < T / 2 ? yat(T / 2) : m.hb), X(m.xa), GY));
      out.push(poly("path", function (s) { return m.xa + m.vb * (s - tb); }, tb, T));
      // the two pieces and their centre of mass at two times after the burst; the dots grow with the mass
      [0.4, 0.75].forEach(function (q, i) {
        var s = tb + q * (T - tb), y = Y(yat(s)), x1 = X(m.xa), x2 = X(m.xa + m.vb * (s - tb));
        var xc = v.k * x1 + (1 - v.k) * x2;
        out.push(ln("muted", x1, y, x2, y));
        out.push(circ("dot-a", x1, y, 1.6 + 3 * v.k), circ("dot-a", x2, y, 1.6 + 3 * (1 - v.k)));
        out.push(circ("soft", xc, y, 2.6));
        if (i === 1) {
          out.push(tx("lab a", x1 - 6, y + 4, "1", "end"), tx("lab a", x2 + 5, y - 4, "2", "start"));
        }
      });
      // the burst
      out.push(circ("dot", X(m.xa), Y(m.hb), 2.4));
      // its name to the upper left before the top, where the shell came from below, and to the upper right after it
      var late = tb > T / 2 + 0.03;
      out.push(tx("lab", X(m.xa) + (late ? 5 : -5), Y(m.hb) - 5, t.lang === "vi" ? "nổ" : "burst", late ? "start" : "end"));
      // the landing point of the centre of mass
      out.push(tx("lab", X(R) - 7, GY - 4, '<tspan class="it">R</tspan>', "end"));
      return out.join("");
    },
  };
})());
