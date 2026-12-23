/* S14, chapter 5, fig:tdm-boat (sec:tdm-relative, ex:tdm-boat). A boat crosses a river 60 m wide, as in the still
   figs/S14/s14-05-boat.py. The reader sets the speed of the boat relative to the water, the speed of the current and
   the angle by which the boat points up the river, away from straight across. With x along the river (with the
   current) and y straight across, v_BR = (-v_b sin th, v_b cos th), v_RG = (v_c, 0) and v_BG = v_BR + v_RG. The time to
   cross is 60 m / v_y, and the drift down the river is v_x times this time (negative: up the river).
   (a) The river from above, to scale: 1 to 3 px per metre, less when the drift needs the room. The boat on the
   lower bank points along the dashed line; the accent line is its path over the ground, to the accent landing
   point. Dimension lines give the width and the drift; the open arrow in the water is the current.
   (b) The velocities head to tail, 32 px per m/s: v_BR, then v_RG from its head, and the accent sum v_BG. */
phbFigure("tdm-river", (function () {
  var W = 600, H = 262, RW = 60, XL = 50, XR = 330, BX = 150, U = 32, CY = 128, PX = 352, PW = 240, PB = 226;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function poly(c, p, extra) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function arrow(p, q, acc) {
    var dx = q[0] - p[0], dy = q[1] - p[1], n = Math.sqrt(dx * dx + dy * dy), hd = 8;
    if (n < 0.5) return "";
    var ux = dx / n, uy = dy / n, h = Math.min(hd, n), bx = q[0] - ux * h, by = q[1] - uy * h, w = hd * 0.38;
    return ln(acc ? "path" : "line", p[0], p[1], bx, by) +
      poly(acc ? "fill-a" : "fill-ink", [q, [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  function vname(s) { return '<tspan style="font-weight:700">v</tspan><tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  // a label beside the middle of the arrow p to q, on the side away from the point c, w px wide; while it
  // overlaps a label placed before (the boxes in the list done), it moves 13 px further out
  function label(p, q, c, s, w, acc, done) {
    var mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2, dx = q[0] - p[0], dy = q[1] - p[1];
    var n = Math.sqrt(dx * dx + dy * dy);
    if (n < 0.5) return "";
    var nx = -dy / n, ny = dx / n;
    if ((mx - c[0]) * nx + (my - c[1]) * ny < 0) { nx = -nx; ny = -ny; }
    var anchor = nx > 0.35 ? "start" : nx < -0.35 ? "end" : "middle";
    var x = mx + nx * 9, y = my + ny * 9 + 4, k, b;
    // keep the box clear of the slope of the arrow
    if (anchor === "middle") y += (ny > 0 ? 0 : -4) + (ny > 0 ? 1 : -1) * (w / 2) * Math.min(Math.abs(dy / (dx || 1e-9)), 3);
    else x += (nx > 0 ? 1 : -1) * 6.5 * Math.min(Math.abs(dx / (dy || 1e-9)), 3);
    for (k = 0; k < 6; k++) {
      b = [anchor === "start" ? x : anchor === "end" ? x - w : x - w / 2, y - 10];
      if (!done.some(function (e) { return b[0] < e[0] + e[2] && e[0] < b[0] + w && b[1] < e[1] + 13 && e[1] < b[1] + 13; })) break;
      x += nx * 13; y += ny * 13;
    }
    done.push([b[0], b[1], w]);
    return tx(acc ? "lab a" : "lab", x, y, s, anchor);
  }
  function near(a, b) { return Math.abs(a - b) < 1e-6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = v.th * Math.PI / 180, vx = v.vc - v.vb * Math.sin(th), vy = v.vb * Math.cos(th);
      var t = RW / vy, d = vx * t, d0 = Math.round(RW * v.vc / v.vb), say;
      if (near(v.vb, 3) && near(v.vc, 2) && v.th < 1e-9) say = "example";
      else if (v.vc < 1e-9) say = "still";
      else if (v.th < 1e-9) say = "straight";
      else if (Math.abs(d) < 1) say = "across";
      else if (d < 0) say = "upstream";
      else if (v.vb <= v.vc + 1e-9) say = d < d0 ? "too-weak" : "too-far";
      else say = "less-drift";
      return { t: t, d: d, d0: d0, up: Math.round(-d), vg: Math.sqrt(vx * vx + vy * vy), vx: vx, vy: vy, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var th = v.th * Math.PI / 180, d = m.d;
      // (a) the scale: at most 3 px per metre, less when the drift needs the room, but never under 1 px per metre
      var K = Math.max(1, Math.min(3, (XR - 12 - BX) / Math.max(d, 1), (BX - XL - 12) / Math.max(-d, 1)));
      var wy = RW * K, y0 = CY + wy / 2, y1 = CY - wy / 2, xl = BX + d * K;
      out.push(rect("fill-grid", XL, y1, XR - XL, wy), ln("line", XL, y0, XR, y0), ln("line", XL, y1, XR, y1));
      // the heading of the boat, dashed, to the other bank or to the end of the picture
      var hx = BX - Math.tan(th) * wy;
      out.push(ln("ref", BX, y0, Math.max(XL, hx), hx < XL ? y0 - (BX - XL) / Math.tan(th) : y1));
      // the path over the ground; when the landing point is off the picture the path ends in an arrow at the edge
      var xe = Math.min(XR - 4, Math.max(XL + 4, xl)), cut = Math.abs(xe - xl) > 1e-6;
      var ye = cut ? y0 + (xe - BX) / (xl - BX) * (y1 - y0) : y1;
      if (cut) out.push(arrow([BX, y0], [xe, ye], 1));
      else out.push(ln("path", BX, y0, xl, y1), circ("dot-a", xl, y1, 3.5));
      // the boat, pointing along its heading
      var ux = -Math.sin(th), uy = -Math.cos(th), px = -uy, py = ux;
      out.push(poly("fill-a", [[BX + ux * 18, y0 + uy * 18], [BX + ux * 7 + px * 6, y0 + uy * 7 + py * 6],
        [BX - ux * 9 + px * 6, y0 - uy * 9 + py * 6], [BX - ux * 9 - px * 6, y0 - uy * 9 - py * 6],
        [BX + ux * 7 - px * 6, y0 + uy * 7 - py * 6]], ' style="fill-opacity:.6"'));
      if (v.th > 1e-9) out.push(tx("lab", BX - 6, y0 + 16, t.num(v.th, 0) + "°", "middle"));
      // the width, left of the river, and the drift, above it
      out.push(ln("tick", XL - 10, y0, XL - 10, y1), ln("tick", XL - 14, y0, XL - 6, y0), ln("tick", XL - 14, y1, XL - 6, y1));
      out.push(tx("lab", XL - 14, CY + 4, t.num(RW, 0) + " m", "end"));
      if (Math.abs(d) >= 0.5) {
        out.push(ln("tick", BX, y1 - 12, xe, y1 - 12), ln("tick", BX, y1 - 17, BX, y1 - 7));
        if (!cut) out.push(ln("tick", xl, y1 - 17, xl, y1 - 7));
        var dl = t.num(Math.abs(d), 0) + " m " + (d > 0 ? (vi ? "xuôi dòng" : "down the river") : (vi ? "ngược dòng" : "up the river"));
        out.push(tx("lab", Math.min(XR - 60, Math.max(XL + 40, (BX + xe) / 2)), y1 - 20, dl, "middle"));
      }
      // the current, an open arrow in the water near the lower right corner
      if (v.vc > 1e-9) {
        var cl = 16 + 8 * v.vc, cx = XR - 16 - cl, cy = y0 - 14;
        out.push(poly("body", [[cx, cy - 3], [cx + cl - 8, cy - 3], [cx + cl - 8, cy - 7], [cx + cl, cy], [cx + cl - 8, cy + 7],
          [cx + cl - 8, cy + 3], [cx, cy + 3]], ' style="stroke-width:1"'));
        out.push(tx("lab", XR, y0 + 16, (vi ? "dòng chảy, " : "current, ") + t.num(v.vc, 1) + " m/s", "end"));
      }
      // (b) the velocities head to tail
      var br = [-v.vb * Math.sin(th), v.vb * Math.cos(th)], bg = [m.vx, m.vy];
      var xs = [0, br[0], bg[0]], xmin = Math.min.apply(null, xs), xmax = Math.max.apply(null, xs);
      var ox = PX + PW / 2 - U * (xmin + xmax) / 2, oy = Math.min(PB, 150 + U * m.vy / 2);
      function P(q) { return [ox + U * q[0], oy - U * q[1]]; }
      var o = P([0, 0]), a = P(br), s = P(bg), c = [(o[0] + a[0] + s[0]) / 3, (o[1] + a[1] + s[1]) / 3];
      out.push(arrow(o, s, 1), arrow(o, a, 0), arrow(a, s, 0));
      var done = [[PX + PW / 2 - 12, H - 16, 24]];
      if (v.vc > 1e-9) out.push(label(a, s, [a[0], a[1] + 1], vname("RG") + ", " + t.num(v.vc, 1) + " m/s", 70, 0, done));
      out.push(label(o, a, c, vname("BR") + ", " + t.num(v.vb, 1) + " m/s", 70, 0, done));
      out.push(label(o, s, a, vname("BG") + ", " + t.num(m.vg, 2) + " m/s", 78, 1, done));
      out.push(tx("lab", (XL + XR) / 2, H - 6, "(a)", "middle"), tx("lab", PX + PW / 2, H - 6, "(b)", "middle"));
      return out.join("");
    }
  };
})());
