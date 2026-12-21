/* M1, chapter 11, fig:tunnel-through-earth. (a) The Earth and a straight tunnel at the distance d from the centre,
   with the nine dots of the still picture (the ball of a uniform Earth at the times T/16 apart) and the ball at the
   time t. (b) The position x/R along a tunnel through the centre against the time in minutes: the uniform Earth
   (dashed) and PREM (accent), the run of figs/M1/m1-11-tunnel-through-earth.py (velocity Verlet in 1 s steps with
   g(r) of prem_profile in figs/M1/_m1_11.py), with the two balls at the time t. After it reaches the far end each
   ball comes back the same way. */
phbFigure("tunnel-through-earth", (function () {
  var G = 6.67430e-11, GM_E = 3.986004e14, R_MEAN = 6.371e6, PREM_A = 6371.0e3;
  var OM = Math.sqrt(GM_E / Math.pow(R_MEAN, 3));       // 1/s, the angular frequency of a uniform Earth
  var PREM = [  // PREM, Dziewonski and Anderson 1981, Table 1: top radius in km, density in g/cm^3 as a cubic in r/a
    [1221.5, [13.0885, 0.0, -8.8381, 0.0]], [3480.0, [12.5815, -1.2638, -3.6426, -5.5281]],
    [5701.0, [7.9565, -6.4761, 5.5283, -3.0807]], [5771.0, [5.3197, -1.4836, 0.0, 0.0]],
    [5971.0, [11.2494, -8.0298, 0.0, 0.0]], [6151.0, [7.1089, -3.8045, 0.0, 0.0]],
    [6346.6, [2.6910, 0.6924, 0.0, 0.0]], [6356.0, [2.900, 0.0, 0.0, 0.0]], [6368.0, [2.600, 0.0, 0.0, 0.0]],
    [6371.0, [1.020, 0.0, 0.0, 0.0]]];
  function rho(r) {
    var x = r / PREM_A;
    for (var i = 0; i < PREM.length; i++) {
      var c = PREM[i][1];
      if (r <= PREM[i][0] * 1e3 + 1e-6) return 1000.0 * (c[0] + c[1] * x + c[2] * x * x + c[3] * Math.pow(x, 3));
    }
    return 0.0;
  }
  // prem_profile(n = 6371): the field g(r) on the edges, by the trapezoid rule on 4 pi r^2 rho
  var RS = [0.0], GS = [0.0];
  (function () {
    var n = 6371, e = [0.0, PREM_A], m = 0.0, i;
    PREM.forEach(function (p) { e.push(p[0] * 1e3); });
    for (i = 0; i <= n; i++) e.push(PREM_A * i / n);
    e.sort(function (a, b) { return a - b; });
    var edges = e.filter(function (x, k) { return k === 0 || x !== e[k - 1]; });
    for (i = 1; i < edges.length; i++) {
      var a = edges[i - 1], b = edges[i];
      if (b - a < 1e-6) continue;
      var ra = rho(a + 1e-6), rb = rho(b - 1e-6);
      m += 0.5 * (4 * Math.PI * a * a * ra + 4 * Math.PI * b * b * rb) * (b - a);
      RS.push(b); GS.push(G * m / (b * b));
    }
  })();
  function gPrem(r) {
    var lo = 0, hi = RS.length;                          // bisect_left
    while (lo < hi) { var mid = (lo + hi) >> 1; if (RS[mid] < r) lo = mid + 1; else hi = mid; }
    var i = Math.min(Math.max(lo, 1), RS.length - 1), r0 = RS[i - 1], r1 = RS[i];
    return GS[i - 1] + (GS[i] - GS[i - 1]) * (r - r0) / (r1 - r0);
  }
  function sgn(x) { return x < 0 || Object.is(x, -0) ? -1 : 1; }
  // prem_run(dt = 1 s): from rest at x = R until the ball stops at the far end; the times, positions and speeds
  var RUN = (function () {
    var dt = 1.0, x = RS[RS.length - 1], v = 0.0, t = 0.0, out = [[t, x, v]];
    var a = -gPrem(Math.abs(x)) * sgn(x);
    while (t < 6000) {
      v += 0.5 * dt * a; x += dt * v;
      a = -gPrem(Math.abs(x)) * sgn(x);
      v += 0.5 * dt * a; t += dt;
      out.push([t, x, v]);
      if (v >= 0 || x <= -RS[RS.length - 1]) break;
    }
    return out;
  })();
  var TP = RUN[RUN.length - 1][0], RE = RS[RS.length - 1], VPC = 0;
  RUN.forEach(function (p) { VPC = Math.max(VPC, Math.abs(p[2])); });
  function prem(ts) {                                   // position/R and speed at the time ts (s), going and coming back
    var back = ts > TP, s = back ? Math.min(ts - TP, TP) : ts, k = Math.min(Math.round(s), RUN.length - 1);
    return [(back ? -1 : 1) * RUN[k][1] / RE, Math.abs(RUN[k][2])];
  }

  var W = 400, H = 182, CX = 82, CY = 88, U = 70;        // (a): the centre of the Earth at (CX, CY), U px for R
  var L = 204, R = 388, T = 22, B = 150;                 // (b): t from 0 to 45 min, x/R from -1.1 to 1.1
  function X(t) { return L + (R - L) * t / 45; }
  function Y(x) { return B - (B - T) * (x + 1.1) / 2.2; }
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
  var UNI = [], PRM = [];
  for (var k = 0; k <= 270; k++) {
    var tm = 45 * k / 270;
    UNI.push(f(X(tm)) + "," + f(Y(Math.cos(OM * tm * 60))));
    PRM.push(f(X(tm)) + "," + f(Y(prem(tm * 60)[0])));
  }
  UNI = '<polyline class="alt" points="' + UNI.join(" ") + '"/>';
  PRM = '<polyline class="path" points="' + PRM.join(" ") + '"/>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = Math.sqrt(1 - v.d * v.d), ts = v.t * 60, half = Math.PI / OM / 60;
      return { d: v.d, t: v.t, len: Math.round(2 * h * R_MEAN / 1e3),
        vu: OM * h * R_MEAN * Math.abs(Math.sin(OM * ts)) / 1e3, vp: prem(ts)[1] / 1e3,
        half: half, tprem: TP / 60, vpc: VPC / 1e3,
        say: v.t === 0 ? "start" : v.t < TP / 60 ? "going" : v.t < half ? "prem" : "back" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // (a) the Earth, the tunnel, the dots T/16 apart and the ball
      var h = Math.sqrt(1 - v.d * v.d), ty = CY - U * v.d;
      out.push('<circle class="ground" cx="' + CX + '" cy="' + CY + '" r="' + U + '"/>');
      out.push(ln("line", CX - U * h, ty, CX + U * h, ty, ' stroke-width="3.5"'));
      if (v.d > 0) {
        out.push(ln("ref", CX, CY, CX, ty + 2), tx("lab", CX + 5, (CY + ty) / 2 + 4, it("d"), "start"));
      }
      out.push('<circle class="dot" cx="' + CX + '" cy="' + CY + '" r="1.8"/>');
      for (var i = 0; i < 9; i++) {
        out.push('<circle class="dot-a" cx="' + f(CX + U * h * Math.cos(Math.PI * i / 8)) + '" cy="' + f(ty) + '" r="2"/>');
      }
      var bx = CX + U * h * Math.cos(OM * v.t * 60);
      out.push('<circle class="planet" cx="' + f(bx) + '" cy="' + f(ty) + '" r="4.6"/>');
      // (b) the graph
      [0, 10, 20, 30, 40].forEach(function (s) {
        out.push(ln("grid", X(s), T, X(s), B), ln("tick", X(s), B, X(s), B + 3), tx("num", X(s), B + 13, String(s)));
      });
      [-1, 0, 1].forEach(function (x) {
        out.push(ln("grid", L, Y(x), R, Y(x)), ln("tick", L - 3, Y(x), L, Y(x)),
          tx("num", L - 5, Y(x) + 3.5, String(x).replace("-", "\u2212"), "end"));
      });
      out.push(ln("axis", L, B, R + 6, B), ln("axis", L, B, L, T - 8));
      out.push(tx("lab", (L + R) / 2, B + 27, it("t") + (vi ? " (phút)" : " (min)")));
      out.push(tx("lab", L - 4, T - 11, it("x") + "\u2009/\u2009" + it("R"), "middle"));
      out.push(UNI, PRM);
      out.push(tx("num", X(44), Y(0.78), vi ? "đồng nhất: 42,2 phút" : "uniform: 42.2 min", "end"));
      out.push(tx("lab a", X(44), Y(0.5), vi ? "PREM: 38,2 phút" : "PREM: 38.2 min", "end"));
      var p = prem(v.t * 60);
      out.push(ln("ref", X(v.t), Math.min(Y(Math.cos(OM * v.t * 60)), Y(p[0])) + 4, X(v.t), B));
      out.push('<circle class="dot" cx="' + f(X(v.t)) + '" cy="' + f(Y(Math.cos(OM * v.t * 60))) + '" r="3.2"/>');
      out.push('<circle class="dot-a" cx="' + f(X(v.t)) + '" cy="' + f(Y(p[0])) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());
