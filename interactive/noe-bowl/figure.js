/* M3, chapter 4, fig:noe-bowl-ueff. A marble slides without friction in a round bowl of radius R = 0.15 m. It starts at
   half height, theta0 = 60 degrees from the lowest point, moving level round the bowl at the speed v0 that the reader
   sets. Per unit mass, p_phi/m = R sin(theta0) v0 and the energy is e = v0^2/2 - g R cos(theta0). The effective
   potential of @eq:noe-bowl-ueff per unit mass is u = (p_phi/m)^2 / (2 R^2 sin^2 theta) - g R cos theta; its hollow
   theta_b is where du/dtheta = 0, and the marble turns back at the two angles where u = e: the start and theta2,
   below the start when theta_b < theta0 and above it when theta_b > theta0 (section 01). At theta2 it moves level,
   at the speed (p_phi/m)/(R sin theta2). Left, the bowl seen from the side with the band of heights the marble
   sweeps; right, u against theta, with the level line of the energy between the two angles. */
phbFigure("noe-bowl", (function () {
  var RAD = Math.PI / 180, G = 9.81, R = 0.15, TH0 = 60 * RAD;
  var W = 360, H = 200, CX = 70, CY = 70, RP = 58;
  var X0 = 168, X1 = 350, YT = 22, YB = 166, UMIN = -1.6, UMAX = 2;
  function PX(d) { return X0 + (X1 - X0) * d / 90; }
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
  function u(lz, th) { var s = Math.sin(th); return lz * lz / (2 * R * R * s * s) - G * R * Math.cos(th); }
  function du(lz, th) { var s = Math.sin(th); return -lz * lz * Math.cos(th) / (R * R * s * s * s) + G * R * s; }
  function root(fn, a, b) {          // fn changes sign between a and b
    var fa = fn(a), k, c, fc;
    for (k = 0; k < 200; k++) {
      c = 0.5 * (a + b); fc = fn(c);
      if ((fc > 0) === (fa > 0)) { a = c; fa = fc; } else { b = c; }
      if (b - a < 1e-14) break;
    }
    return 0.5 * (a + b);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var lz = R * Math.sin(TH0) * v.v0, e = 0.5 * v.v0 * v.v0 - G * R * Math.cos(TH0);
      var thb = root(function (t) { return du(lz, t); }, 1e-4, Math.PI / 2);
      var gap = function (t) { return u(lz, t) - e; }, th2;
      if (Math.abs(thb - TH0) < 1e-9) th2 = TH0;
      else if (thb < TH0) th2 = root(gap, 1e-6, thb);
      else th2 = root(gap, thb, Math.PI / 2);
      var vc = Math.sqrt(G * R * Math.sin(TH0) * Math.sin(TH0) / Math.cos(TH0));   // the speed of a level circle
      return {
        lz: lz, e: e, thb: thb / RAD, th2: th2 / RAD, h2: R * (1 - Math.cos(th2)),
        v2: lz / (R * Math.sin(th2)), say: Math.abs(v.v0 - vc) < 0.03 ? "level" : thb < TH0 ? "down" : "up",
      };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the bowl from the side, the band of heights between the two angles, the marble at both
      var lo = Math.min(m.th2, 60) * RAD, hi = Math.max(m.th2, 60) * RAD;
      var ylo = CY + RP * Math.cos(lo), yhi = CY + RP * Math.cos(hi);
      var band = [], dd, st = (hi - lo) / 40;
      if (st > 1e-8) {
        for (dd = hi; dd >= lo - 1e-9; dd -= st) band.push(f(CX + RP * Math.sin(dd)) + "," + f(CY + RP * Math.cos(dd)));
        for (dd = lo; dd <= hi + 1e-9; dd += st) band.push(f(CX - RP * Math.sin(dd)) + "," + f(CY + RP * Math.cos(dd)));
        out.push('<polygon class="fill-soft" points="' + band.join(" ") + '"/>');
      }
      out.push('<path class="line" d="M ' + f(CX - RP) + " " + f(CY) + " A " + RP + " " + RP + " 0 0 0 " +
        f(CX + RP) + " " + f(CY) + '"/>');
      out.push(ln("ref", CX, CY - 12, CX, CY + RP + 6));
      out.push(ln("ref", CX - RP * Math.sin(lo), ylo, CX + RP * Math.sin(lo), ylo));
      out.push(ln("ref", CX - RP * Math.sin(hi), yhi, CX + RP * Math.sin(hi), yhi));
      out.push(circ("dot", CX + RP * Math.sin(TH0), CY + RP * Math.cos(TH0), 3.6));
      out.push(circ("dot-a", CX - RP * Math.sin(m.th2 * RAD), CY + RP * Math.cos(m.th2 * RAD), 3.6));
      out.push(tx("num", CX, CY + RP + 22, it("v") + sub("0") + " = " + t.num(v.v0, 2) + " m/s"));
      out.push(tx("num", CX, CY + RP + 36, it("p") + sub("ϕ") + "/" + it("m") + " = " + t.num(m.lz, 3) +
        " m²/s"));
      // the plot of u against theta: grid, ticks, titles
      for (k = -1; k <= 2; k++) {
        out.push(ln(k === 0 ? "ref" : "grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, t.num(k, 0).replace("-", "\u2212"), "end"));
      }
      for (k = 0; k <= 90; k += 30) {
        out.push(ln("tick", PX(k), YB, PX(k), YB + 4));
        out.push(tx("num", PX(k), YB + 14, t.num(k, 0).replace("-", "\u2212")));
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      out.push(tx("num", X0 - 24, YT - 10, it("U") + sub("eff") + "/" + it("m") + " (J/kg)", "start"));
      out.push(tx("num", X1, YB + 27, it("θ") + " (°)", "end"));
      // the curve from where it comes into the plot, the energy between the two angles, the hollow
      var p = [], d, uu;
      for (d = 0.5; d <= 90.001; d += 0.5) {
        uu = u(m.lz, d * RAD);
        if (uu <= UMAX) p.push(f(PX(d)) + "," + f(PY(uu)));
      }
      out.push('<polyline class="path" points="' + p.join(" ") + '"/>');
      out.push(ln("line", PX(Math.min(m.th2, 60)), PY(m.e), PX(Math.max(m.th2, 60)), PY(m.e)));
      out.push(circ("dot", PX(60), PY(m.e), 3.2), circ("dot-a", PX(m.th2), PY(m.e), 3.2));
      out.push(circ("dot", PX(m.thb), PY(u(m.lz, m.thb * RAD)), 2));
      out.push(tx("num", X1 - 2, YT + 2, it("θ") + sub("2") + " = " + t.num(m.th2, 1) + "°", "end"));
      return out.join("");
    },
  };
})());
