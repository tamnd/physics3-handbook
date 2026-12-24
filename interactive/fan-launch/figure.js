/* S15, chapter 1, fig:fan-paths (sec:fan-launch-angle). A launch from level ground at V0 = 20 m/s, the speed of the
   still figs/S15/s15-01-paths.py, drawn to scale on the axes of the still, 11.6 px per metre, x from 0 to 45 m and y
   from 0 to 21 m. No air, g = 9.81 m/s^2. The accent curve is the path at the launch angle theta, with the launch
   velocity as an ink arrow and the arc of theta at the launch point. The grey dashed curve is the path at 90 degrees
   - theta, which lands at the same point; at 45 degrees the two are one path and only one is drawn. A dashed line
   marks the greatest height H at the top, and a dot the landing point at the range R. Each path is marked with its
   angle near its top, as in the still. Each label takes the first free place from a short list, clear of the other
   labels and of the lines. */
phbFigure("fan-launch", (function () {
  var W = 600, H = 330, G = 9.81, V0 = 20, K = 11.6, OX = 50, OY = 282, XM = 45, YM = 21, AV = 60, AR = 26, TOL = 1e-9;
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
  function line(c, p) {
    return '<polyline class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  // the launch at the angle th in degrees: the components, the time of flight, the greatest height and the range
  function launch(th) {
    var r = th * Math.PI / 180, vx = V0 * Math.cos(r), vy = V0 * Math.sin(r);
    return { vx: vx, vy: vy, t: 2 * vy / G, H: vy * vy / (2 * G), R: V0 * V0 * Math.sin(2 * r) / G };
  }
  // the path in px, from the launch to the landing
  function curve(L) {
    var p = [], k, q;
    for (k = 0; k <= 60; k++) { q = L.t * k / 60; p.push([OX + K * L.vx * q, OY - K * (L.vy * q - G * q * q / 2)]); }
    return p;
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
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var L = launch(v.th), say;
      if (Math.abs(v.th - 30) < TOL) say = "example";
      else if (Math.abs(v.th - 45) < TOL) say = "best";
      else say = v.th < 45 ? "low" : "high";
      return { v0x: L.vx, v0y: L.vy, t: L.t, H: L.H, R: L.R, th: v.th, th2: 90 - v.th, v0: V0, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, i;
      var segs = [], boxes = [];
      function place(cands, w, s, c) {
        for (var i = 0; i < cands.length; i++) {
          var p = cands[i], b = box(p[0], p[1], w, p[2]), ok = true, j;
          if (b[0] < 2 || b[2] > W - 2 || b[1] < 2 || b[3] > H - 2) continue;
          for (j = 0; j < boxes.length && ok; j++) if (meets(b, boxes[j])) ok = false;
          for (j = 0; j < segs.length && ok; j++) if (cuts(b, segs[j])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return; }
        }
      }
      function addPath(p) { for (var k = 1; k < p.length; k++) segs.push([p[k - 1][0], p[k - 1][1], p[k][0], p[k][1]]); }
      // the grid, the axes and their numbers, as in the still
      for (k = 0; k <= 40; k += 10) {
        out.push(ln("grid", OX + K * k, OY, OX + K * k, OY - K * YM));
        out.push(tx("num", OX + K * k, OY + 15, t.num(k, 0), "middle"));
        boxes.push(box(OX + K * k, OY + 15, 14, "middle"));
      }
      for (k = 10; k <= 20; k += 10) {
        out.push(ln("grid", OX, OY - K * k, OX + K * XM, OY - K * k));
        out.push(tx("num", OX - 6, OY - K * k + 4, t.num(k, 0), "end"));
      }
      out.push(ln("axis", OX, OY, OX + K * XM + 8, OY), ln("axis", OX, OY, OX, OY - K * YM - 8));
      out.push(poly("fill-ink", [[OX + K * XM + 14, OY], [OX + K * XM + 6, OY - 3.5], [OX + K * XM + 6, OY + 3.5]]));
      out.push(poly("fill-ink", [[OX, OY - K * YM - 14], [OX - 3.5, OY - K * YM - 6], [OX + 3.5, OY - K * YM - 6]]));
      out.push(tx("lab", OX + K * XM + 14, OY + 30, it("x") + " (m)", "end"), tx("lab", OX + 10, OY - K * YM - 6, it("y") + " (m)"));
      boxes.push(box(OX + K * XM + 14, OY + 30, 34, "end"), box(OX + 10, OY - K * YM - 6, 34, "start"));
      segs.push([OX, OY, OX + K * XM + 8, OY], [OX, OY, OX, OY - K * YM - 8]);
      // the fixed launch speed, in the corner
      out.push(tx("lab", W - 14, 22, it("v") + sub("0") + " = " + t.num(V0, 0) + " m/s", "end"));
      boxes.push(box(W - 14, 22, 70, "end"));
      // the path at 90 degrees - theta, faint, then the path at theta
      var L = launch(v.th), L2 = launch(90 - v.th), two = Math.abs(v.th - 45) > TOL;
      var p1 = curve(L), p2 = curve(L2), xr = OX + K * L.R, xm = OX + K * L.R / 2, ym = OY - K * L.H;
      var ym2 = OY - K * L2.H;
      if (two) { out.push(line("alt", p2)); addPath(p2); }
      out.push(line("path", p1)); addPath(p1);
      // the greatest height: a dashed line down from the top
      if (K * L.H > 3) { out.push(ln("ref", xm, ym, xm, OY)); segs.push([xm, ym, xm, OY]); }
      // the launch velocity and the arc of theta
      var rad = v.th * Math.PI / 180, ux = Math.cos(rad), uy = -Math.sin(rad), hx = OX + AV * ux, hy = OY + AV * uy;
      var bx = OX + (AV - 9) * ux, by = OY + (AV - 9) * uy, w = 3.4;
      out.push(ln("line", OX, OY, bx, by, ' style="stroke-width:2"'));
      out.push(poly("fill-ink", [[hx, hy], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]));
      segs.push([OX, OY, hx, hy]);
      out.push('<path class="muted" d="M ' + f(OX + AR) + " " + f(OY) + " A " + AR + " " + AR + " 0 0 0 " +
        f(OX + AR * ux) + " " + f(OY + AR * uy) + '"/>');
      for (k = 0; k < 12; k++) {
        var a1 = rad * k / 12, a2 = rad * (k + 1) / 12;
        segs.push([OX + AR * Math.cos(a1), OY - AR * Math.sin(a1), OX + AR * Math.cos(a2), OY - AR * Math.sin(a2)]);
      }
      out.push(circ("dot", OX, OY, 2.5), circ("dot", xr, OY, 3));
      // the labels, theta first: inside the angle where it fits, else beside the arrow
      var cands = [];
      var hb = rad / 2;
      for (i = 0; i < 6; i++) cands.push([OX + Math.cos(hb) * (AR + 9 + 6 * i), OY - Math.sin(hb) * (AR + 9 + 6 * i) + 4, "middle"]);
      [12, 20, 28].forEach(function (g) {
        var a = rad + g * Math.PI / 180;
        if (a < Math.PI / 2 + 0.3) [8, 16, 24].forEach(function (e) {
          cands.push([OX + Math.cos(a) * (AR + e), OY - Math.sin(a) * (AR + e) + 4, "middle"]);
        });
      });
      place(cands, 8, it("θ"), "lab");
      // the launch speed beside the head of its arrow
      cands = [];
      [8, 14, 20].forEach(function (d) {
        cands.push([hx + uy * d, hy - ux * d + 4, "end"], [hx + ux * d, hy + uy * d + 4, ux > 0.5 ? "start" : "middle"]);
        cands.push([hx - uy * d, hy + ux * d + 4, "start"]);
      });
      place(cands, 14, it("v") + sub("0"), "lab");
      // the angles of the paths, near their tops
      cands = [];
      [0, 8, 16].forEach(function (e) {
        cands.push([xm, ym - 7 - e, "middle"]);
        [12, 24, 36].forEach(function (d) { cands.push([xm + d, ym - 7 - e, "start"], [xm - d, ym - 7 - e, "end"]); });
      });
      if (L.H * K > 30) [14, 24].forEach(function (e) { cands.push([xm + 6, ym + e, "start"]); });
      place(cands, 24, t.num(v.th, 0) + "°", "lab a");
      if (two) {
        cands = [];
        var xm2 = OX + K * L2.R / 2;
        [0, 8, 16].forEach(function (e) {
          cands.push([xm2, ym2 - 7 - e, "middle"]);
          [12, 24, 36].forEach(function (d) { cands.push([xm2 + d, ym2 - 7 - e, "start"], [xm2 - d, ym2 - 7 - e, "end"]); });
        });
        if (L2.H * K > 30) [14, 24].forEach(function (e) { cands.push([xm2 - 6, ym2 + e, "end"]); });
        place(cands, 24, t.num(90 - v.th, 0) + "°", "lab");
      }
      // H beside its dashed line, R above the landing point
      if (K * L.H > 22) {
        cands = [];
        [0.5, 0.35, 0.65, 0.2].forEach(function (q) { cands.push([xm + 5, OY - K * L.H * q + 4, "start"], [xm - 5, OY - K * L.H * q + 4, "end"]); });
        place(cands, 8, it("H"), "lab");
      }
      cands = [];
      [0, 8, 16, 24].forEach(function (d) { cands.push([xr + 6 + d, OY - 6, "start"], [xr + 6 + d, OY - 16, "start"]); });
      place(cands, 8, it("R"), "lab");
      return out.join("");
    }
  };
})());
