/* S15, chapter 10, fig:rot-radian (01-rot-angle.md), the moving version of the still figs/S15/s15-10-radian.py.
   A circle of radius r about its centre O. One radius lies along the line to the right; the reader turns a second
   radius counterclockwise from it through the angle theta, from 0 to a full turn, and sets the radius r. The arc
   between the ends of the two radii is drawn thick in the accent; its length is s = r theta (eq:rot-arc), so the angle
   is theta = s / r (eq:rot-radian) in radians, and 360 theta / (2 pi) in degrees (eq:rot-turn). Marks along the circle
   stand at 1, 2, ..., 6 rad. An angle within 0.005 rad of a multiple of pi/4 counts as that multiple, so that the
   slider values 0.79, 1.57, 3.14, 4.71 and 6.28 give 45, 90, 180, 270 and 360 degrees exactly. On the right, the
   arc, the radius and the angle in radians and in degrees. Each label takes the first free place from a short list,
   clear of the other labels and of the lines. At the start values (1 rad on a circle of radius 1.00 m, RAD_THETA and
   RAD_R of _s15_10a.py) it shows the still: the arc is as long as the radius. */
phbFigure("rot-radian", (function () {
  var TOL = 1e-9, SNAP = 0.005, PI = Math.PI;
  var SW = 560, SH = 300, CX = 180, CY = 150, K = 84, PX = 352;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sp(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  // a point on the circle of radius R round the centre at the angle a in radians, counterclockwise from the right
  function on(R, a) { return [CX + R * Math.cos(a), CY - R * Math.sin(a)]; }
  // an arc of radius R round the centre, counterclockwise from a0 to a1 (radians, a1 - a0 below a full turn)
  function arcPath(R, a0, a1) {
    var p0 = on(R, a0), p1 = on(R, a1);
    return "M " + f(p0[0]) + " " + f(p0[1]) + " A " + f(R) + " " + f(R) + " 0 " + (a1 - a0 > PI ? 1 : 0) + " 0 " +
      f(p1[0]) + " " + f(p1[1]);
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
  // the anchor of a label placed in the direction a (radians) from its point
  function anchor(a) { var c = Math.cos(a); return c > 0.35 ? "start" : c < -0.35 ? "end" : "middle"; }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var th = Math.min(Math.max(v.th, 0), 2 * PI), k = Math.round(th / (PI / 4)), say;
      if (Math.abs(th - k * PI / 4) < SNAP) th = k * PI / 4;
      var s = v.r * th, deg = th * 180 / PI;
      if (th < TOL) say = "zero";
      else if (Math.abs(th - 1) < TOL) say = "one";
      else if (Math.abs(th - PI) < TOL) say = "half";
      else if (Math.abs(th - 2 * PI) < TOL) say = "full";
      else say = "other";
      return { th: th, deg: deg, s: s, r: v.r, q: s / v.r, turns: th / (2 * PI), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], segs = [], boxes = [];
      var R = K * m.r, th = m.th, i, k, cands;
      function seg(x1, y1, x2, y2) { segs.push([x1, y1, x2, y2]); }
      function arcSegs(Rr, a0, a1, n) {
        for (var j = 0; j < n; j++) {
          var p1 = on(Rr, a0 + (a1 - a0) * j / n), p2 = on(Rr, a0 + (a1 - a0) * (j + 1) / n);
          seg(p1[0], p1[1], p2[0], p2[1]);
        }
      }
      function place(cs, w, s, c) {
        for (var j = 0; j < cs.length; j++) {
          var p = cs[j], b = box(p[0], p[1], w, p[2]), ok = true, q;
          if (b[0] < 3 || b[2] > SW - 3 || b[1] < 3 || b[3] > SH - 3) continue;
          for (q = 0; q < boxes.length && ok; q++) if (meets(b, boxes[q])) ok = false;
          for (q = 0; q < segs.length && ok; q++) if (clip(b, segs[q])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return true; }
        }
        return false;
      }
      // the circle, and the arc s from the fixed radius to the turned one, thick in the accent
      out.push(circ("line", CX, CY, R, ' style="stroke-width:1.2"'));
      arcSegs(R, 0, 2 * PI, 48);
      if (th > 2 * PI - TOL) out.push(circ("path", CX, CY, R, ' style="stroke-width:4"'));
      else if (th > TOL) out.push('<path class="path" d="' + arcPath(R, 0, th) + '" style="stroke-width:4"/>');
      // the marks at 1, 2, ..., 6 rad across the circle
      for (k = 1; k <= 6; k++) {
        var m1 = on(R - 4, k), m2 = on(R + 4, k);
        out.push(ln("line", m1[0], m1[1], m2[0], m2[1], ' style="stroke-width:1.2"'));
        seg(m1[0], m1[1], m2[0], m2[1]);
      }
      // the angle theta at O, from the fixed radius to the turned one
      var RA = Math.min(22, 0.4 * R);
      if (th > TOL && th < 2 * PI - TOL) {
        out.push('<path class="muted" d="' + arcPath(RA, 0, th) + '" style="fill:none;stroke-width:1"/>');
        arcSegs(RA, 0, th, 16);
      } else if (th > TOL) {
        out.push(circ("muted", CX, CY, RA, ' style="fill:none;stroke-width:1"'));
        arcSegs(RA, 0, 2 * PI, 16);
      }
      // the two radii, with dots at their ends and at O
      var e1 = on(R, 0), e2 = on(R, th);
      out.push(ln("line", CX, CY, e1[0], e1[1]), ln("line", CX, CY, e2[0], e2[1]));
      seg(CX, CY, e1[0], e1[1]); seg(CX, CY, e2[0], e2[1]);
      out.push(circ("dot", CX, CY, 2.4), circ("dot", e1[0], e1[1], 2.6), circ("dot", e2[0], e2[1], 2.6));
      boxes.push([CX - 3, CY - 3, CX + 3, CY + 3]);
      // the panel on the right: the arc, the radius and the angle
      var A = "num", big = ' style="font-size:12px"', y0 = 92, dy = 22;
      out.push(tx(A + " a", PX, y0, it(A + " a", "s") + sp(A + " a", " = " + t.num(m.s, 2) + " m"), "start", big));
      out.push(tx(A, PX, y0 + dy, it(A, "r") + sp(A, " = " + t.num(m.r, 2) + " m"), "start", big));
      out.push(tx(A, PX, y0 + 2 * dy, it(A, "\u03b8") + sp(A, " = ") + it(A, "s") + sp(A, " / ") + it(A, "r") +
        sp(A, " = " + t.num(m.th, 3) + " rad"), "start", big));
      out.push(tx(A, PX, y0 + 3 * dy, it(A, "\u03b8") + sp(A, " = " + t.num(m.deg, 1) + "\u00b0"), "start", big));
      boxes.push([PX - 4, y0 - 14, SW, y0 + 3 * dy + 5]);
      // the numbers of the marks, just outside the circle, or inside it near the edge of the picture (the mark under the
      // turned radius gives way to its end)
      for (k = 1; k <= 6; k++) {
        var p = on(R + 13, k), a = anchor(k), w = 30;
        var p2 = on(R + 20, k), p3 = on(R - 12, k), ai = a === "start" ? "end" : a === "end" ? "start" : a;
        place([[p[0], p[1] + 4 - 5 * Math.sin(k), a], [p2[0], p2[1] + 4 - 5 * Math.sin(k), a],
          [p3[0], p3[1] + 4 + 5 * Math.sin(k), ai]], w, k + " rad", "num");
      }
      // theta on the line that halves its angle, moving out until it is free
      if (th > TOL) {
        cands = [];
        for (i = 0; i < 6; i++) [0, 0.18, -0.18].forEach(function (g) {
          var q = on(RA + 10 + 6 * i, th / 2 + g);
          cands.push([q[0], q[1] + 4, "middle"]);
        });
        place(cands, 9, it("lab", "\u03b8"), "lab");
      }
      // s by the middle of the arc, inside the circle or outside the numbers of the marks
      if (th > TOL) {
        cands = [];
        [0, 0.12, -0.12, 0.25, -0.25].forEach(function (g) {
          var am = th < 2 * PI - TOL ? th / 2 + g * Math.min(1, th) : 0.5 + g;
          var qi = on(R - 13, am), qo = on(R + 34, am), qf = on(R + 46, am);
          cands.push([qi[0], qi[1] + 4, "middle"], [qo[0], qo[1] + 4, anchor(am)], [qf[0], qf[1] + 4, anchor(am)]);
        });
        place(cands, 9, it("lab a", "s"), "lab a");
      }
      // r beside the middle of each radius: the fixed one below, the turned one on its outer side
      cands = [];
      [0.55, 0.4, 0.7].forEach(function (q) { cands.push([CX + q * R, CY + 14, "middle"], [CX + q * R, CY - 6, "middle"]); });
      place(cands, 8, it("lab", "r"), "lab");
      if (th > TOL && th < 2 * PI - TOL) {
        cands = [];
        [0.55, 0.4, 0.7].forEach(function (q) {
          [9, -9, 16, -16].forEach(function (e) {
            var c = on(q * R, th), n = [-Math.sin(th), -Math.cos(th)];
            cands.push([c[0] + e * n[0], c[1] + e * n[1] + 4, "middle"]);
          });
        });
        place(cands, 8, it("lab", "r"), "lab");
      }
      // O below and to the left of the centre
      place([[CX - 6, CY + 15, "end"], [CX - 6, CY - 6, "end"], [CX + 6, CY + 15, "start"], [CX - 4, CY + 13, "end"],
        [CX - RA - 4, CY + 15, "end"], [CX - RA - 4, CY - 5, "end"], [CX + 5, CY - RA - 4, "start"]], 9, it("lab", "O"),
        "lab");
      return out.join("");
    }
  };
})());
