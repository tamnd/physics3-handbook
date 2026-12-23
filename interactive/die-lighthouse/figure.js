/* A1, chapter 9, fig:die-lighthouse. The lighthouse model of a pulsar (gold1968), as the still program
   figs/A1/a1-09-lighthouse.py. The neutron star turns about its rotation axis z; its magnetic axis m is tilted by
   the angle alpha from z, and a beam of radio waves leaves each magnetic pole, along m and along -m. The Earth lies
   in the direction e at the angle zeta from z. At the turn phi the magnetic axis is
   m = (sin alpha cos phi, sin alpha sin phi, cos alpha), so the angle theta between the north beam and the Earth
   obeys cos theta1 = cos alpha cos zeta + sin alpha sin zeta cos phi, and the south beam has cos theta2 = -cos theta1.
   The Earth is in a beam when theta < rho, the half-width of the beam. The beam is taken as a cone of half-width
   rho = 5.75 deg (P / 1 s)^(-1/2), the outer cone of Rankin (1993, rankin1993) at 1 GHz, so fast pulsars have wide
   beams; the period runs from 10 ms to 10 s, where this law was measured (it does not hold for millisecond
   pulsars, which are left out). Over one turn the north beam passes within |zeta - alpha| of the Earth and the south
   beam within |180 - zeta - alpha|; a beam gives a pulse when this is less than rho, and its pulse lasts the
   fraction dphi/pi of the period, with cos dphi = (cos rho - cos alpha cos zeta)/(sin alpha sin zeta) for the north
   beam and (cos rho + cos alpha cos zeta)/(sin alpha sin zeta) for the south one. When the Earth stays inside a beam
   all through the turn the signal is steady: no pulses either. The brightness across a beam is taken as
   1 - (theta/rho)^2, a simplification that only shapes the drawn pulses.
   On the left the star, its rotation axis (dashed), the two beams at the turn phi (the poles N and S, in
   Vietnamese B and N), the circles their tips sweep, and
   the Earth, seen from 18 degrees above the equator of the star; the Earth turns to the accent colour when a beam is
   on it. On the right the signal at the Earth over three turns, from -P/2 to 5P/2, with the present marked. The
   model gives P in ms, rho, the number of pulses per turn n, the width of the main pulse in ms, the closest passes
   of both beams, and whether the Earth is lit now. At the start values (P = 33.1 ms, near the Crab pulsar, alpha =
   45 deg, zeta = 50 deg) the north beam gives one pulse per turn, 7.9 ms wide. */
phbFigure("die-lighthouse", (function () {
  var W = 640, H = 340;
  var SX = 160, SY = 178, L = 92, EPS = 18 * Math.PI / 180;   // the star (px), the beam length (px), the view
  var X0 = 352, X1 = 624, YB = 250, YH = 120;                 // the pulse train: axis and height (px)
  var T0 = -0.5, T1 = 2.5;                                    // its window, in turns
  var D = Math.PI / 180;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  function pathd(c, pts) {
    var d = pts.map(function (p, i) { return (i ? "L" : "M") + f(p[0]) + " " + f(p[1]); }).join("");
    return '<path class="' + c + '" d="' + d + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function mark(s, vi) { return vi ? s.replace(".", ",") : s; }
  // a time in seconds with three figures, in ms below 1 s
  function time(s, vi) {
    if (s < 1) return mark(Number((s * 1e3).toPrecision(3)).toString(), vi) + " ms";
    return mark(Number(s.toPrecision(3)).toString(), vi) + " s";
  }
  function deg(x, vi) { return mark(x.toFixed(1), vi) + "°"; }

  // the screen point of a direction v (unit vectors scaled by k), seen from EPS above the equator
  function P(v, k) { return [SX + k * L * v[0], SY - k * L * (v[1] * Math.sin(EPS) + v[2] * Math.cos(EPS))]; }
  function depth(v) { return -v[1] * Math.cos(EPS) + v[2] * Math.sin(EPS); }

  // the half-width in phase (rad) of the pulse of a beam: 0 if it misses, pi if the Earth stays in it
  function half(cr, ca, cz, s, sign) {
    var num = cr - sign * ca * cz;
    if (s < 1e-12) return num <= 0 ? Math.PI : 0;
    var c = num / s;
    return c >= 1 ? 0 : c <= -1 ? Math.PI : Math.acos(c);
  }
  function geom(v) {
    var Ps = Math.pow(10, v.lgP), rho = 5.75 / Math.sqrt(Ps);
    var a = v.alpha * D, z = v.zeta * D, r = rho * D;
    var ca = Math.cos(a), cz = Math.cos(z), s = Math.sin(a) * Math.sin(z), cr = Math.cos(r);
    return { Ps: Ps, rho: rho, r: r, a: a, z: z, ca: ca, cz: cz, s: s,
      h1: half(cr, ca, cz, s, 1), h2: half(cr, ca, cz, s, -1) };
  }
  // the brightness at the Earth at the turn phi (rad): the larger of the two beams
  function bright(g, phi) {
    var c1 = g.ca * g.cz + g.s * Math.cos(phi);
    var t1 = Math.acos(Math.max(-1, Math.min(1, c1))), t2 = Math.PI - t1;
    var b = 0;
    if (t1 < g.r) b = Math.max(b, 1 - (t1 / g.r) * (t1 / g.r));
    if (t2 < g.r) b = Math.max(b, 1 - (t2 / g.r) * (t2 / g.r));
    return b;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = geom(v);
      var p1 = g.h1 > 0 && g.h1 < Math.PI, p2 = g.h2 > 0 && g.h2 < Math.PI;
      var steady = g.h1 >= Math.PI || g.h2 >= Math.PI;
      var n = steady ? 0 : (p1 ? 1 : 0) + (p2 ? 1 : 0);
      var hmain = steady ? 0 : Math.max(p1 ? g.h1 : 0, p2 ? g.h2 : 0);
      var b1 = Math.abs(v.zeta - v.alpha), b2 = Math.abs(180 - v.zeta - v.alpha);
      var bmiss = p1 && !p2 ? b2 : p2 && !p1 ? b1 : Math.min(b1, b2);
      var phi = v.phase * D, now = bright(g, phi);
      return {
        P: g.Ps, P_ms: g.Ps * 1e3, rho: g.rho, n: n, w_ms: g.Ps * 1e3 * hmain / Math.PI, duty: hmain / Math.PI,
        b1: b1, b2: b2, lit: now > 0 ? 1 : 0,
        P_en: time(g.Ps, false), P_vi: time(g.Ps, true),
        w_en: time(g.Ps * hmain / Math.PI, false), w_vi: time(g.Ps * hmain / Math.PI, true),
        rho_en: deg(g.rho, false), rho_vi: deg(g.rho, true),
        miss_en: deg(bmiss, false), miss_vi: deg(bmiss, true),
        say: steady ? "steady" : n === 2 ? "two" : n === 1 ? "one" : "none",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var g = geom(v), phi = v.phase * D, k;
      var mv = [Math.sin(g.a) * Math.cos(phi), Math.sin(g.a) * Math.sin(phi), Math.cos(g.a)];
      var mn = [-mv[0], -mv[1], -mv[2]];

      // the rotation axis and the circles the tips of the two beams sweep
      out.push('<line class="ref" x1="' + f(SX) + '" y1="' + f(P([0, 0, 1], 1.3)[1]) + '" x2="' + f(SX) + '" y2="' +
        f(P([0, 0, -1], 1.3)[1]) + '"/>');
      out.push(tx("num", SX - 6, P([0, 0, 1], 1.3)[1] + 4, vi ? "trục quay" : "rotation axis", "end"));
      [1, -1].forEach(function (sg) {
        var pts = [];
        for (k = 0; k <= 72; k++) {
          var u = 2 * Math.PI * k / 72;
          pts.push(P([Math.sin(g.a) * Math.cos(u), Math.sin(g.a) * Math.sin(u), sg * Math.cos(g.a)], 1));
        }
        out.push(pathd("alt", pts));
      });

      // a beam along d: a cone of half-width rho, as a wedge and the ellipse of its end
      function beam(d) {
        var tip = P(d, Math.cos(g.r)), dx = tip[0] - SX, dy = tip[1] - SY, len = Math.sqrt(dx * dx + dy * dy);
        var hw = L * Math.sin(g.r), ux = len > 1e-6 ? dx / len : 1, uy = len > 1e-6 ? dy / len : 0;
        var nx = -uy, ny = ux, ry = hw * Math.min(1, Math.abs(depth(d)) + 0.02);
        var s = poly("soft", [[SX, SY], [tip[0] + nx * hw, tip[1] + ny * hw], [tip[0] - nx * hw, tip[1] - ny * hw]]);
        var ang = Math.atan2(ny, nx) / D;
        s += '<ellipse class="soft" cx="' + f(tip[0]) + '" cy="' + f(tip[1]) + '" rx="' + f(hw) + '" ry="' + f(ry) +
          '" transform="rotate(' + f(ang) + " " + f(tip[0]) + " " + f(tip[1]) + ')"/>';
        return s;
      }
      // the farther beam first, then the star, then the nearer beam
      var far = depth(mv) < 0 ? mv : mn, near = far === mv ? mn : mv;
      out.push(beam(far));
      out.push(circ("fill-ink", SX, SY, 8));
      out.push(beam(near));
      out.push(ln("muted", P(mn, 1.12)[0], P(mn, 1.12)[1], P(mv, 1.12)[0], P(mv, 1.12)[1]));
      var lm = P(mv, 1.25);
      var ls = P(mn, 1.25);
      out.push(tx("num", lm[0], lm[1] + 4, vi ? "B" : "N"), tx("num", ls[0], ls[1] + 4, vi ? "N" : "S"));

      // the Earth, far off in the direction e
      var e = [Math.sin(g.z), 0, Math.cos(g.z)], pe = P(e, 1.38), pl = [pe[0], v.zeta > 120 ? pe[1] + 20 : pe[1] - 12];
      out.push('<line class="ref" x1="' + f(SX) + '" y1="' + f(SY) + '" x2="' + f(pe[0]) + '" y2="' + f(pe[1]) +
        '" style="stroke-dasharray:1 3"/>');
      if (m.lit) out.push(circ("dot-a", pe[0], pe[1], 7));
      else out.push(circ("bg", pe[0], pe[1], 7), circ("muted", pe[0], pe[1], 7));
      out.push(tx(m.lit ? "lab a" : "lab", pl[0], pl[1], vi ? "Trái Đất" : "Earth"));
      out.push(tx("num", 14, H - 12, it("α") + " = " + v.alpha + "°, " + it("ζ") + " = " + v.zeta + "°, " +
        it("ρ") + " = " + (vi ? m.rho_vi : m.rho_en), "start"));

      // the signal at the Earth over three turns
      function X(u) { return X0 + (u - T0) / (T1 - T0) * (X1 - X0); }
      out.push(tx("lab", X0, 40, vi ? "tín hiệu tới Trái Đất" : "signal at the Earth", "start"));
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YB - YH - 10));
      [[0, "0"], [1, it("P")], [2, "2" + it("P")]].forEach(function (q) {
        out.push(ln("tick", X(q[0]), YB, X(q[0]), YB + 4), tx("num", X(q[0]), YB + 16, q[1]));
      });
      out.push(tx("num", (X0 + X1) / 2, YB + 34, (vi ? "thời gian, " : "time, ") + it("P") + " = " +
        (vi ? m.P_vi : m.P_en)));
      // the samples: an even grid, and a dense grid across each pulse so that narrow pulses are drawn in full
      var us = [];
      for (k = 0; k <= 900; k++) us.push(T0 + (T1 - T0) * k / 900);
      [[g.h1, 0], [g.h2, 0.5]].forEach(function (q) {
        if (!(q[0] > 0 && q[0] < Math.PI)) return;
        for (var c = -1; c <= 3; c++) {
          for (var j = -40; j <= 40; j++) {
            var u = c + q[1] + j / 40 * q[0] / (2 * Math.PI);
            if (u > T0 && u < T1) us.push(u);
          }
        }
      });
      us.sort(function (p, q) { return p - q; });
      out.push(pathd("path", us.map(function (u) { return [X(u), YB - YH * bright(g, 2 * Math.PI * u)]; })));
      // the present
      var un = v.phase / 360, yn = YB - YH * bright(g, phi);
      out.push(ln("ref", X(un), YB, X(un), YB - YH - 10), circ("dot-a", X(un), yn, 3.5));
      out.push(tx("lab a", X(un), YB - YH - 16, vi ? "lúc này" : "now"));
      if (m.say === "none") {
        out.push(tx("lab", (X0 + X1) / 2, YB - 52, vi ? "không có xung:" : "no pulses:"),
          tx("lab", (X0 + X1) / 2, YB - 36, vi ? "cả hai chùm đều trượt Trái Đất" :
            "both beams miss the Earth"));
      } else if (m.say === "steady") {
        out.push(tx("lab", (X0 + X1) / 2, YB - YH - 34, vi ? "không có xung: Trái Đất luôn ở trong chùm" :
          "no pulses: the Earth stays in the beam"));
      }
      return out.join("");
    },
  };
})());
