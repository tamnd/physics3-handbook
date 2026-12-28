/* S15, chapter 9, fig:trq-door (01-trq-turning-effect.md), the moving version of the still
   figs/S15/s15-09-door.py. A door 0.80 m wide seen from above, the hinge (the axis, end on) at its left end against a
   piece of wall. A push of size F acts at the distance r from the hinge, at the angle theta between the door (the
   line from the hinge to the point of the push) and the push, from 0 to 180 degrees, so that it comes from the side
   below the door. The lever arm is r_perp = r sin theta (eq:trq-lever-arm), and the torque about the hinge is
   tau = F r_perp = r F sin theta (eq:trq-angle), counterclockwise seen from above, so it is positive or zero.
   The drawing: the push as an accent arrow (3 px for each newton) with its head at the door, its line dashed across
   the picture, the angle theta at the point of the push, the lever arm from the hinge to the line, at right angles
   to it, and a curved arrow round the hinge whose span is 3 degrees for each N m, as in the still. Each label takes
   the first free place from a short list, clear of the other labels and of the lines. At the start values (20 N at
   right angles, 0.75 m from the hinge) it shows the first door of the still and tau = 15 N m. */
phbFigure("trq-door", (function () {
  var W = 0.80, TOL = 1e-9;
  var SW = 560, SH = 290, K = 300, HX = 150, HY = 140, TH = 6.75, KF = 3, RA = 95, RT = 20;
  var WORDS = {
    hinge: ["hinge", "b\u1ea3n l\u1ec1"],
    above: ["seen from above", "nh\u00ecn t\u1eeb tr\u00ean xu\u1ed1ng"]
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
    return it(c, s) + (i ? '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c +
      '" dy="-3">\u200b</tspan>' : "");
  }
  // sin of an angle in degrees, with the zeros at 0 and 180 degrees exact
  function sind(a) { var s = Math.sin(a * Math.PI / 180); return Math.abs(s) < 1e-12 ? 0 : s; }
  function cosd(a) { var c = Math.cos(a * Math.PI / 180); return Math.abs(c) < 1e-12 ? 0 : c; }
  // a point on the circle of radius R round (cx, cy) at the angle a in degrees, counterclockwise from the right
  function on(cx, cy, R, a) { return [cx + R * cosd(a), cy - R * sind(a)]; }
  // an arc of radius R round (cx, cy) from a0 to a1 degrees (counterclockwise when a1 > a0) with a head at a1
  function arcArrow(cx, cy, R, a0, a1, c, hc) {
    var s = a1 > a0 ? 1 : -1, h = 9, w = 3.6, b = a1 - s * (h / R) * 180 / Math.PI, p0 = on(cx, cy, R, a0);
    var p1 = on(cx, cy, R, b), tip = on(cx, cy, R, a1), ux = tip[0] - p1[0], uy = tip[1] - p1[1];
    var n = Math.sqrt(ux * ux + uy * uy); ux /= n; uy /= n;
    return '<path class="' + c + '" d="M ' + f(p0[0]) + " " + f(p0[1]) + " A " + f(R) + " " + f(R) + " 0 " +
      (Math.abs(b - a0) > 180 ? 1 : 0) + " " + (s > 0 ? 0 : 1) + " " + f(p1[0]) + " " + f(p1[1]) +
      '" style="fill:none;stroke-width:1.4"/>' +
      pg(hc, [tip, [p1[0] - uy * w, p1[1] + ux * w], [p1[0] + uy * w, p1[1] - ux * w]]);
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
      var s = sind(v.th), rp = v.r * s, tau = v.F * rp, say;
      if (v.r < TOL) say = "hinge";
      else if (s === 0) say = "along";
      else if (Math.abs(v.th - 90) < TOL) say = v.r > W - TOL ? "max" : "right";
      else say = "slant";
      return { r: v.r, th: v.th, F: v.F, rp: rp, tau: tau, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], segs = [], boxes = [];
      var vi = t.lang === "vi" ? 1 : 0, i, k;
      function seg(x1, y1, x2, y2) { segs.push([x1, y1, x2, y2]); }
      function place(cands, w, s, c) {
        for (var i = 0; i < cands.length; i++) {
          var p = cands[i], b = box(p[0], p[1], w, p[2]), ok = true, j;
          if (b[0] < 3 || b[2] > SW - 3 || b[1] < 3 || b[3] > SH - 3) continue;
          for (j = 0; j < boxes.length && ok; j++) if (meets(b, boxes[j])) ok = false;
          for (j = 0; j < segs.length && ok; j++) if (clip(b, segs[j])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return true; }
        }
        return false;
      }
      var c = cosd(v.th), s = sind(v.th), px = HX + K * v.r, py = HY, ux = c, uy = -s;
      // the wall, the door with its handle at 0.75 m, and the hinge
      out.push(pg("ground", [[HX - 90, HY - 15], [HX - 12, HY - 15], [HX - 12, HY + 15], [HX - 90, HY + 15]],
        ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.1"'));
      seg(HX - 90, HY - 15, HX - 12, HY - 15); seg(HX - 90, HY + 15, HX - 12, HY + 15);
      seg(HX - 90, HY - 15, HX - 90, HY + 15); seg(HX - 12, HY - 15, HX - 12, HY + 15);
      boxes.push([HX - 90, HY - 15, HX - 12, HY + 15]);
      var xe = HX + K * W;
      out.push(pg("body", [[HX, HY - TH], [xe, HY - TH], [xe, HY + TH], [HX, HY + TH]], ' style="stroke-width:1.2"'));
      seg(HX, HY - TH, xe, HY - TH); seg(HX, HY + TH, xe, HY + TH); seg(xe, HY - TH, xe, HY + TH);
      boxes.push([HX, HY - TH, xe, HY + TH]);
      out.push(ln("line", HX + 0.75 * K, HY + TH, HX + 0.75 * K, HY + TH + 14, ' style="stroke-width:2"'));
      seg(HX + 0.75 * K, HY + TH, HX + 0.75 * K, HY + TH + 14);
      boxes.push(box(12, 20, 6.6 * WORDS.above[vi].length, "start"));
      out.push(tx("lab", 12, 20, WORDS.above[vi], "start"));
      // the line of the push, dashed across the picture
      var big = 1e4, line = [px - big * ux, py - big * uy, px + big * ux, py + big * uy], cl = clip([6, 30, SW - 6, SH - 6], line);
      if (cl) {
        var a = [line[0] + cl[0] * (line[2] - line[0]), line[1] + cl[0] * (line[3] - line[1])];
        var b = [line[0] + cl[1] * (line[2] - line[0]), line[1] + cl[1] * (line[3] - line[1])];
        out.push(ln("muted", a[0], a[1], b[0], b[1], ' style="stroke-dasharray:5 3;stroke-width:1"'));
        seg(a[0], a[1], b[0], b[1]);
      }
      // the lever arm from the hinge to its foot Q on the line of the push, with a right angle at Q
      var qx = HX + K * v.r * s * s, qy = HY + K * v.r * s * c, lq = K * m.rp;
      if (lq > 0.5) {
        out.push(ln("line", HX, HY, qx, qy, ' style="stroke-width:1.5"'));
        seg(HX, HY, qx, qy);
        if (lq > 12) {
          var ex = (HX - qx) / lq, ey = (HY - qy) / lq, fx = ux, fy = uy, e = 6;
          if ((px - qx) * fx + (py - qy) * fy < 0) { fx = -fx; fy = -fy; }
          out.push('<polyline class="line" points="' + pts([[qx + e * ex, qy + e * ey],
            [qx + e * ex + e * fx, qy + e * ey + e * fy], [qx + e * fx, qy + e * fy]]) + '" style="fill:none;stroke-width:1"/>');
        }
      }
      // the angle theta at the point of the push, from the door (outward) to the line of the push; a dotted line
      // carries the door on when the push is near its end
      if (v.th > TOL) {
        var rt = v.th < 25 ? 34 : RT, q0 = on(px, py, rt, 0), q1 = on(px, py, rt, v.th);
        if (px + rt + 6 > xe) { out.push(ln("muted", xe, py, px + rt + 8, py, ' style="stroke-dasharray:1.5 2.5"')); seg(xe, py, px + rt + 8, py); }
        out.push('<path class="muted" d="M ' + f(q0[0]) + " " + f(q0[1]) + " A " + f(rt) + " " + f(rt) + " 0 0 0 " +
          f(q1[0]) + " " + f(q1[1]) + '" style="fill:none;stroke-width:1"/>');
        for (k = 0; k < 12; k++) {
          var p1 = on(px, py, rt, v.th * k / 12), p2 = on(px, py, rt, v.th * (k + 1) / 12);
          seg(p1[0], p1[1], p2[0], p2[1]);
        }
      }
      // the push: its head at the face of the door below, or at the point itself when it runs along the door; when
      // that arrow would run into the wall, the same force is drawn from the point outward along its line
      var d = s > 0.3 ? TH / s : 0, L = KF * v.F, hx = px - d * ux, hy = py - d * uy, tx0 = hx - L * ux, ty0 = hy - L * uy;
      if (clip([HX - 93, HY - 18, HX - 9, HY + 18], [tx0, ty0, hx - 6 * ux, hy - 6 * uy])) {
        tx0 = px + d * ux; ty0 = py + d * uy; hx = tx0 + L * ux; hy = ty0 + L * uy;
      }
      var hh = 10, ww = 4, bx = hx - hh * ux, by = hy - hh * uy;
      out.push(ln("path", tx0, ty0, bx, by, ' style="stroke-width:2"'));
      out.push(pg("fill-a head", [[hx, hy], [bx - uy * ww, by + ux * ww], [bx + uy * ww, by - ux * ww]]));
      seg(tx0, ty0, hx, hy);
      // the torque: a curved arrow round the hinge, 3 degrees for each N m from 12 degrees (at least 15 degrees, so
      // that a small torque still shows its arc)
      if (m.tau > 0.005) {
        var a1 = 12 + Math.max(3 * m.tau, 15);
        out.push(arcArrow(HX, HY, RA, 12, a1, "line", "fill-ink head"));
        for (k = 0; k < 16; k++) {
          var r1 = on(HX, HY, RA, 12 + (a1 - 12) * k / 16), r2 = on(HX, HY, RA, 12 + (a1 - 12) * (k + 1) / 16);
          seg(r1[0], r1[1], r2[0], r2[1]);
        }
      }
      out.push(circ("body", HX, HY, 5, ' style="stroke-width:1.2"'), circ("dot", HX, HY, 1.4));
      // the labels: the torque first, by the middle of its arc or above the hinge
      var A = "num", dg = m.tau >= 9.95 ? 0 : 1, cands = [];
      var tl = it(A, "\u03c4") + '<tspan class="' + A + '"> = ' + (m.tau > 0.005 ? "+" + t.num(m.tau, dg) +
        " N m" : "0") + "</tspan>", tw = m.tau > 0.005 ? 74 : 38;
      if (m.tau > 0.005) {
        var am = 12 + Math.max(1.5 * m.tau, 7.5);
        [0, 14, -14, 28, -28].forEach(function (g) {
          [12, 24, 36].forEach(function (e) {
            var p = on(HX, HY, RA + e, am + g);
            cands.push([p[0], p[1] + 4, p[0] > HX + 20 ? "start" : p[0] < HX - 20 ? "end" : "middle"]);
          });
        });
      }
      [[HX + 12, HY - 22, "start"], [HX - 12, HY - 22, "end"], [HX + 12, HY - 40, "start"], [HX - 12, HY - 40, "end"],
        [HX - 20, HY - 60, "end"], [HX + 30, HY - 60, "start"]].forEach(function (p) { cands.push(p); });
      place(cands, tw, tl, A);
      // F past the tail of the push, then beside it
      cands = [];
      for (i = 0; i < 4; i++) {
        var dd = 10 + 7 * i, mx = (tx0 + bx) / 2, my = (ty0 + by) / 2;
        cands.push([tx0 - ux * dd, ty0 - uy * dd + 4, -ux > 0.4 ? "start" : -ux < -0.4 ? "end" : "middle"]);
        cands.push([mx - uy * dd, my + ux * dd + 4, -uy > 0.4 ? "start" : -uy < -0.4 ? "end" : "middle"]);
        cands.push([mx + uy * dd, my - ux * dd + 4, uy > 0.4 ? "start" : uy < -0.4 ? "end" : "middle"]);
      }
      place(cands, 8, it("lab", "F"), "lab");
      // theta on the line that halves its arc, moving out until it is free
      if (v.th > TOL) {
        cands = [];
        var rt2 = v.th < 25 ? 34 : RT;
        for (i = 0; i < 8; i++) [0, 8, -8].forEach(function (g) {
          var p = on(px, py, rt2 + 9 + 6 * i, v.th / 2 + g);
          cands.push([p[0], p[1] + 4, "middle"]);
        });
        place(cands, 8, it("lab", "\u03b8"), "lab");
      }
      // r_perp beside the middle of the lever arm, on either side, then along it
      if (lq > 14) {
        cands = [];
        var nx = -(qy - HY) / lq, ny = (qx - HX) / lq;
        [0.5, 0.35, 0.65, 0.2, 0.8].forEach(function (q) {
          [10, -10, 18, -18].forEach(function (e) {
            var x = HX + q * (qx - HX) + e * nx, y = HY + q * (qy - HY) + e * ny;
            cands.push([x, y + 4, Math.abs(nx * e) < 4 ? "middle" : nx * e > 0 ? "start" : "end"]);
          });
        });
        // a short lever arm leaves little room beside it: then past its foot Q, away from the hinge
        var gx = (qx - HX) / lq, gy = (qy - HY) / lq;
        [14, 22, 30].forEach(function (e) {
          var x = qx + e * gx, y = qy + e * gy + 4;
          cands.push([x, y, gx > 0.5 ? "start" : gx < -0.5 ? "end" : "middle"]);
          cands.push([x + 8, y, "start"], [x - 8, y, "end"]);
        });
        place(cands, 14, sym(A, "r", "\u22a5"), A);
      }
      // the word hinge under the hinge, else beside it
      var hw = 7 * WORDS.hinge[vi].length;
      place([[HX, HY + 26, "middle"], [HX - 6, HY + 26, "end"], [HX + 6, HY + 26, "start"], [HX - 51, HY + 32, "middle"],
        [HX - 6, HY - 24, "end"], [HX - 51, HY - 22, "middle"]], hw, WORDS.hinge[vi], "lab");
      return out.join("");
    }
  };
})());
