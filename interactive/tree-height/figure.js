/* F2, chapter 6, fig:prp-best-angle. The height of a tree and the best angle to sight it, computed from a formula, not
   simulated. The reader sets the distance d and the angle of sight theta; u(d) = 0.02 m and u(theta) = 0.5 degree are
   held. The height is H = d tan(theta), with c_d = tan(theta) and c_theta = d / cos^2(theta), and u_c(H) comes from
   eq:prp-law. The plot is the relative standard uncertainty against the angle from 0 to 90 degrees: the contribution of
   the angle, 2 u(theta) / sin(2 theta) of eq:prp-best-angle, a U with its minimum 1.745 percent at 45 degrees (ink); the
   distance, the level line u(d)/d (dashed); their root sum of squares, u_c(H)/H (accent), with a dot at the present
   angle. The band from 30 to 60 degrees, where the angle contributes at most 2.02 percent, is shaded. At d = 20.00 m
   and theta = 40 degrees the figure is the still picture figs/F2/f2-06-best-angle.py with the tree of ex:prp-tree
   marked: H = 16.782 m, u_c(H) = 0.298 m, 1.78 percent. */
phbFigure("tree-height", (function () {
  var W = 380, H = 250, X0 = 48, X1 = 366, Y0 = 210, Y1 = 46, YMAX = 6;
  var DEG = Math.PI / 180, UTH = 0.5 * DEG, UD = 0.02;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="2">' + s + '</tspan><tspan dy="-2">\u200b</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function X(deg) { return X0 + (X1 - X0) * deg / 90; }
  function Y(pc) { return Y0 - (Y0 - Y1) * Math.min(pc, YMAX + 0.3) / YMAX; }
  function angle(deg) { return 100 * 2 * UTH / Math.sin(2 * deg * DEG); }     // percent

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = Math.max(0.1, v.d), deg = Math.max(1, Math.min(89, v.th)), t = deg * DEG;
      var h = d * Math.tan(t), c = Math.cos(t);
      var ud = Math.tan(t) * UD, uth = d / (c * c) * UTH, uc = Math.sqrt(ud * ud + uth * uth);
      return {
        H: h, ud: ud, uth: uth, uc: uc, rel: 100 * uc / h, relTh: angle(deg), relD: 100 * UD / d,
        d45: h, rel45: 100 * Math.sqrt((UD / h) * (UD / h) + 4 * UTH * UTH),
        say: deg >= 30 && deg <= 60 ? "flat" : "steep",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(tx("lab", 8, 16, it("H") + " = " + it("d") + " tan " + it("θ") + " = " + t.num(m.H, 3) + " m,  " +
        it("u") + sb("c") + "(" + it("H") + ") = " + t.num(m.uc, 3) + " m (" + t.num(m.rel, 2) + " %)", "start"));
      // the band from 30 to 60 degrees
      out.push('<rect class="fill-grid" x="' + f(X(30)) + '" y="' + f(Y1) + '" width="' + f(X(60) - X(30)) +
        '" height="' + f(Y0 - Y1) + '"/>');
      // the axes
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1));
      [0, 15, 30, 45, 60, 75, 90].forEach(function (a) {
        out.push(ln("tick", X(a), Y0, X(a), Y0 + 4), tx("num", X(a), Y0 + 15, t.num(a, 0)));
      });
      [0, 1, 2, 3, 4, 5, 6].forEach(function (q) {
        out.push(ln("tick", X0 - 4, Y(q), X0, Y(q)), tx("num", X0 - 7, Y(q) + 3.5, t.num(q, 0), "end"));
      });
      out.push(tx("lab", X1, Y0 + 32, it("θ") + (vi ? " (độ)" : " (degrees)"), "end"));
      out.push(tx("lab", 8, Y1 - 10, (vi ? "độ bất định tương đối (%)" : "relative uncertainty (%)"), "start"));
      // the angle (U), the distance (level line), the combined value (accent)
      var pu = [], pc = [];
      for (var a = 3; a <= 87.01; a += 0.5) {
        var q = angle(a);
        if (q > YMAX + 0.3) continue;
        pu.push(f(X(a)) + "," + f(Y(q)));
        pc.push(f(X(a)) + "," + f(Y(Math.sqrt(q * q + m.relD * m.relD))));
      }
      out.push('<polyline class="line" points="' + pu.join(" ") + '"/>');
      out.push(ln("ref", X(0), Y(m.relD), X(90), Y(m.relD)));
      out.push('<polyline class="path" points="' + pc.join(" ") + '"/>');
      out.push(tx("num", X(88), Y(m.relD) - 4, (vi ? "khoảng cách " : "distance ") + t.num(m.relD, 2) + " %", "end"));
      // the minimum of the U at 45 degrees
      out.push('<circle class="dot" cx="' + f(X(45)) + '" cy="' + f(Y(angle(45))) + '" r="2.5"/>');
      out.push(tx("num", X(45), Y(angle(45)) + 14, t.num(angle(45), 2) + " % " + (vi ? "ở" : "at") + " 45°"));
      // the present angle
      var deg = Math.max(1, Math.min(89, v.th));
      if (m.rel <= YMAX) {
        out.push('<circle class="dot-a" cx="' + f(X(deg)) + '" cy="' + f(Y(m.rel)) + '" r="3.5"/>');
        out.push(tx("lab a", X(deg) + (deg > 60 ? -6 : 6), Y(m.rel) - 6, t.num(m.rel, 2) + " %", deg > 60 ? "end" : "start"));
      } else {
        out.push(tx("lab a", X(deg), Y1 + 10, "↑ " + t.num(m.rel, 1) + " %"));
      }
      return out.join("");
    },
  };
})());
