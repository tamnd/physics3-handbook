/* S15, chapter 1, fig:fan-components (sec:fan-components). A force on squared paper, one square for 20 N, 1 px per
   newton, with the axes x to the right and y up through the tail point. The force F at the angle theta from the
   positive x axis is the solid ink arrow. Its components are dashed accent arrows along the axes, from the tail point
   to F_x = F cos theta and to F_y = F sin theta, and thin dotted lines join the head of the force to their tips. The
   arc from the positive x axis to the force marks theta, all the way round to 360 degrees. A component of zero is not
   drawn. Each label takes the first free place from a short list, clear of the other labels and of the lines. At the
   start values, 120 N at 30 degrees, the drawing is the still figs/S15/s15-01-components.py with the numbers of
   ex:fan-pull. */
phbFigure("fan-components", (function () {
  var W = 560, H = 360, OX = 280, OY = 180, K = 1, SQ = 20, NSQ = 8, AR = 22, TOL = 1e-9;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, p) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub it" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  var DASH = ' style="stroke-dasharray:5 3"', DOT = ' style="stroke-dasharray:1.5 2.5"';
  // an arrow from p to q in px: the force has a solid ink line and head, a component a dashed accent line, as in the still
  function arrow(p, q, acc) {
    var dx = q[0] - p[0], dy = q[1] - p[1], n = Math.sqrt(dx * dx + dy * dy), hd = 9;
    if (n < 0.5) return "";
    var ux = dx / n, uy = dy / n, h = Math.min(hd, n), bx = q[0] - ux * h, by = q[1] - uy * h, w = hd * 0.38;
    return ln(acc ? "path" : "line", p[0], p[1], bx, by, acc ? DASH : ' style="stroke-width:2"') +
      poly(acc ? "fill-a" : "fill-ink", [q, [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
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
  function trig(th) {
    var r = th * Math.PI / 180, c = Math.cos(r), s = Math.sin(r);
    if (Math.abs(c) < 1e-12) c = 0;
    if (Math.abs(s) < 1e-12) s = 0;
    return [c, s];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cs = trig(v.th), Fx = v.F * cs[0], Fy = v.F * cs[1], say;
      if (Math.abs(v.F - 120) < TOL && Math.abs(v.th - 30) < TOL) say = "example";
      else if (v.th >= 360 - TOL) say = "full";
      else if (cs[1] === 0) say = cs[0] > 0 ? "px" : "nx";
      else if (cs[0] === 0) say = cs[1] > 0 ? "py" : "ny";
      else if (cs[1] > 0) say = cs[0] > 0 ? "q1" : "q2";
      else say = cs[0] < 0 ? "q3" : "q4";
      return { c: cs[0], s: cs[1], Fx: Fx, Fy: Fy, sq: Fx * Fx + Fy * Fy, F2: v.F * v.F, F: v.F, th: v.th, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, L = NSQ * SQ * K;
      var hx = OX + K * m.Fx, hy = OY - K * m.Fy, O = [OX, OY];
      // the squared paper and the axes
      for (k = -NSQ; k <= NSQ; k++) {
        out.push(ln("grid", OX + k * SQ * K, OY - L, OX + k * SQ * K, OY + L));
        out.push(ln("grid", OX - L, OY + k * SQ * K, OX + L, OY + k * SQ * K));
      }
      out.push(ln("axis", OX - L - 6, OY, OX + L + 8, OY), ln("axis", OX, OY + L + 6, OX, OY - L - 8));
      out.push(poly("fill-ink", [[OX + L + 14, OY], [OX + L + 6, OY - 3.5], [OX + L + 6, OY + 3.5]]));
      out.push(poly("fill-ink", [[OX, OY - L - 14], [OX - 3.5, OY - L - 6], [OX + 3.5, OY - L - 6]]));
      out.push(tx("lab", OX + L + 18, OY + 4, it("x")), tx("lab", OX + 8, OY - L - 8, it("y")));
      out.push(tx("lab", 14, H - 12, (t.lang === "vi" ? "1 ô = " : "1 square = ") + t.num(SQ, 0) + " N"));
      // the lines that labels must not cross
      var segs = [[OX - L - 6, OY, OX + L + 8, OY], [OX, OY + L + 6, OX, OY - L - 8], [OX, OY, hx, hy]];
      if (m.Fx !== 0 && m.Fy !== 0) segs.push([hx, hy, hx, OY], [hx, hy, OX, hy]);
      var boxes = [box(OX + 8, OY - L - 8, 8, "start"), box(OX + L + 18, OY + 4, 8, "start"), box(14, H - 12, 90, "start")];
      // the angle arc, from the positive x axis to the force
      var rad = v.th * Math.PI / 180;
      // a narrow angle gets a wider arc, so that the arc shows and theta fits inside it; the arc stays inside the force
      var ar = v.th > TOL && v.th < 40 ? Math.min(60, Math.max(AR, 14 / Math.sin(rad))) : AR;
      ar = Math.min(ar, Math.max(10, 0.7 * K * v.F));
      var ax = OX + ar * Math.cos(rad), ay = OY - ar * Math.sin(rad);
      for (k = 0; k < 36 && v.th > TOL; k++) {
        var a1 = rad * k / 36, a2 = rad * (k + 1) / 36;
        segs.push([OX + ar * Math.cos(a1), OY - ar * Math.sin(a1), OX + ar * Math.cos(a2), OY - ar * Math.sin(a2)]);
      }
      if (v.th >= 360 - TOL) out.push(circ("muted", OX, OY, ar));
      else if (v.th > TOL) {
        out.push('<path class="muted" d="M ' + f(OX + ar) + " " + f(OY) + " A " + f(ar) + " " + f(ar) + " 0 " +
          (v.th > 180 ? 1 : 0) + " 0 " + f(ax) + " " + f(ay) + '"/>');
      }
      // the dotted lines from the head to the tips of the components, the components and the force
      if (m.Fx !== 0 && m.Fy !== 0) out.push(ln("muted", hx, hy, hx, OY, DOT), ln("muted", hx, hy, OX, hy, DOT));
      if (m.Fx !== 0) out.push(arrow(O, [hx, OY], 1));
      if (m.Fy !== 0) out.push(arrow(O, [OX, hy], 1));
      out.push(arrow(O, [hx, hy], 0), circ("dot", OX, OY, 2.5));
      // the labels, each at the first free place of its list
      function place(cands, w, s, c) {
        for (var i = 0; i < cands.length; i++) {
          var p = cands[i], b = box(p[0], p[1], w, p[2]), ok = true, j;
          if (b[0] < 2 || b[2] > W - 2 || b[1] < 2 || b[3] > H - 2) continue;
          for (j = 0; j < boxes.length && ok; j++) if (meets(b, boxes[j])) ok = false;
          for (j = 0; j < segs.length && ok; j++) if (cuts(b, segs[j])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return; }
        }
      }
      var ux = Math.cos(rad), uy = -Math.sin(rad), sx = m.Fx >= 0 ? 1 : -1, sy = m.Fy >= 0 ? 1 : -1, i, cands = [];
      // F past the head, along the force and then to either side
      for (i = 0; i < 4; i++) {
        var d = 12 + 6 * i;
        cands.push([hx + ux * d, hy + uy * d + 4, ux > 0.4 ? "start" : ux < -0.4 ? "end" : "middle"]);
        cands.push([hx - uy * d, hy + ux * d + 4, -uy > 0.4 ? "start" : -uy < -0.4 ? "end" : "middle"]);
        cands.push([hx + uy * d, hy - ux * d + 4, uy > 0.4 ? "start" : uy < -0.4 ? "end" : "middle"]);
      }
      place(cands, 8, it("F"), "lab");
      // theta on the line that halves the arc, moving out until it is free, then past the arc
      cands = [];
      if (v.th > TOL) {
        var hb = rad / 2, bx = Math.cos(hb), by = -Math.sin(hb);
        for (i = 0; i < 8; i++) [0, 9, -9].forEach(function (e) {
          var rr = ar + 9 + 7 * i + (e ? 3 : 0);
          cands.push([OX + bx * rr - by * e, OY + by * rr + bx * e + 4, "middle"]);
        });
        [12, -12, 24, -24, 36, -36, 48, -48].forEach(function (g) {
          var a2 = (v.th + g) * Math.PI / 180;
          [10, 18].forEach(function (e) {
            cands.push([OX + Math.cos(a2) * (ar + e), OY - Math.sin(a2) * (ar + e) + 4, "middle"]);
          });
        });
        // keep the places inside the angle, or a little past the force, never on the other side of the x axis
        cands = cands.filter(function (p) {
          var phi = Math.atan2(OY - (p[1] - 4), p[0] - OX) * 180 / Math.PI;
          if (phi < 0) phi += 360;
          return phi <= v.th + 60;
        });
        place(cands, 8, it("θ"), "lab");
      }
      // F_x beside its arrow, on the far side from the head first, from the middle out to the tip
      cands = [];
      if (m.Fx !== 0) [0.5, 0.7, 0.3, 0.85].forEach(function (q) {
        cands.push([OX + K * m.Fx * q, OY + (sy > 0 ? 15 : -7), "middle"], [OX + K * m.Fx * q, OY + (sy > 0 ? -7 : 15), "middle"]);
      });
      // then past the tip of the component, beside the axis
      if (m.Fx !== 0) [0, 10, 20, 30, 40].forEach(function (o) {
        [15, -7].forEach(function (e) {
          cands.push([OX + K * m.Fx + sx * (12 + o), OY + (sy > 0 ? e : 8 - e), sx > 0 ? "start" : "end"]);
        });
      });
      place(cands, 14, it("F") + sub("x"), "lab a");
      cands = [];
      if (m.Fy !== 0) [0.5, 0.7, 0.3, 0.85].forEach(function (q) {
        cands.push([OX - sx * 7, OY - K * m.Fy * q + 4, sx > 0 ? "end" : "start"], [OX + sx * 7, OY - K * m.Fy * q + 4, sx > 0 ? "start" : "end"]);
      });
      if (m.Fy !== 0) [0, 10, 20, 30, 40].forEach(function (o) {
        [-7, 7].forEach(function (e) {
          cands.push([OX + sx * e, OY - K * m.Fy + (sy > 0 ? -6 - o : 14 + o), sx * e > 0 ? "start" : "end"]);
        });
      });
      place(cands, 14, it("F") + sub("y"), "lab a");
      return out.join("");
    }
  };
})());
