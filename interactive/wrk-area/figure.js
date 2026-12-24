/* S15, chapter 2, fig:wrk-spring (04-wrk-graphs.md). A hand stretches a spring of stiffness k slowly from its
   natural length by the extension x. By Hooke's law the hand pulls with F = k x, and its work is the area of the
   triangle under the line F = k x up to x: W = k x^2 / 2 (eq:wrk-spring). Top, as panel (a) of the still: the spring
   from a wall to the hand, a grip, with the pull of the hand as a solid ink arrow, 0.7 px per newton, and the
   extension x marked from the natural length (a dotted line) to the hand. Below, as panel (b): the graph of F
   against x on fixed axes, x to 0.20 m and F to 80 N, with the line F = k x in accent and the triangle under it, up
   to the present x, shaded. The graph has the same scale across as the spring, 1400 px per metre, and its origin
   lies under the natural length, so a dashed line drops from the hand to the corner of the triangle. Each label
   takes the first free place from a short list, clear of the other labels and of the lines. At the start values,
   200 N/m and 0.10 m, the drawing is the still figs/S15/s15-02-spring.py, with the numbers of ex:wrk-spring:
   F = 20 N and W = 1.0 J. */
phbFigure("wrk-area", (function () {
  var TOL = 1e-9, SW = 560, SH = 392;
  var WX = 50, SY = 58, OX = 190, S = 1400, XM = 0.2, OY = 350, KF = 2.5, FM = 80, KP = 0.7, GW = 12;
  var NAMES = { hand: ["hand", "tay"] };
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
  function line(c, p) {
    return '<polyline class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  var DOT = ' style="stroke-dasharray:1.5 2.5"';
  // a solid ink arrow from (x1, y1) to (x2, y2) in px
  function arrow(x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(9, n), w = 3.4, bx = x2 - ux * h, by = y2 - uy * h;
    return ln("line", x1, y1, bx, by, ' style="stroke-width:2"') +
      poly("fill-ink", [[x2, y2], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  // the place of a label: a box of width w around (x, y) with the anchor a; free when it meets no box and no line
  function box(x, y, w, a) {
    var x0 = a === "end" ? x - w : a === "middle" ? x - w / 2 : x;
    return [x0 - 1, y - 10, x0 + w + 1, y + 3];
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

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var F = v.k * v.x, W = 0.5 * v.k * v.x * v.x, say;
      if (v.x <= TOL) say = "zero";
      else if (Math.abs(v.k - 200) < TOL && Math.abs(v.x - 0.1) < TOL) say = "example";
      else if (Math.abs(v.k - 200) < TOL && Math.abs(v.x - 0.2) < TOL) say = "double";
      else say = "stretch";
      return { F: F, W: W, k: v.k, x: v.x, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], segs = [], boxes = [], k;
      var vi = t.lang === "vi" ? 1 : 0;
      function place(cands, w, s, c) {
        for (var i = 0; i < cands.length; i++) {
          var p = cands[i], b = box(p[0], p[1], w, p[2]), ok = true, j;
          if (b[0] < 2 || b[2] > SW - 2 || b[1] < 2 || b[3] > SH - 2) continue;
          for (j = 0; j < boxes.length && ok; j++) if (meets(b, boxes[j])) ok = false;
          for (j = 0; j < segs.length && ok; j++) if (cuts(b, segs[j])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return; }
        }
      }
      var xe = OX + S * v.x, top = OY - KF * FM, yF = OY - KF * m.F, on = v.x > TOL;
      // (a) the wall, the spring and the grip of the hand
      out.push(ln("line", WX, SY - 26, WX, SY + 26));
      for (k = 0; k < 7; k++) out.push(ln("tick", WX, SY - 24 + 8 * k, WX - 6, SY - 18 + 8 * k));
      var x1 = WX + 10, x2 = xe - 8, N = 16, A = 8, pts = [[WX, SY], [x1, SY]];
      for (k = 0; k < N; k++) pts.push([x1 + (k + 0.5) * (x2 - x1) / N, SY + (k % 2 ? A : -A)]);
      pts.push([x2, SY], [xe, SY]);
      out.push(line("line", pts));
      segs.push([WX, SY - 26, WX, SY + 26], [WX, SY - A, xe, SY - A], [WX, SY + A, xe, SY + A]);
      out.push('<rect class="body" x="' + f(xe) + '" y="' + f(SY - 9) + '" width="' + GW + '" height="18" rx="3"/>');
      segs.push([xe, SY - 9, xe + GW, SY - 9], [xe, SY + 9, xe + GW, SY + 9], [xe, SY - 9, xe, SY + 9],
        [xe + GW, SY - 9, xe + GW, SY + 9]);
      // the pull of the hand
      var ax = xe + GW + KP * m.F;
      if (on) { out.push(arrow(xe + GW, SY, ax, SY)); segs.push([xe + GW, SY, ax, SY]); }
      // the natural length, dotted down to the graph, and the extension x
      out.push(ln("muted", OX, SY + 14, OX, top - 8, DOT));
      segs.push([OX, SY + 14, OX, top - 8]);
      var my = SY + 26;
      if (on) {
        out.push(ln("muted", OX, my, xe, my), ln("muted", xe, my - 4, xe, my + 4), ln("muted", OX, my - 4, OX, my + 4));
        segs.push([OX, my, xe, my], [xe, my - 4, xe, my + 4]);
        // the dashed line from the hand down to the corner of the triangle
        out.push(ln("ref", xe, SY + 12, xe, yF));
        segs.push([xe, SY + 12, xe, yF]);
      }
      // (b) the grid, the axes and their numbers
      for (k = 1; k <= 4; k++) {
        out.push(ln("grid", OX + S * 0.05 * k, OY, OX + S * 0.05 * k, top));
        out.push(ln("grid", OX, OY - KF * 20 * k, OX + S * XM, OY - KF * 20 * k));
        out.push(tx("num", OX - 6, OY - KF * 20 * k + 4, t.num(20 * k, 0), "end"));
      }
      for (k = 0; k <= 4; k++) {
        out.push(tx("num", OX + S * 0.05 * k, OY + 15, t.num(0.05 * k, k ? 2 : 0), "middle"));
        boxes.push(box(OX + S * 0.05 * k, OY + 15, 22, "middle"));
      }
      out.push(ln("axis", OX, OY, OX + S * XM + 10, OY), ln("axis", OX, OY, OX, top - 10));
      out.push(poly("fill-ink", [[OX + S * XM + 16, OY], [OX + S * XM + 8, OY - 3.5], [OX + S * XM + 8, OY + 3.5]]));
      out.push(poly("fill-ink", [[OX, top - 16], [OX - 3.5, top - 8], [OX + 3.5, top - 8]]));
      out.push(tx("lab", OX + S * XM + 16, OY + 32, it("x") + " (m)", "end"), tx("lab", OX + 10, top - 8, it("F") + " (N)"));
      boxes.push(box(OX + S * XM + 16, OY + 32, 30, "end"), box(OX + 10, top - 8, 30, "start"));
      segs.push([OX, OY, OX + S * XM + 10, OY], [OX, OY, OX, top - 10]);
      // the triangle under the line up to x, then the line F = k x over the whole axis
      if (on) out.push(poly("soft", [[OX, OY], [xe, OY], [xe, yF]]));
      var ex = OX + S * XM, ey = OY - KF * v.k * XM;
      out.push(ln("path", OX, OY, ex, ey));
      segs.push([OX, OY, ex, ey], [xe, OY, xe, yF]);
      out.push(circ("dot", xe, yF, 3));
      // the stiffness, top right
      out.push(tx("lab", SW - 14, 22, it("k") + " = " + t.num(v.k, 0) + " N/m", "end"));
      boxes.push(box(SW - 14, 22, 72, "end"));
      // the labels: F past the head of the pull, the hand above the grip, x under its measure
      var cands = [];
      if (on) {
        [8, 14, 20].forEach(function (d) { cands.push([ax + d, SY + 4, "start"], [ax - 4, SY - 8 - d / 2, "middle"]); });
        [0, 10, 20].forEach(function (d) { cands.push([(xe + GW + ax) / 2, SY - 8 - d, "middle"]); });
        place(cands, 8, it("F"), "lab");
      }
      cands = [];
      [14, 22, 30].forEach(function (d) {
        cands.push([xe + GW / 2, SY - d + 2, "middle"], [xe - 4, SY - d + 2, "end"], [xe + GW + 4, SY - d + 2, "start"]);
      });
      place(cands, vi ? 18 : 26, NAMES.hand[vi], "lab");
      if (on) {
        cands = [];
        [14, 22].forEach(function (d) {
          cands.push([(OX + xe) / 2, my + d, "middle"], [xe + 6, my + d - 6, "start"], [OX - 6, my + d - 6, "end"]);
        });
        place(cands, 8, it("x"), "lab");
      }
      // F = k x by the line near its end, W inside the triangle when it is large enough
      cands = [];
      [0.95, 0.85, 0.75, 0.6].forEach(function (q) {
        var lx = OX + S * XM * q, ly = OY - KF * v.k * XM * q;
        cands.push([lx - 6, ly - 6, "end"], [lx + 8, ly + 12, "start"], [lx + 6, ly - 4, "start"]);
      });
      place(cands, 40, it("F") + " = " + it("k") + it("x"), "lab a");
      if (S * v.x > 36 && KF * m.F > 24) {
        place([[OX + S * v.x * 2 / 3, OY - KF * m.F / 3 + 4, "middle"], [OX + S * v.x * 0.75, OY - 6, "middle"]], 10,
          it("W"), "lab");
      }
      return out.join("");
    }
  };
})());
