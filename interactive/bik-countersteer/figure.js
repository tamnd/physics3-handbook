/* B1, chapter 5, fig:bik-countersteer. A turn to the left at 20 km/h from the model of eq:bik-steer-lean,
   h phi'' = g phi - (v^2/w) delta, with phi, delta and the heading psi positive to the left, h = 1.1 m and w = 1.0 m
   (model values). The rider's rule is that of countersteer() in figs/B1/_b1_05.py:
   delta = (w/v^2) (g phi + K1 (phi - phi_ref) + K2 phi'), K1 = 6.875 m/s^2, K2 = 5.5 m/s, where phi_ref is the lean
   of the steady turn, tan(phi_ref) = v^2/(g R) (eq:bik-lean). The other rider steers at once by w/R to the left
   (eq:bik-turn-radius) and holds it. RK4 steps of 1 ms, as in the program; the run stops when the lean reaches 30
   degrees. Left, the path from above (7 px for each metre) with the first direction dashed. Middle, the bicycle from
   above at its heading, with the steer drawn three times larger as in the still picture. Right, the bicycle from
   behind at its lean. */
phbFigure("bik-countersteer", (function () {
  var G = 9.81, H = 1.1, WB = 1.0, V = 20 / 3.6, K1 = 6.875, K2 = 5.5, DT = 0.001, TEND = 3, RAD = Math.PI / 180;
  var W = 360, H0 = 212, KP = 7, PX0 = 96, PY0 = 190;
  var cache = {};

  function run(r, rule) {   // the states at each ms: [phi, delta, psi, x, y]
    var key = r + "/" + rule;
    if (cache[key]) return cache[key];
    var pref = Math.atan(V * V / (G * r));
    function steer(s) {
      return rule === 1 ? (WB / (V * V)) * (G * s[0] + K1 * (s[0] - pref) + K2 * s[1]) : WB / r;
    }
    function rhs(s) {
      var d = steer(s);
      return [s[1], (G * s[0] - V * V * d / WB) / H, V * d / WB, -V * Math.sin(s[2]), V * Math.cos(s[2])];
    }
    function add(s, k, h) { return s.map(function (x, i) { return x + h * k[i]; }); }
    var s = [0, 0, 0, 0, 0], rows = [], n = Math.round(TEND / DT), i, fell = false;
    for (i = 0; i <= n; i++) {
      rows.push([s[0], steer(s), s[2], s[3], s[4]]);
      if (i === n) break;
      if (fell || Math.abs(s[0]) > 30 * RAD) { fell = true; continue; }
      var k1 = rhs(s), k2 = rhs(add(s, k1, DT / 2)), k3 = rhs(add(s, k2, DT / 2)), k4 = rhs(add(s, k3, DT));
      s = s.map(function (x, j) { return x + DT / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]); });
    }
    cache[key] = { rows: rows, pref: pref };
    return cache[key];
  }
  function at(v) { var R = run(v.r, v.rule); return R.rows[Math.round(v.t / DT)]; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function wheel(x, y, a, half) {   // a wheel from above along the direction a (radians from straight up, left)
    var ux = -Math.sin(a), uy = -Math.cos(a);
    return '<line class="line" style="stroke-width:4" x1="' + f(x - half * ux) + '" y1="' + f(y - half * uy) +
      '" x2="' + f(x + half * ux) + '" y2="' + f(y + half * uy) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H0,
    model: function (v) {
      var s = at(v), pref = run(v.r, v.rule).pref, say;
      if (v.rule === 0) say = s[0] <= -30 * RAD ? "fallen" : "outward";
      else if (s[1] <= 0) say = "counter";
      else if (v.t >= 1.5 && Math.abs(s[0] - pref) < 1.5 * RAD) say = "steady";
      else say = "into";
      return { phi: s[0] / RAD, delta: s[1] / RAD, psi: s[2] / RAD, target: pref / RAD, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H0 + '"/>'], k;
      var vi = t.lang === "vi", R = run(v.r, v.rule), now = Math.round(v.t / DT), s = R.rows[now];
      // titles
      out.push(tx("num", 66, 14, vi ? "đường đi, từ trên" : "path, from above"));
      out.push(tx("num", 188, 14, vi ? "từ trên, góc lái × 3" : "from above, steer × 3"));
      out.push(tx("num", 296, 14, vi ? "nhìn từ phía sau" : "from behind"));
      // the path from above: the first direction dashed, the whole run thin, the part up to t in the accent
      out.push(ln("ref", PX0, PY0, PX0, 26));
      var all = [], done = [];
      for (k = 0; k < R.rows.length; k += 25) {
        var p = f(PX0 + KP * R.rows[k][3]) + "," + f(PY0 - KP * R.rows[k][4]);
        all.push(p);
        if (k <= now) done.push(p);
      }
      done.push(f(PX0 + KP * s[3]) + "," + f(PY0 - KP * s[4]));
      out.push('<polyline class="alt" points="' + all.join(" ") + '"/>');
      if (done.length > 1) out.push('<polyline class="path" points="' + done.join(" ") + '"/>');
      out.push(circ("dot-a", PX0 + KP * s[3], PY0 - KP * s[4], 3.4));
      out.push(tx("num", PX0 + 4, PY0 + 14, "5 m", "start"), ln("axis", PX0 - 35, PY0 + 10, PX0, PY0 + 10));
      // the bicycle from above, at its heading, the front wheel turned by 3 delta
      var bx = 188, by = 140, LB = 64, ux = -Math.sin(s[2]), uy = -Math.cos(s[2]);
      var fx = bx + LB * ux, fy = by + LB * uy;
      out.push(ln("ref", bx, by + 24, bx, 30));
      out.push(wheel(bx, by, s[2], 20), wheel(fx, fy, s[2] + 3 * s[1], 20));
      out.push(ln("line", bx, by, fx - 9 * ux, fy - 9 * uy));
      var ba = s[2] + 3 * s[1], nx = Math.cos(ba), ny = -Math.sin(ba), hx = fx - 9 * ux, hy = fy - 9 * uy;
      out.push(ln("line", hx - 15 * nx, hy - 15 * ny, hx + 15 * nx, hy + 15 * ny));
      out.push(circ("body", bx + 0.3 * LB * ux, by + 0.3 * LB * uy, 6));
      // the bicycle from behind, leaning by phi to the left; at a lean of 30 degrees either way the head stays
      // inside the view
      var cx = 296, cy = 178, L = 92, sn = Math.sin(s[0]), cs = Math.cos(s[0]);
      for (k = 252; k <= 340; k += 12) out.push(ln("tick", k, cy, k - 5, cy + 7));
      out.push(ln("line", 246, cy, 346, cy), ln("ref", cx, cy, cx, cy - L - 6));
      out.push(ln("line", cx, cy, cx - L * sn, cy - L * cs));
      out.push(circ("body", cx - (L + 8) * sn, cy - (L + 8) * cs, 7));
      out.push(circ("dot", cx - 0.8 * L * sn, cy - 0.8 * L * cs, 3.2));
      out.push(tx("num", 248, cy + 22, vi ? "trái" : "left", "start"), tx("num", 344, cy + 22, vi ? "phải" : "right", "end"));
      return out.join("");
    },
  };
})());
