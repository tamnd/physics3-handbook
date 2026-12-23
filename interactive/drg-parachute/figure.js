/* S14, chapter 11, fig:drg-parachute (sec:drg-raindrops). The skydiver of ex:drg-skydiver, m = 80 kg, falls from
   rest, down positive: the weight m g down and the drag of the air b v^2 (eq:drg-quadratic) up. b = 0.25 kg/m until
   the parachute opens at t0; then it grows evenly to 30 kg/m in FILL = 3 s and stays there (para_b of
   figs/S14/_s14_11a.py). The model steps forward with steps of DT = 0.001 s over the whole graph, the acceleration
   (m g - b v^2) / m taken as constant within each step, as steps() of the helper does, and reads off the speed at t.
   Left, as the still figs/S14/s14-11-parachute-fbd.py: the skydiver flat on her belly before the opening, upright
   under the canopy after it, with the forces to one scale (K px for each newton: the weight is a quarter of the unit
   U of the drawing, as KW of the still, and a bar gives the scale). The weight acts at her middle, the drag from her
   back or from the top of the canopy. The drag reaches 7.6 times the weight, and the drawing has room for it, so no
   arrow is cut. The velocity is an open arrow that points down at all times; its length is 1.4 px for each m/s, but
   never less than 14 px, so that the slow fall at the end still shows (the still also draws it longer than to
   scale). Right, as the still figs/S14/s14-11-parachute.py: the velocity-time graph, the curve up to t in the accent
   colour and after it in grey, the dashed lines of the two terminal speeds, and a mark at the opening. */
phbFigure("drg-parachute", (function () {
  var G = 9.81, M = 80, B1 = 0.25, B2 = 30, FILL = 3, DT = 0.001, TM = 45, NM = Math.round(TM / DT), EVERY = 100;
  var W = 520, H = 300;
  var CX = 120, CY = 258, U = 70, S = 0.8, K = 0.25 * U / (M * G), VX = CX + 80;
  var X0 = 304, X1 = 506, Y0 = 244, Y1 = 40, VM = 66;
  var NAMES = {
    weight: ["weight", "trọng lượng"],
    drag: ["drag of the air", "lực cản của không khí"],
    vel: ["velocity", "vận tốc"],
    closed: ["parachute closed", "dù chưa mở"],
    open: ["parachute open", "dù đã mở"],
    opens: ["the parachute opens", "dù mở"]
  };
  function bof(s, t0) {
    if (s <= t0) return B1;
    if (s >= t0 + FILL) return B2;
    return B1 + (B2 - B1) * (s - t0) / FILL;
  }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function pl(c, ps, extra) {
    return '<polyline class="' + c + '" points="' + ps.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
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
    var w = 2.2, h = Math.min(10, y2 - y1);
    return poly("body", [[x - w, y1], [x - w, y2 - h], [x - 2.6 * w, y2 - h], [x, y2], [x + 2.6 * w, y2 - h],
      [x + w, y2 - h], [x + w, y1]], ' style="stroke-width:1.1"');
  }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub it" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  // a point of the drawing of the still, (x, y) in its units with y up, from the middle of the skydiver
  function P(x, y) { return [CX + U * x, CY - U * y]; }
  var LINE = ' style="stroke-width:1.6"', TRUNK = ' style="stroke-width:2.6"';
  function skydiver(out, flat) {   // skydiver() of _s14_11a.py with s = S
    var s = S, hd;
    if (flat) {
      hd = P(-0.5 * s, 0);
      out.push(pl("line", [P(-0.41 * s, 0), P(0.2 * s, 0)], TRUNK));
      out.push(pl("line", [P(-0.3 * s, 0), P(-0.48 * s, 0.22 * s), P(-0.62 * s, 0.3 * s)], LINE));
      out.push(pl("line", [P(0.2 * s, 0), P(0.45 * s, 0.12 * s), P(0.65 * s, 0.28 * s)], LINE));
    } else {
      hd = P(0, 0.42 * s);
      out.push(pl("line", [P(0, 0.33 * s), P(0, -0.12 * s)], TRUNK));
      [-1, 1].forEach(function (k) {
        out.push(pl("line", [P(0, -0.12 * s), P(0.1 * k * s, -0.55 * s)], LINE));
        out.push(pl("line", [P(0, 0.25 * s), P(0.16 * k * s, 0.5 * s)], LINE));
      });
    }
    out.push('<circle class="body" cx="' + f(hd[0]) + '" cy="' + f(hd[1]) + '" r="' + f(0.09 * s * U) + '"/>');
  }
  function canopy(out, half, h) {   // canopy() of _s14_11a.py, the rim at 0.95 over the middle, with its lines
    var n = 40, k, ps = [], y = 0.95;
    for (k = 0; k <= n; k++) ps.push(P(half * Math.cos(Math.PI * k / n), y + h * Math.sin(Math.PI * k / n)));
    for (k = 0; k <= n; k++) ps.push(P(-half + 2 * half * k / n, y + 0.06 * Math.sin(Math.PI * k / n)));
    [-1, 1].forEach(function (sg) {
      [half, 0.35 * half].forEach(function (xx) {
        out.push(pl("muted", [P(sg * xx, y), P(0.16 * sg * S, 0.5 * S)], ' style="stroke-width:0.6"'));
      });
    });
    out.push(poly("ground", ps, ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.2"'));
    return y + h;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t0 = v.t0, n = Math.round(v.t / DT), u = 0, i, s, bb, r;
      var at = null, bat = B1, peak = 0, tpk = 0, vmin = null, ts = [0], vs = [0];
      for (i = 0; i < NM; i++) {
        s = i * DT;
        bb = bof(s, t0);
        if (i === n) { at = u; bat = bb; }
        r = bb * (u * u) / (M * G);
        if (r > peak) { peak = r; tpk = s; }
        if (s >= t0 && (vmin === null || u < vmin)) vmin = u;
        u = u + (M * G - bb * (u * u)) / M * DT;
        if ((i + 1) % EVERY === 0) { ts.push((i + 1) * DT); vs.push(u); }
      }
      if (at === null) { at = u; bat = bof(NM * DT, t0); }
      var fg = M * G, fd = bat * (at * at), vt1 = Math.sqrt(M * G / B1), vt2 = Math.sqrt(M * G / B2), opened = v.t > t0;
      var say;
      if (!opened) say = Math.abs(at - vt1) <= 0.01 * vt1 ? "steady-closed" : "falls";
      else if (bat === B2 && Math.abs(at - vt2) <= 0.01 * vt2) say = "steady-open";
      else say = fd > fg ? "slows" : "fills";
      return { t: v.t, t0: t0, v: at, b: bat, FD: fd, Fg: fg, Fnet: fg - fd, a: (fg - fd) / M, vt1: vt1, vt2: vt2,
        peak: peak, tpeak: tpk - t0, vmin: vmin, down: vmin !== null && vmin >= 0, opened: opened, ts: ts, vs: vs,
        say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, top, LW = K * m.Fg, LD = K * m.FD;
      // the skydiver, and the canopy once it opens: it grows from the shape of panel (b) to that of panel (c)
      if (m.opened) {
        var q = Math.min(1, (m.t - m.t0) / FILL);
        top = CY - U * canopy(out, 0.38 + 0.22 * q, 0.4 - 0.12 * q);
        skydiver(out, false);
      } else {
        skydiver(out, true);
        top = CY - U * 0.03;
      }
      // the forces to one scale: the weight from her middle, the drag from her back or the top of the canopy
      out.push(arrow("vel", CX, CY, CX, CY + LW, ' style="stroke-width:1.9"'));
      out.push(tx("lab", CX + 12, CY + 16, NAMES.weight[vi], "start"));
      out.push(tx("num", CX + 12, CY + 29, t.num(m.Fg, 0) + " N", "start"));
      if (LD >= 0.5) {
        out.push(arrow("force", CX, top, CX, top - LD));
        var yv = Math.min(top - LD / 2 + 4, top - 22);
        out.push(tx("lab a", CX - 12, yv - 13, NAMES.drag[vi], "end"), tx("num a", CX - 12, yv, t.num(m.FD, 0) + " N", "end"));
      }
      // the velocity, down at all times
      var VY = CY - 72, VL = Math.max(14, 1.4 * m.v);
      if (m.v > 1e-9) {
        out.push(open(VX, VY, VY + VL), tx("lab", VX + 10, VY + VL / 2 + 4, NAMES.vel[vi], "start"));
      } else {
        out.push(tx("lab", VX - 6, VY + 12, '<tspan class="it">v</tspan> = 0', "start"));
      }
      // the scale of the forces
      out.push(ln("line", 10, 24, 10 + K * 1000, 24, ' style="stroke-width:1.2"'));
      out.push(ln("tick", 10, 20, 10, 28), ln("tick", 10 + K * 1000, 20, 10 + K * 1000, 28));
      out.push(tx("num", 10 + K * 1000 + 5, 27.5, "1000 N", "start"));
      // the velocity-time graph
      function PX(s) { return X0 + (X1 - X0) * s / TM; }
      function PY(u) { return Y0 - (Y0 - Y1) * u / VM; }
      for (k = 20; k <= 60; k += 20) out.push(ln("grid", X0, PY(k), X1, PY(k)));
      for (k = 0; k <= 60; k += 20) out.push(tx("num", X0 - 5, PY(k) + 3.5, t.num(k, 0), "end"));
      for (k = 0; k <= 40; k += 10) out.push(ln("tick", PX(k), Y0, PX(k), Y0 + 4), tx("num", PX(k), Y0 + 15, t.num(k, 0)));
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1 - 6));
      out.push(tx("lab", X0 - 6, Y1 - 12, '<tspan class="it">v</tspan> (m/s)', "end"));
      out.push(tx("lab", (X0 + X1) / 2, Y0 + 32, '<tspan class="it">t</tspan> (s)'));
      out.push(ln("ref", X0, PY(m.vt1), X1, PY(m.vt1)), ln("ref", X0, PY(m.vt2), X1, PY(m.vt2)));
      out.push(tx("num", PX(2), PY(m.vt1) - 4, NAMES.closed[vi], "start"));
      out.push(tx("num", PX(2) + 30, PY(m.vt2) - 4, NAMES.open[vi], "start"));
      var done = [], rest = [];
      m.ts.forEach(function (s, i) {
        var p = [PX(s), PY(m.vs[i])];
        if (s <= m.t + 1e-9) done.push(p);
        if (s >= m.t - 1e-9) rest.push(p);
      });
      done.push([PX(m.t), PY(m.v)]);
      rest.unshift([PX(m.t), PY(m.v)]);
      if (rest.length > 1) out.push(pl("muted", rest, ' style="stroke-width:1.2"'));
      out.push(pl("path", done));
      // the opening: a short arrow down to the top of the graph
      var ox = PX(m.t0), lx = Math.min(Math.max(ox, X0 + 50), X1 - 46);
      out.push(arrow("vel", ox, Y1 - 12, ox, Y1 - 1, ' style="stroke-width:0.8"'));
      out.push(tx("num", lx, Y1 - 16, NAMES.opens[vi]));
      out.push('<circle class="dot-a" cx="' + f(PX(m.t)) + '" cy="' + f(PY(m.v)) + '" r="3.6" ' +
        'style="stroke:var(--paper, #fff);stroke-width:1"/>');
      return out.join("");
    }
  };
})());
