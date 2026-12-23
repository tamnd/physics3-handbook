/* F1, chapter 5, fig:bpi-drag-curve. The drag coefficient of a smooth sphere against the Reynolds number, on log-log
   axes as figs/F1/f1-05-drag-curve.py: Re from 0.1 to 1e6 and C_D from 0.05 to 1000, the correlation of Morrison
   (2016) in the accent and the law of Stokes, C_D = 24/Re, dashed. The black dot is the ball of ex:bpi-same-re, 0.10 m
   at 15 m/s in air, Re = 9.98e4. The reader sets the fluid, air (rho = 1.204 kg/m^3, eta = 1.81e-5 Pa s) or water
   (998 kg/m^3, 1.002e-3 Pa s), the diameter D through lg(D/1 m), from 10 um to 32 cm, and the speed v. The model
   gives Re = rho v D/eta, C_D from the correlation (the law of Stokes below Re = 0.1) and the drag
   F = C_D rho v^2 A/2 with A = pi D^2/4 (eq:bpi-cd). A ring marks the sphere of the reader on the curve, dashed when
   it lies beyond the graph, at its edge; the fluid and its two values stand at the upper right. At the start values,
   the ball in air, the graph is the still picture with the ring on the dot. */
phbFigure("bpi-drag-curve", (function () {
  var W = 340, H = 246, PX0 = 52, PX1 = 330, PYT = 22, PYB = 206, XA = -1, XB = 6;
  var YA = Math.log(0.05) / Math.LN10, YB = 3;
  var FLUID = [[1.204, 1.81e-5], [998, 1.002e-3]];
  var RE_BALL = 1.204 * 15 * 0.1 / 1.81e-5;

  function cd(re) {
    return 24 / re + 2.6 * (re / 5.0) / (1 + Math.pow(re / 5.0, 1.52)) +
      0.411 * Math.pow(re / 2.63e5, -7.94) / (1 + Math.pow(re / 2.63e5, -8.0)) + 0.25 * (re / 1e6) / (1 + re / 1e6);
  }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return PX0 + (PX1 - PX0) * (x - XA) / (XB - XA); }
  function Y(y) { return PYB - (PYB - PYT) * (y - YA) / (YB - YA); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = FLUID[v.fl], D = Math.pow(10, v.e), re = p[0] * v.v * D / p[1];
      var c = re < 0.1 ? 24 / re : cd(re), F = c * 0.5 * p[0] * v.v * v.v * Math.PI * D * D / 4;
      var say = re < 0.1 ? "below" : re < 1 ? "stokes" : re < 1e3 ? "middle" : re < 2e5 ? "flat" : re <= 1e6 ? "crisis" : "beyond";
      return { D: D, Re: re, cd: c, F: F, nu: p[1] / p[0], say: say };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      for (i = XA; i <= XB; i++) {
        var lx = i === 0 ? "1" : i === 1 ? "10" : "10" + sup(i < 0 ? "−" + -i : String(i));
        out.push(ln("grid", X(i), PYT, X(i), PYB), tx("num", X(i), PYB + 14, lx));
      }
      [0.1, 1, 10, 100, 1000].forEach(function (y) {
        out.push(ln("grid", PX0, Y(lg(y)), PX1, Y(lg(y))), tx("num", PX0 - 4, Y(lg(y)) + 3.5, t.num(y, y < 1 ? 1 : 0), "end"));
      });
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 + 4, PYT - 8, it("C") + sub("D"), "start"));
      out.push(tx("lab", PX1, PYB + 30, "Re", "end"));
      // the law of Stokes, the correlation and the ball of the example, as the still
      out.push(ln("line", X(-1), Y(lg(240)), X(2), Y(lg(0.24)), ' style="stroke-width:1;stroke-dasharray:4 3"'));
      var p = [];
      for (i = 0; i <= 280; i++) { var x = -1 + 7 * i / 280; p.push(f(X(x)) + "," + f(Y(lg(cd(Math.pow(10, x)))))); }
      out.push('<polyline class="path" points="' + p.join(" ") + '"/>');
      out.push(tx("lab", X(lg(2)) + 6, Y(lg(25)) + 4, "Stokes, 24/Re", "start"));
      out.push(tx("lab", X(lg(1.5e5)) - 6, Y(lg(0.2)) + 4, en ? "drag crisis" : "khủng hoảng lực cản", "end"));
      var bx = X(lg(RE_BALL)), by = Y(lg(cd(RE_BALL)));
      out.push('<circle class="dot" cx="' + f(bx) + '" cy="' + f(by) + '" r="2.8"/>');
      out.push(tx("lab", bx, by - 10, en ? "ball in air or in water" : "quả bóng"));
      // the fluid of the reader
      var fl = FLUID[v.fl];
      out.push(tx("lab", PX1 - 4, PYT + 14, en ? (v.fl ? "water" : "air") : (v.fl ? "nước" : "không khí"), "end"));
      out.push(tx("lab", PX1 - 4, PYT + 29, it("ρ") + " = " + t.num(fl[0], v.fl ? 0 : 3) + " kg/m" + sup("3"), "end"));
      var ex = v.fl ? -3 : -5;
      out.push(tx("lab", PX1 - 4, PYT + 44, it("η") + " = " + t.num(fl[1] / Math.pow(10, ex), v.fl ? 3 : 2) + " × 10" +
        sup("−" + -ex) + " Pa s", "end"));
      // the sphere of the reader: a ring on the curve, dashed at the edge when it is beyond the graph
      var rx = lg(m.Re), ry = lg(m.cd), off = rx < XA || rx > XB || ry < YA || ry > YB;
      rx = Math.min(Math.max(rx, XA), XB); ry = Math.min(Math.max(ry, YA), YB);
      out.push('<circle class="path"' + (off ? ' style="stroke-dasharray:2 2"' : "") + ' cx="' + f(X(rx)) + '" cy="' +
        f(Y(ry)) + '" r="4.5"/>');
      return out.join("");
    },
  };
})());
