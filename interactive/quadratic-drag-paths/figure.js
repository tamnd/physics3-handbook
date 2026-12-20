/* M1, chapter 2, fig:quadratic-drag-paths. A ball leaves the ground at 20 m/s and 45 degrees and moves under gravity and
   a quadratic drag, a = g - (g / vt^2) |v| v, so that vt is its terminal speed. RK4 with a step of 1 ms integrates the
   path to the ground, and the landing is put on y = 0 by a straight line between the last two steps, as drag_path in
   figs/M1/_m1_02.py does. The grey paths are the golf ball (vt = 32.4 m/s) and the table tennis ball (8.38 m/s) of
   the still picture, figs/M1/m1-02-quadratic-drag-paths.py, and the dashed path is the one in vacuum. */
phbFigure("quadratic-drag-paths", (function () {
  var G = 9.81, V0 = 20, TH = 45 * Math.PI / 180, DT = 1e-3;
  var W = 320, H = 150, L = 30, R = 302, B = 124, TOP = 12, XM = 44, YM = 11.5;
  var GOLF = Math.sqrt(2 * 45.93e-3 * G / (0.5 * 1.2 * Math.PI * 0.04267 * 0.04267 / 4));
  var TT = Math.sqrt(2 * 2.7e-3 * G / (0.5 * 1.2 * Math.PI * 0.04 * 0.04 / 4));

  // the path: points every 10 ms, the range, the time of flight and the top (the highest step)
  function flight(vt) {
    var k0 = G / (vt * vt), s = [0, 0, V0 * Math.cos(TH), V0 * Math.sin(TH)], t = 0, i = 0;
    var pts = [[0, 0]], top = [0, 0];
    function d(u) {
      var k = k0 * Math.sqrt(u[2] * u[2] + u[3] * u[3]);
      return [u[2], u[3], -k * u[2], -G - k * u[3]];
    }
    function add(u, w, h) { return [u[0] + h * w[0], u[1] + h * w[1], u[2] + h * w[2], u[3] + h * w[3]]; }
    for (;;) {
      var k1 = d(s), k2 = d(add(s, k1, DT / 2)), k3 = d(add(s, k2, DT / 2)), k4 = d(add(s, k3, DT));
      var n = [0, 1, 2, 3].map(function (j) { return s[j] + DT / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]); });
      t += DT;
      i += 1;
      if (n[1] < 0 && n[3] < 0) {
        var q = s[1] / (s[1] - n[1]), land = s[0] + q * (n[0] - s[0]);
        pts.push([land, 0]);
        return { pts: pts, range: land, time: t - DT + q * DT, top: top };
      }
      s = n;
      if (s[1] > top[1]) top = [s[0], s[1]];
      if (i % 10 === 0) pts.push([s[0], s[1]]);
    }
  }
  var REF = [flight(GOLF), flight(TT)];

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return L + x / XM * (R - L); }
  function Y(y) { return B - y / YM * (B - TOP); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(X(p[0])) + "," + f(Y(p[1])); })
      .join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = flight(v.vt);
      return { vt: v.vt, R: p.range, H: p.top[1], frac: 100 * p.top[0] / p.range, T: p.time,
        say: "drag" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [10, 20, 30, 40].forEach(function (x) {
        out.push(ln("grid", X(x), B, X(x), TOP), tx("num", X(x), B + 13, String(x), "middle"));
      });
      [5, 10].forEach(function (y) {
        out.push(ln("grid", L, Y(y), R, Y(y)), tx("num", L - 5, Y(y) + 3.5, String(y), "end"));
      });
      out.push(ln("axis", L, B, R + 6, B), ln("axis", L, B, L, TOP - 4));
      out.push(tx("num", W - 2, B + 13, '<tspan class="it">x</tspan> (m)', "end"));
      out.push(tx("num", L + 6, TOP + 2, '<tspan class="it">y</tspan> (m)'));
      var vac = [];
      for (var i = 0; i <= 80; i++) {
        var s = 2 * V0 * Math.sin(TH) / G * i / 80;
        vac.push([V0 * Math.cos(TH) * s, V0 * Math.sin(TH) * s - G * s * s / 2]);
      }
      out.push(poly("alt", vac), tx("num", X(37), Y(9.6), vi ? "chân không" : "vacuum"));
      out.push(poly("muted", REF[0].pts), tx("num", X(28.6), Y(4.6), vi ? "bóng golf" : "golf ball"));
      out.push(poly("muted", REF[1].pts), tx("num", X(9.6), Y(2.4), vi ? "bóng bàn" : "table tennis ball"));
      var p = flight(m.vt);
      out.push(poly("path", p.pts));
      out.push('<circle class="dot-a" cx="' + f(X(p.top[0])) + '" cy="' + f(Y(p.top[1])) + '" r="3"/>');
      return out.join("");
    },
  };
})());
