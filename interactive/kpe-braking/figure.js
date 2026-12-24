/* S15, chapter 3, fig:kpe-braking (02-kpe-braking.md). The car of ex:kpe-car, m = 1200 kg, brakes on a level road
   from the speed v (km/h) to rest. The braking force is that of ex:kpe-brake-force, F = K / d at 48 km/h and 14 m,
   7619.05 N, the same at every speed: the same road, tyres and brakes. Its work -F d takes away the kinetic energy
   K = m v^2 / 2, so d = K / F = m v^2 / (2 F) (eq:kpe-braking), which is d = 14 m (v / 48 km/h)^2. The drawing is the
   still figs/S15/s15-03-braking.py: the braking distance d (m) against the speed v (km/h) on fixed axes, v to
   125 km/h and d to 90 m, with the ticks of the speed at the six speeds of the Highway Code (data/S14/highway-code-
   stopping) and the code as ink dots. The curve that grows as v^2 through the dot at 48 km/h is in accent, as the
   chapter 2 figures draw their line. A ring on the curve follows the slider, with dashed lines down to the speed
   and across to the distance; at a speed of the code the ring goes round the dot of the code. The mass and the
   braking force stand in the first free place of a short list, clear of the curve, the dots and the dashed lines. */
phbFigure("kpe-braking", (function () {
  var M = 1200, K48 = 0.5 * M * (48 / 3.6) * (48 / 3.6), F = K48 / 14, TOL = 1e-9;
  var HC_KMH = [32, 48, 64, 80, 96, 112], HC_BRAKE = [6, 14, 24, 38, 55, 75];
  var SW = 560, SH = 330, OX = 62, OY = 290, KX = 3.7, KY = 2.85, VM = 125, DM = 90;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return "<line class=\"" + c + "\" x1=\"" + f(x1) + "\" y1=\"" + f(y1) + "\" x2=\"" + f(x2) + "\" y2=\"" + f(y2) +
      "\"" + (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return "<text class=\"" + c + "\" x=\"" + f(x) + "\" y=\"" + f(y) + "\" text-anchor=\"" + (anchor || "start") +
      "\">" + s + "</text>";
  }
  function poly(c, p) {
    return "<polygon class=\"" + c + "\" points=\"" + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      "\"/>";
  }
  function line(c, p) {
    return "<polyline class=\"" + c + "\" points=\"" + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      "\"/>";
  }
  function circ(c, x, y, r, extra) {
    return "<circle class=\"" + c + "\" cx=\"" + f(x) + "\" cy=\"" + f(y) + "\" r=\"" + f(r) + "\"" + (extra || "") + "/>";
  }
  function it(s) { return "<tspan class=\"it\">" + s + "</tspan>"; }
  function brake(vk) { return 14 * (vk / 48) * (vk / 48); }
  function X(vk) { return OX + KX * vk; }
  function Y(d) { return OY - KY * d; }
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
      var vs = v.vk / 3.6, K = 0.5 * M * vs * vs, i = -1, k, say;
      for (k = 0; k < HC_KMH.length; k++) if (Math.abs(v.vk - HC_KMH[k]) < TOL) i = k;
      if (Math.abs(v.vk - 48) < TOL) say = "example";
      else if (Math.abs(v.vk - 96) < TOL) say = "double";
      else if (i >= 0) say = "code";
      else say = "other";
      return { vk: v.vk, vs: vs, K: K / 1000, F: F / 1000, d: K / F, dc: i >= 0 ? HC_BRAKE[i] : null, m: M, say: say };
    },
    draw: function (v, m, t) {
      var out = ["<rect class=\"bg\" x=\"0\" y=\"0\" width=\"" + SW + "\" height=\"" + SH + "\"/>"], segs = [], boxes = [];
      var k, top = Y(DM), right = X(VM);
      function place(cands, w, s, c) {
        for (var i = 0; i < cands.length; i++) {
          var p = cands[i], b = box(p[0], p[1], w, p[2]), ok = true, j;
          if (b[0] < 2 || b[2] > SW - 2 || b[1] < 2 || b[3] > SH - 2) continue;
          for (j = 0; j < boxes.length && ok; j++) if (meets(b, boxes[j])) ok = false;
          for (j = 0; j < segs.length && ok; j++) if (cuts(b, segs[j])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return true; }
        }
        return false;
      }
      // the axes, their ticks and their numbers: the speeds of the code across, every 20 m up
      out.push(ln("axis", OX, OY, right + 6, OY), ln("axis", OX, OY, OX, top - 8));
      out.push(poly("fill-ink", [[right + 12, OY], [right + 4, OY - 3.5], [right + 4, OY + 3.5]]));
      out.push(poly("fill-ink", [[OX, top - 14], [OX - 3.5, top - 6], [OX + 3.5, top - 6]]));
      segs.push([OX, OY, right + 12, OY], [OX, OY, OX, top - 14]);
      [0].concat(HC_KMH).forEach(function (s) {
        out.push(ln("tick", X(s), OY, X(s), OY + 4), tx("num", X(s), OY + 15, t.num(s, 0), "middle"));
        boxes.push(box(X(s), OY + 15, 16, "middle"));
      });
      for (k = 1; k <= 4; k++) {
        out.push(ln("tick", OX - 4, Y(20 * k), OX, Y(20 * k)), tx("num", OX - 7, Y(20 * k) + 4, t.num(20 * k, 0), "end"));
      }
      out.push(tx("lab", right + 12, OY + 32, it("v") + " (km/h)", "end"), tx("lab", OX + 10, top - 6, it("d") + " (m)"));
      boxes.push(box(right + 12, OY + 32, 50, "end"), box(OX + 10, top - 6, 34, "start"));
      // the curve that grows as the square of the speed through 14 m at 48 km/h, up to 120 km/h
      var pts = [];
      for (k = 0; k <= 60; k++) pts.push([X(2 * k), Y(brake(2 * k))]);
      out.push(line("path", pts));
      for (k = 0; k < 60; k++) segs.push([pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1]]);
      // the marker: dashed lines to the axes, then the ring on the curve
      var mx = X(v.vk), my = Y(m.d);
      out.push(ln("ref", mx, my + 6, mx, OY), ln("ref", OX, my, mx - 6, my));
      segs.push([mx, my, mx, OY], [OX, my, mx, my]);
      // the code, as ink dots
      for (k = 0; k < HC_KMH.length; k++) {
        var cx = X(HC_KMH[k]), cy = Y(HC_BRAKE[k]);
        out.push(circ("dot", cx, cy, 3));
        boxes.push([cx - 4, cy - 4, cx + 4, cy + 4]);
      }
      out.push(circ("path", mx, my, 6));
      boxes.push([mx - 7, my - 7, mx + 7, my + 7]);
      // the mass of the car and the braking force, the same at every speed
      var s = it("m") + " = " + t.num(M, 0) + " kg, " + it("F") + " = " + t.num(m.F, 2) + " kN";
      place([[OX + 24, top + 22, "start"], [OX + 24, top + 40, "start"], [OX + 150, top + 22, "start"],
        [right - 6, OY - 40, "end"], [right - 6, OY - 22, "end"]], 150, s, "lab");
      return out.join("");
    }
  };
})());
