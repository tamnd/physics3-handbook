/* B1, chapter 5, fig:bik-geometry. The lower part of the front wheel of a bicycle from the side, the front to
   the right, as figs/B1/b1-05-geometry.py: a wheel of radius r = 0.34 m on the ground, the steering axis at the head
   angle theta, the fork blade through the axle parallel to the axis at the offset d, the trail c along the ground
   from the contact point to the point of the axis, and the normal trail c_n from the contact point to the axis.
   c = (r cos(theta) - d)/sin(theta) (eq:bik-trail), c_n = r cos(theta) - d (eq:bik-normal-trail), and the steer
   torque at a lean of 5 degrees is tau = F_N,F c_n sin(5 degrees) with F_N,F = 0.40 x 80 kg x 9.81 m/s^2
   (eq:bik-steer-torque). Drawn at 440 px for each metre; the distances c, c_n and d are drawn to the same scale. */
phbFigure("bik-trail", (function () {
  var R = 0.34, FN = 0.40 * 80 * 9.81, RAD = Math.PI / 180;
  var W = 320, H = 228, K = 440, OX = 145, OY = 196;
  function X(x) { return OX + K * x; }
  function Y(y) { return OY - K * y; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function dim(x1, y1, x2, y2, lab, lx, ly, anchor) {   // a dimension line with two small bars and its name
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)) || 1, px = -(y2 - y1) / n * 4, py = (x2 - x1) / n * 4;
    return ln("line", x1, y1, x2, y2) + ln("line", x1 - px, y1 - py, x1 + px, y1 + py) +
      ln("line", x2 - px, y2 - py, x2 + px, y2 + py) + tx("lab it", lx, ly, lab, anchor);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t = v.th * RAD, cn = R * Math.cos(t) - v.d / 1000, c = cn / Math.sin(t);
      var say = Math.abs(c) < 0.003 ? "zero" : c > 0 ? "positive" : "negative";
      return { c: 1000 * c, cn: 1000 * cn, tau: FN * cn * Math.sin(5 * RAD), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts;
      var th = v.th * RAD, ux = -Math.cos(th), uy = Math.sin(th), nx = Math.sin(th), ny = Math.cos(th);
      var c = m.c / 1000, cn = m.cn / 1000, d = v.d / 1000, top = OY / K;
      // the ground, hatched below
      for (k = 12; k <= 312; k += 12) out.push(ln("tick", k, OY, k - 5, OY + 7));
      out.push(ln("line", 4, OY, 316, OY));
      // the lower part of the wheel: the tyre and the rim, up to the top of the picture
      [[R, "line"], [R - 0.03, "muted"]].forEach(function (q) {
        var amax = Math.acos(Math.max(-1, (R - top) / q[0])), a;
        pts = [];
        for (a = -amax; a <= amax + 1e-9; a += amax / 60)
          pts.push(f(X(q[0] * Math.sin(a))) + "," + f(Y(R - q[0] * Math.cos(a))));
        out.push('<polyline class="' + q[1] + '" fill="none" points="' + pts.join(" ") + '"/>');
      });
      // the steering axis through the point (c, 0), and the fork blade through the axle (0, r), parallel to it
      var sb = -0.03 / uy, st = top / uy, sf = (top - R) / uy;
      out.push(ln("ref", X(c + sb * ux), Y(sb * uy), X(c + st * ux), Y(st * uy)));
      out.push('<line class="line" style="stroke-width:3" x1="' + f(X(0)) + '" y1="' + f(Y(R)) + '" x2="' +
        f(X(sf * ux)) + '" y2="' + f(Y(R + sf * uy)) + '"/>');
      out.push(circ("dot", X(0), Y(R), 3), circ("dot", X(0), Y(0), 2.6));
      // the offset d, from the axis to the axle at right angles to the axis
      var fx = -d * nx, fy = R - d * ny;
      if (d > 0.004) out.push(dim(X(fx), Y(fy), X(0), Y(R), "d", X(0) + 9, Y(R) + 4, "start"));
      // the head angle at the point of the axis on the ground, between the ground behind it and the axis
      var r0 = 26;
      out.push('<path class="muted" fill="none" d="M ' + f(X(c) - r0) + " " + f(OY) + " A " + r0 + " " + r0 +
        " 0 0 1 " + f(X(c) + r0 * ux) + " " + f(OY - r0 * uy) + '"/>');
      var hx = Math.cos(Math.PI - th / 2), hy = Math.sin(Math.PI - th / 2);
      out.push(tx("lab it", X(c) + (r0 + 9) * hx, OY - (r0 + 9) * hy + 4, "θ"));
      // the trail c below the ground and the normal trail c_n from the contact point to the axis
      if (Math.abs(c) > 0.004) out.push(dim(X(0), OY + 14, X(c), OY + 14, "c", X(c / 2), OY + 28));
      var qx = cn * nx, qy = cn * ny;
      if (Math.abs(cn) > 0.004) {
        out.push(ln("force", X(0), Y(0), X(qx), Y(qy)));
        out.push(tx("lab", X(qx) + (cn > 0 ? 7 : -7), Y(qy) - 3,
          '<tspan class="it">c</tspan><tspan class="sub" dy="3">n</tspan>', cn > 0 ? "start" : "end"));
      }
      // the direction of travel
      out.push(tx("num", 284, 214, t.lang === "vi" ? "phía trước" : "front", "end"),
        ln("line", 288, 211, 308, 211), '<path class="fill-ink" d="M 312 211 L 305 208 L 305 214 Z"/>');
      return out.join("");
    },
  };
})());
