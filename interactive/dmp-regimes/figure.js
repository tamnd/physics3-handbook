/* M2, chapter 2, fig:dmp-regimes. The oscillator x'' + gamma x' + omega0^2 x = 0 released from rest at x0, in units
   of x0 and 1/omega0 (figs/M2/_m2_02.py, from_rest): weak damping x = e^(-g u/2) cos(w u - phi)/cos(phi) with
   w = sqrt(1 - g^2/4) and tan(phi) = (g/2)/w, critical damping (1 + u) e^(-u), strong damping
   (s- e^(s+ u) - s+ e^(s- u))/(s- - s+), where u = omega0 t and g = gamma/omega0. The right panel is the complex
   plane of s/omega0: the roots s = -g/2 +- sqrt(g^2/4 - 1) run on the circle of radius 1 while g < 2, meet at -1 and
   then split along the real axis. The grey curves and the grey rings are the three cases of the still picture,
   figs/M2/m2-02-regimes.py (g = 0.5, 2 and 5); the live one replaces its grey twin. Each name goes at the first
   free place of a list, away from every curve and every other name, for any slider value. */
phbFigure("dmp-regimes", (function () {
  var REFS = [0.5, 2, 5];
  var W = 340, H = 200;
  var X0 = 26, XS = 13.5, YC = 95, YS = 70;                  // the graph: u from 0 to 12, x/x0 from -1.05 to 1.05
  var RX = 318, RS = 21, RY = 95;                             // the complex plane: Re from -5.2 to 0.6

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(u) { return X0 + XS * u; }
  function Y(x) { return YC - YS * x; }

  function x(u, g) {
    if (Math.abs(g - 2) < 1e-12) return (1 + u) * Math.exp(-u);
    if (g < 2) {
      var w = Math.sqrt(1 - g * g / 4), phi = Math.atan2(g / 2, w);
      return Math.exp(-g * u / 2) * Math.cos(w * u - phi) / Math.cos(phi);
    }
    var q = Math.sqrt(g * g / 4 - 1), sp = -g / 2 + q, sm = -g / 2 - q;
    return (sm * Math.exp(sp * u) - sp * Math.exp(sm * u)) / (sm - sp);
  }
  // the roots s/omega0 as [re, im] pairs: s+ first
  function roots(g) {
    if (g < 2) { var w = Math.sqrt(1 - g * g / 4); return [[-g / 2, w], [-g / 2, -w]]; }
    var q = Math.sqrt(g * g / 4 - 1);
    return [[-g / 2 + q, 0], [-g / 2 - q, 0]];
  }
  function samples(g) {
    var pts = [];
    for (var k = 0; k <= 480; k++) { var u = 12 * k / 480; pts.push([X(u), Y(x(u, g))]); }
    return pts;
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  function gname(g, t) {
    var s = t.num(g, 2).replace(/([.,]\d*?)0+$/, "$1").replace(/[.,]$/, "");
    return '<tspan class="it">γ</tspan> = ' + s +
      (g === 0 ? "" : ' <tspan class="it">ω</tspan><tspan class="sub" dy="3">0</tspan>');
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = v.g, r = roots(g);
      return {
        wd: g < 2 ? Math.sqrt(1 - g * g / 4) : 0,
        rate: -r[0][0],
        x12: x(12, g),
        say: g === 0 ? "none" : g < 2 ? "weak" : g === 2 ? "critical" : "strong",
      };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the graph
      for (k = 2; k <= 12; k += 2) out.push(ln("grid", X(k), Y(1.05), X(k), Y(-1.05)));
      for (k = 0; k <= 12; k += 2) out.push(tx("num", X(k), Y(-1.05) + 12, String(k)));
      [-1, -0.5, 0.5, 1].forEach(function (y) {
        out.push(ln("grid", X(0), Y(y), X(12), Y(y)), tx("num", X0 - 4, Y(y) + 3.5, t.num(y, y % 1 ? 1 : 0).replace("-", "−"), "end"));
      });
      out.push(tx("num", X0 - 4, Y(0) + 3.5, "0", "end"));
      out.push(ln("axis", X(0), Y(0), X(12.4), Y(0)), ln("axis", X(0), Y(-1.05), X(0), Y(1.05)));
      out.push(tx("lab", X0 + 4, 11, '<tspan class="it">x</tspan>/<tspan class="it">x</tspan>' +
        '<tspan class="sub" dy="3">0</tspan>', "start"));
      out.push(tx("lab", X(12), Y(-1.05) + 25, '<tspan class="it">ω</tspan><tspan class="sub" dy="3">0</tspan>' +
        '<tspan class="it" dy="-3">t</tspan>', "end"));
      var refs = REFS.filter(function (g) { return Math.abs(g - v.g) > 1e-9; });
      var live = samples(v.g), all = live.slice();
      refs.forEach(function (g) { var s = samples(g); out.push(poly("muted", s)); all = all.concat(s); });
      out.push(poly("path", live));
      // the names: the first free box of a list of places near each curve
      var boxes = [];
      function free(b) {
        if (b[0] < X0 + 2 || b[2] > X(12.3) || b[1] < 14 || b[3] > Y(-1.05) - 1) return false;
        for (var i = 0; i < all.length; i++) {
          var p = all[i];
          if (p[0] > b[0] - 1.5 && p[0] < b[2] + 1.5 && p[1] > b[1] - 1.5 && p[1] < b[3] + 1.5) return false;
        }
        return boxes.every(function (c) { return b[2] < c[0] - 2 || b[0] > c[2] + 2 || b[3] < c[1] - 1 || b[1] > c[3] + 1; });
      }
      function place(cls, g, s, w, us) {
        for (var i = 0; i < us.length; i++) {
          var u = us[i], y0 = Y(x(u, g));
          var tries = [[X(u) + 3, y0 - 6], [X(u) + 3, y0 + 14], [X(u) - w - 3, y0 - 6], [X(u) - w - 3, y0 + 14]];
          for (var j = 0; j < tries.length; j++) {
            var b = [tries[j][0], tries[j][1] - 9, tries[j][0] + w, tries[j][1] + 2];
            if (free(b)) { boxes.push(b); out.push(tx(cls, tries[j][0], tries[j][1], s, "start")); return; }
          }
        }
      }
      var us = [4.2, 2.3, 7.5, 1.4, 3.2, 5.5, 6.5, 8.5, 9.5, 10.5, 0.6];
      place("lab a", v.g, gname(v.g, t), v.g === 0 ? 34 : 50, [0.9, 1.6, 2.4, 3.2, 0.5, 5.5, 7, 8.5, 10]);
      refs.forEach(function (g) {
        var first = g === 0.5 ? 4.2 : g === 2 ? 2.3 : 7.5;
        place("num", g, gname(g, t), g === 0.5 ? 46 : 36, [first].concat(us));
      });
      // the complex plane of s/omega0
      function RXp(re) { return RX + RS * re; }
      function RYp(im) { return RY - RS * im; }
      out.push(tx("lab", RXp(-2.3), 11, '<tspan class="it">s</tspan>/<tspan class="it">ω</tspan>' +
        '<tspan class="sub" dy="3">0</tspan>'));
      out.push('<path class="ref" d="M ' + f(RXp(0)) + " " + f(RYp(1)) + " A " + RS + " " + RS + " 0 0 0 " +
        f(RXp(0)) + " " + f(RYp(-1)) + '"/>');
      out.push(ln("axis", RXp(-5.2), RY, RXp(0.6), RY), ln("axis", RXp(0), RYp(2.6), RXp(0), RYp(-2.6)));
      [-4, -2].forEach(function (re) {
        out.push(ln("tick", RXp(re), RY - 2, RXp(re), RY + 2), tx("num", RXp(re), RY + 26, String(re).replace("-", "−")));
      });
      [1, -1].forEach(function (im) { out.push(ln("tick", RXp(0) - 2, RYp(im), RXp(0) + 2, RYp(im))); });
      out.push(tx("num", RXp(0) + 4, RYp(1) + 3.5, "1", "start"), tx("num", RXp(0) + 4, RYp(-1) + 3.5, "−1", "start"));
      out.push(tx("num", RXp(0.6), RY + 12, "Re", "end"), tx("num", RXp(0) - 3, RYp(2.6) + 8, "Im", "end"));
      refs.forEach(function (g) {
        roots(g).forEach(function (r) {
          out.push('<circle class="muted" cx="' + f(RXp(r[0])) + '" cy="' + f(RYp(r[1])) + '" r="2.6"/>');
        });
      });
      var r = roots(v.g);
      r.forEach(function (p) {
        out.push('<circle class="dot-a" cx="' + f(RXp(p[0])) + '" cy="' + f(RYp(p[1])) + '" r="3.2"/>');
      });
      function sname(sign) {
        return '<tspan class="it">s</tspan><tspan class="sub" dy="3">' + sign + "</tspan>";
      }
      if (v.g < 2) {
        // a complex pair: s+ above, s- below, each name left of its dot (right of it near the imaginary axis is
        // the axis itself)
        out.push(tx("lab a", RXp(r[0][0]) - 5, RYp(r[0][1]) - 4, sname("+"), "end"));
        out.push(tx("lab a", RXp(r[1][0]) - 5, RYp(r[1][1]) + 11, sname("−"), "end"));
      } else if (v.g === 2) {
        out.push(tx("lab a", RXp(-1) - 6, RY - 6, sname("+") + '<tspan dy="-3"> = </tspan>' + sname("−"), "end"));
      } else {
        // two real roots: s+ above and left of its dot, clear of the imaginary axis; s- above its dot, or under it
        // when the two are close
        var close = RXp(r[0][0]) - RXp(r[1][0]) < 26;
        out.push(tx("lab a", RXp(r[0][0]) - 3, RY - 7, sname("+"), "end"));
        out.push(tx("lab a", RXp(r[1][0]), close ? RY + 15 : RY - 7, sname("−")));
      }
      return out.join("");
    },
  };
})());
