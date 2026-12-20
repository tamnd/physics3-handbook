/* E1, chapter 7, fig:mag-right-hand. F = q v x B in three dimensions, as in figs/E1/e1-07-right-hand.py: v = (1.5, 0, 0)
   along x, B = 1.3 (cos theta, sin theta, 0) in the plane (x, y), and F = q v x B / 1.4 = (0, 0, 1.5 × 1.3 sin theta / 1.4)
   for q = +1, along -z for q = -1. The camera is the one of the still program, view=(-58, 24): orthographic, with
   the azimuth -58 degrees and the elevation 24 degrees, z up. The shaded plane of v and B is the one of the still
   program, (-0.3..1.9) × (-0.4..1.4); it grows to the left when B turns past the y axis. The readout is sin theta and
   the force of ex:mag-proton-earth, e v B sin theta with e = 1.602176634e-19 C (_e1_07.py), v = 1.0e7 m/s and B =
   30 µT. */
phbFigure("lorentz-force-3d", (function () {
  var E = 1.602176634e-19, VP = 1.0e7, BE = 30e-6;
  var AZ = -58 * Math.PI / 180, EL = 24 * Math.PI / 180;
  var EYE = [Math.cos(EL) * Math.cos(AZ), Math.cos(EL) * Math.sin(AZ), Math.sin(EL)];
  var RN = Math.sqrt(EYE[0] * EYE[0] + EYE[1] * EYE[1]), RIGHT = [-EYE[1] / RN, EYE[0] / RN, 0];
  var UP = [EYE[1] * RIGHT[2] - EYE[2] * RIGHT[1], EYE[2] * RIGHT[0] - EYE[0] * RIGHT[2], EYE[0] * RIGHT[1] - EYE[1] * RIGHT[0]];
  var S = 62, W = 340, H = 214, X0 = 150, Y0 = 108;

  function P(p) {
    return [X0 + S * (p[0] * RIGHT[0] + p[1] * RIGHT[1] + p[2] * RIGHT[2]),
      Y0 - S * (p[0] * UP[0] + p[1] * UP[1] + p[2] * UP[2])];
  }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, a, b) {
    return '<line class="' + c + '" x1="' + f(a[0]) + '" y1="' + f(a[1]) + '" x2="' + f(b[0]) + '" y2="' + f(b[1]) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function poly(c, pts, extra) {
    return '<polygon class="' + c + '" points="' + pts.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function arrow(c, a, b, hl, hw) {
    var n = Math.sqrt((b[0] - a[0]) * (b[0] - a[0]) + (b[1] - a[1]) * (b[1] - a[1]));
    if (n < 1e-6) return "";
    var ux = (b[0] - a[0]) / n, uy = (b[1] - a[1]) / n, h = Math.min(hl || 7, 0.6 * n), w = (hw || 3.4) * h / (hl || 7);
    var bx = b[0] - ux * h, by = b[1] - uy * h;
    return ln(c, a, [bx, by]) + poly(c + " head", [b, [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function bold(s) { return '<tspan class="it" font-weight="700">' + s + "</tspan>"; }

  function sine(theta) {
    var s = Math.sin(theta * Math.PI / 180);
    return Math.abs(s) < 1e-9 ? 0 : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = sine(v.theta), on = s > 0;
      return { theta: v.theta, q: v.q, s: s, Fp: E * VP * BE * s * 1e17, say: !on ? "zero" : (v.q > 0 ? "up" : "down") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var th = v.theta * Math.PI / 180, c = Math.cos(th), sn = Math.sin(th), q = v.q > 0 ? 1 : -1;
      var Vv = [1.5, 0, 0], Bv = [1.3 * c, 1.3 * sn, 0], Fz = q * 1.5 * 1.3 * m.s / 1.4, Fv = [0, 0, Fz];
      var o = P([0, 0, 0]), pv = P(Vv), pb = P(Bv), pf = P(Fv), x0 = Math.min(-0.3, Bv[0] - 0.3);
      var plane = [P([x0, -0.4, 0]), P([1.9, -0.4, 0]), P([1.9, 1.4, 0]), P([x0, 1.4, 0])];
      // a force that points down starts behind the plane: draw it first, so that the plane hides the part under it
      if (Fz < 0) out.push(arrow("vel", o, pf));
      out.push(poly("fill-soft", plane, ' opacity="0.8"'), poly("muted", plane));
      if (Fz > 0) out.push(arrow("vel", o, pf));
      // the angle theta, in the plane of v and B
      if (v.theta > 0) {
        var arc = [], k, r = 0.32, n = 24;
        for (k = 0; k <= n; k++) {
          var a = th * k / n;
          arc.push(P([r * Math.cos(a), r * Math.sin(a), 0]));
        }
        out.push('<polyline class="line" stroke-width="1" points="' + arc.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
        if (v.theta >= 40) {     // below 40 degrees the name has no room between v and B; the value is at the bottom
          var lp = P([0.56 * Math.cos(th / 2), 0.56 * Math.sin(th / 2), 0]);
          out.push(tx("lab", lp[0], lp[1] + 4, it("θ")));
        }
      }
      // the right angle between F and v
      if (Fz !== 0) {
        var e = 0.1, a1 = P([e, 0, 0]), a2 = P([e, 0, e * q]), a3 = P([0, 0, e * q]);
        out.push('<polyline class="line" stroke-width="1" points="' + [a1, a2, a3].map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>');
      }
      out.push(arrow("vel", o, pv, 8, 3.6), arrow("force", o, pb, 8, 3.6));
      out.push('<circle class="' + (q > 0 ? "dot-a" : "dot") + '" cx="' + f(o[0]) + '" cy="' + f(o[1]) + '" r="2.6"/>');
      // the labels
      out.push(tx("lab", pv[0], pv[1] + 15, bold("v")));
      var bx = pb[0] + 6, by = pb[1] + 4, anc = "start";
      if (v.theta < 30) { bx = pb[0]; by = pb[1] - 8; anc = "middle"; }          // above the tip, clear of v
      else if (v.theta > 120) { bx = pb[0] - 6; anc = "end"; }
      out.push(tx("lab a", bx, by, bold("B"), anc));
      if (Fz !== 0) {
        out.push(tx("lab", pf[0] + 7, pf[1] + (Fz > 0 ? 8 : 0), bold("F") + " = " + it("q") + bold("v") + " × " + bold("B"), "start"));
      }
      out.push(tx(q > 0 ? "lab a" : "lab", o[0] - 6, o[1] + 13, it("q"), "end"));     // as in _e1_07.py: + in the accent, − in ink
      var qs = q > 0 ? "+" + it("e") : "−" + it("e");
      out.push(tx("num", W / 2, H - 8, it("θ") + " = " + t.num(v.theta, 0) + "°, " + it("q") + " = " + qs));
      return out.join("");
    },
  };
})());
