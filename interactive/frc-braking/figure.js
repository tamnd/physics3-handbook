/* S14, chapter 10, fig:frc-braking (sec:frc-roads). A car brakes on a level road. The reader sets its speed v,
   the road (dry or wet) and the wheels (rolling at the limit of static friction, or locked and sliding). The
   coefficients are those of the still figs/S14/s14-10-braking.py (rubber on concrete, Table 6.1 of ling2016): dry
   rolling mu_s = 1.0, dry locked mu_k = 0.7, wet rolling mu_s = 0.6, wet locked mu_k = 0.4. Friction is the only
   horizontal force, so the deceleration is a = mu g and stays the same until the car stops; the braking distance is
   v^2 / (2 mu g). The thinking time is that of the Highway Code row of 70 mph, 21 m at 31.29 m/s, kept unrounded,
   so the thinking distance is v x 21 / 31.29 and does not depend on the road. As the still: a key, a bar of the
   Highway Code (drawn when v is one of its speeds, 20 to 70 mph), and the four cases, each a grey part (thinking)
   and a shaded part (braking), with the stopping distance at its end. The case of the reader is drawn darker. */
phbFigure("frc-braking", (function () {
  var G = 9.81, MPH = 0.44704, TR = 21 / 31.29;
  var MU = [1.0, 0.7, 0.6, 0.4];
  var HC_MPH = [20, 30, 40, 50, 60, 70], HC_THINK = [6, 9, 12, 15, 18, 21], HC_BRAKE = [6, 14, 24, 38, 55, 75];
  var W = 520, H = 232;
  var BX = 182, KX = 1.4, XM = 200;                  // the bars start at BX; px for each metre; the axis to 200 m
  var Y0 = 40, DY = 30, BH = 18, AY = 190;           // the top of the first bar, the step between bars, the axis
  var NAMES = {
    code: [["Highway Code"], ["Bộ luật Giao thông", "Đường bộ Anh"]],
    none: ["no row of the code at this speed", "bảng của luật không có tốc độ này"],
    think: ["thinking distance", "quãng đường phản ứng"],
    brake: ["braking distance", "quãng đường phanh"],
    dist: ["distance (m)", "quãng đường (m)"],
    cases: [["dry, rolling", "khô, bánh lăn"], ["dry, locked", "khô, bánh bó cứng"],
      ["wet, rolling", "ướt, bánh lăn"], ["wet, locked", "ướt, bánh bó cứng"]]
  };
  var SAY = ["dry-rolling", "dry-locked", "wet-rolling", "wet-locked"];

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
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(Math.max(w, 0)) + '" height="' +
      f(h) + '"' + (extra || "") + "/>";
  }
  function X(s) { return BX + KX * s; }
  var DARK = ' style="fill-opacity:.6;stroke:var(--accent, #a1381b);stroke-width:1"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = 2 * v.road + v.lock, mu = MU[i], a = mu * G, think = v.v * TR, brake = v.v * v.v / (2 * a);
      var mph = v.v / MPH, hc = -1, k;
      for (k = 0; k < HC_MPH.length; k++) if (Math.abs(v.v - HC_MPH[k] * MPH) < 0.006) hc = k;
      var out = { v: v.v, mph: mph, mu: mu, a: a, think: think, brake: brake, stop: think + brake, tr: TR,
        hc: hc < 0 ? null : HC_MPH[hc], hcStop: hc < 0 ? null : HC_THINK[hc] + HC_BRAKE[hc], i: i, say: SAY[i] };
      for (k = 0; k < 4; k++) {
        out["b" + k] = v.v * v.v / (2 * (MU[k] * G));
        out["s" + k] = think + out["b" + k];
      }
      return out;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, y;
      // the key
      out.push(rect("ground", 10, 8, 16, 10), tx("lab", 31, 17, NAMES.think[vi], "start"));
      out.push(rect("soft", 200, 8, 16, 10), tx("lab", 221, 17, NAMES.brake[vi], "start"));
      // the axis
      for (k = 0; k <= XM; k += 25) {
        out.push(ln("grid", X(k), Y0 - 6, X(k), AY));
        out.push(ln("tick", X(k), AY, X(k), AY + 4));
        if (k % 50 === 0) out.push(tx("num", X(k), AY + 15, t.num(k, 0)));
      }
      out.push(ln("axis", BX, AY, X(XM) + 4, AY));
      out.push(tx("lab", X(XM / 2), AY + 32, NAMES.dist[vi]));
      // the Highway Code
      y = Y0;
      var cn = NAMES.code[vi];
      for (k = 0; k < cn.length; k++) {
        out.push(tx("lab", BX - 6, y + BH / 2 + 4 + 12 * (k - (cn.length - 1) / 2), cn[k], "end"));
      }
      if (m.hc !== null) {
        var hk = HC_MPH.indexOf(m.hc);
        out.push(rect("ground", X(0), y, KX * HC_THINK[hk], BH));
        out.push(rect("soft", X(HC_THINK[hk]), y, KX * HC_BRAKE[hk], BH));
        out.push(tx("lab", X(m.hcStop) + 4, y + BH / 2 + 4, t.num(m.hcStop, 0) + " m", "start"));
      } else {
        out.push(tx("num", X(0) + 4, y + BH / 2 + 3.5, NAMES.none[vi], "start"));
      }
      // the four cases
      for (k = 0; k < 4; k++) {
        y = Y0 + DY * (k + 1);
        var me = k === m.i, th = m.think, st = m["s" + k];
        out.push(rect("ground", X(0), y, KX * th, BH));
        out.push(me ? rect("fill-a", X(th), y, KX * m["b" + k], BH, DARK) : rect("soft", X(th), y, KX * m["b" + k], BH));
        var mu = '<tspan class="it">μ</tspan><tspan class="sub it" dy="3">' + (k % 2 ? "k" : "s") +
          '</tspan><tspan dy="-3"> = ' + t.num(MU[k], 1) + "</tspan>";
        out.push(tx(me ? "lab vel" : "lab", BX - 6, y + BH / 2 + 4, NAMES.cases[k][vi] + ", " + mu, "end"));
        out.push(tx(me ? "lab vel" : "lab", X(st) + 4, y + BH / 2 + 4, t.num(st, 1) + " m", "start"));
      }
      return out.join("");
    }
  };
})());
