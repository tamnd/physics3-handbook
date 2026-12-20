/* M2, chapter 3, fig:rsn-beats. An oscillator with f0 = 1 Hz, at rest at x = 0, is driven by F0 cos(omega t) from
   t = 0. The motion is the steady part A cos(omega t - delta), with A/(F0/k) = 1/sqrt((1 - u^2)^2 + (u/Q)^2) and
   u = omega/omega0, plus the free part e^(-gamma t/2) (C cos(omega_d t) + D sin(omega_d t)) that cancels its position
   and velocity at t = 0 (from_rest of figs/M2/_m2_03.py). Near resonance the two beat with the period
   1/|f_d - f| and the beats fade on the time 2Q/omega0. At the start values, u = 0.9 and Q = 30, the curve is the one
   of the still picture, figs/M2/m2-03-beats.py: the steady amplitude 5.20, the beat period 10.0 s and the largest
   swing 8.34, 1.6 times the steady amplitude. The dashed lines are the steady amplitude; the grey curves are the
   bounds A +- sqrt(C^2 + D^2) e^(-gamma t/2) inside which the beats fade. The largest swing is found on a grid of
   1/400 s over the 40 s of the plot. The sentence speaks of beats when the beat period is less than twice the rise
   time 2Q/omega0; otherwise the free motion dies before the two parts get out of step. */
phbFigure("rsn-transient", (function () {
  var W = 340, H = 196, X0 = 34, X1 = 300, YM = 96, YH = 78, TMAX = 40, W0 = 2 * Math.PI;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // the parts of the motion from rest: the steady amplitude and lag, and the free part
  function parts(u, q) {
    var w = u * W0, g = W0 / q, wd = Math.sqrt(W0 * W0 - g * g / 4);
    var a = 1 / Math.sqrt((1 - u * u) * (1 - u * u) + (u / q) * (u / q)), d = Math.atan2(u / q, 1 - u * u);
    var c = -a * Math.cos(d), dd = (-a * w * Math.sin(d) + g / 2 * c) / wd;
    return { w: w, g: g, wd: wd, a: a, d: d, c: c, dd: dd };
  }
  function x(p, t) {
    return p.a * Math.cos(p.w * t - p.d) + Math.exp(-p.g * t / 2) * (p.c * Math.cos(p.wd * t) + p.dd * Math.sin(p.wd * t));
  }
  function nice(top) {
    var steps = [0.5, 1, 2, 5, 10, 20, 50, 100], k;
    for (k = 0; k < steps.length; k++) if (top / steps[k] <= 3.2) return steps[k];
    return 200;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = parts(v.u, v.Q), big = 0, k, fd = p.wd / W0, beat = Math.abs(fd - v.u);
      for (k = 0; k <= TMAX * 400; k++) big = Math.max(big, Math.abs(x(p, k / 400)));
      return { A: p.a, Tb: beat > 1e-12 ? 1 / beat : null, trise: 2 * v.Q / W0, big: big, ratio: big / p.a,
               say: 1 / beat > 2 * (2 * v.Q / W0) ? "settle" : "beats" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var p = parts(v.u, v.Q), top = m.big * 1.12, step = nice(top);
      function X(tt) { return X0 + (X1 - X0) * tt / TMAX; }
      function Y(s) { return YM - YH * s / top; }
      for (k = 10; k <= TMAX; k += 10) out.push(ln("grid", X(k), Y(top), X(k), Y(-top)));
      for (k = 0; k <= TMAX; k += 10) out.push(tx("num", X(k), Y(-top) + 13, String(k)));
      for (k = step; k < top; k += step) {
        out.push(ln("grid", X(0), Y(k), X(TMAX), Y(k)), ln("grid", X(0), Y(-k), X(TMAX), Y(-k)));
        out.push(tx("num", X0 - 4, Y(k) + 3.5, t.num(k, k < 1 ? 1 : 0), "end"),
          tx("num", X0 - 4, Y(-k) + 3.5, "−" + t.num(k, k < 1 ? 1 : 0), "end"));
      }
      out.push(tx("num", X0 - 4, Y(0) + 3.5, "0", "end"));
      out.push(ln("axis", X(0), Y(0), X(TMAX), Y(0)), ln("axis", X(0), Y(-top), X(0), Y(top)));
      out.push(tx("lab", X0 + 4, 11, '<tspan class="it">x</tspan>/(<tspan class="it">F</tspan><tspan class="sub" ' +
        'dy="3">0</tspan><tspan dy="-3" dx="1">/</tspan><tspan class="it">k</tspan>)', "start"));
      out.push(tx("lab", W - 4, H - 6, '<tspan class="it">t</tspan> (s)', "end"));
      // the bounds of the fading beats, from where they enter the plot, and the steady amplitude
      var r = Math.hypot(p.c, p.dd), up = [], dn = [];
      for (k = 0; k <= 400; k++) {
        var tt = TMAX * k / 400, e = p.a + r * Math.exp(-p.g * tt / 2);
        if (e > top) continue;
        up.push(f(X(tt)) + "," + f(Y(e)));
        dn.push(f(X(tt)) + "," + f(Y(-e)));
      }
      out.push('<polyline class="muted" points="' + up.join(" ") + '"/>', '<polyline class="muted" points="' +
        dn.join(" ") + '"/>');
      out.push(ln("ref", X(0), Y(m.A), X(TMAX), Y(m.A)), ln("ref", X(0), Y(-m.A), X(TMAX), Y(-m.A)));
      // the motion, 100 points a second
      var pts = [];
      for (k = 0; k <= TMAX * 100; k++) pts.push(f(X(k / 100)) + "," + f(Y(x(p, k / 100))));
      out.push('<polyline class="path" style="stroke-width:1.2" points="' + pts.join(" ") + '"/>');
      // the value of the steady amplitude in the right margin
      out.push(tx("num", X1 + 4, Y(m.A) + 3.5, t.num(m.A, 2), "start"));
      return out.join("");
    },
  };
})());
