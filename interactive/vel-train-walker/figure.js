/* S14, chapter 2, fig:vel-train-walker (sec:vel-relative, ex:vel-train-walker). A train moves along a straight
   track at v_TG relative to the ground, and a passenger walks along the aisle at v_WT relative to the train. One line,
   one positive direction (to the right) for both frames: the velocity of the walker relative to the ground is
   v_WG = v_WT + v_TG. Top: the train, as the still figs/S14/s14-02-train-walker.py, with the arrow of v_TG above it,
   the arrow of v_WT at the walker and the arrow of v_WG under the track. These arrows show the directions and are not
   to scale: their lengths grow as the square root of the speed, so that a slow walk still shows. Bottom: the three
   velocities on a scale in m/s, head to tail: v_WT starts at the tip of v_TG and ends at the tip of v_WG. At the start
   values, 20 m/s and -1.5 m/s, v_WG = 18.5 m/s (66.6 km/h). */
phbFigure("vel-train-walker", (function () {
  var W = 600, H = 320, CX = 300, TOL = 1e-9, LMAX = 210, VMAX = 25, K = 8, AX = 300, AY = 292;
  var NAMES = {
    scale: ["not to scale", "không theo tỉ lệ"],
    line: ["to scale, head to tail", "theo tỉ lệ, nối đuôi nhau"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function arrow(c, x1, y1, x2, y2, extra, hd) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(hd || 7, n), w = (hd || 7) * 0.52;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function sym(i) {   // v with a subscript
    return '<tspan class="it">v</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function len(v) { return (v < 0 ? -1 : 1) * LMAX * Math.sqrt(Math.abs(v) / VMAX); }   // not to scale
  function S(v) { return AX + K * v; }                                                     // to scale
  var INK = ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.5"';
  var SOFT = ' style="fill:var(--accent-soft, #f7ebe6);stroke:var(--ink, #1a1a1a);stroke-width:1.3"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tg = v.vTG, wt = v.vWT, g = wt + tg, say;
      if (Math.abs(g) < TOL) g = 0;
      var tg0 = Math.abs(tg) < TOL, wt0 = Math.abs(wt) < TOL;
      if (tg0 && wt0) say = "rest";
      else if (tg0) say = "parked";
      else if (wt0) say = "stand";
      else if (tg * wt > 0) say = "with";
      else if (g === 0) say = "nowhere";
      else if (Math.abs(tg) > Math.abs(wt)) say = "against";
      else say = "outwalk";
      return { vTG: tg, vWT: wt, vWG: g, kmh: g * 3.6, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, k, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function val(i, x) { return sym(i) + " = " + t.num(x, 1) + " m/s"; }
      // the ground, the rails and the train
      out.push(ln("line", 90, 150, 510, 150), ln("line", 90, 153, 510, 153));
      for (k = 0; k < 36; k++) out.push(ln("tick", 92 + 12 * k, 162, 100 + 12 * k, 155));
      out.push('<rect x="150" y="62" width="300" height="78" rx="7"' + SOFT + "/>");
      [162, 212, 340, 390].forEach(function (x) { out.push('<rect class="body" x="' + x + '" y="72" width="48" height="22" rx="3"/>'); });
      [180, 210, 390, 420].forEach(function (x) { out.push(circ("body", x, 145, 7)); });
      // the walker: a stick figure that faces the way it walks
      var s = m.vWT < 0 ? -1 : 1, lean = m.vWT === 0 ? 0 : 3 * s;
      out.push(circ("body", CX + lean, 84, 7));
      out.push(ln("line", CX + lean, 91, CX, 116), ln("line", CX, 116, CX - 7, 138), ln("line", CX, 116, CX + 7, 138));
      out.push(ln("line", CX + lean * 0.8, 99, CX + lean * 0.8 + 9 * (m.vWT === 0 ? 0 : s), 109));
      // the three arrows of the picture, not to scale
      var lt = len(m.vTG), lw = len(m.vWT), lg = len(m.vWG);
      if (m.vTG !== 0) out.push(arrow("vel", CX - lt / 2, 44, CX + lt / 2, 44, "", 8));
      out.push(tx("lab", CX, 34, val("TG", m.vTG), "middle"));
      if (m.vWT !== 0) {
        out.push(arrow("force", CX - 9 * s, 108, CX - 9 * s + lw, 108, "", 7));
        // a label that would cross the end of the train moves under the arrow, against that end
        var tip = CX - 9 * s + lw;
        if (Math.abs(tip - CX) > 64) out.push(tx("lab a", s < 0 ? 158 : 442, 127, val("WT", m.vWT), s < 0 ? "start" : "end"));
        else out.push(tx("lab a", tip + 5 * s, 112, val("WT", m.vWT), s < 0 ? "end" : "start"));
      } else {
        out.push(tx("lab a", CX + 14, 112, val("WT", 0)));
      }
      if (m.vWG !== 0) out.push(arrow("force", CX - lg / 2, 176, CX + lg / 2, 176, ' style="stroke-width:2.2"', 9));
      out.push(tx("lab a", CX, 194, val("WG", m.vWG), "middle"));
      out.push(tx("num", 590, 18, NAMES.scale[vi], "end"));
      // the scale in m/s, with the three velocities head to tail
      out.push(ln("axis", S(-30) - 4, AY, S(30) + 6, AY));
      for (k = -30; k <= 30; k += 5) out.push(ln("tick", S(k), AY - (k % 10 ? 3 : 5), S(k), AY + (k % 10 ? 3 : 5)));
      for (k = -30; k <= 30; k += 10) out.push(tx("num", S(k), AY + 16, t.num(k, 0), "middle"));
      out.push(tx("lab", S(30) + 8, AY + 4, '<tspan class="it">v</tspan> (m/s)'));
      out.push(tx("num", S(-30), 216, NAMES.line[vi]));
      var rows = [[0, m.vTG, "vel", "TG", 236, ""], [m.vTG, m.vWG, "force", "WT", 254, ""],
        [0, m.vWG, "force", "WG", 274, ' style="stroke-width:2.2"']];
      rows.forEach(function (r) {
        out.push(tx(r[2] === "vel" ? "lab" : "lab a", S(-30) - 8, r[4] + 4, sym(r[3]), "end"));
        if (Math.abs(r[1] - r[0]) * K >= 1) out.push(arrow(r[2], S(r[0]), r[4], S(r[1]), r[4], r[5], 7));
        else out.push(circ(r[2] === "vel" ? "dot" : "dot-a", S(r[0]), r[4], 2.5));
      });
      out.push(ln("ref", S(0), 228, S(0), AY));
      out.push(ln("ref", S(m.vTG), 236, S(m.vTG), 254), ln("ref", S(m.vWG), 254, S(m.vWG), 274));
      return out.join("");
    }
  };
})());
