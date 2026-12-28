/* M3, chapter 4, fig:noe-hoop-energy. A bead of 5.0 g on a hoop of radius R = 0.12 m that turns at the rate Omega
   about its vertical diameter; the reader sets Omega. The bead is let go at rest on the hoop at theta1 = 20 degrees
   from the bottom. With A = m R^2 Omega^2 / 2 and B = m g R, the effective potential is
   U_eff = -A sin^2 theta - B cos theta = A c^2 - B c - A with c = cos theta, and the energy function of
   @eq:noe-hoop-h is h = U_eff(theta1). The bead turns back where U_eff = h again: c1 + c2 = B/A, so
   cos theta2 = 2 g/(R Omega^2) - cos theta1. When that is 1 or more the bottom is the one hollow, and the bead swings
   through it to -theta1. The energy along the swing is E = h + 2 A sin^2 theta (@eq:noe-hoop-e-h). Left, the hoop
   with the bead at its start and where it turns back; right, U_eff against theta, the level line of h and the
   energy E (dashed) between the two angles, all in mJ. */
phbFigure("noe-hoop", (function () {
  var RAD = Math.PI / 180, G = 9.81, R = 0.12, MB = 0.005, TH1 = 20 * RAD;
  var W = 360, H = 200, CX = 62, CY = 96, RP = 46;
  var X0 = 150, X1 = 348, YT = 22, YB = 168, UMIN = -16, UMAX = 24;
  function PX(d) { return X0 + (X1 - X0) * (d + 180) / 360; }
  function PY(u) { return YB - (YB - YT) * (u - UMIN) / (UMAX - UMIN); }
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
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function hoopAt(d) { return [CX + RP * Math.sin(d * RAD), CY + RP * Math.cos(d * RAD)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 0.5 * MB * R * R * v.om * v.om * 1e3, b = MB * G * R * 1e3;      // mJ
      var ueff = function (th) { var s = Math.sin(th); return -a * s * s - b * Math.cos(th); };
      var h = ueff(TH1), c2 = a > 0 ? b / a - Math.cos(TH1) : Infinity, th2, say;
      if (c2 >= 1) { th2 = -TH1; say = v.om === 0 ? "still" : "through"; }
      else { th2 = Math.acos(c2); say = th2 < TH1 ? "in" : "out"; }
      var e1 = h + 2 * a * Math.sin(TH1) * Math.sin(TH1), e2 = h + 2 * a * Math.sin(th2) * Math.sin(th2);
      return { a: a, b: b, h: h, th2: th2 / RAD, e1: e1, e2: e2, w: e2 - e1, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d;
      var ueff = function (dd) { var s = Math.sin(dd * RAD); return -m.a * s * s - m.b * Math.cos(dd * RAD); };
      var lo = Math.min(20, m.th2), hi = Math.max(20, m.th2);
      // the hoop, its axis, the sense of turning, the arc of the swing, the start and the turning back
      out.push(ln("ref", CX, CY - RP - 14, CX, CY + RP + 10));
      out.push(circ("line", CX, CY, RP));
      if (v.om > 0) {
        out.push('<path class="line" d="M ' + f(CX - 14) + " " + f(CY - RP - 9) + " A 14 4.5 0 0 0 " + f(CX + 11) +
          " " + f(CY - RP - 6) + '"/>');
        out.push(arrow("vel", CX + 7, CY - RP - 5.4, CX + 13, CY - RP - 7));
      }
      var arc = [];
      for (d = lo; d <= hi + 1e-9; d += Math.max(0.5, (hi - lo) / 80))
        arc.push(f(hoopAt(d)[0]) + "," + f(hoopAt(d)[1]));
      out.push('<polyline class="path" points="' + arc.join(" ") + '"/>');
      var p1 = hoopAt(20), p2 = hoopAt(m.th2);
      out.push(circ("dot", p1[0], p1[1], 3.6), circ("dot-a", p2[0], p2[1], 3.6));
      out.push(tx("num", CX, H - 6, it("Ω") + " = " + t.num(v.om, 1) + " rad/s"));
      // the plot: grid, ticks, titles
      for (k = -16; k <= 24; k += 8) {
        out.push(ln(k === 0 ? "ref" : "grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, t.num(k, 0).replace("-", "\u2212"), "end"));
      }
      for (k = -180; k <= 180; k += 90) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4));
        out.push(tx("num", PX(k), YB + 14, t.num(k, 0).replace("-", "\u2212")));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("num", X0 - 20, YT - 10, "(mJ)", "start"));
      out.push(tx("num", X1, YB + 27, it("θ") + " (°)", "end"));
      // U_eff, then h level between the two angles, then E along the swing
      var pu = [], pe = [];
      for (k = -180; k <= 180; k += 3) pu.push(f(PX(k)) + "," + f(PY(ueff(k))));
      out.push('<polyline class="path" points="' + pu.join(" ") + '"/>');
      out.push(ln("line", PX(lo), PY(m.h), PX(hi), PY(m.h)));
      for (d = lo; d <= hi + 1e-9; d += Math.max(0.5, (hi - lo) / 80)) {
        var s = Math.sin(d * RAD);
        pe.push(f(PX(d)) + "," + f(PY(m.h + 2 * m.a * s * s)));
      }
      out.push('<polyline class="alt" points="' + pe.join(" ") + '"/>');
      out.push(circ("dot", PX(20), PY(m.h), 3.2), circ("dot-a", PX(m.th2), PY(m.h), 3.2));
      out.push(tx("num", CX, H - 32, it("h") + " = " + t.num(m.h, 2).replace("-", "\u2212") + " mJ"));
      out.push(tx("num", CX, H - 19, it("E") + ": " + t.num(m.e1, 2).replace("-", "\u2212") + " → " + t.num(m.e2, 2).replace("-", "\u2212") + " mJ"));
      return out.join("");
    },
  };
})());
