/* S14, chapter 13, fig:nla-atwood (sec:nla-atwood, der:nla-atwood, ex:nla-atwood-bottles). Two bottles, m1 on the
   left and m2 on the right, hang from a light string that does not stretch over a light smooth pulley; no air drag,
   g = 9.81 m/s^2. With the axis of m1 up and the axis of m2 down, a = (m2 - m1) g / (m1 + m2) (eq:nla-atwood-a) and
   F_T = 2 m1 m2 g / (m1 + m2) (eq:nla-atwood-t). A negative a means that m1 is the heavier one and goes down. The
   reader sets the two masses and the distance x that the heavier bottle has fallen from rest, up to 1.0 m (the fall
   of ex:nla-atwood-bottles): the bottles move by x, one up and one down, and the readout gives the time
   t = sqrt(2 x / |a|) and the speed v = sqrt(2 |a| x), with the time of a free fall over x beside it. With equal
   masses nothing moves, and the time to fall any distance is infinite (null). As the still figs/S14/s14-13-atwood.py:
   (a) the machine, with a thin arrow for the acceleration of each bottle (longer for a larger a) and a stage 1.0 m
   under the heavier bottle; (b) and (c) the free-body diagrams of bottle 1 and bottle 2, F_T up and F_g down, to one
   scale (K px for each newton), each with its axis. The weight in ink, the pull of the string in the accent colour,
   as the figures of chapter 10. The start values, 0.50 kg and 0.60 kg, are ex:nla-atwood-bottles: a = 0.8918 m/s^2,
   F_T = 5.351 N, a fall of 1.0 m in 1.498 s. */
phbFigure("nla-atwood", (function () {
  var G = 9.81, X = 1.0, TOL = 1e-9, BIG = 5;
  var W = 600, H = 352;
  var PX = 110, CEIL = 10, PCY = 44, PR = 22, YS = 80;            // (a): the pulley; px for each metre of the fall
  var Y0 = [150, 190], BWD = 30, BHT = 56;                         // the tops of the caps at rest; the bottles
  var CX = [330, 500], CY = 182, K = 9;                            // (b) and (c): the dots; px for each newton
  var NAMES = {
    cap: ["(a)", "(b)", "(c)"],
    on: [["on bottle 1", "on bottle 2"], ["lên chai 1", "lên chai 2"]]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function poly(c, ps, extra) {
    return '<polygon class="' + c + '" points="' + ps.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  // a force or an acceleration: an arrow from (x1, y1) to (x2, y2) with a full head
  function arrow(c, x1, y1, x2, y2, extra, hd) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(hd || 7, n), w = (hd || 7) * 0.52;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  // a plastic bottle that hangs from the top of its cap at (x, y), as bottle() of figs/S14/_s14_13a.py
  function bottle(x, y, name) {
    var w = BWD, h = BHT, cap = 0.045 / 0.46 * h, neck = 0.06 / 0.46 * h, sh = 0.08 / 0.46 * h;
    var cw = 0.36 * w, nw = 0.3 * w, bot = y + h, ys = y + cap + neck, yb = ys + sh, wl = bot - 0.8 * (bot - yb);
    var body = [[x + w / 2, bot], [x + w / 2, yb], [x + nw / 2, ys], [x + nw / 2, y + cap], [x - nw / 2, y + cap],
      [x - nw / 2, ys], [x - w / 2, yb], [x - w / 2, bot]];
    return poly("body", body) + rect("fill-grid", x - w / 2 + 0.75, wl, w - 1.5, bot - wl - 0.75) +
      poly("body", body, ' style="fill:none"') + rect("ground", x - cw / 2, y, cw, cap, EDGE) +
      tx("lab", x, (bot + yb) / 2 + 4, name);
  }
  function sym(s, i) {   // an italic symbol with a subscript
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  var WIDE = ' style="stroke-width:1.9"', THIN = ' style="stroke-width:1"';
  var EDGE = ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.1"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m1 = v.m1, m2 = v.m2, x = v.x, M = m1 + m2;
      var d = Math.abs(m2 - m1) <= TOL ? 0 : m2 - m1;
      var a = d * G / M, FT = 2 * m1 * m2 * G / M, A = Math.abs(a);
      var dir = d > 0 ? 1 : d < 0 ? -1 : 0, r = Math.max(m1, m2) / Math.min(m1, m2), say;
      var moved = dir === 0 ? 0 : x;                     // the distance that each bottle has moved
      var t = x === 0 ? 0 : dir === 0 ? null : Math.sqrt(2 * x / A);
      if (dir === 0) say = "equal";
      else if (r >= BIG) say = dir > 0 ? "big2" : "big1";
      else say = dir > 0 ? "down2" : "down1";
      return { m1: m1, m2: m2, x: x, X: X, g: G, a: a, FT: FT, W1: m1 * G, W2: m2 * G, T2: 2 * Math.min(m1, m2) * G,
        dir: dir, ratio: r, moved: moved, t: t, v: Math.sqrt(2 * A * moved), tf: Math.sqrt(2 * x / G),
        t1: dir === 0 ? null : Math.sqrt(2 * X / A), tf1: Math.sqrt(2 * X / G), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, xl = PX - PR, xr = PX + PR, s = YS * m.moved * m.dir;   // s > 0: m1 up and m2 down
      var y1 = Y0[0] - s, y2 = Y0[1] + s;
      // (a) the machine: the beam, the pulley, the string, the two bottles, the stage under the heavier one
      out.push(ln("line", PX - 40, CEIL, PX + 40, CEIL));
      for (k = 0; k < 7; k++) out.push(ln("tick", PX - 34 + 12 * k, CEIL, PX - 40 + 12 * k, CEIL - 6));
      out.push(ln("line", PX, CEIL, PX, PCY, ' style="stroke-width:1.2"'));
      out.push('<path class="line" d="M ' + f(xl) + " " + f(y1) + " L " + f(xl) + " " + f(PCY) + " A " + f(PR) + " " +
        f(PR) + " 0 0 1 " + f(xr) + " " + f(PCY) + " L " + f(xr) + " " + f(y2) + '" style="stroke-width:1.2"/>');
      out.push('<circle class="ground" cx="' + f(PX) + '" cy="' + f(PCY) + '" r="' + f(PR) + '"' + EDGE + "/>");
      out.push('<circle class="dot" cx="' + f(PX) + '" cy="' + f(PCY) + '" r="1.8"/>');
      if (m.dir !== 0) {
        var hx = m.dir > 0 ? xr : xl, sy = Y0[m.dir > 0 ? 1 : 0] + BHT + YS * X;
        out.push(rect("ground", hx - 22, sy, 44, 5, EDGE));
      }
      out.push(bottle(xl, y1, sym("m", "1")), bottle(xr, y2, sym("m", "2")));
      // the acceleration of each bottle: a thin arrow beside it, up for the lighter one and down for the heavier
      if (m.dir !== 0) {
        var al = 14 + 5 * Math.abs(m.a), ax1 = xl - BWD / 2 - 10, ax2 = xr + BWD / 2 + 10;
        var c1 = y1 + BHT / 2, c2 = y2 + BHT / 2, u = m.dir;      // u = 1: m1 up, m2 down
        out.push(arrow("vel", ax1, c1 + u * al / 2, ax1, c1 - u * al / 2, THIN, 6));
        out.push(tx("lab", ax1 - 5, c1 + 4, '<tspan class="it">a</tspan>', "end"));
        out.push(arrow("vel", ax2, c2 - u * al / 2, ax2, c2 + u * al / 2, THIN, 6));
        out.push(tx("lab", ax2 + 5, c2 + 4, '<tspan class="it">a</tspan>', "start"));
      } else {
        out.push(tx("lab", PX, Y0[1] + BHT + 22, '<tspan class="it">a</tspan> = 0'));
      }
      // (b) and (c): the free-body diagram of each bottle, F_T up and F_g down, with its axis
      [[m.W1, m.m1, -1], [m.W2, m.m2, 1]].forEach(function (b, i) {
        var x = CX[i], up = CY - K * m.FT, dn = CY + K * b[0];
        out.push(tx("lab", x, 22, NAMES.on[vi][i]));
        out.push(tx("num", x, 37, sym("m", String(i + 1)) + " = " + t.num(b[1], 2) + " kg"));
        out.push(arrow("force", x, CY, x, up));
        out.push(arrow("vel", x, CY, x, dn, WIDE));
        out.push('<circle class="dot" cx="' + f(x) + '" cy="' + f(CY) + '" r="2"/>');
        out.push(tx("lab a", x + 6, Math.min(up + 4, CY - 6), sym("F", "T") + " = " + t.num(m.FT, 2) + " N", "start"));
        out.push(tx("lab", x + 6, Math.max(dn + 4, CY + 14), sym("F", "g") + " = " + t.num(b[0], 2) + " N", "start"));
        var axx = x - 42, ay = CY + b[2] * 22;      // the axis: up for bottle 1, down for bottle 2
        out.push(arrow("axis", axx, CY - b[2] * 22, axx, ay, ' style="fill:var(--ink-2, #404040)"', 6));
        out.push(tx("lab", axx - 5, ay + 4, "+", "end"));
      });
      // the names of the panels
      [PX, CX[0], CX[1]].forEach(function (x, i) { out.push(tx("lab", x, H - 8, NAMES.cap[i])); });
      return out.join("");
    }
  };
})());
