/* S14, chapter 11, fig:drg-fall-fbd (sec:drg-terminal). A body falls from rest through still air; down is the
   positive direction. The weight F_g = m g acts down, from the middle of the cork; the drag of the air F_D = b v^2
   (eq:drg-quadratic) acts up, from the top of the skirt, as in the still figs/S14/s14-11-fall-fbd.py. The model steps
   forward from rest with steps of DT = 0.001 s, the acceleration (m g - b v^2) / m taken as constant within each step,
   as the text does; v_t = sqrt(m g / b) (eq:drg-terminal). The start values are the shuttlecock of the text, m = 5.0 g
   and b = 1.0e-3 kg/m (figs/S14/_s14_11a.py), at t = 0.6 s.
   Left: the shuttlecock with the two forces to one scale (K px for each mN; K makes the weight WL px long, and a bar
   gives the scale), the velocity as an open arrow on the left (KV px for each m/s), the acceleration under it, and a
   ruler that moves up past the body as it falls, marked in metres fallen. Right: the velocity-time graph, the curve
   up to t in the accent colour and after t in grey, the dashed line of v_t, and the grey line of a fall with no air. */
phbFigure("drg-fall", (function () {
  var G = 9.81, DT = 0.001, TM = 6, NM = Math.round(TM / DT), EVERY = 20;
  var W = 520, H = 260;
  var CX = 140, CY = 132, S = 56, WL = 72, KV = 6, RX = 18, RP = 24;   // the body, the weight in px, the ruler
  var X0 = 292, X1 = 506, Y0 = 214, Y1 = 34;                            // the graph
  var VMAX = [2, 4, 6, 8, 10, 12, 16, 20, 24];
  var NAMES = {
    weight: ["weight", "trọng lượng"],
    drag: ["drag of the air", "lực cản của không khí"],
    vel: ["velocity", "vận tốc"],
    noair: ["no air", "không có không khí"],
    fallen: ["fallen (m)", "đã rơi (m)"]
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
  function poly(c, ps, extra) {
    return '<polygon class="' + c + '" points="' + ps.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function arrow(c, x1, y1, x2, y2, extra) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(8, n), w = 4, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  function open(x, y1, y2) {   // a velocity down, an open arrow: an outline with the colour of the paper inside
    var n = y2 - y1, w = 2.2, h = Math.min(10, n);
    if (n < 1) return "";
    return poly("body", [[x - w, y1], [x - w, y2 - h], [x - 2.6 * w, y2 - h], [x, y2], [x + 2.6 * w, y2 - h],
      [x + w, y2 - h], [x + w, y1]], ' style="stroke-width:1.1"');
  }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub it" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function shuttle(out, x, y) {   // the shuttlecock of _s14_11a.py, cork down, the middle of the cork at (x, y)
    var w0 = 0.1 * S, w1 = 0.3 * S, top = y - 0.75 * S, y0 = y - 0.05 * S, k;
    out.push(poly("body", [[x - w0, y0], [x - w1, top], [x + w1, top], [x + w0, y0]], ' style="stroke-width:1.2"'));
    for (k = 1; k < 6; k++) out.push(ln("muted", x + (-1 + 2 * k / 6) * w0, y0, x + (-1 + 2 * k / 6) * w1, top));
    [0.4, 0.75].forEach(function (q) {
      var yy = y0 - q * (0.68 * S - 0.05 * S), ww = w0 + q * (w1 - w0);
      out.push(ln("muted", x - ww, yy, x + ww, yy));
    });
    out.push('<circle class="ground" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(0.11 * S) +
      '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2"/>');
    return top;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = v.m / 1000, b = v.b / 1000, n = Math.round(v.t / DT), u = 0, d = 0, i;
      var vt = Math.sqrt(m * G / b), ts = [0], vs = [0], at = 0, dat = 0;
      for (i = 0; i < NM; i++) {
        if (i === n) { at = u; dat = d; }
        d = d + u * DT;
        u = u + (m * G - b * u * u) / m * DT;
        if ((i + 1) % EVERY === 0) { ts.push((i + 1) * DT); vs.push(u); }
      }
      if (n >= NM) { at = u; dat = d; }
      var fd = b * at * at, fn = m * G - fd, near = Math.abs(at - vt) <= 0.01 * vt;
      return { t: v.t, v: at, d: dat, vt: vt, Fg: m * G * 1000, FD: fd * 1000, Fnet: fn * 1000, a: fn / m,
        FDt: b * vt * vt * 1000, ratio: at / vt, near: near, ts: ts, vs: vs,
        say: n === 0 ? "release" : near ? "steady" : "speeds" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, K = WL / m.Fg, LD = K * m.FD;
      // the ruler beside the fall: a mark for each metre fallen, moving up as the body falls
      out.push(ln("axis", RX, 24, RX, H - 12));
      for (k = Math.floor(m.d - 6); k <= m.d + 6; k++) {
        var ry = CY + (k - m.d) * RP;
        if (k < 0 || ry < 28 || ry > H - 14) continue;
        out.push(ln("tick", RX, ry, RX + 6, ry), tx("num", RX + 9, ry + 3.5, t.num(k, 0), "start"));
      }
      out.push(poly("fill-ink", [[RX - 1, CY], [RX - 7, CY - 4], [RX - 7, CY + 4]]));
      out.push(tx("lab", 6, 14, NAMES.fallen[vi], "start"));
      // the body and its forces, to one scale
      var top = shuttle(out, CX, CY);
      out.push(arrow("vel", CX, CY, CX, CY + WL, ' style="stroke-width:1.9"'));
      out.push(tx("lab", CX + 9, CY + 0.6 * WL, NAMES.weight[vi], "start"));
      out.push(tx("num", CX + 9, CY + 0.6 * WL + 13, t.num(m.Fg, 2) + " mN", "start"));
      if (LD >= 0.5) {
        out.push(arrow("force", CX, top, CX, top - LD));
        var dy = Math.min(top - 0.5 * LD, top - 14);
        out.push(tx("lab a", CX + 9, dy, NAMES.drag[vi], "start"));
        out.push(tx("num a", CX + 9, dy + 13, t.num(m.FD, 2) + " mN", "start"));
      }
      // the velocity, an open arrow left of the body, and the acceleration under the body
      var VX = 96, VY = top + 4;
      if (m.v * KV >= 1) {
        out.push(open(VX, VY, VY + KV * m.v));
        out.push(tx("lab", VX - 10, VY + 0.5 * KV * m.v + 4, NAMES.vel[vi], "end"));
      } else {
        out.push(tx("lab", VX + 4, VY + 14, '<tspan class="it">v</tspan> = 0', "end"));
      }
      out.push(tx("lab", CX, H - 10, '<tspan class="it">a</tspan> = ' + t.num(m.a, 2) + " m/s²"));
      // the scale of the forces
      var SB = [1, 2, 5, 10, 20, 50, 100].filter(function (s) { return K * s >= 14; })[0];
      out.push(ln("line", 196, 24, 196 + K * SB, 24, ' style="stroke-width:1.2"'));
      out.push(ln("tick", 196, 20, 196, 28), ln("tick", 196 + K * SB, 20, 196 + K * SB, 28));
      out.push(tx("num", 196, 14, t.num(SB, 0) + " mN", "start"));
      // the velocity-time graph
      var vm = VMAX.filter(function (x) { return x >= 1.12 * m.vt; })[0] || 24, dv = vm <= 2 ? 0.5 : vm <= 4 ? 1 : vm <= 12 ? 2 : 4;
      function PX(s) { return X0 + (X1 - X0) * s / TM; }
      function PY(u) { return Y0 - (Y0 - Y1) * u / vm; }
      for (k = dv; k <= vm; k += dv) out.push(ln("grid", X0, PY(k), X1, PY(k)));
      for (k = 0; k <= vm; k += dv) out.push(tx("num", X0 - 5, PY(k) + 3.5, t.num(k, dv < 1 ? 1 : 0), "end"));
      for (k = 0; k <= TM; k++) out.push(ln("tick", PX(k), Y0, PX(k), Y0 + 4), tx("num", PX(k), Y0 + 15, t.num(k, 0)));
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1 - 6));
      out.push(tx("lab", X0 - 4, Y1 - 14, '<tspan class="it">v</tspan> (m/s)'));
      out.push(tx("lab", (X0 + X1) / 2, Y0 + 32, '<tspan class="it">t</tspan> (s)'));
      var tn = vm / G;
      out.push(ln("muted", PX(0), PY(0), PX(tn), PY(vm)));
      out.push(tx("num", PX(tn) + 5, PY(vm) + 9, NAMES.noair[vi], "start"));
      out.push(ln("ref", X0, PY(m.vt), X1, PY(m.vt)));
      out.push(tx("lab", X1, PY(m.vt) - 8, sym("v", "t"), "end"));
      var done = [], rest = [];
      m.ts.forEach(function (s, i) {
        var p = f(PX(s)) + "," + f(PY(m.vs[i]));
        if (s <= m.t + 1e-9) done.push(p);
        if (s >= m.t - 1e-9) rest.push(p);
      });
      done.push(f(PX(m.t)) + "," + f(PY(m.v)));
      rest.unshift(f(PX(m.t)) + "," + f(PY(m.v)));
      if (rest.length > 1) out.push('<polyline class="muted" points="' + rest.join(" ") + '" style="stroke-width:1.2"/>');
      out.push('<polyline class="path" points="' + done.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(PX(m.t)) + '" cy="' + f(PY(m.v)) + '" r="3.6" ' +
        'style="stroke:var(--paper, #fff);stroke-width:1"/>');
      return out.join("");
    }
  };
})());
