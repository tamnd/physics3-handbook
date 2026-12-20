/* E1, chapter 12, fig:mxw-cup. A cup of radius s on a loop C round the wire that charges a capacitor with round
   plates of radius R. Inside the radius s the plate holds the fraction s^2/R^2 of its charge, so the current of
   charges through the tube of the cup is I(1 - s^2/R^2), and the displacement current through its disc in the gap
   is I s^2/R^2. Left, the oblique view of figs/E1/e1-12-cup.py (a circle at right angles to the wire shows as an
   ellipse with the horizontal semi-axis K = 0.28 times its radius); the cup has the radius that the reader sets.
   Right, the two currents against s/R, with the live cup as two dots. At the start value, s = 0.55 R, it is the
   still picture. */
phbFigure("two-surfaces", (function () {
  var K = 0.28, XC = 2.6, RC = 1.4, XL = 4.0, XR = 4.5, R = 1.0, XG = 0.5 * (XL + XR + 0.06);
  var W = 410, H = 206, U = 37;
  function X(x) { return 8 + U * (x + 0.2); }
  function Y(y) { return 100 - U * y; }
  var GX0 = 272, GXK = 112, GY0 = 176, GYK = 112;     // panel (b): px per unit of s/R and of current/I
  function GX(u) { return GX0 + GXK * u; }
  function GY(c) { return GY0 - GYK * c; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function head(c, x1, y1, x2, y2, h, w) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  // a line with a head at its end: the class of the line, then the class of the head
  function arrow(c, hc, x1, y1, x2, y2, h, w) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    var bx = x2 - (x2 - x1) / n * h * 0.8, by = y2 - (y2 - y1) / n * h * 0.8;
    return ln(c, x1, y1, bx, by) + head(hc, x1, y1, x2, y2, h, w);
  }
  // the circle of radius r round the wire at x, in the oblique view
  function oval(c, x, r, extra) {
    return '<ellipse class="' + c + '" cx="' + f(X(x)) + '" cy="' + f(Y(0)) + '" rx="' + f(K * r * U) + '" ry="' +
      f(r * U) + '"' + (extra || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sq(s) { return it(s) + '<tspan class="sup" dy="-4">2</tspan><tspan dy="4">'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = v.s, say = u < 1e-9 ? "wire" : (u > 1 - 1e-9 ? "gap" : "both");
      return { s: u, Ic: v.I * (1 - u * u), Id: v.I * u * u, sum: v.I, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a, r0, r1, pts, u;
      var s = v.s;
      out.push(tx("num", 4, 12, "(a)", "start"), tx("num", GX0 - 26, 12, "(b)", "start"));
      // (a) the wire, the plates and the current that spreads out in the left plate
      out.push(ln("line", X(-0.1), Y(0), X(XL), Y(0)));
      out.push(oval("soft", XL + 0.06, R), oval("soft", XL, R));
      for (k = 0; k < 8; k++) {
        a = k * Math.PI / 4; r0 = 0.25; r1 = 0.8;
        out.push(arrow("soft", "fill-a", X(XL + 0.06 + K * r0 * Math.cos(a)), Y(r0 * Math.sin(a)),
          X(XL + 0.06 + K * r1 * Math.cos(a)), Y(r1 * Math.sin(a)), 4, 1.8));
      }
      out.push(oval("ground", XR + 0.06, R), oval("ground", XR, R));
      out.push(ln("line", X(XR + 0.06), Y(0), X(5.5), Y(0)));
      // the cup: a flat ring from C in to the radius s, a tube of radius s, and a disc of radius s in the gap
      var ro = { x: X(XC), y: Y(0), ax: K * RC * U, ay: RC * U }, ri = { ax: K * s * U, ay: s * U };
      pts = "M" + f(ro.x) + "," + f(ro.y - ro.ay) + " A" + f(ro.ax) + "," + f(ro.ay) + " 0 1 0 " + f(ro.x) + "," +
        f(ro.y + ro.ay) + " A" + f(ro.ax) + "," + f(ro.ay) + " 0 1 0 " + f(ro.x) + "," + f(ro.y - ro.ay) + " Z";
      if (s > 0.005) {
        pts += " M" + f(ro.x) + "," + f(ro.y - ri.ay) + " A" + f(ri.ax) + "," + f(ri.ay) + " 0 1 0 " + f(ro.x) + "," +
          f(ro.y + ri.ay) + " A" + f(ri.ax) + "," + f(ri.ay) + " 0 1 0 " + f(ro.x) + "," + f(ro.y - ri.ay) + " Z";
      }
      out.push('<path class="fill-soft" fill-rule="evenodd" opacity="0.7" d="' + pts + '"/>');
      out.push(oval("path", XC, RC, ' fill-opacity="0"'));
      if (s > 0.005) {
        out.push(oval("soft", XC, s, ' fill-opacity="0"'));
        out.push(ln("soft", X(XC), Y(s), X(XG), Y(s)), ln("soft", X(XC), Y(-s), X(XG), Y(-s)));
        out.push(oval("soft", XG, s, ' opacity="0.85"'));
      }
      out.push(arrow("force", "force head", X(0.45), Y(0.16), X(1.05), Y(0.16), 6, 3.2));
      out.push(tx("lab a", X(0.75), Y(0.16) - 6, it("I")));
      out.push(tx("lab a", X(XC - K * RC * 0.7) - 3, Y(RC * 0.72) - 3, it("C"), "end"));
      out.push(tx("lab", X(XL), Y(-R) + 13, it("R")));
      // the radius of the cup, on the right of the gap
      var xd = X(XG + 0.35);
      if (s * U > 9) {
        out.push(ln("axis", xd, Y(0) - 3, xd, Y(s) + 3), head("fill-ink", xd, Y(0) - 1, xd, Y(0), 4, 1.8),
          head("fill-ink", xd, Y(s) + 1, xd, Y(s), 4, 1.8));
        out.push(ln("ref", xd - 6, Y(s), xd + 3, Y(s)));
      }
      out.push(tx("lab", xd + 5, Math.min(Y(s / 2) + 4, Y(0) - 4), it("s"), "start"));
      // (b) the two currents against s/R
      [0.5, 1].forEach(function (q) {
        out.push(ln("grid", GX(q), GY(0), GX(q), GY(1.08)), ln("grid", GX(0), GY(q), GX(1.08), GY(q)));
      });
      out.push(ln("axis", GX(0), GY(0), GX(1.12), GY(0)), head("fill-ink", GX(1.08), GY(0), GX(1.14), GY(0), 6, 2.6));
      out.push(ln("axis", GX(0), GY(0), GX(0), GY(1.17)), head("fill-ink", GX(0), GY(1.13), GX(0), GY(1.19), 6, 2.6));
      [[0, "0"], [0.5, t.num(0.5, 1)], [1, "1"]].forEach(function (q) {
        out.push(tx("num", GX(q[0]), GY0 + 12, q[1]));
        out.push(tx("num", GX0 - 4, GY(q[0]) + 3.5, q[1], "end"));
      });
      out.push(tx("lab", GX0 + 6, GY(1.17) + 4, (t.lang === "vi" ? "dòng điện/" : "current/") + it("I"), "start"));
      out.push(tx("lab", GX(1.14), GY0 + 26, it("s") + "/" + it("R"), "end"));
      out.push(ln("ref", GX(0), GY(1), GX(1), GY(1)));
      out.push(tx("num", GX(0.75), GY(1) - 5, (t.lang === "vi" ? "tổng " : "sum ") + it("I")));
      var p1 = [], p2 = [];
      for (k = 0; k <= 50; k++) {
        u = k / 50;
        p1.push(f(GX(u)) + "," + f(GY(1 - u * u)));
        p2.push(f(GX(u)) + "," + f(GY(u * u)));
      }
      out.push('<polyline class="line" points="' + p1.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + p2.join(" ") + '"/>');
      out.push(ln("ref", GX(s), GY(0), GX(s), GY(1)));
      out.push(tx("lab", GX(0.04), GY(0.6), it("I") + "(1 − " + sq("s") + "/</tspan>" + sq("R") + ")</tspan>", "start"));
      out.push(tx("lab a", GX(0.04), GY(0.3), it("I") + sq("s") + "/</tspan>" + sq("R") + "</tspan>", "start"));
      out.push('<circle class="dot" cx="' + f(GX(s)) + '" cy="' + f(GY(1 - s * s)) + '" r="3.2"/>');
      out.push('<circle class="dot-a" cx="' + f(GX(s)) + '" cy="' + f(GY(s * s)) + '" r="3.2"/>');
      return out.join("");
    },
  };
})());
