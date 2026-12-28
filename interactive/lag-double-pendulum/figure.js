/* M3, chapter 2, fig:lag-parting. The double pendulum of two equal rulers of length l = 0.30 m, from rest at the
   angles a1 and a2, by @eq:lag-rulers with k = g/l, solved with steps of RK4 of 2 ms, as _m3_02.rulers_rhs. A ghost
   starts 0.1 degrees away in the lower ruler. The model gives the two angles at the time t, wrapped to (-180, 180],
   and the drift D, the larger of the two wrapped differences between the run and the ghost. Left, the rulers at the
   time t, with the ghost in grey; right, theta_2 against the time up to t for the run (solid) and the ghost
   (dashed). */
phbFigure("lag-double-pendulum", (function () {
  var G = 9.81, L = 0.30, KK = G / L, H0 = 0.002, EVERY = 10, GHOST = 0.1, RAD = Math.PI / 180;
  var W = 360, H = 200, CX = 88, CY = 100, RL = 44;
  var X0 = 200, X1 = 348, YT = 22, YB = 172, TMAX = 10;
  function PX(s) { return X0 + (X1 - X0) * s / TMAX; }
  function PY(d) { return YB - (YB - YT) * (d + 180) / 360; }
  function wrap(d) { return d - 360 * Math.ceil((d - 180) / 360); }
  function rhs(y) {
    var d = y[0] - y[1], c = Math.cos(d), s = Math.sin(d);
    var r1 = -3 * s * y[3] * y[3] - 9 * KK * Math.sin(y[0]);
    var r2 = 3 * s * y[2] * y[2] - 3 * KK * Math.sin(y[1]);
    var det = 16 - 9 * c * c;
    return [y[2], y[3], (2 * r1 - 3 * c * r2) / det, (8 * r2 - 3 * c * r1) / det];
  }
  function add(y, k, a) { return [y[0] + a * k[0], y[1] + a * k[1], y[2] + a * k[2], y[3] + a * k[3]]; }
  function step(y) {
    var k1 = rhs(y), k2 = rhs(add(y, k1, H0 / 2)), k3 = rhs(add(y, k2, H0 / 2)), k4 = rhs(add(y, k3, H0));
    return [0, 1, 2, 3].map(function (i) { return y[i] + H0 / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]); });
  }
  function run(a1, a2, n) {               // the states after n steps, and theta_2 in degrees every EVERY steps
    var y = [a1 * RAD, a2 * RAD, 0, 0], tr = [a2], i;
    for (i = 1; i <= n; i++) { y = step(y); if (i % EVERY === 0) tr.push(y[1] / RAD); }
    return { y: y, tr: tr };
  }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function trace(c, tr) {                 // theta_2 against time, wrapped, broken where it passes the top
    var out = [], pts = [], k, prev = null;
    for (k = 0; k < tr.length; k++) {
      var d = wrap(tr[k]);
      if (prev !== null && Math.abs(d - prev) > 180) {
        if (pts.length > 1) out.push('<polyline class="' + c + '" points="' + pts.join(" ") + '"/>');
        pts = [];
      }
      pts.push(f(PX(k * EVERY * H0)) + "," + f(PY(d)));
      prev = d;
    }
    if (pts.length > 1) out.push('<polyline class="' + c + '" points="' + pts.join(" ") + '"/>');
    return out.join("");
  }
  function rulers(c, y, wd) {
    var jx = CX + RL * Math.sin(y[0]), jy = CY + RL * Math.cos(y[0]);
    var ex = jx + RL * Math.sin(y[1]), ey = jy + RL * Math.cos(y[1]);
    return '<polyline class="' + c + '" style="stroke-width:' + wd + '" points="' + f(CX) + "," + f(CY) + " " +
      f(jx) + "," + f(jy) + " " + f(ex) + "," + f(ey) + '"/>' + circ("dot", jx, jy, 2);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.t / H0), a = run(v.a1, v.a2, n), b = run(v.a1, v.a2 + GHOST, n);
      var th1 = wrap(a.y[0] / RAD), th2 = wrap(a.y[1] / RAD);
      var D = Math.max(Math.abs(wrap((a.y[0] - b.y[0]) / RAD)), Math.abs(wrap((a.y[1] - b.y[1]) / RAD)));
      var say = D < 1 ? "together" : D < 30 ? "apart" : "parted";
      return { th1: th1, th2: th2, D: D, say: say, ya: a.y, yb: b.y, tra: a.tr, trb: b.tr };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the rulers at the time t: the ghost in grey, then the run; the nail on top
      out.push(ln("ref", CX, CY, CX, CY + 2 * RL - 6));
      out.push(rulers("muted", m.yb, 4));
      out.push(rulers("line", m.ya, 3));
      out.push(circ("dot-a", CX, CY, 3));
      out.push(tx("num", 8, 30, it("t") + " = " + t.num(v.t, 2) + " s", "start"));
      out.push(tx("num", 8, 16, vi ? "xám: bóng mờ" : "grey: the ghost", "start"));
      // the plot of theta_2 against time: grid, ticks, titles
      for (k = -180; k <= 180; k += 90) {
        out.push(ln(k === 0 ? "ref" : "grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 0; k <= TMAX; k += 1) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + (k % 5 === 0 ? 4 : 2.5)));
        if (k % 5 === 0) out.push(tx("num", PX(k), YB + 14, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("num", X0 - 20, YT - 10, it("θ") + '<tspan class="sub" dy="3">2</tspan><tspan dy="-3">\u200b</tspan> (°)', "start"));
      out.push(tx("num", X1, YB + 27, it("t") + " (s)", "end"));
      out.push(trace("alt", m.trb));
      out.push(trace("path", m.tra));
      out.push(circ("dot-a", PX(v.t), PY(m.th2), 3.2));
      return out.join("");
    },
  };
})());
