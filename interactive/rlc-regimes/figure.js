/* E1, chapter 11, fig:lac-rlc-regimes. q/q0 of a series RLC circuit that starts with the charge q0 and no current,
   against w0 t from 0 to 20, as in rlc_charge of figs/E1/_e1_11.py: under damped (gamma < w0)
   q/q0 = e^(-gamma t) (cos w_d t + gamma/w_d sin w_d t) with w_d = sqrt(w0^2 - gamma^2), critically damped
   (1 + gamma t) e^(-gamma t), and over damped (s1 e^(s2 t) - s2 e^(s1 t))/(s1 - s2) with s = -gamma +- sqrt(gamma^2 - w0^2).
   The grey curves are the cases of the still program figs/E1/e1-11-rlc-regimes.py, gamma = 0.1 w0, w0 (solid) and
   3 w0 (dashed); the live curve is the gamma of the slider. */
phbFigure("rlc-regimes", (function () {
  var W = 470, H = 236, GX0 = 50, GX1 = 430, YZ = 124, K = 88;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function gx(t) { return GX0 + (GX1 - GX0) * t / 20; }
  function gy(q) { return YZ - K * q; }
  function crit(g) { return Math.abs(g - 1) < 1e-9; }
  function charge(t, g) {                                  // q/q0 at w0 t = t for gamma/w0 = g
    if (crit(g)) return (1 + t) * Math.exp(-t);
    if (g < 1) { var wd = Math.sqrt(1 - g * g); return Math.exp(-g * t) * (Math.cos(wd * t) + g / wd * Math.sin(wd * t)); }
    var r = Math.sqrt(g * g - 1), s1 = -g + r, s2 = -g - r;
    return (s1 * Math.exp(s2 * t) - s2 * Math.exp(s1 * t)) / (s1 - s2);
  }
  function curve(c, g) {
    var p = [], k;
    for (k = 0; k <= 400; k++) p.push(f(gx(k / 20)) + "," + f(gy(charge(k / 20, g))));
    return poly(c, p);
  }
  function gam(s) { return '<tspan class="it">γ</tspan> = ' + s + '<tspan class="it">ω</tspan><tspan class="sub" dy="3">0</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = v.g, z = Math.abs(g) < 1e-9, c = crit(g);
      return { Q: z ? null : 1 / (2 * g), wd: c || g > 1 ? 0 : Math.sqrt(1 - g * g),
        rate: z ? 0 : c ? 1 : g < 1 ? g : g - Math.sqrt(g * g - 1),
        say: z ? "undamped" : c ? "critical" : g < 1 ? "under" : "over" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], g = v.g;
      out.push(ln("grid", GX0, YZ, GX1, YZ), ln("axis", GX0, gy(-1) + 6, GX1 + 10, gy(-1) + 6), ln("axis", GX0, gy(-1) + 6, GX0, gy(1.1) - 6));
      [0, 5, 10, 15, 20].forEach(function (s) {
        out.push(ln("tick", gx(s), gy(-1) + 6, gx(s), gy(-1) + 10), tx("num", gx(s), gy(-1) + 21, String(s)));
      });
      [-1, -0.5, 0, 0.5, 1].forEach(function (q) {
        out.push(ln("tick", GX0 - 4, gy(q), GX0, gy(q)), tx("num", GX0 - 6, gy(q) + 3.5, t.num(q, q % 1 ? 1 : 0).replace("-", "−"), "end"));
      });
      out.push(tx("lab", GX1 + 14, gy(-1) + 10, '<tspan class="it">ω</tspan><tspan class="sub" dy="3">0</tspan><tspan class="it" dx="1" dy="-3">t</tspan>', "start"));
      out.push(tx("lab", GX0 + 6, gy(1.1) - 8, '<tspan class="it">q</tspan>/<tspan class="it">q</tspan><tspan class="sub" dy="3">0</tspan>', "start"));
      // the three cases of the still picture
      out.push(curve("muted", 0.1), curve("muted", 1), curve("alt", 3));
      out.push(tx("num", gx(5.6), gy(-0.55) + 16, gam(t.num(0.1, 1) + " ")));
      out.push(tx("num", gx(2.8) + 6, gy(0.25) + 4, gam(""), "start"), tx("num", gx(16), gy(0.2), gam("3 ")));
      // the live curve
      out.push(curve("path", g));
      out.push(tx("lab a", GX1, gy(1.1) - 8, gam(t.num(g, 2) + " "), "end"));
      return out.join("");
    },
  };
})());
