/* S15, chapter 1, fig:fan-slope-weight (sec:fan-slopes). The block of the still figs/S15/s15-01-slope-weight.py,
   m = 2.0 kg, F_g = m g = 19.62 N with g = 9.81 m/s^2, on a board of fixed length that the reader tilts to the angle
   theta about its foot, with the coefficient of static friction mu_s. The parts of the weight are
   F_par = F_g sin theta down the slope and F_perp = F_g cos theta into it (eq:fan-slope-parts), and F_N = F_perp
   (eq:fan-normal). At rest, static friction equals F_par up the slope; its limit is mu_s F_N. So the block rests
   while tan theta <= mu_s and slips when tan theta > mu_s (eq:fan-slip). The text gives no coefficient of kinetic
   friction, so a block that slips on a rough board has no friction arrow and no acceleration: the figure shows the
   limit mu_s F_N as a dashed arrow, shorter than F_par, or short lines behind the block when the limit is too short
   to reach out of it. With mu_s = 0 the board is smooth and a = g sin theta (eq:fan-smooth).
   Left, as panel (a) of the still: the board as a wedge with theta at its foot, the block on it, and from its centre
   the forces on it, to one scale: the weight, the normal force and static friction. Right, as panel (b): the weight
   on a dot, to a larger scale, with its two parts dashed and theta between the weight and the part into the slope.
   The start values, 30 degrees, are the still (F_par = 9.81 N, F_perp = 16.99 N); mu_s = 0.35 is ex:fan-slip, so at
   the start the block slips. Each label of the left panel takes the first free place from a short list. */
phbFigure("fan-slope", (function () {
  var G = 9.81, M = 2.0, FG = M * G, TOL = 1e-9;
  var W = 560, H = 310;
  var X0 = 30, Y0 = 205, S = 250, AT = 0.55, BW = 30, BH = 20, K = 90 / FG, AR = 40;   // panel (a), px per newton K
  var BX = 440, BY = 52, K2 = 120 / FG, AR2 = 30;                                       // panel (b)
  var NAMES = {
    rest: ["the block rests", "khối vật đứng yên"],
    edge: ["the block is about to slip", "khối vật sắp trượt"],
    slip: ["the block slips", "khối vật trượt"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, ps, extra) {
    return '<polygon class="' + c + '" points="' + ps.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  // an arrow: a solid ink force, a dashed accent part, or a grey dashed limit
  function arrow(kind, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(8, n), w = 3.4, bx = x2 - ux * h, by = y2 - uy * h;
    var head = [[x2, y2], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]];
    if (kind === "part") return ln("path", x1, y1, bx, by, ' style="stroke-dasharray:5 3"') + poly("fill-a", head);
    if (kind === "limit") return ln("line", x1, y1, bx, by, ' style="stroke-dasharray:4 3;stroke-width:1.4"') + poly("fill-ink", head);
    return ln("line", x1, y1, bx, by, ' style="stroke-width:1.9"') + poly("fill-ink", head);
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function box(x, y, w, a) {
    var x0 = a === "end" ? x - w : a === "middle" ? x - w / 2 : x;
    return [x0 - 1, y - 10, x0 + w + 1, y + 4];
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
    if (Math.abs(s) < 1e-12) s = 0;
    return [c, s];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cs = trig(v.th), c = cs[0], s = cs[1], mu = v.mus, Fpar = FG * s, Fperp = FG * c, tan = s / c, say;
      if (v.th <= TOL) say = "flat";
      else if (mu <= TOL) say = "smooth";
      else if (tan < mu - TOL) say = "rest";
      else if (tan <= mu + TOL) say = "edge";
      else say = "slip";
      var holds = say === "flat" || say === "rest" || say === "edge";
      return { th: v.th, mus: mu, tan: tan, Fg: FG, Fpar: Fpar, Fperp: Fperp, FN: Fperp, lim: mu * Fperp,
        ts: Math.atan(mu) * 180 / Math.PI, Fs: holds ? Fpar : null, a: say === "smooth" ? G * s : null, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, i, rad = v.th * Math.PI / 180, c = Math.cos(rad), s = Math.sin(rad), segs = [], boxes = [];
      var ux = c, uy = -s, nx = -s, ny = -c;                 // up the slope, and out of it, in px directions
      var tx0 = X0 + S * c, ty0 = Y0 - S * s, moves = m.say === "slip" || m.say === "smooth";
      function place(cands, w, str, cls) {
        for (var i = 0; i < cands.length; i++) {
          var p = cands[i], b = box(p[0], p[1], w, p[2]), ok = true, j;
          if (b[0] < 2 || b[2] > W - 2 || b[1] < 2 || b[3] > H - 2) continue;
          for (j = 0; j < boxes.length && ok; j++) if (meets(b, boxes[j])) ok = false;
          for (j = 0; j < segs.length && ok; j++) if (cuts(b, segs[j])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(cls, p[0], p[1], str, p[2])); return; }
        }
      }
      // (a) the floor, the wedge of the board and the angle at its foot
      out.push(ln("line", 6, Y0, 296, Y0));
      for (k = 0; k < 24; k++) out.push(ln("tick", 12 + 12 * k, Y0, 6 + 12 * k, Y0 + 6));
      segs.push([6, Y0, 296, Y0], [X0, Y0, tx0, ty0], [tx0, Y0, tx0, ty0]);
      if (v.th > TOL) {
        out.push(poly("ground", [[X0, Y0], [tx0, Y0], [tx0, ty0]]));
        out.push('<path class="muted" d="M ' + f(X0 + AR) + " " + f(Y0) + " A " + AR + " " + AR + " 0 0 0 " +
          f(X0 + AR * c) + " " + f(Y0 - AR * s) + '"/>');
        for (k = 0; k < 8; k++) {
          var a1 = rad * k / 8, a2 = rad * (k + 1) / 8;
          segs.push([X0 + AR * Math.cos(a1), Y0 - AR * Math.sin(a1), X0 + AR * Math.cos(a2), Y0 - AR * Math.sin(a2)]);
        }
      } else out.push(ln("line", X0, Y0 - 1, tx0, Y0 - 1, ' style="stroke-width:2.5"'));
      // the block, its base at AT of the way up the board
      var bx = X0 + AT * S * ux, by = Y0 + AT * S * uy;
      var c0 = [bx - BW / 2 * ux, by - BW / 2 * uy], c1 = [bx + BW / 2 * ux, by + BW / 2 * uy];
      var c2 = [c1[0] + BH * nx, c1[1] + BH * ny], c3 = [c0[0] + BH * nx, c0[1] + BH * ny];
      out.push(poly("body", [c0, c1, c2, c3], ' style="stroke-width:1.3"'));
      segs.push([c0[0], c0[1], c1[0], c1[1]], [c1[0], c1[1], c2[0], c2[1]], [c2[0], c2[1], c3[0], c3[1]], [c3[0], c3[1], c0[0], c0[1]]);
      if (m.say === "smooth" || (moves && m.lim * K <= BW / 2 + 8)) {   // short lines behind the upper end of the block: it slides down
        for (k = 0; k < 2; k++) {
          var q = BH * (0.3 + 0.4 * k), sx = c1[0] + 5 * ux + q * nx, sy = c1[1] + 5 * uy + q * ny;
          out.push(ln("muted", sx, sy, sx + 22 * ux, sy + 22 * uy));
          segs.push([sx, sy, sx + 22 * ux, sy + 22 * uy]);
        }
      }
      // the forces from the centre of the block, to one scale
      var cx = bx + BH / 2 * nx, cy = by + BH / 2 * ny;
      var gx = cx, gy = cy + K * FG, nnx = cx + K * m.FN * nx, nny = cy + K * m.FN * ny;
      out.push(arrow("force", cx, cy, gx, gy), arrow("force", cx, cy, nnx, nny));
      segs.push([cx, cy, gx, gy], [cx, cy, nnx, nny]);
      var fx = null, fy = null, lx = null, ly = null;
      if (m.Fs !== null && m.Fs * K > 0.5) {
        fx = cx + K * m.Fs * ux; fy = cy + K * m.Fs * uy;
        out.push(arrow("force", cx, cy, fx, fy)); segs.push([cx, cy, fx, fy]);
      } else if (m.say === "slip" && m.lim * K > BW / 2 + 8) {   // a limit shorter than this would hide in the block
        lx = cx + K * m.lim * ux; ly = cy + K * m.lim * uy;
        out.push(arrow("limit", cx, cy, lx, ly)); segs.push([cx, cy, lx, ly]);
      }
      out.push('<circle class="dot" cx="' + f(cx) + '" cy="' + f(cy) + '" r="2"/>');
      // the state, top left
      var state = m.say === "edge" ? "edge" : moves ? "slip" : "rest";
      out.push(tx(moves ? "lab a" : "lab", 14, 20, NAMES[state][vi]));
      boxes.push(box(14, 20, 170, "start"));
      // the labels of the left panel: theta, then the forces
      var cands = [];
      if (v.th > TOL) {
        for (i = 0; i < 6; i++) cands.push([X0 + Math.cos(rad / 2) * (AR + 10 + 8 * i) + 2, Y0 - Math.sin(rad / 2) * (AR + 10 + 8 * i) + 4, "middle"]);
        [0, 12, 24].forEach(function (e) { cands.push([X0 + AR + 10 + e, Y0 - 6, "start"]); });
        // a narrow angle: above the board, past the end of the arc
        [6, 14, 22].forEach(function (e) { cands.push([X0 + (AR + e) * c, Y0 - (AR + e) * s - 8, "middle"]); });
        place(cands, 8, it("θ"), "lab");
      }
      function near(x, y, dx, dy, w, str, cls) {
        var n = Math.sqrt(dx * dx + dy * dy) || 1, ex = dx / n, ey = dy / n, cs = [];
        [10, 16, 24, 32, 40].forEach(function (d) {
          cs.push([x + ex * d, y + ey * d + 4, ex > 0.4 ? "start" : ex < -0.4 ? "end" : "middle"]);
          cs.push([x - ey * d, y + ex * d + 4, -ey > 0.4 ? "start" : -ey < -0.4 ? "end" : "middle"]);
          cs.push([x + ey * d, y - ex * d + 4, ey > 0.4 ? "start" : ey < -0.4 ? "end" : "middle"]);
        });
        place(cs, w, str, cls);
      }
      near(gx, gy, 0, 1, 14, sym("F", "g"), "lab");
      near(nnx, nny, nx, ny, 16, sym("F", "N"), "lab");
      if (fx !== null) near(fx, fy, ux, uy, 14, sym("F", "s"), "lab");
      if (lx !== null) near(lx, ly, ux, uy, 30, sym("μ", "s") + sym("F", "N"), "lab");
      // (b) the weight on a dot, to a larger scale, with its two parts dashed
      var wy = BY + K2 * FG;
      var px = BX - K2 * m.Fpar * c, py = BY + K2 * m.Fpar * s;      // down the slope
      var qx = BX + K2 * m.Fperp * s, qy = BY + K2 * m.Fperp * c;    // into the slope
      if (m.Fpar * K2 > 0.5) out.push(ln("muted", px, py, BX, wy, ' style="stroke-dasharray:1.5 2.5"'), ln("muted", qx, qy, BX, wy, ' style="stroke-dasharray:1.5 2.5"'));
      out.push(arrow("force", BX, BY, BX, wy));
      if (m.Fpar * K2 > 0.5) out.push(arrow("part", BX, BY, px, py));
      out.push(arrow("part", BX, BY, qx, qy));
      out.push('<circle class="dot" cx="' + BX + '" cy="' + BY + '" r="2.2"/>');
      out.push(tx("lab", BX - 7, wy + 14, sym("F", "g"), "end"));
      if (m.Fpar * K2 > 6) out.push(tx("lab a", px - 7, py + 6, sym("F", "∥"), "end"));
      out.push(tx("lab a", qx + 7, qy + 8, sym("F", "⊥")));
      if (v.th > TOL) {
        // theta between the weight (straight down) and the part into the slope; a narrow angle gets a wider arc, so
        // that theta fits between the two arrows, and below 6 degrees theta goes left of the weight, by its arc
        var hb = rad / 2, r2 = v.th < 20 ? Math.min(90, Math.max(AR2, 7 / Math.sin(hb))) : AR2;
        out.push('<path class="muted" d="M ' + f(BX) + " " + f(BY + r2) + " A " + f(r2) + " " + f(r2) + " 0 0 0 " +
          f(BX + r2 * s) + " " + f(BY + r2 * c) + '"/>');
        if (2 * (r2 + 11) * Math.sin(hb) >= 10) out.push(tx("lab", BX + (r2 + 11) * Math.sin(hb), BY + (r2 + 11) * Math.cos(hb) + 4, it("θ"), "middle"));
        else out.push(tx("lab", BX - 6, BY + r2 + 4, it("θ"), "end"));
      }
      out.push(tx("lab", W - 12, H - 12, it("m") + " = " + t.num(M, 1) + " kg, " + sym("F", "g") + " = " + t.num(FG, 2) + " N", "end"));
      return out.join("");
    }
  };
})());
