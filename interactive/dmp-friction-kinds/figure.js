/* M2, chapter 2, fig:dmp-friction-kinds. The oscillator of period T = 1 s (omega0 = 2 pi rad/s), released from rest
   at x0 = 1, with one of three losses set so that the amplitude falls at the rate r (x0 per second) at the start
   (figs/M2/_m2_02_friction.py and _m2_02.py):
   1. dry friction x_f = r/4: each half swing of 0.5 s is half a cycle about +x_f or -x_f, so the next turning point
      is 2 x_f - x or -2 x_f - x, and the block stops at the first turning point with |x| <= x_f; the envelope is
      1 - 4 x_f t;
   2. linear drag gamma = 2 r: x = e^(-gamma t/2) cos(w t - phi)/cos(phi), the envelope e^(-r t);
   3. quadratic drag x'' = -omega0^2 x - (B/m) v|v| with kappa = r and B/m = 3 pi kappa/(4 omega0), by RK4 in
      24000 steps as the still program; the envelope 1/(1 + kappa t).
   The live motion is in the accent, with its envelope dashed. The grey lines are the envelopes of the two other
   kinds at the same rate. The three names are in the right margin, each at the end of its envelope. */
phbFigure("dmp-friction-kinds", (function () {
  var W = 350, H = 200, X0 = 28, XS = 19, YC = 98, YS = 72, W0 = 2 * Math.PI, T1 = 12;
  var NAMES = {
    en: ["dry friction", "linear drag", "quadratic drag"],
    vi: ["ma sát khô", "cản bậc nhất", "cản bậc hai"],
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(tt) { return X0 + XS * tt; }
  function Y(x) { return YC - YS * x; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }

  function turns(xf) {
    var xs = [1];
    while (Math.abs(xs[xs.length - 1]) > xf) {
      var x = xs[xs.length - 1];
      xs.push(x > 0 ? 2 * xf - x : -2 * xf - x);
      if (xs.length > 400) break;
    }
    return xs;
  }
  function dry(r) {
    var xf = r / 4, tp = turns(xf), half = Math.PI / W0, pts = [];
    for (var k = 0; k <= 1440; k++) {
      var tt = T1 * k / 1440, j = Math.floor(tt / half), x;
      if (j >= tp.length - 1) x = tp[tp.length - 1];
      else {
        var c = tp[j] > 0 ? xf : -xf;
        x = c + (tp[j] - c) * Math.cos(W0 * (tt - j * half));
      }
      pts.push([tt, x]);
    }
    return pts;
  }
  function linear(r) {
    var g = 2 * r, wd = Math.sqrt(W0 * W0 - g * g / 4), phi = Math.atan2(g / 2, wd), pts = [];
    for (var k = 0; k <= 1440; k++) {
      var tt = T1 * k / 1440;
      pts.push([tt, Math.exp(-g * tt / 2) * Math.cos(wd * tt - phi) / Math.cos(phi)]);
    }
    return pts;
  }
  function quadratic(r) {
    var bm = 3 * Math.PI * r / (4 * W0), n = 24000, h = T1 / n, x = 1, v = 0, pts = [[0, 1]];
    function acc(x, v) { return -W0 * W0 * x - bm * v * Math.abs(v); }
    for (var i = 1; i <= n; i++) {
      var k1x = v, k1v = acc(x, v);
      var k2x = v + h * k1v / 2, k2v = acc(x + h * k1x / 2, v + h * k1v / 2);
      var k3x = v + h * k2v / 2, k3v = acc(x + h * k2x / 2, v + h * k2v / 2);
      var k4x = v + h * k3v, k4v = acc(x + h * k3x, v + h * k3v);
      x += h * (k1x + 2 * k2x + 2 * k3x + k4x) / 6;
      v += h * (k1v + 2 * k2v + 2 * k3v + k4v) / 6;
      if (i % 20 === 0) pts.push([i * h, x]);
    }
    return pts;
  }
  // the upper envelope of a kind at the time tt
  function envAt(kind, r, tt) { return kind === 1 ? 1 - r * tt : kind === 2 ? Math.exp(-r * tt) : 1 / (1 + r * tt); }
  // the upper envelope of a kind, as [t, A] points (the one of dry friction ends where it meets zero)
  function envelope(kind, r) {
    var pts = [], end = kind === 1 ? Math.min(T1, 1 / r) : T1;
    for (var k = 0; k <= 120; k++) {
      var tt = end * k / 120;
      pts.push([tt, envAt(kind, r, tt)]);
    }
    return pts;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      if (v.kind === 1) {
        var tp = turns(v.r / 4), n = tp.length - 1;
        return { a12: Math.abs(tp[Math.min(24, n)]), stop: 0.5 * n, say: "dry" };
      }
      if (v.kind === 2) return { a12: Math.exp(-v.r * T1), stop: null, say: "linear" };
      return { a12: 1 / (1 + v.r * T1), stop: null, say: "quadratic" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var names = NAMES[t.lang] || NAMES.en;
      for (k = 2; k <= 12; k += 2) out.push(ln("grid", X(k), Y(1.1), X(k), Y(-1.1)));
      for (k = 0; k <= 12; k += 2) out.push(tx("num", X(k), Y(-1.1) + 12, String(k)));
      out.push(tx("lab", X(12) + 8, Y(-1.1) + 12, '<tspan class="it">t</tspan> (s)', "start"));
      [-1, 1].forEach(function (y) { out.push(ln("grid", X(0), Y(y), X(12), Y(y))); });
      out.push(tx("num", X0 - 4, Y(1) + 3.5, "1", "end"), tx("num", X0 - 4, Y(0) + 3.5, "0", "end"),
        tx("num", X0 - 4, Y(-1) + 3.5, "−1", "end"));
      out.push(ln("axis", X(0), Y(0), X(12), Y(0)), ln("axis", X(0), Y(-1.1), X(0), Y(1.1)));
      out.push(tx("lab", X0 + 4, 11, '<tspan class="it">x</tspan>/<tspan class="it">x</tspan>' +
        '<tspan class="sub" dy="3">0</tspan>', "start"));
      function px(pts, s) { return pts.map(function (p) { return [X(p[0]), Y(s * p[1])]; }); }
      // the grey envelopes of the other kinds
      [1, 2, 3].forEach(function (kd) {
        if (kd === v.kind) return;
        [1, -1].forEach(function (s) { var p = px(envelope(kd, v.r), s); out.push(poly("muted", p)); });
      });
      // the live motion and its envelope
      var mot = px(v.kind === 1 ? dry(v.r) : v.kind === 2 ? linear(v.r) : quadratic(v.r), 1);
      [1, -1].forEach(function (s) { var p = px(envelope(v.kind, v.r), s); out.push(poly("ref", p)); });
      out.push(poly("path", mot));
      // the names, in the right margin at the height where the upper envelope of each kind ends (at 12 s, or at
      // zero for dry friction that has stopped). The order from the top is always quadratic, linear, dry, as
      // 1/(1 + r t) >= e^(-r t) >= 1 - r t, so each name is pushed down to 12 px under the one above it.
      var ys = [3, 2, 1].map(function (kd) { return Y(Math.max(0, envAt(kd, v.r, T1))) + 4; });
      for (k = 1; k < 3; k++) ys[k] = Math.max(ys[k], ys[k - 1] + 12);
      [3, 2, 1].forEach(function (kd, i) {
        out.push(tx(kd === v.kind ? "lab a" : "num", X(T1) + 5, ys[i], names[kd - 1], "start"));
      });
      return out.join("");
    },
  };
})());
