/* M3, chapter 1, fig:cns-hoop-force. A bead on a smooth hoop of radius R = 0.20 m in a vertical plane, let go at rest
   at the angle phi0 from the top. The angle theta is measured from the lowest point, so the bead starts at
   theta0 = 180 - phi0 degrees. Energy gives v^2 = 2 g R (cos theta - cos theta0), and the radial part of Newton's
   second law gives the push of the wire F_N/mg = 3 cos theta - 2 cos theta0, positive toward the centre; for phi0 = 0
   it is 2 + 3 cos theta, the text of section 2 and figs/M3/m3-01-hoop-force.py. A bead never rises above its
   start, so an angle beyond theta0 is shown dashed and the readouts are those of the turning point theta0. Left, the
   hoop with the bead, the arc that it sweeps, the push of the wire (11 px for the weight) and the weight; right, F_N/mg
   against theta for this start, with the dot at the bead. */
phbFigure("cns-hoop", (function () {
  var G = 9.81, R = 0.20, RAD = Math.PI / 180;
  var W = 360, H = 200, CX = 86, CY = 98, RP = 64, K = 11;
  var X0 = 210, X1 = 348, YT = 22, YB = 172, FMIN = -1.5, FMAX = 5.5;
  function PX(d) { return X0 + (X1 - X0) * d / 180; }
  function PY(F) { return YB - (YB - YT) * (F - FMIN) / (FMAX - FMIN); }
  function cosd(d) {                       // exact at the multiples of 90 degrees, so that the zero of the push is 0
    if (d % 90 === 0) return [1, 0, -1, 0][(d / 90) % 4];
    return Math.cos(d * RAD);
  }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function onHoop(d, r) { return [CX + r * Math.sin(d * RAD), CY + r * Math.cos(d * RAD)]; }
  function arc(c, d0, d1, r) {
    var pts = [], k, n = Math.max(2, Math.ceil(Math.abs(d1 - d0) / 3));
    for (k = 0; k <= n; k++) { var p = onHoop(d0 + (d1 - d0) * k / n, r); pts.push(f(p[0]) + "," + f(p[1])); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  var FN = '<tspan class="it">F</tspan><tspan class="sub" dy="3">N</tspan><tspan dy="-3">\u200b</tspan>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th0 = 180 - v.p0, te = Math.min(v.th, th0), c0 = cosd(th0), ce = cosd(te);
      var F = 3 * ce - 2 * c0, u = 2 * G * R * (ce - c0);
      var say = v.th > th0 ? "unreached" : F === 0 ? "zero" : F > 0 ? "inward" : "outward";
      return { F: F, v: Math.sqrt(Math.max(0, u)), Fo: -F, te: te, th0: th0, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the hoop, the arc that the bead sweeps, the start (hollow) and the bead
      out.push(circ("line", CX, CY, RP));
      out.push(circ("dot", CX, CY, 1.6));
      if (m.th0 > 0) out.push(arc("path", -m.th0, m.th0, RP));
      var s0 = onHoop(m.th0, RP), b = onHoop(m.te, RP);
      out.push('<circle class="ref" cx="' + f(s0[0]) + '" cy="' + f(s0[1]) + '" r="4"/>');
      out.push(tx("num", s0[0] + (m.th0 > 150 ? 8 : 9), s0[1] + (m.th0 > 150 ? -6 : 0),
        vi ? "thả" : "let go", "start"));
      if (v.th > m.th0) {
        var g = onHoop(v.th, RP);
        out.push('<circle class="ref" cx="' + f(g[0]) + '" cy="' + f(g[1]) + '" r="3"/>');
      }
      // the forces: the weight (K px) and the push of the wire along the radius, inward for F > 0
      out.push(arrow("vel", b[0], b[1], b[0], b[1] + K));
      var ix = (CX - b[0]) / RP, iy = (CY - b[1]) / RP, L = K * m.F;
      if (Math.abs(L) >= 2) {
        out.push(arrow("force", b[0], b[1], b[0] + ix * L, b[1] + iy * L));
        var ex = b[0] + ix * L + ix * 8 * Math.sign(L), ey = b[1] + iy * L + iy * 8 * Math.sign(L);
        out.push(tx("lab", ex, ey + 4, FN));
      }
      out.push(circ("dot-a", b[0], b[1], 4.5));
      out.push(tx("num", CX, H - 6, '<tspan class="it">R</tspan> = ' + t.num(R, 2) + " m"));
      // the plot of F_N/mg against theta for this start
      for (k = -1; k <= 5; k++) {
        out.push(ln(k === 0 ? "ref" : "grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, k < 0 ? "−" + (-k) : String(k), "end"));
      }
      for (k = 0; k <= 180; k += 45) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4));
        if (k % 90 === 0) out.push(tx("num", PX(k), YB + 14, String(k)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("lab", X0 - 22, YT - 10, FN + "/<tspan class=\"it\">mg</tspan>", "start"));
      out.push(tx("lab", X1, YB + 27, '<tspan class="it">θ</tspan> (°)', "end"));
      out.push(tx("num", X0 + 4, PY(-1) - 4, vi ? "ra ngoài" : "outward", "start"));
      out.push(tx("num", X1 - 2, PY(4) - 4, vi ? "vào trong" : "inward", "end"));
      var pts = [], n = Math.max(1, Math.ceil(m.th0 / 2));
      for (k = 0; k <= n; k++) {
        var d = m.th0 * k / n;
        pts.push(f(PX(d)) + "," + f(PY(3 * cosd(d) - 2 * cosd(m.th0))));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(circ("dot-a", PX(m.te), PY(m.F), 3.6));
      return out.join("");
    },
  };
})());
