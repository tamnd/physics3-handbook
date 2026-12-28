/* S15, chapter 9, fig:trq-ladder (05-trq-ladder.md, der:trq-ladder and eq:trq-ladder), the moving version of the
   still figs/S15/s15-09-ladder.py. A uniform ladder 3.0 m long, of mass 12 kg (ex:trq-ladder), stands on a rough
   floor with its top against a smooth wall on the right, at the angle theta to the floor. The reader sets theta
   (20 to 85 degrees) and the coefficient of static friction mu_s of the floor (0.05 to 1.0). The model is that of
   der:trq-ladder: F_N = F_g = m g, F_W = F_g/(2 tan theta), the friction needed F_f,s = F_W, the most the floor can
   give mu_s F_N, and the ladder stays when mu_s >= 1/(2 tan theta), that is above the least angle theta_min with
   tan theta_min = 1/(2 mu_s). Neither the length nor the mass enters the rule, so they are not sliders. The start
   is the still (LAD_* of _s15_09d.py): 70 degrees and mu_s = 0.30, so the ladder stands and slips below 59.0 degrees.
   The drawing: the floor, the wall, the ladder with its rungs, the axis at the foot (a small circle with a dot), the
   angle theta at the foot, and the four forces at their points, on one fixed scale (1 px for each newton, so F_g
   is 118 px); an arrow shorter than 10 px is drawn 10 px long so that its head shows. The friction has its tail at
   the foot and points toward the wall. The dashed lines and the two double arrows give the lever arms about the
   foot, (L/2) cos theta and L sin theta, as in the still. When the floor cannot give the friction needed, the
   ladder slips: the friction is drawn in ink at its largest value mu_s F_N, a faint dashed ladder 6 degrees lower
   shows the way it goes (the foot out, the top down), and the word "slips" stands at the top left. The drawing
   shows whether the ladder slips, not how fast. */
phbFigure("trq-ladder", (function () {
  var G = 9.81, M = 12, TOL = 1e-9, SLIP = 6;
  var SW = 560, SH = 350, GY = 262, WX = 440, WT = 12, LP = 240, WD = 7, STEP = 22.4, KF = 1.0, AMIN = 10;
  var YD = GY + 40, XL = WX + WT + 26;
  var WORDS = {
    stays: ["stays", "\u0111\u1ee9ng y\u00ean"],
    edge: ["about to slip", "s\u1eafp tr\u01b0\u1ee3t"],
    slips: ["slips", "tr\u01b0\u1ee3t"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c +
      '" dy="-3">\u200b</tspan>';
  }
  function rm(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  function sind(a) { return Math.sin(a * Math.PI / 180); }
  function cosd(a) { return Math.cos(a * Math.PI / 180); }
  // a point on the circle of radius R round (cx, cy) at the angle a in degrees, counterclockwise from the right
  function on(cx, cy, R, a) { return [cx + R * cosd(a), cy - R * sind(a)]; }
  // an arrow from (x0, y0) to (x1, y1) in the picture, with a filled head of class hc
  function arrow(c, hc, x0, y0, x1, y1, w, h) {
    var dx = x1 - x0, dy = y1 - y0, n = Math.sqrt(dx * dx + dy * dy), ux = dx / n, uy = dy / n, bx = x1 - h * ux,
      by = y1 - h * uy;
    return ln(c, x0, y0, bx, by, ' style="stroke-width:' + w + '"') +
      pg(hc, [[x1, y1], [bx - uy * h * 0.4, by + ux * h * 0.4], [bx + uy * h * 0.4, by - ux * h * 0.4]]);
  }
  // the place of a label: a box of width w around (x, y) with the anchor a; free when it meets no box and no line
  function box(x, y, w, a) {
    var x0 = a === "end" ? x - w : a === "middle" ? x - w / 2 : x;
    return [x0 - 1, y - 10, x0 + w + 1, y + 3];
  }
  function meets(b, c) { return b[0] < c[2] && c[0] < b[2] && b[1] < c[3] && c[1] < b[3]; }
  // the part [t0, t1] of the segment s = [x1, y1, x2, y2] inside the box b, or null
  function clip(b, s) {
    var t0 = 0, t1 = 1, dx = s[2] - s[0], dy = s[3] - s[1], p = [-dx, dx, -dy, dy];
    var q = [s[0] - b[0], b[2] - s[0], s[1] - b[1], b[3] - s[1]];
    for (var i = 0; i < 4; i++) {
      if (Math.abs(p[i]) < TOL) { if (q[i] < 0) return null; }
      else {
        var r = q[i] / p[i];
        if (p[i] < 0) { if (r > t1) return null; if (r > t0) t0 = r; }
        else { if (r < t0) return null; if (r < t1) t1 = r; }
      }
    }
    return [t0, t1];
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var Fg = M * G, FN = Fg, tn = Math.tan(v.th * Math.PI / 180), FW = Fg / (2 * tn), most = v.mu * FN;
      var mumin = 1 / (2 * tn), thmin = Math.atan(1 / (2 * v.mu)) * 180 / Math.PI, say;
      if (Math.abs(v.mu - mumin) < TOL) say = "edge";
      else say = v.mu > mumin ? "stays" : "slips";
      return { th: v.th, mu: v.mu, FN: FN, FW: FW, need: FW, most: most, mumin: mumin, thmin: thmin, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], segs = [], boxes = [];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", slips = m.say === "slips", k;
      function seg(x1, y1, x2, y2) { segs.push([x1, y1, x2, y2]); }
      function free(b) {
        if (b[0] < 3 || b[2] > SW - 3 || b[1] < 3 || b[3] > SH - 3) return false;
        for (var j = 0; j < boxes.length; j++) if (meets(b, boxes[j])) return false;
        for (j = 0; j < segs.length; j++) if (clip(b, segs[j])) return false;
        return true;
      }
      // the first free place of a short list; if none is free, the first place
      function place(cands, w, s, c) {
        for (var i = 0; i <= cands.length; i++) {
          var p = cands[i === cands.length ? 0 : i], b = box(p[0], p[1], w, p[2]);
          if (i === cands.length || free(b)) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return i; }
        }
      }
      // a point (X right, Y up, in px) from the foot of the wall in the picture
      function S(X, Y) { return [WX + X, GY - Y]; }
      // the ladder at th degrees: two rails, the far one cut by the floor, and the rungs. Gives the foot, the top
      // and the middle in the picture.
      function ladder(th, c, style, rungs) {
        var co = cosd(th), si = sind(th), n = [-si, co], foot = [-LP * co, 0], top = [0, LP * si];
        var a = [foot[0] - WD / si, 0], b = [top[0] + WD * n[0], top[1] + WD * n[1]];
        var p = [S(foot[0], foot[1]), S(top[0], top[1]), S(a[0], a[1]), S(b[0], b[1])];
        out.push(ln(c, p[0][0], p[0][1], p[1][0], p[1][1], style), ln(c, p[2][0], p[2][1], p[3][0], p[3][1], style));
        seg(p[0][0], p[0][1], p[1][0], p[1][1]); seg(p[2][0], p[2][1], p[3][0], p[3][1]);
        if (rungs) {
          for (var k = 1; k * STEP < LP - 8; k++) {
            var q = [foot[0] + k * STEP * co, k * STEP * si], r0 = S(q[0], q[1]), r1 = S(q[0] + WD * n[0], q[1] + WD * n[1]);
            out.push(ln(c, r0[0], r0[1], r1[0], r1[1], ' style="stroke-width:1.2"'));
          }
        }
        return { foot: p[0], top: p[1], mid: S(foot[0] + LP / 2 * co, LP / 2 * si) };
      }
      // a force: an arrow of the length KF per newton (at least AMIN) from (x0, y0) along (ux, uy), or with its head
      // at (x0, y0) when head is true. Gives the tail and the head.
      function force(c, hc, x0, y0, ux, uy, F, head, w) {
        var L = Math.max(KF * F, AMIN), a = head ? [x0 - L * ux, y0 - L * uy] : [x0, y0];
        var b = head ? [x0, y0] : [x0 + L * ux, y0 + L * uy];
        out.push(arrow(c, hc, a[0], a[1], b[0], b[1], w || 2, 9));
        seg(a[0], a[1], b[0], b[1]);
        boxes.push([b[0] - 3, b[1] - 3, b[0] + 3, b[1] + 3]);
        return { a: a, b: b, L: L };
      }
      var dash = ' style="stroke-dasharray:4 3;stroke-width:0.8"';
      // the floor and the wall
      out.push(pg("ground", [[20, GY], [WX, GY], [WX, GY + 7], [20, GY + 7]], ' style="stroke:none"'));
      out.push(ln("line", 20, GY, WX, GY, ' style="stroke-width:1.2"'));
      out.push(pg("ground", [[WX, 10], [WX + WT, 10], [WX + WT, GY + 7], [WX, GY + 7]]));
      out.push(ln("line", WX, 10, WX, GY, ' style="stroke-width:1.2"'));
      boxes.push([20, GY, WX, GY + 7], [WX, 10, WX + WT, GY + 7]);
      seg(20, GY, WX, GY);
      var co = cosd(v.th), si = sind(v.th), foot = S(-LP * co, 0), top = S(0, LP * si), mid = S(-LP / 2 * co, LP / 2 * si);
      // the lever arms about the foot: the line of the weight and the upright through the foot under the floor,
      // down to the level arm (L/2) cos theta (the arrow of the weight carries its line above the floor); the level of the foot and of the top behind the wall, with the upright
      // arm L sin theta between them
      out.push(ln("muted", mid[0], GY + 27, mid[0], YD + 5, dash), ln("muted", foot[0], GY + 27, foot[0], YD + 5, dash));
      seg(mid[0], GY + 27, mid[0], YD + 5); seg(foot[0], GY + 27, foot[0], YD + 5);
      if (mid[0] - foot[0] > 22) {
        var xm = (foot[0] + mid[0]) / 2;
        out.push(arrow("line", "fill-ink head", xm, YD, foot[0], YD, 1, 7), arrow("line", "fill-ink head", xm, YD, mid[0], YD, 1, 7));
      } else out.push(ln("line", foot[0], YD, mid[0], YD, ' style="stroke-width:1"'));
      seg(foot[0], YD, mid[0], YD);
      out.push(ln("muted", WX + WT + 2, top[1], XL + 6, top[1], dash), ln("muted", WX + WT + 2, GY, XL + 6, GY, dash));
      seg(WX + WT + 2, top[1], XL + 6, top[1]); seg(WX + WT + 2, GY, XL + 6, GY);
      var ym = (top[1] + GY) / 2;
      out.push(arrow("line", "fill-ink head", XL, ym, XL, top[1], 1, 7), arrow("line", "fill-ink head", XL, ym, XL, GY, 1, 7));
      seg(XL, top[1], XL, GY);
      // when it slips: the faint ladder a little lower, the way it goes
      if (slips) ladder(v.th - SLIP, "muted", ' style="stroke-dasharray:4 3;stroke-width:1.2"', false);
      var lad = ladder(v.th, "line", ' style="stroke-width:2"', true);
      // the angle theta at the foot, between the floor and the ladder
      var ra = Math.max(12, Math.min(22, 0.45 * LP * co)), q1 = on(foot[0], foot[1], ra, v.th);
      out.push('<path class="muted" d="M ' + f(foot[0] + ra) + " " + f(GY) + " A " + f(ra) + " " + f(ra) + " 0 0 0 " +
        f(q1[0]) + " " + f(q1[1]) + '" style="fill:none;stroke-width:1"/>');
      for (k = 0; k < 10; k++) {
        var e1 = on(foot[0], foot[1], ra, v.th * k / 10), e2 = on(foot[0], foot[1], ra, v.th * (k + 1) / 10);
        seg(e1[0], e1[1], e2[0], e2[1]);
      }
      // the four forces at their points; the friction from the edge of the axis mark toward the wall, and when it
      // slips in ink at its largest value mu_s F_N
      out.push(circ("dot", mid[0], mid[1], 2));
      var fg = force("force", "force head", mid[0], mid[1], 0, 1, m.FN, false);
      var fn = force("force", "force head", foot[0], foot[1], 0, -1, m.FN, false);
      var fw = force("force", "force head", top[0], top[1], -1, 0, m.FW, false);
      // the friction last, on a patch of paper a little larger than its head, so that the head shows clear of the
      // rails and of the head of the weight when they come near
      var fl = Math.max(KF * (slips ? m.most : m.need), AMIN), fb = foot[0] + 5 + fl;
      out.push(pg("bg", [[fb + 2.5, GY], [fb - 11.5, GY - 6.1], [fb - 11.5, GY + 6.1]], ' style="stroke:none"'));
      var ff = slips ? force("vel", "fill-ink head", foot[0] + 5, foot[1], 1, 0, m.most, false, 2.6)
        : force("force", "force head", foot[0] + 5, foot[1], 1, 0, m.need, false);
      out.push(circ("body", foot[0], foot[1], 4.6, ' style="stroke-width:1.2"'), circ("dot", foot[0], foot[1], 1.3));
      boxes.push([foot[0] - 6, foot[1] - 6, foot[0] + 6, foot[1] + 6]);
      // the state, the least angle and mu_s at the top left
      var word = WORDS[m.say][vi];
      out.push(tx(slips ? "lab a" : "lab", 14, 24, word, "start"));
      out.push(tx(A, 14, 42, sym(A, "\u03b8", "min") + rm(A, " = " + t.num(m.thmin, 1) + "\u00b0"), "start"));
      out.push(tx(A, 14, 58, sym(A, "\u03bc", "s") + rm(A, " = " + t.num(v.mu, 2)), "start"));
      boxes.push([10, 10, 20 + Math.max(7 * word.length, 70), 62]);
      // the labels: theta in the corner at the foot, as far in as it fits, and never past the wall
      var cands = [], i;
      for (i = 0; i < 12; i++) [0, 0.25, -0.25, 0.4, -0.4].forEach(function (g) {
        var p = on(foot[0], foot[1], ra + 7 + 4 * i, v.th * (0.5 + g));
        cands.push([Math.min(p[0], WX - 5), p[1] + 4, "middle"]);
      });
      place(cands, 6, it("lab", "\u03b8"), "lab");
      // F_N beside its arrow on the left, then on the right
      cands = [];
      [0.7, 0.45, 0.9].forEach(function (q) {
        [6, 13, 20].forEach(function (d) {
          cands.push([foot[0] - d, foot[1] - q * fn.L + 4, "end"]);
        });
      });
      cands.push([foot[0], fn.b[1] - 5, "middle"], [foot[0] + 6, foot[1] - 0.7 * fn.L + 4, "start"]);
      place(cands, 17, sym(A, "F", "N"), A);
      // the friction under its arrow, in the free band above the dashed lines, kept off the wall
      var fl = slips ? sym(A, "F", "f,s") + rm(A, " = ") + sym(A, "\u03bc", "s") + rm(A, " ") + sym(A, "F", "N")
        : sym(A, "F", "f,s"), fwid = slips ? 64 : 24, fx = (ff.a[0] + ff.b[0]) / 2;
      fx = Math.min(fx, WX - 3 - fwid / 2);
      cands = [[fx, GY + 21, "middle"], [ff.a[0], GY + 21, "start"], [ff.b[0], GY + 21, "end"], [foot[0] - 8, GY + 21, "end"]];
      place(cands, fwid, fl, A);
      // F_W above its arrow, then under it, then past its head
      var wx = Math.min((fw.a[0] + fw.b[0]) / 2, WX - 4 - 9);
      place([[wx, top[1] - 7, "middle"], [wx, top[1] + 16, "middle"], [fw.b[0] - 6, top[1] + 4, "end"],
        [fw.b[0] - 6, top[1] - 7, "end"], [fw.b[0] - 6, top[1] + 16, "end"]], 18, sym(A, "F", "W"), A);
      // F_g beside the lower part of its arrow, on the right, then on the left, then by the middle of the ladder
      cands = [];
      [0.7, 0.45, 0.9].forEach(function (q) {
        cands.push([mid[0] + 6, mid[1] + q * fg.L + 4, "start"], [mid[0] - 6, mid[1] + q * fg.L + 4, "end"]);
      });
      cands.push([mid[0], fg.b[1] + 14, "middle"]);
      [12, 20, 28].forEach(function (d) { cands.push([mid[0] - d, mid[1] + 4, "end"], [mid[0] - d, mid[1] - 8, "end"]); });
      place(cands, 16, sym(A, "F", "g"), A);
      // the lever arms: (L/2) cos theta under its double arrow, L sin theta beside its upright
      var dl = rm(A, "(") + it(A, "L") + rm(A, "/2) cos ") + it(A, "\u03b8"), dm = (foot[0] + mid[0]) / 2;
      place([[dm, YD + 16, "middle"], [mid[0] + 6, YD + 16, "start"], [foot[0] - 6, YD + 16, "end"]], 56, dl, A);
      place([[XL + 7, ym + 4, "start"]], 38, it(A, "L") + rm(A, " sin ") + it(A, "\u03b8"), A);
      return out.join("");
    }
  };
})());
