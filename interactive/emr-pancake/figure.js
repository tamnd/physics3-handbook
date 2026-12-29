/* R1, chapter 11, fig:emr-pancake. The field lines of a charge that moves to the right at beta c, at the moment it
   passes the centre, as figs/R1/r1-11-pancake.py. The 16 lines leave the charge at 22.5 degrees apart at rest; at
   the speed beta c the line at the angle a points at atan(gamma tan a). On the dashed circle, the accent arrows give
   the size of the field by eq:emr-moving-charge: gamma E_0 across the motion and E_0/gamma^2 along it. The thin
   accent lines mark the angle psi from the plane across the motion at which the field falls to half its value
   across, when there is one. The reader sets beta from 0 to 0.99. The start is 0.9c. */
phbFigure("emr-pancake", (function () {
  var W = 460, H = 330, CX = 170, CY = 215, R0 = 8, R = 62, L0 = 15;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, h, x1, y1, x2, y2, extra) {
    var d = Math.hypot(x2 - x1, y2 - y1);
    if (d < 8) return "";
    var ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 7 * ux, by = y2 - 7 * uy;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + h + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3.5 * uy) + "," + f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>';
  }
  var DASHED = ' stroke-dasharray="4 3"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.beta, g = 1 / Math.sqrt(1 - b * b), along = 1 / (g * g), half = 90;
      if (b > 0) {
        var x = (1 - (1 - b * b) * Math.pow(2, 2 / 3)) / (b * b);
        if (x >= 0 && x <= 1) half = Math.acos(Math.sqrt(x)) * 180 / Math.PI;
      }
      return { gamma: g, across: g, along: along, ratio: g / along, half: half,
               say: b < 1e-12 ? "rest" : (half < 90 ? "flat" : "wide") };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, a;
      var n = function (x, d) { return t.num(x, d); };
      var E0 = it("E") + sub("0");
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<circle class="muted" fill="none" cx="' + CX + '" cy="' + CY + '" r="' + R + '"' + DASHED + "/>");
      for (k = 0; k < 16; k++) {
        a = 22.5 * k * Math.PI / 180;
        a = Math.atan2(Math.sin(a), Math.cos(a) / m.gamma);
        out.push(ln("line", CX + R0 * Math.cos(a), CY - R0 * Math.sin(a), CX + R * Math.cos(a), CY - R * Math.sin(a)));
      }
      if (m.half < 90) {
        [90 - m.half, 90 + m.half, 270 - m.half, 270 + m.half].forEach(function (d) {
          var q = d * Math.PI / 180;
          out.push(ln("path a", CX + R * Math.cos(q), CY - R * Math.sin(q), CX + (R + 12) * Math.cos(q),
            CY - (R + 12) * Math.sin(q)));
        });
      }
      out.push(dot("dot", CX, CY, 3));
      var up = L0 * m.across, side = L0 * m.along;
      out.push(arrow("path", "fill-a", CX, CY - R, CX, CY - R - up), arrow("path", "fill-a", CX + R, CY, CX + R + side, CY));
      out.push(tx("lab a", CX, CY - R - up - 6, (m.across === 1 ? "" : n(m.across, 2)) + E0));
      out.push(tx("lab a", CX + R + Math.max(side, 3) + 5, CY + 4, (m.along === 1 ? "" : n(m.along, 2)) + E0, "start"));
      if (v.beta > 0) {
        out.push(arrow("line", "fill-ink", CX - 30, CY + R + 25, CX + 30, CY + R + 25));
        out.push(tx("lab", CX + 36, CY + R + 29, n(v.beta, 2) + it("c"), "start"));
      }
      var c1 = 320, sep = vi ? "; " : ", ";
      out.push(tx("lab", c1, 160, it("β") + " = " + n(v.beta, 2), "start"));
      out.push(tx("lab", c1, 182, it("γ") + " = " + n(m.gamma, 3), "start"));
      out.push(tx("lab a", c1, 204, (vi ? "vuông góc: " : "across: ") + n(m.across, 3), "start"));
      out.push(tx("lab a", c1, 226, (vi ? "dọc: " : "along: ") + n(m.along, 3), "start"));
      if (m.half < 90) out.push(tx("lab", c1, 248, it("ψ") + " = " + n(m.half, 1) + "°", "start"));
      return out.join("");
    },
  };
})());
