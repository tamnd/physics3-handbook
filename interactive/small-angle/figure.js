/* F3, chapter 2, fig:ser-swing-apart. theta/theta0 against t/T0 from 0 to 5 for the pendulum of the slider (ink),
   the pendulum at 10 degrees (grey) and the small-angle motion cos(2 pi t/T0) (dashed), as in the still program
   figs/F3/f3-02-swing-apart.py: theta'' = -(2 pi)^2 sin theta from rest, RK4 with the step 1e-3 T0. The accent line and
   dots mark the time of the slider; on the right the two pendulums hang side by side at that time. The period is
   1/AGM(1, cos(theta0/2)) of eq:ser-period-agm. At 90 degrees and 3.3 T0 it is the still picture. */
phbFigure("small-angle", (function () {
  var W2 = 4 * Math.PI * Math.PI, H = 1e-3, NT = 5000, TEND = 5;
  var W = 610, HH = 232, GX0 = 40, GX1 = 370, YT = 30, YB = 182, YL = 1.1;
  var P1 = 450, P2 = 540, PY = 88, L = 54;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dx="1" dy="-3">\u200a</tspan>'; }
  function agm(a, b) { for (var i = 0, c; i < 40; i++) { c = (a + b) / 2; b = Math.sqrt(a * b); a = c; } return a; }
  function period(deg) { return 1 / agm(1, Math.cos(deg * Math.PI / 360)); }
  var cache = {};
  function swing(deg) {                    // theta/theta0 at the times i H, i = 0 .. NT, by RK4 from rest
    if (cache[deg]) return cache[deg];
    var th = deg * Math.PI / 180, th0 = th, om = 0, out = new Float64Array(NT + 1), i, k1t, k1o, k2t, k2o, k3t, k3o, k4t, k4o;
    out[0] = 1;
    for (i = 0; i < NT; i++) {
      k1t = om; k1o = -W2 * Math.sin(th);
      k2t = om + H / 2 * k1o; k2o = -W2 * Math.sin(th + H / 2 * k1t);
      k3t = om + H / 2 * k2o; k3o = -W2 * Math.sin(th + H / 2 * k2t);
      k4t = om + H * k3o; k4o = -W2 * Math.sin(th + H * k3t);
      th += H / 6 * (k1t + 2 * k2t + 2 * k3t + k4t);
      om += H / 6 * (k1o + 2 * k2o + 2 * k3o + k4o);
      out[i + 1] = th / th0;
    }
    return (cache[deg] = out);
  }
  function X(t) { return GX0 + (GX1 - GX0) * t / TEND; }
  function Y(y) { return YB - (YB - YT) * (y + YL) / (2 * YL); }
  function poly(c, ys) {
    var pts = [], i;
    for (i = 0; i <= NT; i += 10) pts.push(f(X(i * H)) + "," + f(Y(ys[i])));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function pendulum(px, th, rod, bob) {
    var bx = px + L * Math.sin(th), by = PY + L * Math.cos(th);
    return ln(rod, px, PY, bx, by) + '<circle class="' + bob + '" cx="' + f(bx) + '" cy="' + f(by) + '" r="6"/>' +
      '<circle class="dot" cx="' + f(px) + '" cy="' + f(PY) + '" r="2"/>';
  }

  return {
    view: "0 0 " + W + " " + HH,
    model: function (v) {
      var T = period(v.a), T10 = period(10), N = v.t / T, N10 = v.t / T10;
      return { a: v.a, T: T, pc: 100 * (T - 1), N: N, N10: N10, lag: v.a === 10 ? 0 : N10 - N,
        say: v.a === 10 ? "same" : "more" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HH + '"/>'], i, pts = [];
      var y10 = swing(10), ya = swing(v.a), k = Math.round(v.t / H), xt = X(v.t);
      var deg = function (d) { return t.num(d, 0) + "°"; }, T0 = it("T") + sub("0");
      // the axes and the ticks
      out.push(ln("grid", GX0, Y(0), GX1, Y(0)));
      out.push(ln("axis", GX0, YB, GX1, YB), ln("axis", GX0, YB, GX0, YT - 4));
      for (i = 0; i <= 5; i++) out.push(ln("tick", X(i), YB, X(i), YB + 4), tx("num", X(i), YB + 15, String(i)));
      [-1, 0, 1].forEach(function (y) {
        out.push(ln("tick", GX0 - 4, Y(y), GX0, Y(y)), tx("num", GX0 - 6, Y(y) + 3.5, y < 0 ? "−1" : String(y), "end"));
      });
      out.push(tx("lab", GX1, YB + 32, it("t") + "/" + T0, "end"));
      out.push(tx("lab", GX0 - 6, YT - 12, it("θ") + "/" + it("θ") + sub("0"), "end"));
      // the time of the slider
      out.push(ln("path", xt, Y(-YL), xt, Y(YL)));
      // the curves: 10 degrees grey, the small-angle cosine dashed, the pendulum of the slider ink
      out.push(poly("muted", y10));
      for (i = 0; i <= 500; i++) pts.push(f(X(TEND * i / 500)) + "," + f(Y(Math.cos(2 * Math.PI * TEND * i / 500))));
      out.push('<polyline class="alt" points="' + pts.join(" ") + '"/>');
      if (v.a !== 10) out.push(poly("line", ya));
      out.push('<circle class="dot-a" cx="' + f(xt) + '" cy="' + f(Y(y10[k])) + '" r="3"/>');
      out.push('<circle class="dot-a" cx="' + f(xt) + '" cy="' + f(Y(ya[k])) + '" r="3"/>');
      var tl = t.num(v.t, Math.abs(v.t * 10 - Math.round(v.t * 10)) < 1e-9 ? 1 : 2);
      out.push(tx("lab a", xt < GX0 + 34 ? xt - 2 : xt > GX1 - 34 ? xt + 2 : xt, YT - 12,
        it("t") + " = " + tl + "\u2009" + T0, xt < GX0 + 34 ? "start" : xt > GX1 - 34 ? "end" : "middle"));
      // the labels at the right end
      var e10 = Y(y10[NT]), ea = Y(ya[NT]);
      out.push(tx("lab", GX1 + 5, e10 - 3, it("θ") + sub("0") + " = " + deg(10), "start"));
      out.push(tx("lab", GX1 + 5, e10 + 11, "cos(2π" + it("t") + "/" + T0 + ")", "start"));
      if (v.a !== 10) {
        if (Math.abs(ea - e10) < 28) ea = e10 + 26;
        out.push(tx("lab", GX1 + 5, ea + 4, it("θ") + sub("0") + " = " + deg(v.a), "start"));
      }
      // the two pendulums at the time of the slider
      [P1, P2].forEach(function (px) {
        out.push('<rect class="ground" x="' + f(px - 12) + '" y="' + f(PY - 5) + '" width="24" height="5"/>');
      });
      out.push(pendulum(P1, (10 * Math.PI / 180) * y10[k], "muted", "ground"));
      out.push(pendulum(P2, (v.a * Math.PI / 180) * ya[k], "line", "body"));
      out.push(tx("num", P1, PY + L + 24, deg(10)), tx("num", P2, PY + L + 24, deg(v.a)));
      return out.join("");
    },
  };
})());
