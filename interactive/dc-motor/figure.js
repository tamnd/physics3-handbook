/* E1, chapter 7, fig:mag-motor. A direct current motor with one coil and a commutator, as in figs/E1/e1-07-motor.py.
   (a) The coil, 1.1 high and 1.2 wide with its centre at the height 0.75, turns about a vertical axis between the
   poles N and S, B = B x. The oblique drawing is the one of the still program: (x, y, z) goes to
   (x - 0.55 y cos 32°, z + 0.55 y sin 32°). The plane of the coil holds the vertical and T = (-sin phi, cos phi, 0),
   so its normal is at the angle phi from B and the torque is m B sin phi. The split ring at the height -0.35 turns
   with the coil; its gaps lie along T. The brushes stay on the sides, so the side of the coil on the N side (x < 0)
   always carries the current up. (b) The torque in units of m B against phi: sin phi without the commutator (grey,
   dashed), |sin phi| with it (accent), and the average 2/pi (dotted). The still picture has phi = 60°. The readout is
   for the coil of ex:mag-coil-torque, m B = 100 × 0.50 A × 6.0e-4 m^2 × 0.20 T = 6.0e-3 N m, and its average
   torque (2/pi) m B = 3.8e-3 N m in ex:mag-toy-motor. */
phbFigure("dc-motor", (function () {
  var MB = 100 * 0.5 * 6.0e-4 * 0.2, AVG = 2 / Math.PI;
  var A_ = 1.1, B_ = 1.2, K = 0.55, PHI = 32 * Math.PI / 180, Z0 = 0.75, ZR = -0.35, YB = -1.25;
  var S = 44, XA = 110, YA = 88, W = 468, H = 196;
  var GX0 = 262, GX1 = GX0 + 170, GYC = 84, GH = 2.4 * S;

  function X(x) { return XA + S * x; }
  function Y(z) { return YA - S * z; }
  function P(p) { return [X(p[0] - K * p[1] * Math.cos(PHI)), Y(p[2] + K * p[1] * Math.sin(PHI))]; }
  function GX(u) { return GX0 + (GX1 - GX0) * u / (2 * Math.PI); }
  function GY(y) { return GYC - GH / 2.2 * y; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function pl(c, pts, extra) {
    return '<polyline class="' + c + '" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function pg(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + '"/>';
  }
  function rect(c, x0, y0, x1, y1) {
    return '<rect class="' + c + '" x="' + f(Math.min(x0, x1)) + '" y="' + f(Math.min(y0, y1)) + '" width="' +
      f(Math.abs(x1 - x0)) + '" height="' + f(Math.abs(y1 - y0)) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, hc, a, b, hl) {
    var n = Math.sqrt((b[0] - a[0]) * (b[0] - a[0]) + (b[1] - a[1]) * (b[1] - a[1])), ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n;
    var h = Math.min(hl || 6, 0.6 * n), w = h * 0.5, bx = b[0] - ux * h, by = b[1] - uy * h;
    return ln(c, a[0], a[1], bx, by) + pg(hc, [b, [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function bold(s) { return '<tspan class="it" font-weight="700">' + s + "</tspan>"; }
  function add(a, b) { return [a[0] + b[0], a[1] + b[1], a[2] + b[2]]; }
  function mul(k, a) { return [k * a[0], k * a[1], k * a[2]]; }
  function sine(deg) { var s = Math.sin(deg * Math.PI / 180); return Math.abs(s) < 1e-9 ? 0 : s; }

  function motor(phi, vi) {
    var out = [], th = phi * Math.PI / 180, T = [-Math.sin(th), Math.cos(th), 0], Z = [0, 0, 1];
    // the poles and the field
    [[-2.25, -1.5, "N"], [1.5, 2.25, "S"]].forEach(function (p) {
      out.push(rect("ground", X(p[0]), Y(-0.05), X(p[1]), Y(1.6)), tx("lab", X((p[0] + p[1]) / 2), Y(0.78) + 4, p[2]));
    });
    [0.25, 1.3].forEach(function (z) { out.push(arrow("path", "fill-a", [X(-1.45), Y(z)], [X(1.45), Y(z)])); });
    out.push(tx("lab a", X(1.45) - 4, Y(1.3) - 6, bold("B"), "end"));
    // the axis and the coil
    var ax0 = P([0, 0, ZR - 0.25]), ax1 = P([0, 0, Z0 + A_ / 2 + 0.3]);
    out.push(ln("ref", ax0[0], ax0[1], ax1[0], ax1[1]));
    var s1 = mul(B_ / 2, T), s2 = mul(-B_ / 2, T), h = mul(A_ / 2, Z), c0 = mul(Z0, Z);
    out.push(pg("line", [add(c0, add(s1, mul(-1, h))), add(c0, add(s1, h)), add(c0, add(s2, h)), add(c0, add(s2, mul(-1, h)))].map(P)));
    // the current runs up the side of the coil on the N side: the commutator sees to that
    var side = sine(phi) < 0 ? s2 : s1;
    var lo = P(add(c0, add(side, mul(-1, h)))), hi = P(add(c0, add(side, h)));
    var mx = (lo[0] + hi[0]) / 2, my = (lo[1] + hi[1]) / 2, dx = hi[0] - lo[0], dy = hi[1] - lo[1], dn = Math.sqrt(dx * dx + dy * dy);
    var ux = dx / dn, uy = dy / dn, nx = uy, ny = -ux, off = 0.14 * S, half = 0.35 * S / 2;
    out.push(arrow("force", "force head", [mx + nx * off - ux * half, my + ny * off - uy * half], [mx + nx * off + ux * half, my + ny * off + uy * half]));
    out.push(tx("lab a", mx + nx * (off + 9), my + ny * (off + 9) + 4, it("I")));
    // the split ring: two halves with gaps along the plane of the coil
    var g = Math.atan2(T[1], T[0]) * 180 / Math.PI;
    function half_(a0, a1) {
      var pts = [], k, n = 40;
      for (k = 0; k < n; k++) {
        var u = (a0 + (a1 - a0) * k / (n - 1)) * Math.PI / 180;
        pts.push(P([0.32 * Math.cos(u), 0.32 * Math.sin(u), ZR]));
      }
      return pts;
    }
    var h1 = half_(g + 12, g + 168), h2 = half_(g + 192, g + 348);
    out.push(pl("line", h1, ' stroke-width="2.2"'), pl("line", h2, ' stroke-width="2.2"'));
    var e1 = h1[20], e2 = h2[20];
    out.push(pl("line", [P(add(c0, add(s1, mul(-1, h)))), P([0.6 * s1[0], 0.6 * s1[1], ZR + 0.25]), e2]));
    out.push(pl("line", [P(add(c0, add(s2, mul(-1, h)))), P([0.6 * s2[0], 0.6 * s2[1], ZR + 0.25]), e1]));
    // the brushes, the wires and the battery
    out.push(rect("fill-ink", X(-0.34), Y(ZR - 0.07), X(-0.56), Y(ZR + 0.07)), rect("fill-ink", X(0.34), Y(ZR - 0.07), X(0.56), Y(ZR + 0.07)));
    out.push(tx("num", X(-0.87), Y(ZR + 0.2) + 3, vi ? "chổi than" : "brush"), tx("num", X(0), Y(ZR - 0.42) + 3, vi ? "bộ góp" : "commutator"));
    out.push(pl("line", [[X(-0.56), Y(ZR)], [X(-0.9), Y(ZR)], [X(-0.9), Y(YB)], [X(-0.07), Y(YB)]]));
    out.push(pl("line", [[X(0.56), Y(ZR)], [X(0.9), Y(ZR)], [X(0.9), Y(YB)], [X(0.07), Y(YB)]]));
    out.push(rect("fill-ink", X(-0.07) - 1.1, Y(YB + 0.13), X(-0.07) + 1.1, Y(YB - 0.13)));     // the short thick plate, -
    out.push(ln("line", X(0.07), Y(YB + 0.26), X(0.07), Y(YB - 0.26)));                           // the long thin plate, +
    out.push(tx("num", X(0.07) + 8, Y(YB + 0.2) + 3, "+", "start"));
    return out.join("");
  }

  function graph(phi, vi) {
    var out = [], k, n = 120, u = phi * Math.PI / 180, sn = [], ab = [];
    [-1, 0, 1].forEach(function (y) {
      out.push(ln("grid", GX0, GY(y), GX1, GY(y)), tx("num", GX0 - 5, GY(y) + 3.5, y < 0 ? "−1" : String(y), "end"));
    });
    [[0, "0"], [Math.PI, it("π")], [2 * Math.PI, "2" + it("π")]].forEach(function (p) {
      out.push(ln("grid", GX(p[0]), GY(1.1), GX(p[0]), GY(-1.1)), tx("num", GX(p[0]), GY(-1.1) + 13, p[1]));
    });
    out.push(ln("axis", GX0, GY(-1.1), GX1, GY(-1.1)), ln("axis", GX0, GY(-1.1), GX0, GY(1.1)));
    out.push(ln("line", GX0, GY(0), GX1, GY(0), ' stroke-width="0.9"'));
    out.push(tx("lab", GX1 + 8, GY(-1.1) - 3, it("φ"), "start"));
    out.push(tx("lab", GX0, GY(1.1) - 7, it("τ") + "/" + it("m") + it("B"), "middle"));
    for (k = 0; k <= n; k++) {
      var x = 2 * Math.PI * k / n;
      sn.push([GX(x), GY(Math.sin(x))]); ab.push([GX(x), GY(Math.abs(Math.sin(x)))]);
    }
    out.push(pl("alt", sn), pl("path", ab));
    out.push(ln("line", GX0, GY(AVG), GX1, GY(AVG), ' stroke-dasharray="1.5 2.5"'));
    out.push(tx("num", GX1 + 4, GY(AVG) + 3.5, "2/" + it("π"), "start"));
    // the names of the curves: two lines in the free corner under the first arch, and one line over the graph
    out.push(tx("num", GX(0.06), GY(-0.45) + 3.5, vi ? "không có" : "without", "start"),
      tx("num", GX(0.06), GY(-0.45) + 15, vi ? "bộ góp" : "the commutator", "start"));
    out.push(tx("num a", GX1, GY(1.1) - 7, vi ? "có bộ góp" : "with the commutator", "end"));
    // the live angle: the torque with the commutator (accent) and without it (grey)
    var s = sine(phi);
    if (GX(u) < GX(0.06) + (vi ? 52 : 82)) {     // keep the line clear of the name in the lower left corner
      out.push(ln("ref", GX(u), GY(1.1), GX(u), GY(-0.3)), ln("ref", GX(u), GY(-0.98), GX(u), GY(-1.1)));
    } else out.push(ln("ref", GX(u), GY(1.1), GX(u), GY(-1.1)));
    out.push('<circle class="fill-ink" cx="' + f(GX(u)) + '" cy="' + f(GY(s)) + '" r="2.6"/>');
    out.push('<circle class="dot-a" cx="' + f(GX(u)) + '" cy="' + f(GY(Math.abs(s))) + '" r="3.2"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = sine(v.phi);
      return { phi: v.phi, tw: MB * s * 1e3, tc: MB * Math.abs(s) * 1e3, avg: MB * AVG * 1e3,
        say: s === 0 ? "zero" : (s > 0 ? "first" : "second") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(motor(v.phi, vi), graph(v.phi, vi));
      out.push(tx("num", X(0), H - 22, vi ? "(a) động cơ" : "(a) the motor"),
        tx("num", (GX0 + GX1) / 2, H - 22, vi ? "(b) mômen lực" : "(b) the torque"));
      out.push(tx("num", W / 2, H - 6, it("φ") + " = " + t.num(v.phi, 0) + "°"));
      return out.join("");
    },
  };
})());
