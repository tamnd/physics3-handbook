/* S15, chapter 2, fig:wrk-ramps (03-wrk-net-work.md). The bag of ex:wrk-ramps, m = 12 kg, F_g = m g = 117.72 N with
   g = 9.81 m/s^2, pushed at a steady speed up a smooth ramp at the angle alpha to a table of height h. The push
   balances the part of the weight down the ramp, F = m g sin alpha (eq:fan-slope-parts); the ramp has the length
   L = h / sin alpha, and the push does the work F L = m g h at every angle. Gravity does W_g = -m g h
   (eq:wrk-gravity), so the net work is zero. The ramp and the table are drawn to scale, 80 px per metre, with the top
   of the ramp fixed at the left edge of the table, so a gentle ramp reaches far to the left; at 90 degrees the ramp
   is the side of the table and the push is a straight lift. The bag is a box on the ramp, not to scale, and the push
   is a solid ink arrow up the ramp from the middle of the front face of the bag, 0.525 px per newton. A steep ramp
   on a low table is shorter than the bag and the push together, so the arrow starts on the bag, never behind it,
   and no part of it or of its label goes below the floor. The arc of alpha is at
   the foot of the ramp, L is marked beside the ramp, and h on a measure right of the table. Each label takes the
   first free place from a short list, clear of the other labels and of the lines. At 0.80 m and 15, 30 and
   60 degrees the drawing is one ramp of the still figs/S15/s15-02-ramps.py, but the push is 1.5 times as long as
   there (0.35 px per newton in the still), so that at 10 degrees it is more than its head. */
phbFigure("wrk-ramps", (function () {
  var G = 9.81, M = 12, FG = M * G, TOL = 1e-9;
  var SW = 640, SH = 236, Y0 = 180, PX = 566, PR = 596, HX = 610, K = 80, BW = 20, BH = 14, KF = 0.525, AR = 30;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, p, extra) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  // a solid ink arrow from (x1, y1) to (x2, y2) in px
  function arrow(x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(8, n), w = 3.4, bx = x2 - ux * h, by = y2 - uy * h;
    return ln("line", x1, y1, bx, by, ' style="stroke-width:1.9"') +
      poly("fill-ink", [[x2, y2], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  // the place of a label: a box of width w around (x, y) with the anchor a; free when it meets no box and no line
  function box(x, y, w, a) {
    var x0 = a === "end" ? x - w : a === "middle" ? x - w / 2 : x;
    return [x0 - 1, y - 10, x0 + w + 1, y + 4];
  }
  function meets(b, c) { return b[0] < c[2] && c[0] < b[2] && b[1] < c[3] && c[1] < b[3]; }
  function cuts(b, s) {
    // the segment s = [x1, y1, x2, y2] against the box b, by clipping the segment to the box
    var t0 = 0, t1 = 1, dx = s[2] - s[0], dy = s[3] - s[1], p = [-dx, dx, -dy, dy];
    var q = [s[0] - b[0], b[2] - s[0], s[1] - b[1], b[3] - s[1]];
    for (var i = 0; i < 4; i++) {
      if (Math.abs(p[i]) < TOL) { if (q[i] < 0) return false; }
      else {
        var r = q[i] / p[i];
        if (p[i] < 0) { if (r > t1) return false; if (r > t0) t0 = r; }
        else { if (r < t0) return false; if (r < t1) t1 = r; }
      }
    }
    return true;
  }
  function trig(a) {
    var r = a * Math.PI / 180, c = Math.cos(r), s = Math.sin(r);
    if (Math.abs(c) < 1e-12) c = 0;
    return [c, s];
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var s = trig(v.al)[1], F = FG * s, L = v.h / s, say;
      if (v.al >= 90 - TOL) say = "lift";
      else if (Math.abs(v.h - 0.8) < TOL && [15, 30, 60].some(function (a) { return Math.abs(v.al - a) < TOL; })) say = "example";
      else say = "ramp";
      return { F: F, L: L, Wp: F * L, Wg: -FG * v.h, Fg: FG, al: v.al, h: v.h, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], segs = [], boxes = [], k, i;
      function place(cands, w, s, c) {
        for (var i = 0; i < cands.length; i++) {
          var p = cands[i], b = box(p[0], p[1], w, p[2]), ok = true, j;
          if (b[0] < 2 || b[2] > SW - 2 || b[1] < 2 || b[3] > SH - 2) continue;
          for (j = 0; j < boxes.length && ok; j++) if (meets(b, boxes[j])) ok = false;
          for (j = 0; j < segs.length && ok; j++) if (cuts(b, segs[j])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return; }
        }
      }
      function near(x, y, dx, dy, w, str, cls) {
        var n = Math.sqrt(dx * dx + dy * dy) || 1, ex = dx / n, ey = dy / n, cs = [];
        [10, 16, 24, 32, 40].forEach(function (d) {
          cs.push([x + ex * d, y + ey * d + 4, ex > 0.4 ? "start" : ex < -0.4 ? "end" : "middle"]);
          cs.push([x - ey * d, y + ex * d + 4, -ey > 0.4 ? "start" : -ey < -0.4 ? "end" : "middle"]);
          cs.push([x + ey * d, y - ex * d + 4, ey > 0.4 ? "start" : ey < -0.4 ? "end" : "middle"]);
        });
        place(cs.filter(function (p) { return p[1] + 4 < Y0 - 1; }), w, str, cls);   // above the floor
      }
      var cs = trig(v.al), c = cs[0], sn = cs[1], rad = v.al * Math.PI / 180;
      var hp = K * v.h, Lp = K * m.L, ty = Y0 - hp, fx = PX - Lp * c;
      var ux = c, uy = -sn, nx = -sn, ny = -c;                 // up the ramp, and out of it, in px directions
      // the floor, the ramp and the table, as one wedge
      out.push(ln("line", 8, Y0, SW - 8, Y0));
      for (k = 0; k < 52; k++) out.push(ln("tick", 14 + 12 * k, Y0, 8 + 12 * k, Y0 + 6));
      out.push(poly("ground", [[fx, Y0], [PR, Y0], [PR, ty], [PX, ty]]));
      out.push(ln("line", fx, Y0, PX, ty, ' style="stroke-width:1.6"'));
      segs.push([8, Y0, SW - 8, Y0], [fx, Y0, PX, ty], [PX, ty, PR, ty], [PR, ty, PR, Y0]);
      // the angle at the foot; a narrow angle gets a wider arc, so that alpha fits inside it
      var ar = v.al < 40 ? Math.min(70, Math.max(AR, 14 / sn)) : AR;
      ar = Math.min(ar, 0.75 * Lp);
      out.push('<path class="muted" d="M ' + f(fx + ar) + " " + f(Y0) + " A " + f(ar) + " " + f(ar) + " 0 0 0 " +
        f(fx + ar * c) + " " + f(Y0 - ar * sn) + '"/>');
      for (k = 0; k < 8; k++) {
        var a1 = rad * k / 8, a2 = rad * (k + 1) / 8;
        segs.push([fx + ar * Math.cos(a1), Y0 - ar * Math.sin(a1), fx + ar * Math.cos(a2), Y0 - ar * Math.sin(a2)]);
      }
      // the measure of h, right of the table
      out.push(ln("muted", HX, ty, HX, Y0), ln("muted", HX - 4, ty, HX + 4, ty), ln("muted", HX - 4, Y0, HX + 4, Y0));
      out.push(ln("muted", PR, ty, HX - 4, ty, ' style="stroke-dasharray:1.5 2.5"'));
      out.push(tx("lab", HX + 6, (ty + Y0) / 2 + 4, it("h")));
      // the bag, half way up the ramp, its lower end never below the foot
      var pl = KF * m.F, s = Math.max(Lp / 2, BW / 2);
      var bx = fx + s * ux, by = Y0 + s * uy;
      var c0 = [bx - BW / 2 * ux, by - BW / 2 * uy], c1 = [bx + BW / 2 * ux, by + BW / 2 * uy];
      var c2 = [c1[0] + BH * nx, c1[1] + BH * ny], c3 = [c0[0] + BH * nx, c0[1] + BH * ny];
      out.push(poly("body", [c0, c1, c2, c3], ' style="stroke-width:1.3"'));
      segs.push([c0[0], c0[1], c1[0], c1[1]], [c1[0], c1[1], c2[0], c2[1]], [c2[0], c2[1], c3[0], c3[1]],
        [c3[0], c3[1], c0[0], c0[1]]);
      // the push, up the ramp from the middle of the front face of the bag
      var px = c1[0] + BH / 2 * nx, py = c1[1] + BH / 2 * ny, qx = px + pl * ux, qy = py + pl * uy;
      out.push(arrow(px, py, qx, qy));
      segs.push([px, py, qx, qy]);
      // the mass and the weight, top left
      out.push(tx("lab", 14, 22, it("m") + " = " + t.num(M, 0) + " kg, " + sym("F", "g") + " = " + t.num(FG, 2) + " N"));
      boxes.push(box(14, 22, 150, "start"), box(HX + 6, (ty + Y0) / 2 + 4, 8, "start"));
      // alpha on the line that halves the arc, then beyond the arc, then above the ramp past the end of the arc
      var cands = [], hb = rad / 2;
      for (i = 0; i < 6; i++) {
        cands.push([fx + Math.cos(hb) * (ar + 10 + 8 * i) + 2, Y0 - Math.sin(hb) * (ar + 10 + 8 * i) + 4, "middle"]);
      }
      [0, 12, 24].forEach(function (e) { cands.push([fx + ar + 10 + e, Y0 - 5, "start"]); });
      [6, 14, 22].forEach(function (e) { cands.push([fx + (ar + e) * c + 4 * nx, Y0 - (ar + e) * sn - 8, "middle"]); });
      // a steep ramp: inside the arc, in the corner of the table
      if (ar >= 22) cands.push([fx + Math.cos(hb) * ar * 0.55, Y0 - Math.sin(hb) * ar * 0.55 + 4, "middle"]);
      // never right of the table, where alpha would seem to mark the measure of h
      cands = cands.filter(function (p) { return p[0] + 6 < PR; });
      place(cands, 8, it("α"), "lab");
      // F beside the push, on the outer side
      near(px + pl / 2 * ux, py + pl / 2 * uy, nx, ny, 8, it("F"), "lab");
      // L beside the ramp, on the outer side, away from the bag
      cands = [];
      [10, 16, 24].forEach(function (d) {
        [0.8, 0.2, 0.9, 0.65, 0.35].forEach(function (q) {
          cands.push([fx + q * Lp * ux + d * nx, Y0 + q * Lp * uy + d * ny + 4, nx < -0.4 ? "end" : "middle"]);
        });
      });
      place(cands, 8, it("L"), "lab");
      return out.join("");
    }
  };
})());
