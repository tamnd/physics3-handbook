/* M1, chapter 13, fig:bus-two-frames. The forces on the bob of a strap in a bus that brakes with the deceleration A,
   in the frame of the ground (a) and in the frame of the bus (b), as figs/M1/m1-13-bus-two-frames.py: the tilt is
   theta = atan(A/g) with g = 9.81 m/s^2 and the tension per unit mass is sqrt(g^2 + A^2); the bob has m = 0.20 kg
   (BUS_M of _m1_13.py). The arrows are to scale, 8 px for 1 m/s^2 of force per unit mass (K = 0.2 units of the still
   picture for 1 m/s^2, 40 px for a unit). The bus moves to the right. The start value A = 3.0 m/s^2 is the still
   picture: 17.0 degrees and 2.05 N. */
phbFigure("bus-two-frames", (function () {
  var W = 400, H = 238, G = 9.81, M = 0.2, K = 8, Y0 = 112, XS = [112, 300];
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function bf(s) { return '<tspan font-weight="700">' + s + "</tspan>"; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  // an arrow from (x1, y1) to (x2, y2) with a head of 7 px, in the class c
  function arrow(c, x1, y1, x2, y2, dash) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 1) { return ""; }
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(bx) + '" y2="' + f(by) + '"' +
      (dash ? ' stroke-dasharray="4 3"' : "") + "/>" + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) +
      " " + f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = Math.atan(v.A / G), a = Math.hypot(G, v.A);
      return { A: v.A, theta: th * 180 / Math.PI, gt: a, ft: M * a, say: v.A === 0 ? "rest" : "brake" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var th = m.theta * Math.PI / 180, s = Math.sin(th), c = Math.cos(th), FT = K * m.gt, MG = K * G, MA = K * v.A;
      XS.forEach(function (x, k) {
        var top = [x - 79 * s, Y0 - 79 * c];
        out.push(ln("muted", x, Y0, top[0], top[1]), ln("line", top[0] - 12, top[1], top[0] + 12, top[1]));
        out.push(arrow("vel", x, Y0, x - FT * s, Y0 - FT * c), arrow("vel", x, Y0, x, Y0 + MG));
        out.push('<circle class="soft" cx="' + x + '" cy="' + Y0 + '" r="5"/>');
        out.push(tx("lab", x - 0.6 * FT * s - 8, Y0 - 0.6 * FT * c + 4, bf("F") + sub("T"), "end"));
        out.push(tx("lab", x - 6, Y0 + MG - 4, it("m") + bf("g"), "end"));
        out.push(arrow("vel", x - 74, 22, x - 46, 22), tx("num", x - 42, 25.5, vi ? "phía trước" : "forward", "start"));
        out.push(tx("num", x, H - 6, k === 0 ? (vi ? "(a) hệ quy chiếu mặt đất" : "(a) frame of the ground")
          : (vi ? "(b) hệ quy chiếu xe buýt" : "(b) frame of the bus")));
      });
      // (a) the sum m a = m A points back
      var xa = XS[0], xb = XS[1];
      // an arrow of m A shorter than 16 px (A < 2 m/s^2) would end in the bob: then it is left out with its name
      if (MA >= 16) {
        out.push(arrow("force", xa, Y0, xa - MA, Y0));
        out.push(tx("lab a", xa - MA - 4, Y0 + 15, it("m") + bf("a") + " = " + it("m") + bf("A"), "end"));
      }
      out.push(tx("num", xa, Y0 + 98, MA > 0 ? (vi ? "tổng hướng về phía sau" : "the sum points back")
        : (vi ? "tổng bằng không" : "the sum is zero")));
      // (b) the inertial force -m A points forward, and the three forces close into a triangle
      if (MA > 0) { out.push(ln("ref", xb, Y0 + MG, xb + MA, Y0 + MG), ln("ref", xb + MA, Y0 + MG, xb, Y0)); }
      if (MA >= 16) {
        out.push(arrow("force", xb, Y0, xb + MA, Y0, true));
        out.push(tx("lab a", xb + MA + 4, Y0 + 15, "\u2212" + it("m") + bf("A"), "start"));
      }
      out.push(tx("num", xb, Y0 + 98, vi ? "tổng bằng không" : "the sum is zero"));
      return out.join("");
    },
  };
})());
