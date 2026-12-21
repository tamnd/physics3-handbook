/* F3, chapter 1, fig:vec-cross-parallelogram. a = (1.5, 0.3, 0) and b = (b_x, b_y, 0) of the sliders, their
   parallelogram, a x b (accent) and b x a = -a x b (dashed), as in the still program
   figs/F3/f3-01-cross-parallelogram.py. The view is orthographic with the camera of phb.figlib.space: eye = (cos e cos
   az, cos e sin az, sin e) with e = 24 degrees, right = z x eye, up = eye x right. The arrow under the plane is drawn
   before the parallelogram, the arrow over it after. At b = (0.5, 1.2) and az = 30 it is the still picture. */
phbFigure("cross-drag", (function () {
  var A = [1.5, 0.3, 0], EL = 24 * Math.PI / 180, K = 54, W = 460, H = 300, CX = 230, CY = 150;

  function f(x) { return Number(x).toFixed(2); }
  function r9(x) { return Math.abs(x) < 1e-12 ? 0 : x; }
  function tx(c, p, s, dx, dy, anchor) {
    return '<text class="' + c + '" x="' + f(p[0] + (dx || 0)) + '" y="' + f(p[1] + (dy || 0)) + '" text-anchor="' +
      (anchor || "middle") + '">' + s + "</text>";
  }
  function bold(s) { return '<tspan font-weight="bold">' + s + "</tspan>"; }
  function arrow(c, a, b, hc) {
    var n = Math.hypot(b[0] - a[0], b[1] - a[1]);
    if (n < 2) return "";
    var ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n, h = Math.min(7, 0.5 * n), w = h * 0.45;
    var bx = b[0] - ux * h, by = b[1] - uy * h;
    return '<line class="' + c + '" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(bx) + '" y2="' + f(by) +
      '"/><polygon class="' + (hc || c) + ' head" points="' + f(b[0]) + "," + f(b[1]) + " " + f(bx - uy * w) + "," +
      f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = r9(A[0] * v.by - A[1] * v.bx), dot = A[0] * v.bx + A[1] * v.by;
      var th = Math.hypot(v.bx, v.by) < 1e-9 ? 0 : r9(Math.atan2(Math.abs(z), dot) * 180 / Math.PI);
      return { z: z, area: Math.abs(z), th: th, say: z > 0 ? "up" : z < 0 ? "down" : "flat" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var az = v.az * Math.PI / 180, R = [-Math.sin(az), Math.cos(az), 0];
      var E = [Math.cos(EL) * Math.cos(az), Math.cos(EL) * Math.sin(az), Math.sin(EL)];
      var U = [E[1] * R[2] - E[2] * R[1], E[2] * R[0] - E[0] * R[2], E[0] * R[1] - E[1] * R[0]];
      function P(p) {
        return [CX + K * (p[0] * R[0] + p[1] * R[1] + p[2] * R[2]), CY - K * (p[0] * U[0] + p[1] * U[1] + p[2] * U[2])];
      }
      var B = [v.bx, v.by, 0], S = [A[0] + v.bx, A[1] + v.by, 0], O = P([0, 0, 0]), C = [0, 0, m.z], D = [0, 0, -m.z];
      var up = m.z > 0 ? C : D, dn = m.z > 0 ? D : C, upc = m.z > 0 ? "force" : "alt", dnc = m.z > 0 ? "alt" : "force";
      // under the plane: the arrow that points down
      if (m.z !== 0) out.push(arrow(dnc, O, P(dn), dnc === "alt" ? "fill-ink" : null));
      // the parallelogram and the axes
      if (m.area > 1e-9) {
        out.push('<polygon class="soft" points="' + [[0, 0, 0], A, S, B].map(function (p) { return P(p).map(f).join(","); }).join(" ") + '"/>');
      }
      out.push(arrow("muted", O, P([2.2, 0, 0]), "fill-ink"), arrow("muted", O, P([0, 1.9, 0]), "fill-ink"));
      out.push(tx("lab it", P([2.2, 0, 0]), "x", 0, -7), tx("lab it", P([0, 1.9, 0]), "y", 0, -7));
      // the angle from a to b in the plane
      var ta = Math.atan2(A[1], A[0]), tb = Math.atan2(v.by, v.bx), d = tb - ta, i, pts = [];
      while (d > Math.PI) d -= 2 * Math.PI;
      while (d < -Math.PI) d += 2 * Math.PI;
      if (m.area > 0.05 && Math.hypot(v.bx, v.by) > 0.4) {
        for (i = 0; i <= 24; i++) pts.push(P([0.32 * Math.cos(ta + d * i / 24), 0.32 * Math.sin(ta + d * i / 24), 0]).map(f).join(","));
        out.push('<polyline class="muted" points="' + pts.join(" ") + '"/>');
        out.push(tx("lab it", P([0.5 * Math.cos(ta + d / 2), 0.5 * Math.sin(ta + d / 2), 0]), "θ", 0, 4));
      }
      // a and b, and their names beyond the tips
      var pa = P(A), pb = P(B);
      out.push(arrow("vel", O, pa), arrow("vel", O, pb));
      function beyond(p, s) {
        var dx = p[0] - O[0], dy = p[1] - O[1], n = Math.hypot(dx, dy);
        if (n < 2) return tx("lab", O, s, 10, 16, "start");
        return tx("lab", p, s, 11 * dx / n, 11 * dy / n + 4, dx / n > 0.4 ? "start" : dx / n < -0.4 ? "end" : "middle");
      }
      out.push(beyond(pa, bold("a")), beyond(pb, bold("b")));
      if (m.area > 0.6) out.push(tx("lab", P([0.5 * S[0], 0.5 * S[1], 0]), '<tspan class="it">ab</tspan> sin <tspan class="it">θ</tspan>', 0, 4));
      // over the plane: the arrow that points up, and the names of the two cross products
      if (m.z !== 0) {
        out.push(arrow(upc, O, P(up), upc === "alt" ? "fill-ink" : null));
        out.push(tx("lab a", P(C), bold("a") + " × " + bold("b"), 9, m.z > 0 ? 4 : 10, "start"));
        out.push(tx("lab", P(D), bold("b") + " × " + bold("a"), 9, m.z > 0 ? 10 : 4, "start"));
      }
      out.push('<circle class="dot" cx="' + f(O[0]) + '" cy="' + f(O[1]) + '" r="2"/>');
      return out.join("");
    },
  };
})());
