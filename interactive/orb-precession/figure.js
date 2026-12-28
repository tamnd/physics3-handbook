/* M3, chapter 5, fig:orb-rosettes. A body in the field U = -1/r - beta/r^3, in the units mu = kappa = 1 and l = 1,
   so p = 1. With u = 1/r and phi as the variable the orbit equation is u'' + u = 1 + 3 beta u^2. The body starts at
   u = 1 + e with u' = 0, where e is the eccentricity of the ellipse that beta = 0 would give. RK4 with 2000 steps a
   turn runs for 8 turns of phi. Each near point (a top of u) is found by the parabola through the three samples
   round it, and the turn of the near point in one orbit is (phi_last - phi_first)/(n - 1) - 360 degrees over the n
   near points found. The first-order rate of the section "Orbits that turn" is 6 pi beta/(kappa p^2). For beta up
   to 0.02 and e up to 0.6 nothing plunges: the inner top of the u-potential u^2/2 - u - beta u^3 lies at
   u = 15.6, far beyond u = 1.6. The figure draws the rosette, scaled to fit, with the near points and the
   directions of the first and the last of them. */
phbFigure("orb-precession", (function () {
  var DEG = 180 / Math.PI, TURNS = 8, NS = 2000, HS = 2 * Math.PI / NS, N = TURNS * NS;
  var W = 360, H = 200, CX = 180, CY = 100, RP = 90;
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
  // u at the N + 2 steps after the start, and the near points [phi, u] found in the first N steps
  function run(beta, e) {
    var u = new Float64Array(N + 3), y = 1 + e, w = 0, h = HS, k;
    function acc(z) { return 1 + 3 * beta * z * z - z; }
    u[0] = y;
    for (k = 1; k <= N + 2; k++) {
      var k1y = w, k1w = acc(y);
      var k2y = w + 0.5 * h * k1w, k2w = acc(y + 0.5 * h * k1y);
      var k3y = w + 0.5 * h * k2w, k3w = acc(y + 0.5 * h * k2y);
      var k4y = w + h * k3w, k4w = acc(y + h * k3y);
      y += h * (k1y + 2 * k2y + 2 * k3y + k4y) / 6;
      w += h * (k1w + 2 * k2w + 2 * k3w + k4w) / 6;
      u[k] = y;
    }
    var peaks = [];
    if (u[1] < u[0]) peaks.push([0, u[0]]);           // the start is a near point (u is even about phi = 0)
    for (k = 1; k <= N + 1; k++) {
      if (u[k] > u[k - 1] && u[k] >= u[k + 1]) {
        var a = u[k - 1], b = u[k], c = u[k + 1], den = a - 2 * b + c, dx = den < 0 ? 0.5 * (a - c) / den : 0;
        if ((k + dx) * h <= N * h + 1e-9) peaks.push([(k + dx) * h, b - 0.25 * (a - c) * dx]);
      }
    }
    return { u: u, peaks: peaks };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var o = run(v.beta, v.e), pk = o.peaks, n = pk.length, k, umin = Infinity;
      for (k = 0; k <= N; k++) umin = Math.min(umin, o.u[k]);
      var turn = n > 1 ? ((pk[n - 1][0] - pk[0][0]) / (n - 1) - 2 * Math.PI) * DEG : 0;
      return {
        turn: turn, first: 6 * Math.PI * v.beta * DEG, turnb: Math.abs(turn), firstb: Math.abs(6 * Math.PI * v.beta * DEG),
        n: n, rmax: 1 / umin, umin: umin,
        u: o.u, peaks: pk, say: v.beta === 0 ? "closed" : v.beta > 0 ? "forward" : "back",
      };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, ph, r;
      var s = RP / m.rmax, pts = [], pk = m.peaks;
      // the directions of the first and the last near point, out to the edge of the rosette
      if (pk.length) {
        var p0 = pk[0][0], p1 = pk[pk.length - 1][0];
        out.push(ln("ref", CX, CY, CX + RP * Math.cos(p0), CY - RP * Math.sin(p0)));
        out.push(ln("ref", CX, CY, CX + RP * Math.cos(p1), CY - RP * Math.sin(p1)));
      }
      for (k = 0; k <= N; k += 5) {
        ph = k * HS; r = 1 / m.u[k];
        pts.push(f(CX + r * s * Math.cos(ph)) + "," + f(CY - r * s * Math.sin(ph)));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(circ("dot", CX, CY, 3.2));
      for (k = 0; k < pk.length; k++) {
        r = 1 / pk[k][1];
        out.push(circ("dot-a", CX + r * s * Math.cos(pk[k][0]), CY - r * s * Math.sin(pk[k][0]), 2.8));
      }
      out.push(tx("num", 8, 18, it("β") + " = " + t.num(v.beta, 3).replace("-", "\u2212"), "start"));
      out.push(tx("num", 8, 32, it("e") + " = " + t.num(v.e, 2), "start"));
      var vi = t.lang === "vi";
      out.push(tx("num", W - 8, 18, vi ? "góc quay mỗi vòng" : "turn per orbit", "end"));
      out.push(tx("num", W - 8, 32, t.num(m.turn, 2).replace("-", "\u2212") + "°", "end"));
      out.push(tx("num", W - 8, 46, "6π" + it("β") + " = " + t.num(m.first, 2).replace("-", "\u2212") + "°", "end"));
      return out.join("");
    },
  };
})());
