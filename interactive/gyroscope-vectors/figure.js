/* M1, chapter 9, fig:gyroscope-vectors. As figs/M1/m1-09-gyroscope-vectors.py: (a) from the side, the string pulls up
   at O (F_T), the weight Mg pulls down at the centre of the wheel at d from O, L points along the axle, and the torque
   about O points into the page; (b) from above, L along the axle from O, the torque across it, dL = tau dt at the tip
   of L, the axle at t + dt dashed (along L + dL) and turned by d phi, and the slow turn Omega. The numbers are those
   of ex:bicycle-wheel-precession, with g = 9.80665 m/s^2: I = M k^2, omega = 2 pi f, L = I omega, tau = M g d,
   Omega = tau/L, one turn in 2 pi/Omega. The arrows of L in both views are in proportion to L, and dL is tau dt with
   dt = 0.7 s, so that at 10 turns each second d phi is close to the 14 degrees of the still picture. */
phbFigure("gyroscope-vectors", (function () {
  var M = 2.0, K = 0.30, D = 0.20, G = 9.80665, DT = 0.7;
  var L10 = M * (K * K) * 2 * Math.PI * 10;                  // L at the start, for the scale of the arrows
  var W = 360, H = 134;
  var A = 33, AX0 = 34, AY0 = 64;                            // (a): px per unit of the still drawing, and O
  function ax(x) { return AX0 + A * x; }
  function ay(y) { return AY0 - A * (y - 1.3); }
  var BX0 = 160, BY0 = 84, B = 18, LP = 8.6;           // (b): O, px per unit, px per kg m^2/s

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function head(c, x, y, ux, uy, h) {
    var w = 0.55 * h, bx = x - ux * h, by = y - uy * h;
    return '<polygon class="' + c + ' head" points="' + f(x) + "," + f(y) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n);
    return ln(c, x1, y1, x2 - ux * h, y2 - uy * h) + head(c, x2, y2, ux, uy, h);
  }
  function ell(cx, cy, rx, ry, c) {
    return '<ellipse class="' + c + '" cx="' + f(cx) + '" cy="' + f(cy) + '" rx="' + f(rx) + '" ry="' + f(ry) + '"/>';
  }
  function bv(s) { return '<tspan class="it" font-weight="700">' + s + "</tspan>"; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3"> </tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var I = M * (K * K), w = 2 * Math.PI * v.f, L = I * w, tau = M * G * D, om = tau / L;
      return { f: v.f, I: I, w: w, L: L, tau: tau, om: om, T: 2 * Math.PI / om, r: om / w, rp: 100 * om / w, say: "fast" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // (a) from the side
      out.push(ln("line", ax(-0.5), ay(2.8), ax(0.5), ay(2.8)));
      for (var k = 0; k < 5; k++) { var hx = -0.45 + 0.22 * k; out.push(ln("muted", ax(hx), ay(2.8), ax(hx + 0.12), ay(2.92))); }
      out.push(ln("muted", ax(0), ay(2.8), ax(0), ay(1.3)));
      out.push(ln("ref", ax(0), ay(1.3) + 0.5, ax(1.5), ay(1.3) + 0.5));
      out.push('<line class="line" stroke-width="3" x1="' + f(ax(0)) + '" y1="' + f(ay(1.3)) + '" x2="' + f(ax(2.0)) + '" y2="' + f(ay(1.3)) + '"/>');
      out.push(ell(ax(1.5), ay(1.3), 0.25 * 0.95 * A, 0.95 * A, "line"), ell(ax(1.5), ay(1.3), 0.22 * 0.95 * A, 0.9 * 0.95 * A, "muted"));
      out.push(circ("dot", ax(0), ay(1.3), 2.4), tx("lab", ax(0) + 5, ay(1.3) + 14, "O", "start"));
      out.push(arrow("force", ax(0), ay(1.3), ax(0), ay(2.25)), tx("lab a", ax(0) - 6, ay(2.0) + 4, bv("F") + sub("T"), "end"));
      out.push(arrow("force", ax(1.5), ay(1.3), ax(1.5), ay(0.15)), tx("lab a", ax(1.5) + 7, ay(0.3) + 4, it("M") + bv("g"), "start"));
      var la = 0.8 * m.L / L10;                                 // the arrow of L in (a), 0.8 units at the start
      out.push(arrow("vel", ax(2.0), ay(1.3), ax(2.0 + la), ay(1.3)), tx("lab", ax(2.0 + la / 2), ay(1.3) - 7, bv("L")));
      out.push(tx("lab", ax(0.75), ay(1.3) - 5, it("d")));
      var tx0 = ax(-0.5), ty0 = ay(0.85), s = 3.6;              // the torque, into the page
      out.push(circ("soft", tx0, ty0, 5));
      out.push(ln("force", tx0 - s, ty0 - s, tx0 + s, ty0 + s), ln("force", tx0 - s, ty0 + s, tx0 + s, ty0 - s));
      out.push(tx("lab a", tx0, ty0 + 18, bv("τ")));
      // (b) from above: the axle and the wheel at t, L, tau, dL = tau dt, the axle at t + dt and the slow turn
      var lp = LP * m.L, dl = LP * m.tau * DT, phi = Math.atan2(dl, lp);
      var c = Math.cos(phi), sn = Math.sin(phi), dash = Math.hypot(lp, dl);
      var wx = BX0 + 1.5 * B;                                   // the wheel, at d from O
      out.push(ln("ref", BX0, BY0, BX0 + dash * c, BY0 - dash * sn));
      out.push('<line class="muted" stroke-width="3" x1="' + BX0 + '" y1="' + BY0 + '" x2="' + f(BX0 + 2.0 * B) + '" y2="' + BY0 + '"/>');
      out.push('<rect class="soft" x="' + f(wx - 2.5) + '" y="' + f(BY0 - 0.95 * B) + '" width="5" height="' + f(1.9 * B) + '" rx="1.5"/>');
      out.push(arrow("vel", BX0, BY0, BX0 + lp, BY0), tx("lab", BX0 + (lp + 1.5 * B + 4) / 2 + 4, BY0 + 14, bv("L")));
      out.push(arrow("force", BX0 + lp, BY0, BX0 + lp, BY0 - dl));
      var dlab = '<tspan font-weight="700">d</tspan>' + bv("L") + " = " + bv("τ") + " d" + it("t");
      out.push(tx("lab a", BX0 + lp + 6, BY0 - dl / 2 + 4, dlab, "start"));
      out.push(arrow("force", BX0, BY0, BX0, BY0 - 0.9 * B), tx("lab a", BX0 - 6, BY0 - 0.9 * B + 6, bv("τ"), "end"));
      out.push(circ("dot", BX0, BY0, 2.4), tx("lab", BX0 - 5, BY0 + 14, "O", "end"));
      var rr = Math.min(0.75 * lp, 60);                        // d phi, on an arc inside L, clear of the wheel
      if (Math.abs(rr - 1.5 * B) < 12) rr = rr < 1.5 * B ? 1.5 * B - 12 : 1.5 * B + 12;
      out.push('<path class="line" fill="none" d="M' + f(BX0 + rr) + " " + f(BY0) + " A" + f(rr) + " " + f(rr) + " 0 0 0 " +
        f(BX0 + rr * c) + " " + f(BY0 - rr * sn) + '"/>');
      var la = phi + 9 / rr;                                    // the label just above the dashed axle
      out.push(tx("lab", BX0 + rr * Math.cos(la) - 2, BY0 - rr * Math.sin(la) - 1, "d" + it("ϕ"), "end"));
      var a0 = phi + 0.08, a1 = phi + 0.42, ro = Math.min(dash + 14, (BY0 - 12) / Math.sin(a1));   // the slow turn
      var x1 = BX0 + ro * Math.cos(a0), y1 = BY0 - ro * Math.sin(a0), x2 = BX0 + ro * Math.cos(a1), y2 = BY0 - ro * Math.sin(a1);
      var ux = -Math.sin(a1), uy = -Math.cos(a1);
      out.push('<path class="line" fill="none" d="M' + f(x1) + " " + f(y1) + " A" + f(ro) + " " + f(ro) + " 0 0 0 " +
        f(x2 - 5 * ux) + " " + f(y2 - 5 * uy) + '"/>', head("vel", x2, y2, ux, uy, 6));
      var am = (a0 + a1) / 2;
      out.push(tx("lab", BX0 + (ro + 8) * Math.cos(am), BY0 - (ro + 8) * Math.sin(am) + 4, it("Ω"), "start"));
      out.push(tx("lab", 74, H - 6, vi ? "(a) nhìn từ bên cạnh" : "(a) from the side"));
      out.push(tx("lab", 250, H - 6, vi ? "(b) nhìn từ trên xuống" : "(b) from above"));
      return out.join("");
    },
  };
})());
