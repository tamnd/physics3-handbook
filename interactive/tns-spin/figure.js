/* F4, chapter 12, fig:tns-spin. The phone seen face on, its long edge across, 147.6 mm by 71.6 mm drawn to 1355 px
   per metre, spun at omega = 10 rad/s about an axis in its face at the angle a from the long edge. L = I omega has the
   components I1 omega cos a and I2 omega sin a, with the principal moments I1 = 7.39e-5 kg m^2 (long edge) and
   I2 = 3.11e-4 kg m^2 (short edge) of a box of 171 g, 7.8 mm thick. omega is drawn 110 px long, L in the accent to
   48 000 px per kg m^2/s, and the arc between them is marked with the angle. At the start, a = 25.9 degrees, it is
   panel (b) of figs/F4/f4-12-spin.py: L at 63.9 degrees, 38.0 degrees off the spin. */
phbFigure("tns-spin", (function () {
  var W = 360, H = 250, OX = 150, OY = 190, S = 1355, KW = 110, KL = 48000, WS = 10;
  var M = 0.171, A = 0.1476, B = 0.0716, C = 0.0078, I1 = M * (B * B + C * C) / 12, I2 = M * (A * A + C * C) / 12;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, head, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(7, n), w = 3.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + head + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function c0(x) { return Math.abs(x) < 1e-12 ? 0 : x; }
  function spin(deg) {
    var t = deg * Math.PI / 180;
    return [c0(I1 * WS * Math.cos(t)), c0(I2 * WS * Math.sin(t))];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.max(0, Math.min(90, Number(v.a))), L = spin(a), d = Math.atan2(L[1], L[0]) * 180 / Math.PI;
      return { dir: d, gap: d - a, say: a === 0 || a === 90 ? "edge" : "between" };
    },
    draw: function (v, m, tr) {
      var vi = tr.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = Math.max(0, Math.min(90, Number(v.a))), t = a * Math.PI / 180, d = m.dir * Math.PI / 180;
      var pw = S * A, ph = S * B, L = spin(a), Ln = Math.sqrt(L[0] * L[0] + L[1] * L[1]);
      out.push('<rect class="body" x="' + f(OX - pw / 2) + '" y="' + f(OY - ph / 2) + '" width="' + f(pw) +
        '" height="' + f(ph) + '" rx="12"/>');
      out.push('<rect class="fill-grid" x="' + f(OX - pw / 2 + 6) + '" y="' + f(OY - ph / 2 + 6) + '" width="' +
        f(pw - 12) + '" height="' + f(ph - 12) + '" rx="8"/>');
      out.push(ln("ref", OX, OY, OX + pw / 2 + 40, OY));
      out.push(tx("num", OX + pw / 2 + 44, OY + 4, vi ? "cạnh dài" : "long edge", "start"));
      var wx = OX + KW * Math.cos(t), wy = OY - KW * Math.sin(t);
      var lx = OX + KL * L[0], ly = OY - KL * L[1];
      out.push(arrow("vel", "fill-ink head", OX, OY, wx, wy));
      out.push(arrow("force", "fill-a head", OX, OY, lx, ly));
      out.push(tx("lab vel", wx + 13 * Math.sin(t), wy + 13 * Math.cos(t) + 4, "ω"));
      out.push(tx("lab vel", lx - 12 * Math.sin(d), ly - 12 * Math.cos(d) + 4, "L"));
      if (m.gap > 0.5) {
        var r = 34, pts = [], k, u;
        for (k = 0; k <= 24; k++) {
          u = t + (d - t) * k / 24;
          pts.push(f(OX + r * Math.cos(u)) + "," + f(OY - r * Math.sin(u)));
        }
        out.push('<polyline class="muted" points="' + pts.join(" ") + '"/>');
        // the number at the middle of the arc, moved in or out so that it keeps off the top edge of the phone
        u = (t + d) / 2;
        var rl = [56, 46, 68, 78].filter(function (q) {
          return Math.abs(q * Math.sin(u) - ph / 2) >= 10;
        })[0];
        out.push(tx("lab", OX + rl * Math.cos(u), OY - rl * Math.sin(u) + 4, tr.num(m.gap, 1) + "°"));
      }
      out.push(tx("lab", 10, 18, (vi ? "độ lớn của L: " : "size of L: ") + tr.num(1000 * Ln, 2) +
        " × 10⁻³ kg m²/s", "start"));
      return out.join("");
    },
  };
})());
