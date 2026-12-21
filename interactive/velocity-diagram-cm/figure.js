/* M1, chapter 7, fig:velocity-diagram-cm. Body 1 hits body 2 at rest with the velocity v (taken as 1) along x, in an
   elastic collision; q = m1/m2. The centre of mass moves at v_cm = q/(1 + q), and in its frame body 1 keeps the speed
   r = 1/(1 + q) and turns by theta'. So the tip P of v_1f lies on the circle of radius r about C = (v_cm, 0), at
   P = C + r (cos theta', sin theta'), and the lab angle is theta_1 = atan2(P_y, P_x), as diagram() of
   figs/M1/m1-07-velocity-diagram-cm.py. For q > 1, O lies outside the circle, and theta_1 is at most theta_max, with
   sin theta_max = 1/q (eq:max-scattering-angle); the dashed line goes on from the point where the line from O at
   theta_max touches the circle. 160 px for v. */
phbFigure("velocity-diagram-cm", (function () {
  var S = 160, W = 360, H = 206, OX = 140, OY = 160, RAD = Math.PI / 180;
  function X(x) { return OX + S * x; }
  function Y(y) { return OY - S * y; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function sym(s, i, bold) {
    return '<tspan class="it"' + (bold ? ' font-weight="700"' : "") + ">" + s + '</tspan><tspan class="sub" dy="3">' + i +
      "</tspan>";
  }
  // the distance from the point (x, y) to the segment from (x1, y1) to (x2, y2)
  function dseg(x, y, x1, y1, x2, y2) {
    var dx = x2 - x1, dy = y2 - y1, n = dx * dx + dy * dy, k = n > 0 ? ((x - x1) * dx + (y - y1) * dy) / n : 0;
    k = Math.max(0, Math.min(1, k));
    return Math.hypot(x - x1 - k * dx, y - y1 - k * dy);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cm = v.q / (1 + v.q), r = 1 / (1 + v.q), t = v.thp * RAD;
      var px = cm + r * Math.cos(t), py = r * Math.sin(t);
      return { cm: cm, r: r, px: px, py: py, th1: Math.atan2(py, px) / RAD, s: Math.hypot(px, py),
        thmax: v.q > 1 ? Math.asin(1 / v.q) / RAD : 180,
        say: Math.hypot(px, py) < 1e-9 ? "stops" : Math.abs(v.q - 1) < 1e-9 ? "equal" : v.q < 1 ? "any" : "max" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var cx = X(m.cm), rr = S * m.r, px = X(m.px), py = Y(m.py), lp = Math.hypot(px - OX, py - OY);
      // the first direction, the circle (the half with theta' from 0 to 180 degrees) and the tangent for q > 1
      out.push(ln("ref", 8, OY, W - 8, OY));
      out.push('<path class="line" d="M ' + f(cx + rr) + " " + OY + " A " + f(rr) + " " + f(rr) + " 0 0 0 " + f(cx - rr) +
        " " + OY + '"/>');
      if (v.q > 1) {
        var tm = m.thmax * RAD, tl = Math.sqrt(m.cm * m.cm - m.r * m.r) * S;
        out.push(ln("ref", OX + tl * Math.cos(tm), OY - tl * Math.sin(tm), OX + 1.25 * tl * Math.cos(tm),
          OY - 1.25 * tl * Math.sin(tm)));
      }
      // v_cm from O to C, the turn theta' about C, and v_1f (none when body 1 stops)
      out.push(arrow("vel", OX, OY, cx, OY));
      if (rr >= 2) out.push(arrow("vel", cx, OY, px, py));
      if (lp >= 2) out.push(arrow("force", OX, OY, px, py));
      // the labels of the arrows: v_1f on the side away from C, v_1f' on the side away from O. When the triangle O C P
      // is flat, both go over the line, each over its own part; when it is thin, v_1f' goes past the tip P.
      var hp = OY - py, flat = Math.abs(hp) < 6, thin = !flat && hp < 40, boxes = [[OX - 9, OY + 10], [cx + 9, OY + 10],
        [(OX + cx) / 2, OY + 26]];
      function side(x1, y1, x2, y2, k, d, awayx, awayy) {
        var n = Math.hypot(x2 - x1, y2 - y1), nx = (y2 - y1) / n, ny = -(x2 - x1) / n;
        var mx = x1 + k * (x2 - x1), my = y1 + k * (y2 - y1);
        if (nx * (awayx - mx) + ny * (awayy - my) > 0) { nx = -nx; ny = -ny; }
        return [mx + d * nx, my + d * ny];
      }
      var lab = [], l1 = null, l2 = null;
      if (flat) {
        l1 = [v.thp < 90 ? (OX + cx) / 2 : OX + 0.75 * (px - OX), OY - 11];
        l2 = [(cx + px) / 2, OY - 11];
      } else {
        l1 = side(OX, OY, px, py, v.q > 1 ? 0.4 : thin ? 0.5 : 0.6, 11, cx, OY);
        l2 = thin ? [px + 15 * (px - cx) / rr, py + 15 * (py - OY) / rr] : side(cx, OY, px, py, 0.5, 11, OX, OY);
      }
      if (rr >= 2) lab.push([l2, "lab", sym("v", "1f", true) + '<tspan dy="-3">′</tspan>']);
      if (lp >= 2) lab.push([l1, "lab a", sym("v", "1f", true)]);
      lab.forEach(function (l) { boxes.push(l[0]); out.push(tx(l[1], l[0][0], l[0][1] + 4, l[2])); });
      // the angles: the arcs, and their names where they are clear of the other names, of the arrows and of the dots
      function clear(x, y) {
        for (var i = 0; i < boxes.length; i++) if (Math.abs(boxes[i][0] - x) < 20 && Math.abs(boxes[i][1] - y) < 13) return false;
        return dseg(x, y, OX, OY, px, py) > 8 && dseg(x, y, cx, OY, px, py) > 8 && Math.abs(y - OY) > 7 &&
          Math.hypot(x - cx, y - OY) > 9 && Math.hypot(x - OX, y - OY) > 9;
      }
      function angle(x0, a, r, name) {
        if (a < 8 || r < 6) return;
        var e = a * RAD;
        out.push('<path class="muted" d="M ' + f(x0 + r) + " " + OY + " A " + f(r) + " " + f(r) + " 0 0 0 " +
          f(x0 + r * Math.cos(e)) + " " + f(OY - r * Math.sin(e)) + '"/>');
        var mid = a / 2 * RAD, lx = x0 + (r + 9) * Math.cos(mid), ly = OY - (r + 9) * Math.sin(mid);
        if (clear(lx, ly)) { boxes.push([lx, ly]); out.push(tx("lab", lx, ly + 4, name)); }
      }
      var oc = cx - OX;
      if (!flat) angle(OX, m.th1, Math.min(24, oc - 12), sym("θ", "1"));
      angle(cx, v.thp, Math.min(16, 0.4 * rr, 0.4 * oc), '<tspan class="it">θ</tspan>′');
      out.push(circ("dot", OX, OY, 2.4), circ("dot", cx, OY, 2.4));
      if (lp >= 2) out.push(circ("dot-a", px, py, 3));
      out.push(tx("lab", OX - 4, OY + 14, "O", "end"), tx("lab", cx + 4, OY + 14, "C", "start"));
      out.push(tx("lab", (OX + cx) / 2, OY + 30, sym("v", "cm", true)));
      return out.join("");
    },
  };
})());
