/* S14, chapter 10, fig:frc-slope-tilts. The book of ex:frc-book-parts, m = 2.0 kg, F_g = m g = 19.62 N with
   g = 9.81 m/s^2, on a straight board of length L = 1.0 m whose top the reader lifts to the height h; the base is
   d = sqrt(L^2 - h^2). The parts of the weight are F_par = F_g h / L down the slope and F_perp = F_g d / L into it
   (eq:frc-parts). At rest the normal force is F_perp and static friction is F_par, up the slope; its limit is
   mu_s F_perp. So the book rests while h / d <= mu_s and slips when h / d > mu_s (eq:frc-slip): the slip comes at the
   height h = mu_s L / sqrt(1 + mu_s^2). No angles: the direction of the board is the unit vector (d, h) / L.
   Left, the scene of the still figs/S14/s14-10-slope-tilts.py: the slope as a wedge with its sides h and d, the
   block on it, and from its centre the weight and the two parts of the weight, all to one scale (K px for each
   newton), with dashed lines that complete the rectangle. Right, as the still figs/S14/s14-10-slip.py: F_par and
   the limit mu_s F_N against h, with the slip point and the values of the reader. The start values, h = 0.60 m,
   are panel (b) of the still and ex:frc-book-parts (d = 0.80 m, 11.8 N and 15.7 N); mu_s = 0.50 is the value of
   fig:frc-slip. */
phbFigure("frc-slope", (function () {
  var G = 9.81, M = 2.0, FG = M * G, L = 1.0, TOL = 1e-9;
  var W = 520, H = 270;
  var X0 = 24, Y0 = 186, S = 180;                   // the foot of the slope on the floor, and px for each metre
  var AT = 0.7, BW = 38, BH = 24, K = 64 / FG;      // the block: its middle along the slope, its size; px per newton
  var PX0 = 356, PX1 = 504, PY0 = 200, PY1 = 46, FM = 20;   // the graph: h from 0 to 1 m, force from 0 to 20 N
  var NAMES = {
    rests: ["the block rests", "khối vật đứng yên"],
    slides: ["the block slides", "khối vật trượt"],
    slip: ["slips", "trượt"],
    force: ["force (N)", "lực (N)"]
  };
  function PX(h) { return PX0 + (PX1 - PX0) * h; }
  function PY(F) { return PY0 - (PY0 - PY1) * F / FM; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function poly(c, ps, extra) {
    return '<polygon class="' + c + '" points="' + ps.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function arrow(c, x1, y1, x2, y2, extra) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(7, n), w = 3.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  function sym(s, i) {   // an italic symbol with a subscript
    return '<tspan class="it">' + s + '</tspan><tspan class="sub it" dy="3">' + i + '</tspan><tspan dy="-3"></tspan>';
  }
  function Fs(i) { return sym("F", i); }
  var WIDE = ' style="stroke-width:1.9"';
  var THIN = ' style="stroke-width:1.2"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = v.h, d = Math.sqrt(L * L - h * h), mu = v.mus, par = FG * h / L, perp = FG * d / L, hd = h / d;
      var hs = mu * L / Math.sqrt(1 + mu * mu), lim = mu * perp, say;
      if (h <= TOL) say = "level";
      else if (hd < mu - TOL) say = "rests";
      else if (hd <= mu + TOL) say = "edge";
      else say = "slips";
      return { h: h, d: d, hd: hd, mus: mu, Fg: FG, par: par, perp: perp, lim: lim, FN: perp,
        ff: say === "slips" ? null : par, hs: hs, ds: Math.sqrt(L * L - hs * hs), Fs: FG * hs / L, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, h = m.h, d = m.d, slips = m.say === "slips";
      var ux = d / L, uy = -h / L, nx = -h / L, ny = -d / L;     // up the slope, and out of it, in px directions
      var tx0 = X0 + S * d, ty0 = Y0 - S * h;                       // the top of the slope
      // the floor and the wedge with its height h and base d
      out.push(ln("line", 6, Y0, 236, Y0));
      for (k = 0; k < 19; k++) out.push(ln("tick", 12 + 12 * k, Y0, 6 + 12 * k, Y0 + 6));
      if (h > TOL) out.push(poly("ground", [[X0, Y0], [tx0, Y0], [tx0, ty0]]));
      if (h > 0.04) out.push(tx("lab", tx0 + 6, Y0 - 0.3 * S * h + 4, '<tspan class="it">h</tspan>', "start"));
      out.push(tx("lab", X0 + 0.3 * S * d, Y0 + 19, '<tspan class="it">d</tspan>'));
      // the block, its base at 0.7 of the way up the slope, as in the still
      var bx = X0 + AT * S * ux, by = Y0 + AT * S * uy;
      var c0 = [bx - BW / 2 * ux, by - BW / 2 * uy], c1 = [bx + BW / 2 * ux, by + BW / 2 * uy];
      out.push(poly("body", [c0, c1, [c1[0] + BH * nx, c1[1] + BH * ny], [c0[0] + BH * nx, c0[1] + BH * ny]],
        ' style="stroke-width:1.3"'));
      if (slips) {   // short lines behind the upper end of the block: it slides down
        for (k = 0; k < 2; k++) {
          var q = BH * (0.3 + 0.4 * k), sx = c1[0] + 5 * ux + q * nx, sy = c1[1] + 5 * uy + q * ny;
          out.push(ln("muted", sx, sy, sx + 24 * ux, sy + 24 * uy));
        }
      }
      // the weight from the centre, and its two parts, to one scale
      var cx = bx + BH / 2 * nx, cy = by + BH / 2 * ny;
      var gx = cx, gy = cy + K * FG;
      var px = cx - K * m.par * ux, py = cy - K * m.par * uy;      // down the slope
      var qx = cx - K * m.perp * nx, qy = cy - K * m.perp * ny;    // into the slope
      out.push(ln("ref", px, py, gx, gy), ln("ref", qx, qy, gx, gy));
      out.push(arrow("vel", cx, cy, px, py, THIN), arrow("vel", cx, cy, qx, qy, THIN));
      out.push(arrow("vel", cx, cy, gx, gy, WIDE));
      if (m.par * K > 6) out.push(tx("lab", px - 6, py + 4, Fs("∥"), "end"));
      // F_perp: right of its tip on a gentle slope; on a steeper one under the tip, or right of the side h
      if (h <= 0.5) out.push(tx("lab", qx + 7, qy + 8, Fs("⊥"), "start"));
      else if (qx + 16 < tx0 - 2) out.push(tx("lab", qx + 1, qy + 16, Fs("⊥"), "start"));
      else out.push(tx("lab", tx0 + 5, qy + 4, Fs("⊥"), "start"));
      out.push(tx("lab", gx + 5, gy + 12, Fs("g"), "start"));
      out.push(tx(slips ? "lab a" : "lab", 236, 22, slips ? NAMES.slides[vi] : NAMES.rests[vi], "end"));
      // the graph: F_par = F_g h / L and the limit mu_s F_N = mu_s F_g d / L against h
      for (k = 5; k <= FM; k += 5) out.push(ln("grid", PX0, PY(k), PX1, PY(k)));
      for (k = 0; k <= FM; k += 5) out.push(tx("num", PX0 - 5, PY(k) + 3.5, t.num(k, 0), "end"));
      for (k = 0; k <= 5; k++) {
        out.push(ln("tick", PX(k / 5), PY0, PX(k / 5), PY0 + 4), tx("num", PX(k / 5), PY0 + 15, t.num(k / 5, k % 5 ? 1 : 0)));
      }
      out.push('<rect class="fill-soft" x="' + f(PX(m.hs)) + '" y="' + f(PY1) + '" width="' + f(PX1 - PX(m.hs)) +
        '" height="' + f(PY0 - PY1) + '"/>');
      out.push(ln("axis", PX0, PY0, PX1, PY0), ln("axis", PX0, PY0, PX0, PY1 - 6));
      out.push(tx("lab", PX0 - 26, PY1 - 14, NAMES.force[vi], "start"));
      out.push(tx("lab", (PX0 + PX1) / 2, PY0 + 30, '<tspan class="it">h</tspan> (m)'));
      var lim = [], n = 60;
      for (k = 0; k <= n; k++) {
        var hk = L * (1 - (1 - k / n) * (1 - k / n));        // dense near h = L, where the curve drops
        lim.push(f(PX(hk)) + "," + f(PY(m.mus * FG * Math.sqrt(L * L - hk * hk) / L)));
      }
      out.push('<polyline class="path" points="' + lim.join(" ") + '"/>');
      out.push(ln("line", PX(0), PY(0), PX(1), PY(FG)));
      out.push(tx("lab", PX(0.92) + 5, PY(FG * 0.92) + 13, Fs("∥"), "start"));
      out.push(tx("lab a", PX(0.04), PY(m.mus * FG) + (m.mus * FG > 15 ? 17 : -7), sym("μ", "s") + Fs("N"), "start"));
      out.push(ln("ref", PX(m.hs), PY(m.Fs), PX(m.hs), PY0, ' style="stroke-dasharray:1.5 2.5"'));
      out.push('<circle class="dot" cx="' + f(PX(m.hs)) + '" cy="' + f(PY(m.Fs)) + '" r="2.4"/>');
      out.push(tx("num a", PX(m.hs) + 4, PY1 + 11, NAMES.slip[vi], "start"));
      out.push(ln("ref", PX(h), PY0, PX(h), Math.min(PY(m.par), PY(m.lim))));
      out.push('<circle class="dot-a" cx="' + f(PX(h)) + '" cy="' + f(PY(m.lim)) + '" r="3.4"/>');
      out.push('<circle class="dot" cx="' + f(PX(h)) + '" cy="' + f(PY(m.par)) + '" r="3.4"/>');
      return out.join("");
    }
  };
})());
