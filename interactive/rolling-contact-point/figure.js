/* M1, chapter 8, fig:rolling-contact-point. As figs/M1/m1-08-rolling-contact-point.py: three drawings of one wheel
   on the ground, (a) the motion of the centre, v_cm at every point, (b) the clockwise turn about the centre, k v_cm
   along the rim, with k = omega R/v_cm, (c) the sum. The four points of the still picture, top, front, bottom and back,
   have grey arrows; the reader's point Q, at the angle q clockwise from the top, has its arrow in the accent colour,
   and in (c) a dashed line from P. A rim point at the angle a (counterclockwise from the front) has the turn velocity
   k (sin a, -cos a) in units of v_cm. perp is PQ . v_Q in units of R v_cm, zero when the wheel rolls without
   slipping. Lengths as in the still picture: v_cm is 0.69 R.
   The label Q goes to the place, of 48 around the point, farthest from the arrows, the lines and the other labels. */
phbFigure("rolling-contact-point", (function () {
  var W = 360, H = 134, RP = 32, V = 0.6875 * RP, CY = 68, GY = CY + RP;   // 0.55/0.8 of R, as the still picture
  var PTS = [90, 0, -90, 180];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function head(c, x, y, ux, uy, h) {
    var w = 0.55 * h, bx = x - ux * h, by = y - uy * h;
    return '<polygon class="' + c + ' head" points="' + f(x) + "," + f(y) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arrow(c, x1, y1, dx, dy) {                     // from (x1, y1) by (dx, dy) in px, screen y down
    var n = Math.hypot(dx, dy);
    if (n < 2.5) return "";
    var ux = dx / n, uy = dy / n, h = Math.min(6, n);
    return ln(c, x1, y1, x1 + dx - ux * h, y1 + dy - uy * h) + head(c, x1 + dx, y1 + dy, ux, uy, h);
  }
  function segDist(x, y, s) {                              // the distance from (x, y) to the segment s
    var dx = s[2] - s[0], dy = s[3] - s[1], l = dx * dx + dy * dy, u = l ? ((x - s[0]) * dx + (y - s[1]) * dy) / l : 0;
    u = Math.max(0, Math.min(1, u));
    return Math.hypot(x - s[0] - u * dx, y - s[1] - u * dy);
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function vcm() { return '<tspan class="it" font-weight="700">v</tspan><tspan class="sub" dy="3">cm</tspan>'; }
  // the velocity, in units of v_cm, of the rim point at the angle a (degrees, counterclockwise from the front)
  function vel(mode, k, a) {
    var r = a * Math.PI / 180, tx_ = k * Math.sin(r), ty = -k * Math.cos(r);
    return mode === "cm" ? [1, 0] : mode === "turn" ? [tx_, ty] : [1 + tx_, ty];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = (90 - v.q) * Math.PI / 180, k = v.k;
      var vx = 1 + k * Math.sin(a), vy = -k * Math.cos(a);
      var px = Math.cos(a), py = Math.sin(a) + 1;                 // P to Q, in units of R
      return { k: k, vtop: 1 + k, vbot: 1 - k, vbm: k - 1, vq: Math.hypot(vx, vy), perp: px * vx + py * vy,
        say: k === 0 ? "slide" : k < 1 ? "skid" : k === 1 ? "roll" : "spin" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      ["cm", "turn", "sum"].forEach(function (mode, i) {
        var cx = [44, 160, 278][i], segs = [], boxes = [];        // what the label Q must keep clear of
        function arr(c, x, y, dx, dy) { if (Math.hypot(dx, dy) >= 2.5) segs.push([x, y, x + dx, y + dy]); return arrow(c, x, y, dx, dy); }
        function box(x, y, w, h) { boxes.push([x, y, w, h]); }
        out.push('<rect class="fill-grid" x="' + (cx - 44) + '" y="' + (GY + 1) + '" width="102" height="7"/>');
        out.push(circ("ground", cx, CY, RP), circ("dot", cx, CY, 1.8));
        segs.push([cx - 44, GY, cx + 58, GY]);
        if (mode !== "turn") out.push(arr("vel", cx, CY, V, 0));
        if (mode === "cm") { out.push(tx("lab", cx + V / 2, CY - 8, vcm())); box(cx + V / 2 - 10, CY - 19, 20, 14); }
        var qa = 90 - v.q;
        PTS.forEach(function (a) {
          var r = a * Math.PI / 180, x = cx + RP * Math.cos(r), y = CY - RP * Math.sin(r), w = vel(mode, v.k, a);
          if (mode === "sum" && a !== -90) { out.push(ln("ref", cx, GY, x, y)); segs.push([cx, GY, x, y]); }
          out.push(arr("vel", x, y, V * w[0], -V * w[1]), circ("dot", x, y, 1.8));
        });
        var r = qa * Math.PI / 180, qx = cx + RP * Math.cos(r), qy = CY - RP * Math.sin(r), w = vel(mode, v.k, qa);
        if (mode === "sum" && Math.hypot(qx - cx, qy - GY) > 3) { out.push(ln("ref", cx, GY, qx, qy)); segs.push([cx, GY, qx, qy]); }
        out.push(arr("force", qx, qy, V * w[0], -V * w[1]), circ("dot-a", qx, qy, 3));
        // the label of the top arrow: the first of seven places clear of the arrows and lines, else the clearest
        function topLab(lab, wd) {
          var len = mode === "turn" ? v.k * V : (1 + v.k) * V, y0 = CY - RP;
          var cands = [[cx + 6, y0 - 6], [cx + len + 6, y0 + 4], [cx - 6 - wd, y0 - 6], [cx + len - wd, y0 - 6],
            [cx + 6, y0 - 19], [cx + len - wd, y0 - 19], [cx - 6 - wd, y0 - 19]], best = null, bd = -1;
          cands.forEach(function (c) {
            if (bd >= 6) return;                                   // the first place that is clear wins
            var d = 99;
            for (var a = 0; a <= 4; a++) for (var b = 0; b <= 2; b++) {
              var px = c[0] + a * wd / 4, py = c[1] - 9 + b * 4.5;
              segs.forEach(function (sg) { d = Math.min(d, segDist(px, py, sg)); });
            }
            if (c[0] < cx - 44 || c[0] + wd > cx + 80 || c[1] < 14 || (c[1] < 24 && c[0] < cx - 22)) d = -1;
            if (d > bd) { bd = d; best = c; }
          });
          out.push(tx("lab", best[0], best[1], lab, "start")); box(best[0] - 1, best[1] - 11, wd + 2, 14);
        }
        if (mode === "turn" && v.k > 0) {                      // the clockwise turn, about the centre
          var rr = 14, a1 = 150 * Math.PI / 180, a2 = 30 * Math.PI / 180;
          var x1 = cx + rr * Math.cos(a1), y1 = CY - rr * Math.sin(a1), x2 = cx + rr * Math.cos(a2), y2 = CY - rr * Math.sin(a2);
          var ux = Math.sin(a2), uy = Math.cos(a2);
          out.push('<path class="line" fill="none" d="M' + f(x1) + " " + f(y1) + " A" + rr + " " + rr + " 0 0 1 " +
            f(x2 - 4 * ux) + " " + f(y2 - 4 * uy) + '"/>', head("vel", x2, y2, ux, uy, 5));
          out.push(tx("lab", cx, CY + 17, it("ω"))); box(cx - 5, CY + 8, 10, 12);
          segs.push([x1, y1, cx, CY - rr], [cx, CY - rr, x2, y2]);
          topLab(it("ω") + it("R"), 20);
        }
        if (mode === "sum") {
          var top = 1 + v.k, lab = top === 1 ? "" : top === Math.round(top) ? String(top) : t.num(top, 2);
          topLab(lab + vcm(), lab.length * 6 + 16);
          out.push(tx("lab", cx + 6, GY + 20, "P", "start")); box(cx + 4, GY + 10, 10, 12);
        }
        var best = null, bd = -1;
        for (var j = 0; j < 48; j++) {
          var ang = (j % 16) * Math.PI / 8, rl = [11, 15, 19][Math.floor(j / 16)], lx = qx + rl * Math.cos(ang), ly = qy - rl * Math.sin(ang), d = 99;
          segs.forEach(function (sg) { d = Math.min(d, segDist(lx, ly, sg)); });
          d = Math.min(d, Math.abs(Math.hypot(lx - cx, ly - CY) - RP) + 1);
          boxes.forEach(function (b) {
            var ex = Math.max(b[0] - lx, 0, lx - b[0] - b[2]), ey = Math.max(b[1] - ly, 0, ly - b[1] - b[3]);
            d = Math.min(d, Math.hypot(ex, ey));
          });
          if (lx < cx - 40 || lx > cx + 76 || ly < 22) d = -1;
          if (d > bd + 0.5) { bd = d; best = [lx, ly]; }
        }
        out.push(tx("lab a", best[0], best[1] + 4, "Q"));
        out.push(tx("lab", [2, 116, 234][i], 11, "(" + "abc"[i] + ")", "start"));
      });
      return out.join("");
    },
  };
})());
