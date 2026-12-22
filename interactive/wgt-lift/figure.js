/* S14, chapter 9, fig:wgt-lift-stages. The person of ex:wgt-lift-60, m = 60 kg, on a level bathroom scale in a lift,
   with g = 9.81 m/s^2, on the ride of fig:wgt-lift-ride (RIDE_STAGES of figs/S14/_s14_09b.py): at rest 1 s, speeding
   up upward 1.5 s, a steady speed 8 s, slowing 1.5 s, at rest 3 s, speeding up downward 1.5 s, a steady speed 8 s,
   slowing 1.5 s, at rest 1 s; 27 s in all. The reader sets the time t and the size A of the acceleration of the
   stages of speeding up and slowing (1.2 m/s^2 in the text). The acceleration a is +A, 0 or -A, positive up, and the
   velocity is the area under the graph of a. The person stands still on the scale and moves with the lift, so the
   scale pushes up with F_N = m (g + a) (eq:wgt-lift), and a scale in kilograms shows F_N / g. At A = g the stages
   with a = -A are a free fall, and the reading is zero (ex:wgt-zero).
   Left, one panel of the still picture, figs/S14/s14-09-lift-stages.py: the lift with the person on the scale, the
   velocity (open arrow, its length in proportion to the top speed 1.5 A of the ride) and the acceleration (thin
   arrow, or a = 0), the display of the scale, and the name of the stage. Middle, the forces on the person on a small
   box, to one scale (K px for each newton): the weight and the normal force of the scale. Right, the reading of the
   scale against the time, as panel (b) of fig:wgt-lift-ride, with the dashed weight and the time t marked. At the
   start values, t = 1.8 s and A = 1.2 m/s^2, it is panel (a) of the still: the lift speeds up upward and the scale
   reads 660.6 N; t = 5 s and t = 11 s give panels (b) and (c), 588.6 N and 516.6 N. */
phbFigure("wgt-lift", (function () {
  var G = 9.81, M = 60, FG = M * G, TOL = 1e-9;
  var DUR = [1, 1.5, 8, 1.5, 3, 1.5, 8, 1.5, 1], SIGN = [0, 1, 0, -1, 0, -1, 0, 1, 0], END = 27;
  var W = 500, H = 250;
  var CX0 = 12, CX1 = 122, CY0 = 42, CY1 = 182;        // the car of the lift
  var VX = 148, AX = 177, AY = 108;                    // the velocity and the acceleration, beside the lift
  var FX = 226, FY = 116, BOXW = 26, BOXH = 12, K = 50 / FG;   // the forces on the person: 50 px for the weight
  var PX0 = 290, PX1 = 490, PY0 = 196, PY1 = 34;       // the graph: t from 0 to 27 s
  var STAGES = {
    rest: ["at rest", "đứng yên"],
    upfast: ["going up, speeding up", "đi lên, nhanh dần"],
    upsteady: ["going up, steady speed", "đi lên, chuyển động đều"],
    upslow: ["going up, slowing", "đi lên, chậm dần"],
    downfast: ["going down, speeding up", "đi xuống, nhanh dần"],
    downsteady: ["going down, steady speed", "đi xuống, chuyển động đều"],
    downslow: ["going down, slowing", "đi xuống, chậm dần"]
  };
  function PX(t) { return PX0 + t * (PX1 - PX0) / END; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2, extra, h, w) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    h = Math.min(h || 7, n); w = w || 3.6;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  // the open arrow of a velocity, from (x, y0) to (x, y1)
  function open(x, y0, y1) {
    var s = y1 < y0 ? -1 : 1, hl = Math.min(13, Math.abs(y1 - y0)), b = y1 - s * hl, sw = 4, hw = 9;
    var p = [[x - sw, y0], [x - sw, b], [x - hw, b], [x, y1], [x + hw, b], [x + sw, b], [x + sw, y0]];
    return '<polygon class="body" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '" style="stroke-width:1.2"/>';
  }
  function F(s) { return '<tspan class="it">F</tspan><tspan class="sub it" dy="3">' + s + "</tspan>"; }
  function bold(s) { return '<tspan font-weight="700">' + s + "</tspan>"; }
  // the stages of the ride: [start, end, acceleration] for the size A
  function stages(A) {
    var out = [], t = 0;
    DUR.forEach(function (d, i) { out.push([t, t + d, SIGN[i] * A]); t += d; });
    return out;
  }
  function ride(t, A) {
    var a = 0, v = 0;
    stages(A).forEach(function (s) {
      if (s[0] <= t && t < s[1]) a = s[2];
      v += s[2] * Math.max(0, Math.min(t, s[1]) - s[0]);
    });
    return [a, v];
  }
  function stage(a, v) {
    if (Math.abs(v) < TOL && Math.abs(a) < TOL) return "rest";
    var up = v > TOL || (Math.abs(v) < TOL && a > 0);
    if (Math.abs(a) < TOL) return up ? "upsteady" : "downsteady";
    return (up ? "up" : "down") + ((a > 0) === up ? "fast" : "slow");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = ride(v.t, v.A), a = r[0], FN = M * (G + a), st = stage(a, r[1]);
      return { a: a, v: r[1], FN: FN, kg: FN / G, Fg: FG, stage: st, say: FN < TOL ? "free" : st };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, mid = (CX0 + CX1) / 2;
      // the lift: its cable, its car, the scale on its floor and the person on the scale
      out.push(ln("line", mid, 8, mid, CY0), rect("ground", CX0, CY0, CX1 - CX0, CY1 - CY0));
      out.push(ln("line", CX0, CY1 - 4, CX1, CY1 - 4, ' style="stroke-width:1"'));
      var st = CY1 - 4 - 7;                              // the top of the scale
      out.push(rect("body", mid - 24, st, 48, 7, ' rx="2"'), rect("body", mid + 4, st + 2, 10, 3, ' rx="1"'));
      var hip = st - 40, sh = hip - 34;
      out.push('<path class="line" d="M ' + f(mid - 9) + " " + f(st) + " L " + f(mid) + " " + f(hip) + " L " +
        f(mid + 9) + " " + f(st) + " M " + f(mid) + " " + f(hip) + " L " + f(mid) + " " + f(sh) + " M " + f(mid - 12) +
        " " + f(hip - 4) + " L " + f(mid) + " " + f(sh + 2) + " L " + f(mid + 12) + " " + f(hip - 4) +
        '" style="stroke-width:2"/>');
      out.push('<circle class="body" cx="' + f(mid) + '" cy="' + f(sh - 10) + '" r="9"/>');
      // the display of the scale, below the lift, with a leader to the scale
      out.push(ln("muted", mid + 26, st + 4, mid + 40, CY1 + 12));
      out.push(rect("body", mid + 18, CY1 + 12, 72, 24, ' rx="4"'));
      out.push(tx("lab", mid + 54, CY1 + 29, t.num(m.kg, 1) + " kg"));
      out.push(tx("lab", mid, H - 6, STAGES[m.stage][vi]));
      // the velocity and the acceleration beside the lift
      var vmax = 1.5 * v.A, LV = vmax > 0 ? 64 * Math.abs(m.v) / vmax : 0;
      if (LV > 1) {
        var y0 = m.v > 0 ? AY + LV / 2 : AY - LV / 2, y1 = m.v > 0 ? AY - LV / 2 : AY + LV / 2;
        out.push(open(VX, y0, y1), tx("lab", VX, m.v > 0 ? y1 - 5 : y1 + 14, bold("v")));
      } else {
        out.push(tx("lab", VX, AY + 4, bold("v") + " = 0"));
      }
      if (Math.abs(m.a) > TOL) {
        var ya = m.a > 0 ? -1 : 1;
        out.push(arrow("vel", AX, AY - 15 * ya, AX, AY + 15 * ya, "", 6, 3));
        out.push(tx("lab", AX, m.a > 0 ? AY - 20 : AY + 29, bold("a")));
      } else {
        out.push(tx("lab", AX, AY + 34, bold("a") + " = 0"));
      }
      // the forces on the person, to one scale
      var bt = FY - BOXH / 2, bb = FY + BOXH / 2, LN = K * m.FN;
      out.push(rect("soft", FX - BOXW / 2, bt, BOXW, BOXH));
      if (LN > 0.5) {
        out.push(arrow("force", FX, bt, FX, bt - LN), tx("lab a", FX + 6, bt - LN / 2 + 4, F("N"), "start"));
      } else {
        out.push(tx("lab a", FX, bt - 8, F("N") + '<tspan dy="-3"> = 0</tspan>'));
      }
      out.push(arrow("vel", FX, bb, FX, bb + K * FG, ' style="stroke-width:1.8"'));
      out.push(tx("lab", FX + 6, bb + K * FG / 2 + 4, F("g"), "start"));
      // the reading of the scale against the time: two fixed windows, for a small A and for a large one
      var lo = v.A <= 2.4 ? 400 : 0, hi = v.A <= 2.4 ? 800 : 1200, step = v.A <= 2.4 ? 100 : 300;
      var PY = function (N) { return PY0 - (N - lo) * (PY0 - PY1) / (hi - lo); };
      for (i = lo; i <= hi; i += step) {
        out.push(ln("grid", PX0, PY(i), PX1, PY(i)), tx("num", PX0 - 4, PY(i) + 3.5, String(i), "end"));
      }
      for (i = 0; i <= 27; i += 3) out.push(ln("tick", PX(i), PY0, PX(i), PY0 + 4), tx("num", PX(i), PY0 + 15, String(i)));
      out.push(ln("axis", PX0, PY0, PX1, PY0), ln("axis", PX0, PY0, PX0, PY1));
      out.push(tx("lab", PX0 - 30, 22, F("N") + '<tspan dy="-3"> (N)</tspan>', "start"));
      out.push(tx("lab", PX1, PY0 + 31, '<tspan class="it">t</tspan> (s)', "end"));
      out.push(ln("alt", PX0, PY(FG), PX1, PY(FG)), tx("num", PX((12 + 15) / 2), PY(FG) - 5, vi ? "trọng lượng" : "weight"));
      var pts = [];
      stages(v.A).forEach(function (s) {
        var y = PY(M * (G + s[2]));
        pts.push(f(PX(s[0])) + "," + f(y), f(PX(s[1])) + "," + f(y));
      });
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(ln("ref", PX(v.t), PY1, PX(v.t), PY0));
      out.push('<circle class="dot-a" cx="' + f(PX(v.t)) + '" cy="' + f(PY(m.FN)) + '" r="3.6"/>');
      return out.join("");
    }
  };
})());
