/* F2, chapter 8, fig:cmb-correlated. Two values of g from a short and a long pendulum read with one bent tape hook
   (ex:cmb-correlated, simulated values), combined with their covariance, computed from a formula. The fixed data:
   g_1 = 9.7905 m/s^2 (L_1 = 0.400 m) and g_2 = 9.8062 m/s^2 (L_2 = 2.000 m); the budgets without the hook, 0.0080 and
   0.0030 m/s^2; the hook within +-1.5 mm, u(delta_0) = 1.5/sqrt(3) mm, which gives each g the shared part
   (g_i/L_i) u(delta_0). So u_1 = 0.0226565 and u_2 = 0.00519907 m/s^2. The slider sets r; the covariance is
   r u_1 u_2, and eq:cmb-corr-mean gives the weight a of g_1, the mean a g_1 + (1 - a) g_2 and its u. Top: the two values
   with bars of +-u, the mean with the covariance (filled diamond) and the mean that ignores it (open diamond), on a
   line from 9.76 to 9.84 m/s^2. Bottom: the mean against r from -0.5 to 1, with dashed lines at g_1 and g_2 and at
   r = u_2/u_1 = 0.229, where the mean leaves the interval. At the start, r = 0.764, the top is the still picture
   figs/F2/f2-08-correlated.py: 9.8089 with u = 0.0040 and 9.8054 with u = 0.0051. */
phbFigure("correlated-pair", (function () {
  var G1 = 9.7905, G2 = 9.8062, L1 = 0.4, L2 = 2.0, U0 = 0.0015 / Math.sqrt(3), I1 = 0.008, I2 = 0.003;
  var S1 = G1 / L1 * U0, S2 = G2 / L2 * U0, U1 = Math.sqrt(S1 * S1 + I1 * I1), U2 = Math.sqrt(S2 * S2 + I2 * I2);
  var EDGE = U2 / U1;
  var W = 400, H = 300, X0 = 40, X1 = 380, LO = 9.76, HI = 9.84;
  var YG1 = 40, YG2 = 60, YM = 84, YI = 104, YT = 124;
  var PX0 = 56, PX1 = 380, PY0 = 162, PY1 = 262, RLO = -0.5, RHI = 1.0, MLO = 9.78, MHI = 9.82;
  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return Math.max(X0 - 4, Math.min(X1 + 4, X0 + (x - LO) / (HI - LO) * (X1 - X0))); }
  function PX(r) { return PX0 + (r - RLO) / (RHI - RLO) * (PX1 - PX0); }
  function PY(g) { return PY1 - (g - MLO) / (MHI - MLO) * (PY1 - PY0); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function bar(c, a, b, y) {
    return ln(c, a, y, b, y) + ln(c, a, y - 4, a, y + 4) + ln(c, b, y - 4, b, y + 4);
  }
  function diamond(c, x, y) {
    return '<path class="' + c + '" d="M' + f(x) + "," + f(y - 5) + " L" + f(x + 5) + "," + f(y) + " L" + f(x) + "," +
      f(y + 5) + " L" + f(x - 5) + "," + f(y) + ' Z"/>';
  }
  function comb(r) {
    var cov = r * U1 * U2, den = U1 * U1 + U2 * U2 - 2 * cov, a = (U2 * U2 - cov) / den;
    return { cov: cov, a: a, mean: a * G1 + (1 - a) * G2, um: Math.sqrt(Math.max(0, (U1 * U1 * U2 * U2 - cov * cov) / den)) };
  }
  var IND = comb(0);

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.max(-1, Math.min(1, v.r)), c = comb(r);
      return { a: c.a, mean: c.mean, um: c.um, cov: c.cov, mind: IND.mean, umind: IND.um, u1: U1, u2: U2, edge: EDGE,
        say: r === 0 ? "independent" : c.a < 0 ? "outside" : "inside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(tx("lab", 8, 16, vi ? "(a) Hai giá trị tương quan của " + it("g") + " (mô phỏng)"
        : "(a) Two correlated values of " + it("g") + " (simulated)", "start"));
      out.push(bar("line", X(G1 - U1), X(G1 + U1), YG1), '<circle class="dot" cx="' + f(X(G1)) + '" cy="' + YG1 + '" r="3"/>');
      out.push(bar("line", X(G2 - U2), X(G2 + U2), YG2), '<circle class="dot" cx="' + f(X(G2)) + '" cy="' + YG2 + '" r="3"/>');
      out.push(tx("num", X(G1 + U1) + 6, YG1 + 4, it("g") + sub("1") + (vi ? ", con lắc ngắn" : ", short pendulum"), "start"));
      out.push(tx("num", X(G2 + U2) + 6, YG2 + 4, it("g") + sub("2") + (vi ? ", con lắc dài" : ", long pendulum"), "start"));
      out.push(bar("path", X(m.mean - m.um), X(m.mean + m.um), YM), diamond("fill-a", X(m.mean), YM));
      out.push(tx("lab a", X(m.mean - m.um) - 8, YM + 4, (vi ? "có hiệp phương sai " : "with the covariance ") +
        t.num(m.mean, 4), "end"));
      out.push(bar("line", X(IND.mean - IND.um), X(IND.mean + IND.um), YI), diamond("body", X(IND.mean), YI));
      out.push(tx("num", X(IND.mean - IND.um) - 8, YI + 4, (vi ? "bỏ qua hiệp phương sai " : "ignoring it ") +
        t.num(IND.mean, 4), "end"));
      out.push(ln("axis", X0, YT, X1, YT));
      for (var k = 0; k <= 4; k++) {
        var gx = LO + 0.02 * k;
        out.push(ln("tick", X(gx), YT, X(gx), YT + 4), tx("num", X(gx), YT + 15, t.num(gx, 2)));
      }
      out.push(tx("num", X1, YT + 28, "m/s²", "end"));
      // (b) the mean against r
      out.push(tx("lab", 8, PY0 - 8, vi ? "(b) Giá trị trung bình theo " + it("r") : "(b) The mean against " + it("r"),
        "start"));
      out.push(ln("ref", PX0, PY(G2), PX1, PY(G2)), ln("ref", PX0, PY(G1), PX1, PY(G1)));
      out.push(tx("num", PX0 + 4, PY(G2) - 4, it("g") + sub("2"), "start"), tx("num", PX0 + 4, PY(G1) - 4, it("g") + sub("1"), "start"));
      out.push(ln("ref", PX(EDGE), PY0, PX(EDGE), PY1));
      out.push(tx("num", PX(EDGE) + 3, PY0 + 8, it("u") + sub("2") + "/" + it("u") + sub("1") + " = " + t.num(EDGE, 3),
        "start"));
      var pts = [];
      for (var i = 0; i <= 120; i++) {
        var rr = RLO + (0.99 - RLO) * i / 120;
        pts.push(f(PX(rr)) + "," + f(PY(comb(rr).mean)));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(PX(v.r)) + '" cy="' + f(PY(m.mean)) + '" r="3.6"/>');
      out.push(ln("axis", PX0, PY1, PX1, PY1), ln("axis", PX0, PY0, PX0, PY1));
      for (var j = 0; j <= 6; j++) {
        var rx = RLO + 0.25 * j;
        out.push(ln("tick", PX(rx), PY1, PX(rx), PY1 + 4));
        if (j % 2 === 0) out.push(tx("num", PX(rx), PY1 + 15, t.num(rx, 1)));
      }
      out.push(tx("num", PX1, PY1 + 28, it("r"), "end"));
      for (var q = 0; q <= 4; q++) {
        var gy = MLO + 0.01 * q;
        out.push(ln("tick", PX0 - 4, PY(gy), PX0, PY(gy)), tx("num", PX0 - 6, PY(gy) + 3, t.num(gy, 2), "end"));
      }
      return out.join("");
    },
  };
})());
