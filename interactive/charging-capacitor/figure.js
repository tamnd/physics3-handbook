/* E1, chapter 12, fig:mxw-charging. The capacitor of example ex:mxw-one-nanofarad: round plates of radius R = 10 cm,
   d = 0.28 mm apart, so C = eps0 pi R^2/d. The voltage rises at the rate dV/dt that the reader sets, and the
   displacement current is I_d = C dV/dt. In the middle plane B = mu0 I_d r/(2 pi R^2) inside the plates and
   mu0 I_d/(2 pi r) outside. Left, the side view of figs/E1/e1-12-charging.py; the arrows of I grow as the square
   root of the current. Right, the view along the axis: the circles of B are drawn so that the same flux of B per
   length passes between two neighbours (flux_level_radii of figs/E1/_e1_12.py), with the step 0.25 divided by the
   rate. So the circles are closer for a larger rate, and at the start value, 1 V each microsecond, they are the five
   circles of the still picture. */
phbFigure("charging-capacitor", (function () {
  var EPS0 = 8.8541878188e-12, MU0 = 1.25663706127e-6, RP = 0.10, D = 2.8e-4;
  var W = 410, H = 220, UA = 44, UB = 42, BX = 305, BY = 110;
  function X(x) { return 8 + UA * (x + 2.1); }
  function Y(y) { return 110 - UA * y; }
  function PX(x) { return BX + UB * x; }
  function PY(y) { return BY - UB * y; }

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
  function arrow(c, hc, x1, y1, x2, y2, h, w) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    var bx = x2 - (x2 - x1) / n * h * 0.8, by = y2 - (y2 - y1) / n * h * 0.8;
    return ln(c, x1, y1, bx, by) + head(hc, x1, y1, x2, y2, h, w);
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function bold(s) { return '<tspan font-weight="700">' + s + "</tspan>"; }
  // the radii (in units of R) of the circles of B with the same flux per length between neighbours
  function levels(step, rmax) {
    var out = [], k, level, r;
    for (k = 1; k < 200; k++) {
      level = k * step;
      r = level <= 0.5 ? Math.sqrt(2 * level) : Math.exp(level - 0.5);
      if (r > rmax) break;
      out.push(r);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var C = EPS0 * Math.PI * RP * RP / D, Id = C * v.rate * 1e6;
      return { rate: v.rate, C: C * 1e9, Id: Id * 1e3, B: MU0 * Id / (2 * Math.PI * RP) * 1e9, say: "charge" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, L, x0;
      out.push(tx("num", 4, 12, "(a)", "start"), tx("num", PX(-2.4) - 2, 12, "(b)", "start"));
      // (a) the side view: wires, plates, the field lines of E and a circle of radius r in the middle plane
      out.push(ln("line", X(-2.0), Y(0), X(-0.3), Y(0)), ln("line", X(0.3), Y(0), X(2.0), Y(0)));
      out.push('<rect class="fill-a" x="' + f(X(-0.3) - 1.6) + '" y="' + f(Y(1)) + '" width="3.2" height="' +
        f(2 * UA) + '"/>');
      out.push('<rect class="fill-ink" x="' + f(X(0.3) - 1.6) + '" y="' + f(Y(1)) + '" width="3.2" height="' +
        f(2 * UA) + '"/>');
      [-0.85, -0.55, -0.25, 0.25, 0.55, 0.85].forEach(function (q) {
        out.push(arrow("axis", "fill-ink", X(-0.26), Y(q), X(0.26), Y(q), 5, 2.2));
      });
      out.push(tx("lab", X(0), Y(0.85) - 6, bold("E")));
      out.push(tx("lab a", X(-0.3) - 3, Y(1) - 6, "+" + it("Q"), "end"), tx("lab", X(0.3) + 3, Y(1) - 6, "−" + it("Q"), "start"));
      out.push('<ellipse class="soft" fill-opacity="0" stroke-dasharray="3 2" cx="' + f(X(0)) + '" cy="' + f(Y(0)) +
        '" rx="' + f(0.13 * UA) + '" ry="' + f(0.6 * UA) + '"/>');
      out.push(ln("ref", X(0.13), Y(0.6), X(0.55), Y(0.6)));
      out.push(ln("axis", X(0.55), Y(0.6) + 3, X(0.55), Y(0) - 3), head("fill-ink", X(0.55), Y(0.6) + 1, X(0.55), Y(0.6), 4, 1.8),
        head("fill-ink", X(0.55), Y(0) - 1, X(0.55), Y(0), 4, 1.8));
      out.push(tx("lab", X(0.55) + 5, Y(0.3) + 4, it("r"), "start"));
      // the current in the wires is I_d; its arrows grow as the square root of the rate
      L = 0.5 * Math.sqrt(v.rate);
      [-1.25, 1.25].forEach(function (xc) {
        out.push(arrow("force", "force head", X(xc - L / 2), Y(0.17), X(xc + L / 2), Y(0.17), 5.5, 3));
        out.push(tx("lab a", X(xc), Y(0.17) - 7, it("I")));
      });
      // (b) along the axis: E into the page (crosses) inside the plates, and the circles of B, clockwise
      out.push(circ("ref", PX(0), PY(0), UB, ' fill-opacity="0"'));
      for (var i = -3; i <= 3; i++) {
        for (var j = -3; j <= 3; j++) {
          var x = 0.3 * i, yy = 0.3 * j, c = 0.06 * UB, d = c / Math.SQRT2;
          if (x * x + yy * yy < 0.81 && (i || j)) {
            out.push(circ("axis", PX(x), PY(yy), c), ln("axis", PX(x) - d, PY(yy) - d, PX(x) + d, PY(yy) + d),
              ln("axis", PX(x) - d, PY(yy) + d, PX(x) + d, PY(yy) - d));
          }
        }
      }
      var radii = levels(0.25 / v.rate, 2.3), every = Math.max(1, Math.ceil(radii.length / 6));
      radii.forEach(function (r, k2) {
        out.push(circ("soft", PX(0), PY(0), r * UB, ' fill-opacity="0"'));
      });
      radii.forEach(function (r, k2) {
        if (k2 % every) return;
        var a = (90 - 25 * k2 / every) * Math.PI / 180, px = PX(r * Math.cos(a)), py = PY(r * Math.sin(a));
        var tx0 = Math.sin(a), ty0 = Math.cos(a);   // clockwise on the page, in page coordinates
        out.push(head("fill-a", px - 5 * tx0, py - 5 * ty0, px + 2.5 * tx0, py + 2.5 * ty0, 6, 2.8));
      });
      out.push(tx("lab", PX(0.72) + 2, PY(-0.72) + 12, it("R"), "start"));
      out.push(tx("lab a", PX(1.75), PY(1.85), bold("B"), "start"));   // outside the largest circle, r = 2.3 R
      return out.join("");
    },
  };
})());
