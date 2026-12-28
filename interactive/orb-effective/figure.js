/* M3, chapter 5, fig:orb-ueff. A body in the field U = -kappa/r, in the units mu = 1 and kappa = 1, with the
   angular momentum l and the energy E that the reader sets. The effective potential is U_eff = -1/r + l^2/(2 r^2),
   with its bottom -1/(2 l^2) at r = l^2. The body turns back where U_eff = E: with p = l^2 and
   e = sqrt(1 + 2 E l^2) these points are r = p/(1 + e) and r = p/(1 - e), the roots
   (-1 +- sqrt(1 + 2 E l^2))/(2E) written so that they hold at E = 0 too. For E >= 0 there is no far point (null,
   which the readout shows as the infinite value). Below the bottom no motion has the energy E; the model then gives
   the circle at the bottom. Left, U_eff against r with the level line of E between the turning points; right, the
   orbit u = 1/r = (1 + e cos phi)/p with the centre at a focus, scaled to fit, with a scale bar. */
phbFigure("orb-effective", (function () {
  var W = 360, H = 200;
  var X0 = 34, X1 = 172, YT = 22, YB = 166, RMAX = 4, UMIN = -1.2, UMAX = 0.6;
  var QX0 = 196, QX1 = 354, QY0 = 8, QY1 = 192;          // the box of the orbit
  var BARS = [50, 20, 10, 5, 2, 1, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01];
  function PX(r) { return X0 + (X1 - X0) * r / RMAX; }
  function PY(u) { return YB - (YB - YT) * (u - UMIN) / (UMAX - UMIN); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  // the part of the segment a-b inside the box, as [x1, y1, x2, y2, t1, t2], or null (Liang and Barsky)
  function cut(ax, ay, bx, by, bx0, by0, bx1, by1) {
    var t0 = 0, t1 = 1, dx = bx - ax, dy = by - ay, i, r;
    var p = [-dx, dx, -dy, dy], q = [ax - bx0, bx1 - ax, ay - by0, by1 - ay];
    for (i = 0; i < 4; i++) {
      if (p[i] === 0) { if (q[i] < 0) return null; continue; }
      r = q[i] / p[i];
      if (p[i] < 0) { if (r > t1) return null; if (r > t0) t0 = r; }
      else { if (r < t0) return null; if (r < t1) t1 = r; }
    }
    return [ax + t0 * dx, ay + t0 * dy, ax + t1 * dx, ay + t1 * dy, t0, t1];
  }
  // a polyline of the class c, cut to the box: one polyline for each run inside it
  function clipped(c, pts, box) {
    var out = [], run = [], k, s;
    function flush() {
      if (run.length > 1) out.push('<polyline class="' + c + '" points="' + run.join(" ") + '"/>');
      run = [];
    }
    for (k = 1; k < pts.length; k++) {
      s = cut(pts[k - 1][0], pts[k - 1][1], pts[k][0], pts[k][1], box[0], box[1], box[2], box[3]);
      if (!s) { flush(); continue; }
      if (s[4] > 0) flush();
      if (!run.length) run.push(f(s[0]) + "," + f(s[1]));
      run.push(f(s[2]) + "," + f(s[3]));
      if (s[5] < 1) flush();
    }
    flush();
    return out.join("");
  }
  function ueff(l, r) { return -1 / r + l * l / (2 * r * r); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l2 = v.l * v.l, E = v.E, emin = -1 / (2 * l2), q = 1 + 2 * E * l2, r1, r2, e, say;
      if (q < -1e-12) { r1 = l2; r2 = l2; e = 0; say = "none"; }
      else {
        e = Math.sqrt(Math.max(q, 0));
        r1 = l2 / (1 + e);
        if (E < -1e-12) { r2 = l2 / (1 - e); say = E - emin < 0.005 ? "circle" : "bound"; }
        else { r2 = null; say = Math.abs(E) <= 1e-12 ? "parabola" : "open"; }
      }
      return { r1: r1, r2: r2, e: e, emin: emin, rc: l2, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, r, ph;
      var box = [X0, YT - 10, X1, YB];
      // the plot of U_eff against r: grid, ticks, titles
      for (k = -1; k <= 0.5; k += 0.5) {
        out.push(ln(k === 0 ? "ref" : "grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, t.num(k, 1).replace("-", "\u2212"), "end"));
      }
      for (k = 0; k <= RMAX; k++) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4));
        out.push(tx("num", PX(k), YB + 14, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 10));
      out.push(tx("num", X0 - 26, YT - 12, it("U") + sub("eff"), "start"));
      out.push(tx("num", X1, YB + 27, it("r"), "end"));
      var pu = [];
      for (r = 0.01; r <= RMAX + 1e-9; r += 0.01) pu.push([PX(r), PY(ueff(v.l, r))]);
      out.push(clipped("path", pu, box));
      // the level line of E between the turning points, or dashed over the whole plot when no motion has it
      var ye = PY(v.E), xa = PX(Math.min(m.r1, RMAX)), xb = m.r2 === null ? X1 : PX(Math.min(m.r2, RMAX));
      out.push(tx("num", X1 + 4, ye + 3.5, it("E"), "start"));
      if (m.say === "none") {
        out.push(ln("ref", X0, ye, X1, ye));
        var yb = PY(m.emin);
        if (yb >= YT - 10) out.push(circ("dot", PX(m.rc), yb, 2.4));
      } else {
        if (m.r1 < RMAX) out.push(ln("line", xa, ye, xb, ye));
        if (m.r1 <= RMAX) out.push(circ("dot-a", xa, ye, 3.2));
        if (m.r2 !== null && m.r2 <= RMAX) out.push(circ("dot-a", xb, ye, 3.2));
        // the names of the turning points below the line, on the outer side, where the curve is above E
        var two = m.r2 !== null && xb - xa >= 16;
        if ((two || m.r2 === null) && xa - X0 >= 14) out.push(tx("num", xa - 6, ye + 13, it("r") + sub("1"), "end"));
        if (two && m.r2 <= RMAX && X1 - xb >= 14) out.push(tx("num", xb + 7, ye + 13, it("r") + sub("2"), "start"));
      }
      // the orbit, with the centre at a focus and the near point to the right
      var qw = QX1 - QX0, qh = QY1 - QY0, qcx = 0.5 * (QX0 + QX1), qcy = 0.5 * (QY0 + QY1), s, fx, pts = [];
      if (m.say === "none") {
        out.push(circ("dot", qcx, qcy, 3.2));
        out.push(tx("num", qcx, qcy + 20, t.lang === "vi" ? "không có quỹ đạo" : "no orbit"));
        return out.join("");
      }
      var p = m.rc, e = m.e;
      if (m.r2 !== null) {
        var a = p / (1 - e * e), b = p / Math.sqrt(1 - e * e);
        s = Math.min(0.94 * qw / (2 * a), 0.94 * qh / (2 * b));
        fx = qcx + a * e * s;
        for (k = 0; k <= 720; k++) {
          ph = k * Math.PI / 360; r = p / (1 + e * Math.cos(ph));
          pts.push([fx + r * s * Math.cos(ph), qcy - r * s * Math.sin(ph)]);
        }
      } else {
        s = 34 / m.r1;
        fx = QX1 - 26 - 34;
        var top = Math.acos(-1 / e) - 1e-4;
        for (k = -600; k <= 600; k++) {
          ph = top * k / 600; r = p / (1 + e * Math.cos(ph));
          if (r * s > 3000) continue;
          pts.push([fx + r * s * Math.cos(ph), qcy - r * s * Math.sin(ph)]);
        }
      }
      out.push(clipped("path", pts, [QX0, QY0, QX1, QY1]));
      out.push(circ("dot", fx, qcy, 3.2));
      out.push(circ("dot-a", fx + m.r1 * s, qcy, 3.2));
      if (m.r2 !== null && fx - m.r2 * s >= QX0) out.push(circ("dot-a", fx - m.r2 * s, qcy, 3.2));
      // the scale bar: the longest round length that is at most 50 px
      var bar = BARS[BARS.length - 1];
      for (k = 0; k < BARS.length; k++) { if (BARS[k] * s <= 50) { bar = BARS[k]; break; } }
      var bl = bar * s, by = QY1 - 4;
      out.push(ln("axis", QX0 + 2, by, QX0 + 2 + bl, by));
      out.push(ln("tick", QX0 + 2, by - 3, QX0 + 2, by + 3), ln("tick", QX0 + 2 + bl, by - 3, QX0 + 2 + bl, by + 3));
      out.push(tx("num", QX0 + 6 + bl, by + 3.5, t.num(bar, bar >= 1 ? 0 : bar >= 0.1 ? 1 : 2), "start"));
      return out.join("");
    },
  };
})());
