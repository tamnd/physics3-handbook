/* M3, chapter 2, fig:lag-multiplier. A bead of 5.0 g on a smooth hoop of radius R = 0.20 m, let go at rest at the
   top; the hoop turns at the rate Omega about its vertical diameter, with s = Omega/Omega_c and Omega_c = sqrt(g/R).
   The angle theta is measured from the lowest point. The multiplier of f = r - R gives the push of the wire in the
   plane of the hoop, toward the centre, F_N/mg = 2 + 3 cos theta + 2 s^2 sin^2 theta (section 05 and
   exr:lag-turning-push); for s = 0 it is 2 + 3 cos theta of ex:lag-hoop-lambda. Left, the hoop with its axis, the
   bead, the push (11 px for the weight) and the weight; right, F_N/mg against theta, for this rate (solid) and for a
   fixed hoop (dashed), with the dot at the bead. */
phbFigure("lag-multiplier", (function () {
  var G = 9.81, M = 0.005, RAD = Math.PI / 180, NEAR = 0.03;
  var W = 360, H = 200, CX = 82, CY = 102, RP = 62, K = 11;
  var X0 = 214, X1 = 348, YT = 22, YB = 172, FMIN = -1.5, FMAX = 7.5;
  function PX(d) { return X0 + (X1 - X0) * d / 180; }
  function PY(F) { return YB - (YB - YT) * (F - FMIN) / (FMAX - FMIN); }
  function cosd(d) {                       // exact at the multiples of 90 degrees
    if (d % 90 === 0) return [1, 0, -1, 0][(d / 90) % 4];
    return Math.cos(d * RAD);
  }
  function sind(d) { return d % 180 === 0 ? 0 : d % 90 === 0 ? [1, -1][((d / 90 - 1) / 2) % 2] : Math.sin(d * RAD); }
  function push(s, d) { var c = cosd(d), n = sind(d); return 2 + 3 * c + 2 * s * s * n * n; }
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
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  var FN = it("F") + '<tspan class="sub" dy="3">N</tspan><tspan dy="-3">\u200b</tspan>';
  var OC = it("Ω") + '<tspan class="sub" dy="3">c</tspan><tspan dy="-3">\u200b</tspan>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var F = push(v.s, v.th), N = F * M * G;
      var say = Math.abs(F) < NEAR ? "near" : F > 0 ? "inward" : "outward";
      return { F: F, N: N, Fo: -F, Nout: -N, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the axis of turning, the hoop and the sense of turning
      out.push(ln("ref", CX, CY - RP - 16, CX, CY + RP + 12));
      out.push(circ("line", CX, CY, RP));
      out.push(circ("dot", CX, CY, 1.6));
      if (v.s > 0) {
        out.push('<path class="line" d="M ' + f(CX - 16) + " " + f(CY - RP - 10) + " A 16 5 0 0 0 " + f(CX + 13) +
          " " + f(CY - RP - 7) + '"/>');
        out.push(arrow("vel", CX + 9, CY - RP - 6.2, CX + 15, CY - RP - 8));
        out.push(tx("num", 8, 16, it("Ω") + " = " + t.num(v.s, 2) + " " + OC, "start"));
      } else {
        out.push(tx("num", 8, 16, vi ? "vòng đứng yên" : "fixed hoop", "start"));
      }
      // the bead, the push of the wire along the radius (inward for F > 0) and the weight
      var b = onHoop(v.th, RP), ix = (CX - b[0]) / RP, iy = (CY - b[1]) / RP, L = K * m.F;
      out.push(arrow("vel", b[0], b[1], b[0], b[1] + K));
      out.push(tx("lab", b[0] + 5, b[1] + K + 5, it("mg"), "start"));
      if (Math.abs(L) >= 2) {
        out.push(arrow("force", b[0], b[1], b[0] + ix * L, b[1] + iy * L));
        var ex = b[0] + ix * (L + 10 * Math.sign(L)), ey = b[1] + iy * (L + 10 * Math.sign(L));
        if (L > 30) { ex = b[0] + ix * 0.6 * L + iy * 10; ey = b[1] + iy * 0.6 * L - ix * 10; }   // beside a long push
        out.push(tx("num", ex, ey + 4, FN));
      }
      out.push(circ("dot-a", b[0], b[1], 3.5));
      out.push(tx("num", CX, H - 6, it("R") + " = " + t.num(0.20, 2) + " m"));
      // the plot of F_N/mg against theta: grid, ticks, titles
      for (k = -1; k <= 7; k++) {
        out.push(ln(k === 0 ? "ref" : "grid", X0, PY(k), X1, PY(k)));
        if (k % 2 === 0) out.push(tx("num", X0 - 4, PY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 0; k <= 180; k += 45) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4));
        if (k % 90 === 0) out.push(tx("num", PX(k), YB + 14, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("num", X0 - 22, YT - 10, FN + "/" + it("mg"), "start"));
      out.push(tx("num", X1, YB + 27, it("θ") + " (°)", "end"));
      out.push(tx("num", X0 + 4, PY(-1) - 4, vi ? "ra ngoài" : "outward", "start"));   // between the lines 0 and -1
      // the push for a fixed hoop (dashed) and for this rate (solid), and the bead
      var p0 = [], p1 = [];
      for (k = 0; k <= 180; k += 3) {
        p0.push(f(PX(k)) + "," + f(PY(push(0, k))));
        p1.push(f(PX(k)) + "," + f(PY(push(v.s, k))));
      }
      if (v.s > 0) out.push('<polyline class="alt" points="' + p0.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + p1.join(" ") + '"/>');
      out.push(circ("dot-a", PX(v.th), PY(m.F), 3.6));
      return out.join("");
    },
  };
})());
