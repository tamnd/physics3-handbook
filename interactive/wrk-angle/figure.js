/* S15, chapter 2, fig:wrk-angle (02-wrk-angle.md). The sledge of chapter 1, drawn as a box on level snow, moves
   d = 50 m to the right while the rope pulls on it with the force F at the angle theta to the displacement, from 0 to
   180 degrees. The work of the pull is W = F d cos theta (eq:wrk-angle). The pull is the solid ink arrow from the
   middle of the box, 0.7 px per newton, with the arc of theta from a dotted line along the motion. Its components are
   dashed accent arrows from the same point: F cos theta along the motion and F sin theta across it, and thin dotted
   lines join the head of the pull to their tips. The displacement is an ink arrow under the snow, marked d = 50 m. A
   pull of zero, or a component of zero, is not drawn. Each label takes the first free place from a short list, clear
   of the other labels and of the lines. At the start values, 120 N at 30 degrees, the drawing is the still
   figs/S15/s15-02-angle.py, and the work is that of the rope in ex:wrk-sledge, 5196 J. */
phbFigure("wrk-angle", (function () {
  var D = 50, TOL = 1e-9;
  var SW = 560, SH = 256, Y0 = 196, BX = 250, BW = 64, BH = 36, K = 0.7, AR = 26;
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
  var DASH = ' style="stroke-dasharray:5 3"', DOT = ' style="stroke-dasharray:1.5 2.5"';
  // an arrow from (x1, y1) to (x2, y2) in px: the pull solid ink, a component dashed accent, the displacement thin ink
  function arrow(kind, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(9, n), w = 3.4, bx = x2 - ux * h, by = y2 - uy * h;
    var head = [[x2, y2], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]];
    if (kind === "part") return ln("path", x1, y1, bx, by, DASH) + poly("fill-a", head);
    return ln("line", x1, y1, bx, by, ' style="stroke-width:' + (kind === "force" ? 2 : 1.3) + '"') +
      poly("fill-ink", head);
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
  // cos and sin of an angle in degrees, with the zeros at 90 and 180 degrees exact
  function trig(th) {
    var r = th * Math.PI / 180, c = Math.cos(r), s = Math.sin(r);
    if (Math.abs(c) < 1e-12) c = 0;
    if (Math.abs(s) < 1e-12) s = 0;
    return [c, s];
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var cs = trig(v.th), Fd = v.F * cs[0], Wj = Fd * D, say;
      if (v.F <= TOL) say = "none";
      else if (Math.abs(v.F - 120) < TOL && Math.abs(v.th - 30) < TOL) say = "example";
      else if (v.th <= TOL) say = "along";
      else if (v.th >= 180 - TOL) say = "back";
      else if (cs[0] === 0) say = "right";
      else say = cs[0] > 0 ? "pos" : "neg";
      return { c: cs[0], Fd: Fd, Fs: v.F * cs[1], W: Wj, Wk: Wj / 1000, F: v.F, th: v.th, d: D, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], segs = [], boxes = [], i, k;
      function place(cands, w, s, c) {
        for (var i = 0; i < cands.length; i++) {
          var p = cands[i], b = box(p[0], p[1], w, p[2]), ok = true, j;
          if (b[0] < 2 || b[2] > SW - 2 || b[1] < 2 || b[3] > SH - 2) continue;
          for (j = 0; j < boxes.length && ok; j++) if (meets(b, boxes[j])) ok = false;
          for (j = 0; j < segs.length && ok; j++) if (cuts(b, segs[j])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return; }
        }
      }
      var cs = trig(v.th), rad = v.th * Math.PI / 180, on = v.F > TOL;
      var cx = BX, cy = Y0 - BH / 2, hx = cx + K * m.Fd, hy = cy - K * m.Fs;
      // the snow, and the displacement under it
      out.push(ln("line", 16, Y0, SW - 16, Y0));
      for (k = 0; k < 44; k++) out.push(ln("tick", 22 + 12 * k, Y0, 16 + 12 * k, Y0 + 6));
      segs.push([16, Y0, SW - 16, Y0]);
      var dy = Y0 + 24, d1 = BX - BW / 2, d2 = BX + 190;
      out.push(arrow("disp", d1, dy, d2, dy));
      segs.push([d1, dy, d2, dy]);
      out.push(tx("lab", (d1 + d2) / 2, dy + 17, it("d") + " = " + t.num(D, 0) + " m", "middle"));
      boxes.push(box((d1 + d2) / 2, dy + 17, 52, "middle"));
      // the box
      var b0 = [BX - BW / 2, Y0], b1 = [BX + BW / 2, Y0], b2 = [BX + BW / 2, Y0 - BH], b3 = [BX - BW / 2, Y0 - BH];
      out.push(poly("body", [b0, b1, b2, b3], ' style="stroke-width:1.3"'));
      segs.push([b0[0], b0[1], b1[0], b1[1]], [b1[0], b1[1], b2[0], b2[1]], [b2[0], b2[1], b3[0], b3[1]],
        [b3[0], b3[1], b0[0], b0[1]]);
      if (on) {
        // the dotted line along the motion and the arc of theta from it; a narrow angle gets a wider arc, so that the
        // arc shows and theta fits inside it; the arc stays inside the pull
        var ar = v.th > TOL && v.th < 40 ? Math.min(60, Math.max(AR, 14 / Math.sin(rad))) : AR;
        ar = Math.min(ar, Math.max(10, 0.7 * K * v.F));
        var rl = Math.max(ar + 18, 48);
        out.push(ln("muted", cx, cy, cx + rl, cy, DOT));
        segs.push([cx, cy, cx + rl, cy]);
        if (v.th > TOL) {
          out.push('<path class="muted" d="M ' + f(cx + ar) + " " + f(cy) + " A " + f(ar) + " " + f(ar) + " 0 0 0 " +
            f(cx + ar * Math.cos(rad)) + " " + f(cy - ar * Math.sin(rad)) + '"/>');
          for (k = 0; k < 24; k++) {
            var a1 = rad * k / 24, a2 = rad * (k + 1) / 24;
            segs.push([cx + ar * Math.cos(a1), cy - ar * Math.sin(a1), cx + ar * Math.cos(a2), cy - ar * Math.sin(a2)]);
          }
        }
        // the dotted lines from the head to the tips of the components, the components and the pull
        if (m.Fd !== 0 && m.Fs !== 0) {
          out.push(ln("muted", hx, hy, hx, cy, DOT), ln("muted", hx, hy, cx, hy, DOT));
          segs.push([hx, hy, hx, cy], [hx, hy, cx, hy]);
        }
        if (m.Fd !== 0) { out.push(arrow("part", cx, cy, hx, cy)); segs.push([cx, cy, hx, cy]); }
        if (m.Fs !== 0) { out.push(arrow("part", cx, cy, cx, hy)); segs.push([cx, cy, cx, hy]); }
        out.push(arrow("force", cx, cy, hx, hy));
        segs.push([cx, cy, hx, hy]);
      }
      out.push(circ("dot", cx, cy, 2.5));
      if (!on) return out.join("");
      // F past the head, along the pull and then to either side; a pull too short to leave the box has no label
      var ux = cs[0], uy = -cs[1], sx = m.Fd >= 0 ? 1 : -1, cands = [];
      for (i = 0; i < 4 && K * v.F >= 12; i++) {
        var dd = 12 + 6 * i;
        cands.push([hx + ux * dd, hy + uy * dd + 4, ux > 0.4 ? "start" : ux < -0.4 ? "end" : "middle"]);
        cands.push([hx - uy * dd, hy + ux * dd + 4, -uy > 0.4 ? "start" : -uy < -0.4 ? "end" : "middle"]);
        cands.push([hx + uy * dd, hy - ux * dd + 4, uy > 0.4 ? "start" : uy < -0.4 ? "end" : "middle"]);
      }
      place(cands, 8, it("F"), "lab");
      // theta on the line that halves the arc, moving out until it is free, then past the arc
      cands = [];
      if (v.th > TOL) {
        var hb = rad / 2, bx = Math.cos(hb), by = -Math.sin(hb);
        for (i = 0; i < 8; i++) [0, 9, -9].forEach(function (e) {
          var rr = ar + 9 + 7 * i + (e ? 3 : 0);
          cands.push([cx + bx * rr - by * e, cy + by * rr + bx * e + 4, "middle"]);
        });
        [12, -12, 24, -24, 36, -36].forEach(function (g) {
          var a2 = (v.th + g) * Math.PI / 180;
          [10, 18].forEach(function (e) {
            cands.push([cx + Math.cos(a2) * (ar + e), cy - Math.sin(a2) * (ar + e) + 4, "middle"]);
          });
        });
        // keep the places above the snow line through the middle of the box
        cands = cands.filter(function (p) { return p[1] - 4 < cy; });
        place(cands, 8, it("θ"), "lab");
      }
      // F cos theta below its arrow, from the middle out to the tip, then past the tip
      cands = [];
      if (Math.abs(K * m.Fd) > 10) {
        [0.5, 0.7, 0.85, 0.3].forEach(function (q) {
          cands.push([cx + K * m.Fd * q, cy + 13, "middle"], [cx + K * m.Fd * q, cy - 6, "middle"]);
        });
        [0, 10, 20, 30].forEach(function (o) {
          [4, 13, -6].forEach(function (e) { cands.push([hx + sx * (10 + o), cy + e, sx > 0 ? "start" : "end"]); });
        });
        place(cands, 38, it("F") + " cos " + it("θ"), "lab a");
      }
      // F sin theta beside its arrow, on the side away from the pull, then above its tip
      cands = [];
      if (K * m.Fs > 10) {
        [0.6, 0.75, 0.9, 0.45].forEach(function (q) {
          cands.push([cx - sx * 6, cy - K * m.Fs * q + 4, sx > 0 ? "end" : "start"],
            [cx + sx * 6, cy - K * m.Fs * q + 4, sx > 0 ? "start" : "end"]);
        });
        [0, 10, 20].forEach(function (o) {
          cands.push([cx - sx * 4, hy - 6 - o, sx > 0 ? "end" : "start"], [cx, hy - 8 - o, "middle"]);
        });
        place(cands, 36, it("F") + " sin " + it("θ"), "lab a");
      }
      return out.join("");
    }
  };
})());
