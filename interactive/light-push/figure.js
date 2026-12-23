/* Q1, chapter 2, fig:fst-sail. A mirror sail pushed by a beam of light that falls whole on the sail, at the angle
   theta from the normal of the sail. By eq:fst-light-force the force is (2P/c) cos(theta), at a right angle to the
   sail. The sail starts at rest and the force acts for one day, 86 400 s, so v = F t/m and d = F t^2/(2m); the sail
   stays much slower than light. Left: the sail, three rays of the beam, the reflected rays and the force, whose
   length is in proportion to cos(theta). Right: the speed after one day on a log axis, with the dashed line of
   ex:fst-laser-sail (1 kW on 1 kg at a right angle, 0.58 m/s). The start values are those of the example. */
phbFigure("light-push", (function () {
  var C = 299792458, DAY = 86400, RAD = Math.PI / 180;
  var W = 400, H = 210, OX = 140, OY = 105, HALF = 64;
  var VX = 300, VT = 22, VB = 182, V0 = -2, V1 = 4;      // the log axis of the speed: 0.01 to 10 000 m/s
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function arrow(c, x1, y1, x2, y2, hl) {
    var n = Math.hypot(x2 - x1, y2 - y1);
    if (n < 1) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(hl || 7, 0.5 * n), w = h * 0.45;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + (c === "muted" || c === "alt" ? "fill-ink" : c) +
      ' head" points="' + f(x2) + "," + f(y2) + " " + f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) +
      "," + f(by - ux * w) + '"/>';
  }
  function vy(v) { return VB - (VB - VT) * (Math.log(v) / Math.LN10 - V0) / (V1 - V0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var co = Math.cos(v.th * RAD), F = 2 * v.P * 1e3 * co / C, a = F / (v.m * 1e-3);
      return { F: F * 1e6, v: a * DAY, d: 0.5 * a * DAY * DAY / 1000, co: co, say: v.th === 0 ? "face" : "tilt" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = Math.sin(v.th * RAD), c = Math.cos(v.th * RAD);
      var tx_ = s, ty_ = -c, nx = c, ny = s;                 // along the sail and its normal, in SVG coordinates
      var ox = -Math.cos(2 * v.th * RAD), oy = -Math.sin(2 * v.th * RAD);   // the direction of the reflected rays
      [-0.6, 0, 0.6].forEach(function (k) {
        var px = OX + k * HALF * tx_, py = OY + k * HALF * ty_;
        out.push(arrow("muted", 16, py, px - 2, py, 6));
        var o = v.th === 0 ? 4 : 0;                          // at a right angle the reflected ray is drawn beside
        out.push(arrow("alt", px, py + o, px + 52 * ox, py + 52 * oy + o, 6));
      });
      out.push('<polygon class="fill-ink" points="' + [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(function (q) {
        return f(OX + q[0] * HALF * tx_ + q[1] * 2.2 * nx) + "," + f(OY + q[0] * HALF * ty_ + q[1] * 2.2 * ny);
      }).join(" ") + '"/>');
      out.push(tx("num", OX - HALF * tx_ + 6, OY - HALF * ty_ + 14, vi ? "cánh buồm" : "sail", "start"));
      out.push(tx("num", 18, OY - 0.6 * HALF * c - 8, vi ? "chùm sáng" : "beam", "start"));
      out.push(ln("ref", OX, OY, OX + 92, OY));
      if (v.th >= 6) {
        out.push('<path class="muted" d="M ' + f(OX + 26) + " " + f(OY) + " A 26 26 0 0 1 " + f(OX + 26 * nx) + " " +
          f(OY + 26 * ny) + '"/>');
        out.push(tx("lab", OX + 34 * Math.cos(v.th * RAD / 2), OY + 34 * Math.sin(v.th * RAD / 2) + 4, it("θ")));
      }
      var L = 78 * c;
      out.push(arrow("force", OX, OY, OX + L * nx, OY + L * ny, 8));
      out.push(tx("lab vel a", OX + L * nx - 14 * tx_, OY + L * ny - 14 * ty_ + 4, "F"));   // beside the tip
      // the speed after one day
      out.push(ln("axis", VX, VB, VX, VT));
      for (var k = V0; k <= V1; k++) {
        out.push(ln("tick", VX - 3, vy(Math.pow(10, k)), VX, vy(Math.pow(10, k))));
        var tv = Math.pow(10, k);
        out.push(tx("num", VX - 6, vy(tv) + 3.5, k < 0 ? t.num(tv, -k) : String(tv), "end"));
      }
      var ref = vy(2e3 * DAY / C);
      out.push(ln("ref", VX, ref, VX + 46, ref), tx("num", VX + 48, ref + 12, "1 kW, 1 kg", "start"));
      out.push(ln("path", VX, VB, VX, vy(m.v)));
      out.push('<circle class="dot-a" cx="' + f(VX) + '" cy="' + f(vy(m.v)) + '" r="3.6"/>');
      out.push(tx("lab a", VX + 8, vy(m.v) - 6, t.num(m.v, m.v < 10 ? 3 : 0) + " m/s", "start"));
      out.push(tx("lab", VX - 40, VT - 9, it("v") + (vi ? " sau một ngày (m/s)" : " after one day (m/s)"),
        "start"));
      return out.join("");
    },
  };
})());
