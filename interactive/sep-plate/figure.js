/* F4, chapter 7, fig:sep-plate. A plate a = 20 cm wide with one hot edge 50 K above the other three (70 C and
   20 C), from the series of eq:sep-plate with 199 odd modes. The reader sets the length b of the plate from 5 to
   40 cm. (a) The plate to scale, the hot edge on the left (accent), the isotherms 25, 30, 40, 50 and 60 C found by
   bisection along each line across the plate, and the centre as a dot. (b) Under it, on the same scale of the
   distance y from the hot edge, the temperature on the centre line (accent) and that of a long strip (dashed).
   Computed from the formula, not simulated. At the start, b = 20 cm, the figure is the still picture
   figs/F4/f4-07-plate.py: the centre at 32.5 C and the 30 C point 11.30 cm from the hot edge. */
phbFigure("sep-plate", (function () {
  var W = 400, H = 316, A = 20, U0 = 50, NM = 199;
  var X0 = 52, S = 7, PT = 34;                                       // (a): px per cm, top of the plate
  var GB = 296, GT = 210;                                            // (b): T = 20 C at GB, 70 C at GT
  var LEVELS = [60, 50, 40, 30, 25];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  function clamp(b) { return Math.max(5, Math.min(40, Number(b) || 20)); }
  // the excess above the cold edges at x along the hot edge and y into the plate, all in cm; b = 0 for a long strip
  function u(x, y, b) {
    var s = 0, n, k, r;
    for (n = 1; n <= NM; n += 2) {
      k = n * Math.PI / A;
      r = b > 0 ? Math.exp(-k * y) * (1 - Math.exp(-2 * k * (b - y))) / (1 - Math.exp(-2 * k * b)) : Math.exp(-k * y);
      s += 4 * U0 / (n * Math.PI) * Math.sin(k * x) * r;
    }
    return s;
  }
  // the distance from the hot edge where u falls to lev along the line x, by bisection
  function depth(x, lev, b, steps) {
    var lo = 1e-4, hi = b, mid, i;
    for (i = 0; i < steps; i++) {
      mid = 0.5 * (lo + hi);
      if (u(x, mid, b) > lev) { lo = mid; } else { hi = mid; }
    }
    return 0.5 * (lo + hi);
  }
  function PX(y) { return X0 + S * y; }
  function PY(x) { return PT + S * (A - x); }
  function GY(t) { return GB - (GB - GT) * (t - 20) / 50; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = clamp(v.b);
      var tc = 20 + u(A / 2, b / 2, b);
      var t1 = 20 + 4 * U0 / Math.PI * Math.sinh(Math.PI * b / (2 * A)) / Math.sinh(Math.PI * b / A);
      return { tc: tc, t1: t1, d30: depth(A / 2, 10, b, 50), say: b < 15 ? "short" : "long" };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var b = clamp(v.b), i, j, lev, pts, last = [-99, -99], lx, ly, q, y;
      // (a) the plate and its isotherms
      out.push('<rect class="fill-grid" x="' + f(PX(0)) + '" y="' + f(PY(A)) + '" width="' + f(S * b) +
        '" height="' + f(S * A) + '"/>');
      for (j = 0; j < LEVELS.length; j++) {
        lev = LEVELS[j] - 20;
        pts = [[PX(0), PY(0)]];
        for (i = 1; i < 40; i++) {
          q = A * (0.5 - 0.5 * Math.cos(Math.PI * i / 40));
          pts.push([PX(depth(q, lev, b, 26)), PY(q)]);
        }
        pts.push([PX(0), PY(A)]);
        out.push(poly("line", pts));
        q = j % 2 ? 14 : 6;                                          // the labels in two rows
        lx = PX(depth(q, lev, b, 26));
        ly = PY(q);
        if (lx - last[j % 2] > 15 && lx < PX(b) - 8) {
          out.push(tx("lab", lx, ly + 3.5, String(LEVELS[j])));
          last[j % 2] = lx;
        }
      }
      out.push(poly("line", [[PX(0), PY(0)], [PX(b), PY(0)], [PX(b), PY(A)], [PX(0), PY(A)], [PX(0), PY(0)]]));
      out.push('<rect class="fill-a" x="' + f(PX(0) - 1.5) + '" y="' + f(PY(A)) + '" width="3" height="' +
        f(S * A) + '"/>');
      out.push('<circle class="dot" cx="' + f(PX(b / 2)) + '" cy="' + f(PY(A / 2)) + '" r="2.5"/>');
      out.push(tx("lab a", PX(0) - 5, PY(A / 2) + 3.5, "70 °C", "end"));
      out.push(tx("num", PX(b) + 4, PY(A / 2) + 3.5, "20 °C", "start"));
      // (b) the centre line
      [20, 40, 60].forEach(function (t) {
        out.push(ln("grid", PX(0), GY(t), PX(40), GY(t)), tx("num", PX(0) - 4, GY(t) + 3.5, String(t), "end"));
      });
      out.push(ln("axis", PX(0), GB, PX(40), GB), ln("axis", PX(0), GB, PX(0), GT - 8));
      for (i = 0; i <= 4; i++) {
        out.push(ln("tick", PX(10 * i), GB, PX(10 * i), GB + 3), tx("num", PX(10 * i), GB + 13, String(10 * i)));
      }
      pts = [];
      for (i = 0; i <= 160; i++) {
        y = 0.25 + 39.75 * i / 160;
        pts.push([PX(y), GY(20 + u(A / 2, y, 0))]);
      }
      out.push(poly("ref", [[PX(0), GY(70)]].concat(pts)));
      pts = [[PX(0), GY(70)]];
      for (i = 1; i <= 120; i++) {
        y = b * i / 120;
        pts.push([PX(y), GY(i === 120 ? 20 : 20 + u(A / 2, y, b))]);
      }
      out.push(poly("path", pts));
      out.push('<circle class="dot-a" cx="' + f(PX(b / 2)) + '" cy="' + f(GY(m.tc)) + '" r="2.5"/>');
      out.push(ln("ref", PX(m.d30), GY(30) - 5, PX(m.d30), GB));
      out.push(tx("num", PX(0) + 6, GT - 10, it("T") + " (°C)", "start"));
      out.push(tx("num", PX(40) + 5, GB + 4, it("y") + " (cm)", "start"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", 8, GT - 6, "(b)", "start"));
      return out.join("");
    },
  };
})());
