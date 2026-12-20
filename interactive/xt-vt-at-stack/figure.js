/* M1, chapter 1, fig:xt-vt-at-stack. A car starts from rest at x = 0, speeds up at 2.5 m/s^2 for 4 s, runs at 10 m/s
   for 6 s and brakes at -2 m/s^2 for 5 s to rest: x = 20 m at 4 s, 80 m at 10 s and 105 m at 15 s. The figure draws
   x(t), v(t) and a(t) on one time axis, a cursor at the time t with a dot on each graph, and the car on a track above
   the graphs, with its velocity (black) and its acceleration (red). The functions are those of
   figs/M1/m1-01-xt-vt-at-stack.py, whose still picture has the cursor at 12 s. */
phbFigure("xt-vt-at-stack", (function () {
  var T1 = 4, T2 = 10, T3 = 15, A1 = 2.5, A3 = -2, V = A1 * T1;
  var W = 320, H = 340, L = 44, R = 300, TM = 15.5;
  // the panels: the top and the bottom of each in the picture, and the range of its values
  var PX = { top: 70, bot: 150, lo: 0, hi: 110 }, PV = { top: 176, bot: 236, lo: 0, hi: 11 };
  var PA = { top: 266, bot: 326, lo: -2.5, hi: 3 };
  var TRACK = 40, XMAX = 110;

  function a(t) { return t < T1 ? A1 : t < T2 ? 0 : A3; }
  function v(t) { return t < T1 ? A1 * t : t < T2 ? V : V + A3 * (t - T2); }
  function x(t) {
    if (t < T1) return A1 * t * t / 2;
    if (t < T2) return A1 * T1 * T1 / 2 + V * (t - T1);
    var s = t - T2;
    return A1 * T1 * T1 / 2 + V * (T2 - T1) + V * s + A3 * s * s / 2;
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var dx = x2 - x1, dy = y2 - y1, n = Math.sqrt(dx * dx + dy * dy);
    if (n < 1) return "";
    var ux = dx / n, uy = dy / n, h = Math.min(6, 0.6 * n), w = 0.55 * h, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function T(t) { return L + t / TM * (R - L); }
  function Y(p, y) { return p.bot - (y - p.lo) / (p.hi - p.lo) * (p.bot - p.top); }
  function XT(xm) { return L + xm / XMAX * (R - L); }

  // a vertical line at x in panel p, from its bottom up to top, with gaps where it would cross a number of the time
  // axis or the name t (s) at the right end
  function vline(c, p, x, top) {
    var y0 = Y(p, 0), cuts = [], y = p.bot, out = [];
    if ([T1, T2, T3].some(function (s) { return Math.abs(x - T(s)) < 10; })) cuts.push([y0 + 3, y0 + 16]);
    if (x > R + 6 - 26) cuts.push([y0 - 15, y0 - 2]);
    cuts.sort(function (c1, c2) { return c2[0] - c1[0]; });
    cuts.forEach(function (q) {
      if (q[1] < y) out.push(ln(c, x, y, x, Math.max(q[1], top)));
      y = Math.min(y, q[0]);
    });
    if (y > top) out.push(ln(c, x, y, x, top));
    return out.join("");
  }

  function panel(p, name, unit, ticks, t) {
    var y0 = Y(p, 0), out = [];
    [T1, T2, T3].forEach(function (s) { out.push(vline("grid", p, T(s), p.top)); });
    ticks.forEach(function (y) {
      out.push(ln("grid", L, Y(p, y), R, Y(p, y)));
      out.push(tx("num", L - 5, Y(p, y) + 3.5, t.num(y, y % 1 ? 1 : 0).replace("-", "−"), "end"));
    });
    out.push(ln("axis", L, y0, R + 6, y0), ln("axis", L, p.bot + (p.lo < 0 ? 0 : 0), L, p.top - 6));
    [T1, T2, T3].forEach(function (s) { out.push(tx("num", T(s), y0 + 13, String(s), "middle")); });
    out.push(tx("num", R + 6, y0 - 5, '<tspan class="it">t</tspan> (s)', "end"));
    out.push(tx("num", L + 6, p.top - 2, '<tspan class="it">' + name + "</tspan> (" + unit + ")"));
    return out.join("");
  }

  function curve(p, fn) {
    var pts = [];
    for (var i = 0; i <= 150; i++) { var s = T3 * i / 150; pts.push(f(T(s)) + "," + f(Y(p, fn(s)))); }
    return '<polyline class="path" points="' + pts.join(" ") + '"/>';
  }

  function car(m) {
    var cx = XT(m.x), y = TRACK, out = [];
    out.push('<rect class="body" x="' + f(cx - 9) + '" y="' + f(y - 12) + '" width="18" height="8" rx="2"/>');
    out.push(dot("dot", cx - 5, y - 2.6, 2.6), dot("dot", cx + 5, y - 2.6, 2.6));
    if (m.v > 0) {
      out.push(arrow("vel", cx, y - 18, cx + 3 * m.v, y - 18));
      out.push(tx("lab vel", cx + 3 * m.v + 4, y - 15, '<tspan class="it">v</tspan>'));
    }
    if (m.a !== 0 && m.t < T3) {
      out.push(arrow("force", cx, y - 28, cx + 8 * m.a, y - 28));
      out.push(tx("lab a", cx + 8 * m.a + (m.a > 0 ? 4 : -4), y - 25, '<tspan class="it">a</tspan>', m.a > 0 ? "start" : "end"));
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (p) {
      var t = p.t, m = { t: t, x: x(t), v: v(t), a: a(t) };
      m.say = t >= T3 ? "stopped" : t < T1 ? "speeding" : t < T2 ? "steady" : "braking";
      return m;
    },
    draw: function (p, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the track, in metres
      out.push(ln("ground", L, TRACK, R, TRACK));
      [0, 20, 80, 105].forEach(function (xm) {
        out.push(ln("tick", XT(xm), TRACK, XT(xm), TRACK + 4), tx("num", XT(xm), TRACK + 14, String(xm), "middle"));
      });
      out.push(tx("num", L - 12, TRACK + 4, '<tspan class="it">x</tspan> (m)', "end"));
      out.push(panel(PX, "x", "m", [20, 80, 105], t), panel(PV, "v", "m/s", [5, 10], t));
      out.push(panel(PA, "a", "m/s<tspan class=\"sup\" dy=\"-0.4em\">2</tspan><tspan dy=\"0.4em\">)</tspan>", [-2, 2.5], t)
        .replace("</tspan>)</text>", "</tspan></text>"));
      out.push(curve(PX, x), curve(PV, v));
      [[0, T1, A1], [T1, T2, 0], [T2, T3, A3]].forEach(function (s) {
        out.push(ln("path", T(s[0]), Y(PA, s[2]), T(s[1]), Y(PA, s[2])));
      });
      // the line of the time t in each panel, from its bottom to under its name
      [PX, PV, PA].forEach(function (p) { out.push(vline("ref", p, T(m.t), p.top + 2)); });
      out.push(dot("dot", T(m.t), Y(PX, m.x), 3), dot("dot", T(m.t), Y(PV, m.v), 3), dot("dot", T(m.t), Y(PA, m.a), 3));
      out.push(car(m));
      return out.join("");
    },
  };
})());
