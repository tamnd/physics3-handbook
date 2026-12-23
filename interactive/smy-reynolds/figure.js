/* F1, chapter 6, fig:smy-wakes. Sketches of the flow past a long cylinder, seen along its axis, as
   figs/F1/f1-06-wakes.py: four panels, Re = 1 (the lines close behind the cylinder), Re = 20 (two eddies stay behind
   it), Re = 100 (a street of vortices) and Re = 10^4 (a wide turbulent wake), with the same shapes, 62 px for a unit
   of the still. The lines of the first two panels are those of the flow without viscosity past a circle and past an
   oval that holds the circle and the eddies, found by bisection as in the still; they show the pattern only. The
   reader sets the power of ten k, Re = 10^k, from 0.1 to 10^5. The panel of the regime of that Re has a frame and a
   title in the accent, and on the strip below, a log axis of Re with the bounds of the text (sec The pattern of the
   flow, from williamson1996): steady below 49, a street from 49 to about 190, a street in three dimensions above
   about 190, and turbulent layers from about 10^3, the band of the regime is shaded and a ring marks the Re. Below
   49 both steady panels have the frame. At the start value, k = 2, the panels are the still picture, with the frame
   on the panel Re = 100. */
phbFigure("smy-reynolds", (function () {
  var W = 340, H = 214, S = 62, PW = 2.45 * S, PH = 1.0 * S, R = 0.16;
  var RE_STEADY = 49, RE_3D = 190, RE_TURB = 1000;
  var KA = -1, KB = 5, SX0 = 22, SX1 = 318, SY = 164;
  // the top left corner of each panel (px), the place of the cylinder in it (units of the still) and its title
  var PANELS = [[10, 6, 1.25], [178, 6, 1.1], [10, 76, 0.45], [178, 76, 0.45]];

  function lg(x) { return Math.log(x) / Math.LN10; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function pts(list) { return list.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" "); }

  // a point of panel i, at (x, y) from the centre of its cylinder in units of the still, y up
  function P(i, x, y) { var p = PANELS[i]; return [p[0] + (p[2] + x) * S, p[1] + (0.5 - y) * S]; }
  function circlePsi(x, y) { var r2 = x * x + y * y; return y * (1 - R * R / r2); }
  function ovalPsi(x, y) {
    return circlePsi(x, y) + 0.03 * (Math.atan2(y, x - 0.1) - Math.atan2(y, x - 0.52));
  }
  // the points of the line fn(x, y) = psi in the upper half plane, by bisection in y at each x, as the still
  function contour(psi, fn) {
    var out = [];
    for (var k = 0; k <= 90; k++) {
      var x = -1.1 + 2.2 * k / 90, lo = 1e-4, hi = 0.48;
      if ((fn(x, lo) - psi) * (fn(x, hi) - psi) > 0) continue;
      for (var j = 0; j < 50; j++) {
        var mid = (lo + hi) / 2;
        if ((fn(x, lo) - psi) * (fn(x, mid) - psi) <= 0) hi = mid; else lo = mid;
      }
      out.push([x, (lo + hi) / 2]);
    }
    return out;
  }
  function flowLines(i, fn, body) {
    var out = [];
    [0.05, 0.13, 0.24, 0.36].forEach(function (psi) {
      var c = contour(psi, fn).filter(function (p) { return !body(p[0], p[1]); });
      [1, -1].forEach(function (s) {
        if (c.length > 1) out.push('<polyline class="muted" points="' + pts(c.map(function (p) { return P(i, p[0], s * p[1]); })) + '"/>');
      });
    });
    return out.join("");
  }
  // a curl of radius r about (x, y): counterclockwise for sense > 0, clockwise for sense < 0, with an arrow head
  function curl(i, x, y, r, sense) {
    var q = [];
    for (var k = 0; k <= 30; k++) {
      var a = (30 + 270 * k / 30) * Math.PI / 180;
      if (sense < 0) a = Math.PI - a;
      q.push(P(i, x + r * Math.cos(a), y + r * Math.sin(a)));
    }
    var e = q[30], b = q[28], dx = e[0] - b[0], dy = e[1] - b[1], n = Math.sqrt(dx * dx + dy * dy) || 1;
    dx /= n; dy /= n;
    var bx = e[0] - 3.2 * dx, by = e[1] - 3.2 * dy;
    return '<polyline class="path" style="stroke-width:1" points="' + pts(q.slice(0, 29)) + '"/>' +
      '<polygon class="fill-a" points="' + pts([e, [bx - 1.8 * dy, by + 1.8 * dx], [bx + 1.8 * dy, by - 1.8 * dx]]) + '"/>';
  }
  // a smooth line through the points, by Catmull-Rom pieces
  function smooth(q) {
    var d = "M" + f(q[0][0]) + "," + f(q[0][1]);
    for (var k = 0; k < q.length - 1; k++) {
      var a = q[Math.max(k - 1, 0)], b = q[k], c = q[k + 1], e = q[Math.min(k + 2, q.length - 1)];
      d += " C" + f(b[0] + (c[0] - a[0]) / 6) + "," + f(b[1] + (c[1] - a[1]) / 6) + " " + f(c[0] - (e[0] - b[0]) / 6) +
        "," + f(c[1] - (e[1] - b[1]) / 6) + " " + f(c[0]) + "," + f(c[1]);
    }
    return '<path class="muted" d="' + d + '"/>';
  }
  function cyl(i) { var c = P(i, 0, 0); return '<circle class="ground" cx="' + f(c[0]) + '" cy="' + f(c[1]) + '" r="' + f(R * S) + '"/>'; }
  function SXk(k) { return SX0 + (SX1 - SX0) * (k - KA) / (KB - KA); }

  function regime(re) {
    return re < RE_STEADY ? "steady" : re < RE_3D ? "street" : re < RE_TURB * (1 - 1e-9) ? "street3d" : "turbulent";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var re = Math.pow(10, v.k);
      return { Re: re, say: regime(re) };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var on = { steady: [0, 1], street: [2], street3d: [2], turbulent: [3] }[m.say];
      var titles = ["1", "20", "100", "10" + sup("4")];
      PANELS.forEach(function (p, i) {
        var lit = on.indexOf(i) >= 0;
        out.push('<rect class="' + (lit ? "path" : "muted") + '"' + (lit ? ' style="stroke-width:1.5"' : "") + ' x="' +
          p[0] + '" y="' + p[1] + '" width="' + f(PW) + '" height="' + f(PH) + '" rx="3"/>');
      });
      // Re = 1: the lines close behind the cylinder, the same pattern in front and behind
      out.push(flowLines(0, circlePsi, function (x, y) { return x * x + y * y < R * R; }), cyl(0));
      // Re = 20: two eddies stay behind the cylinder, inside an oval
      out.push(flowLines(1, ovalPsi, function (x, y) { return ovalPsi(x, y) < 0; }));
      out.push(curl(1, R + 0.15, 0.07, 0.055, -1), curl(1, R + 0.15, -0.07, 0.055, 1), cyl(1));
      // Re = 100: a street of vortices, and lines that wave behind the cylinder
      for (var k = 0; k < 4; k++) {
        var s = k % 2 === 0 ? 1 : -1;
        out.push(curl(2, 0.45 + 0.4 * k, s * 0.13, 0.075, -s));
      }
      [-0.36, -0.22, 0.22, 0.36].forEach(function (y0) {
        var q = [];
        for (var j = 0; j < Math.floor(2.35 / 0.02); j++) {
          var x = 0.02 * j, w = Math.min(1, Math.max(0, (x - 0.5) / 0.4));
          q.push(P(2, x - 0.4, y0 + 0.05 * Math.sin(2 * Math.PI * (x - 0.85) / 0.8) * w));
        }
        out.push('<polyline class="muted" points="' + pts(q) + '"/>');
      });
      out.push(cyl(2));
      // Re = 10^4: the layers leave the cylinder near its top and bottom, and a wide wake of small curls follows
      [1, -1].forEach(function (s) {
        out.push(smooth([P(3, -0.4, s * 0.3), P(3, -0.15, s * 0.28), P(3, 0, s * (R + 0.02)), P(3, 0.6, s * 0.3),
          P(3, 1.95, s * 0.4)]));
      });
      [[0.35, 0.08, 1], [0.55, -0.12, -1], [0.75, 0.18, 1], [0.9, -0.02, -1], [1.1, 0.22, -1], [1.2, -0.25, 1],
        [1.4, 0.05, 1], [1.55, -0.15, -1], [1.75, 0.25, 1], [1.85, -0.05, -1], [0.45, -0.02, 1], [1.0, 0.08, 1],
        [1.6, 0.15, -1]].forEach(function (c) {
        out.push(curl(3, c[0], c[1], 0.035 + 0.012 * ((c[0] * 10) % 3), c[2]));
      });
      out.push(cyl(3));
      // the Re of each panel, over the lines of the flow
      PANELS.forEach(function (p, i) {
        out.push(tx(on.indexOf(i) >= 0 ? "lab a" : "lab", p[0] + 4, p[1] + 12, '<tspan>Re = </tspan>' + titles[i], "start"));
      });
      // the strip: a log axis of Re with the bounds of the regimes, the band of the regime and the Re of the reader
      var bounds = [KA, lg(RE_STEADY), lg(RE_3D), lg(RE_TURB), KB];
      var band = ["steady", "street", "street3d", "turbulent"].indexOf(m.say);
      out.push('<rect class="fill-soft" x="' + f(SXk(bounds[band])) + '" y="' + (SY - 9) + '" width="' +
        f(SXk(bounds[band + 1]) - SXk(bounds[band])) + '" height="9"/>');
      out.push(ln("axis", SX0, SY, SX1, SY));
      for (var p = KA; p <= KB; p++) {
        out.push(ln("tick", SXk(p), SY, SXk(p), SY + 4));
        out.push(tx("num", SXk(p), SY + 15, p === -1 ? t.num(0.1, 1) : p <= 1 ? t.num(Math.pow(10, p), 0) : "10" + sup(String(p))));
      }
      [RE_STEADY, RE_3D].forEach(function (b) {
        out.push(ln("line", SXk(lg(b)), SY - 9, SXk(lg(b)), SY, ' style="stroke-width:1"'));
        out.push(tx("num", SXk(lg(b)), SY - 12, t.num(b, 0)));
      });
      out.push(ln("line", SXk(3), SY - 9, SXk(3), SY, ' style="stroke-width:1"'));
      var names = en ? ["steady", "street", "3D", "turbulent"] : ["dừng", "dãy xoáy", "3 chiều", "rối"];
      // the names at the middle of each band; the narrow band of the street has its name on a second row
      var mids = [(KA + bounds[1]) / 2, (bounds[1] + bounds[2]) / 2, (bounds[2] + bounds[3]) / 2, (bounds[3] + KB) / 2];
      names.forEach(function (name, q) {
        out.push(tx(q === band ? "lab a" : "lab", SXk(mids[q]), SY + (q === 1 ? 43 : 30), name));
      });
      out.push(tx("lab", SX1 + 6, SY + 4, "Re", "start"));
      out.push('<circle class="path" cx="' + f(SXk(v.k)) + '" cy="' + SY + '" r="4.5"/>');
      return out.join("");
    },
  };
})());
