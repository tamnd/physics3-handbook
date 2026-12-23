/* S14, chapter 8, fig:trd-interactions (sec:trd-interactions). Three interactions, each with its two forces, as in
   the still figs/S14/s14-08-interactions.py. (a) A hand pushes a box with the push P: the accent arrow from the side
   of the box to the right is the push of the hand on the box, and the accent arrow from the hand to the left is the
   push of the box on the hand, 3.6 px per newton. (b) A bar magnet pulls an iron nail across the gap d. The pull is
   0.30 N (2 cm / d)^2, made-up values; 110 px per newton. The arrow on the magnet starts at its S end, and the
   arrow on the nail starts at its head, a little lower, so that both can be seen. (c) The Earth pulls an apple of
   mass m with its weight m g (g = 9.81 m/s^2), and the apple pulls the Earth up with the same force; 20 px per
   newton, and the Earth is not to scale. The two arrows of each pair carry the same number of small strokes. */
phbFigure("trd-pairs", (function () {
  var W = 600, H = 262, G = 9.81, KP = 3.6, KM = 110, KG = 20, GY = 170, YL = 250;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function poly(c, p) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"/>';
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  // an arrow from (x1, y1) to (x2, y2) with a full head
  function arrow(c, x1, y1, x2, y2, hd) {
    var dx = x2 - x1, dy = y2 - y1, n = Math.sqrt(dx * dx + dy * dy);
    if (n < 0.5) return "";
    var ux = dx / n, uy = dy / n, h = Math.min(hd, n), bx = x2 - ux * h, by = y2 - uy * h, w = hd * 0.4;
    return ln(c, x1, y1, bx, by) + poly(c + " head", [[x2, y2], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  // k small strokes across the middle of an arrow, the mark of its pair
  function marks(x1, y1, x2, y2, k) {
    var dx = x2 - x1, dy = y2 - y1, n = Math.sqrt(dx * dx + dy * dy), s = "", i;
    if (n < 14) return "";
    var ux = dx / n, uy = dy / n, cx = x1 + dx * 0.45, cy = y1 + dy * 0.45;
    for (i = 0; i < k; i++) {
      var o = (i - (k - 1) / 2) * 3.2, px = cx + ux * o, py = cy + uy * o;
      s += ln("force", px - uy * 4.5, py + ux * 4.5, px + uy * 4.5, py - ux * 4.5, ' style="stroke-width:1.1"');
    }
    return s;
  }
  function force(x1, y1, x2, y2, k) { return arrow("force", x1, y1, x2, y2, 7) + marks(x1, y1, x2, y2, k); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var fm = 0.3 * Math.pow(2 / v.d, 2), say;
      if (v.P < 1e-9) say = "none";
      else if (v.d > 4 - 1e-9) say = "far";
      else if (v.d < 1.5 + 1e-9) say = "near";
      else say = "base";
      return { Fh: v.P, Fm: fm, Fg: v.m * G, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function nn(x, d) { return t.num(x, d) + " N"; }
      // (a) the hand and the box, drawn a little apart
      var hy = 145, xb = 112, xh = 106, lp = KP * m.Fh;
      out.push(rect("ground", 10, GY, 180, 6), rect("body", xb, 116, 52, GY - 116));
      out.push(ln("line", 62, 90, 101, 139, ' style="stroke-width:5"'));
      out.push(rect("body", 97, 138, xh - 97, 14, ' rx="3"'));
      out.push(force(xb, hy, xb + lp, hy, 1), force(xh, hy, xh - lp, hy, 1));
      out.push(tx("lab", 140, 106, (vi ? "tay lên hộp, " : "hand on box, ") + nn(m.Fh, 0), "middle"));
      out.push(tx("lab", 12, 162, (vi ? "hộp lên tay, " : "box on hand, ") + nn(m.Fh, 0)));
      // (b) the magnet and the nail across the gap d, 16 px per centimetre
      var ms = 274, xn = ms + 16 * v.d, ym = 128, yn = 141, lm = KM * m.Fm;
      out.push(rect("ground", ms - 62, 122, 31, 24), rect("body", ms - 31, 122, 31, 24));
      out.push(tx("lab", ms - 46.5, 134, "N", "middle"), tx("lab", ms - 15.5, 134, "S", "middle"));
      // the nail: its head, its shaft and its point
      out.push(rect("ground", xn, yn - 6, 3, 12), poly("ground", [[xn + 3, yn - 1.6], [xn + 30, yn - 1.6], [xn + 38, yn],
        [xn + 30, yn + 1.6], [xn + 3, yn + 1.6]]));
      out.push(force(ms, ym, ms + lm, ym, 2), force(xn, yn, xn - lm, yn, 2));
      out.push(tx("lab", 300, 112, (vi ? "đinh lên nam châm, " : "nail on magnet, ") + nn(m.Fm, 2), "middle"));
      out.push(tx("lab", 300, 164, (vi ? "nam châm lên đinh, " : "magnet on nail, ") + nn(m.Fm, 2), "middle"));
      out.push(ln("ref", ms, 176, ms, 190), ln("ref", xn, 176, xn, 190));
      out.push(ln("tick", ms, 184, xn, 184));
      out.push(tx("num", (ms + xn) / 2, 202, "<tspan class=\"it\">d</tspan> = " + t.num(v.d, 1) + " cm", "middle"));
      // (c) the apple and the Earth, not to scale
      var ex = 452, ey = 192, ay = 58, lg = KG * m.Fg;
      out.push(circ("ground", ex, ey, 34));
      out.push(ln("line", ex + 1, ay - 7, ex + 3, ay - 12, ' style="stroke-width:1.2"'), circ("body", ex, ay, 7.5));
      out.push(force(ex, ay, ex, ay + lg, 3), force(ex, ey, ex, ey - lg, 3));
      out.push(tx("lab", ex + 12, 80, vi ? "Trái Đất lên quả táo," : "Earth on apple,"), tx("lab", ex + 12, 93, nn(m.Fg, 2)));
      out.push(tx("lab", ex + 40, 158, vi ? "quả táo lên Trái Đất," : "apple on Earth,"), tx("lab", ex + 40, 171, nn(m.Fg, 2)));
      out.push(tx("lab", 100, YL, "(a)", "middle"), tx("lab", 300, YL, "(b)", "middle"), tx("lab", 500, YL, "(c)", "middle"));
      return out.join("");
    }
  };
})());
