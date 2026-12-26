/* M3, chapter 2, fig:lag-hoop-potential. A bead on a smooth hoop that turns at the rate Omega about its vertical
   diameter, with s = Omega/Omega_c and Omega_c = sqrt(g/R). The angle theta is measured from the lowest point. The
   effective potential of @eq:lag-hoop-ueff in units of m g R is u = -cos theta - s^2 sin^2 theta / 2. For s <= 1 its
   one minimum is the bottom, with omega/Omega_c = sqrt(1 - s^2); for s > 1 the minima sit at cos theta_b = 1/s^2,
   with omega/Omega_c = s sin theta_b (section 04). Right, u against theta from -180 to 180 degrees for this rate
   (solid) and for a fixed hoop (dashed), with the minima as dots; left, the hoop with the bead at rest at a minimum. */
phbFigure("lag-hoop-potential", (function () {
  var RAD = Math.PI / 180, EPS = 1e-6;
  var W = 360, H = 200, CX = 62, CY = 104, RP = 46;
  var X0 = 150, X1 = 348, YT = 22, YB = 172, UMIN = -4, UMAX = 1.5;
  function PX(d) { return X0 + (X1 - X0) * (d + 180) / 360; }
  function PY(u) { return YB - (YB - YT) * (u - UMIN) / (UMAX - UMIN); }
  function u(s, d) { var c = Math.cos(d * RAD), n = Math.sin(d * RAD); return -c - 0.5 * s * s * n * n; }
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
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  var OC = it("Ω") + '<tspan class="sub" dy="3">c</tspan><tspan dy="-3">\u200b</tspan>';
  var UE = it("U") + '<tspan class="sub" dy="3">eff</tspan><tspan dy="-3">\u200b</tspan>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.s, thb, w, say;
      if (s <= 1) { thb = 0; w = Math.sqrt(Math.max(0, 1 - s * s)); }
      else { thb = Math.acos(1 / (s * s)) / RAD; w = s * Math.sqrt(1 - 1 / (s * s * s * s)); }
      say = Math.abs(s - 1) < EPS ? "critical" : s < 1 ? "bottom" : "tilted";
      return { thb: thb, w: w, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the hoop, its axis, the sense of turning and the bead at rest at a minimum
      out.push(ln("ref", CX, CY - RP - 14, CX, CY + RP + 10));
      out.push(circ("line", CX, CY, RP));
      out.push(circ("dot", CX, CY, 1.6));
      if (v.s > 0) {
        out.push('<path class="line" d="M ' + f(CX - 14) + " " + f(CY - RP - 9) + " A 14 4.5 0 0 0 " + f(CX + 11) +
          " " + f(CY - RP - 6) + '"/>');
        out.push(arrow("vel", CX + 7, CY - RP - 5.4, CX + 13, CY - RP - 7));
      }
      var bx = CX + RP * Math.sin(m.thb * RAD), by = CY + RP * Math.cos(m.thb * RAD);
      if (m.thb > 0) {
        out.push(ln("ref", CX, CY, bx, by));
        out.push(circ("dot-a", 2 * CX - bx, by, 4));
      }
      out.push(circ("dot-a", bx, by, 4));
      out.push(tx("num", CX, H - 6, it("Ω") + " = " + t.num(v.s, 2) + " " + OC));
      // the plot of U_eff/mgR against theta: grid, ticks, titles
      for (k = -4; k <= 1; k++) {
        out.push(ln(k === 0 ? "ref" : "grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = -180; k <= 180; k += 90) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4));
        out.push(tx("num", PX(k), YB + 14, t.num(k, 0)));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("num", X0 - 20, YT - 10, UE + "/" + it("mgR"), "start"));
      out.push(tx("num", X1, YB + 27, it("θ") + " (°)", "end"));
      // the curve of a fixed hoop (dashed), of this rate (solid), and the minima
      var p0 = [], p1 = [];
      for (k = -180; k <= 180; k += 4) {
        p0.push(f(PX(k)) + "," + f(PY(u(0, k))));
        p1.push(f(PX(k)) + "," + f(PY(u(v.s, k))));
      }
      if (v.s > 0) out.push('<polyline class="alt" points="' + p0.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + p1.join(" ") + '"/>');
      var um = u(v.s, m.thb);
      out.push(circ("dot-a", PX(m.thb), PY(um), 3.6));
      if (m.thb > 0) {
        out.push(circ("dot-a", PX(-m.thb), PY(um), 3.6));
        out.push(tx("num", PX(m.thb), PY(um) + 14, it("θ") + '<tspan class="sub" dy="3">b</tspan>'));   // below the dot
      }
      out.push(tx("num", X1 - 2, YT + 2, it("ω") + " = " + t.num(m.w, 2) + " " + OC, "end"));
      return out.join("");
    },
  };
})());
