/* E1, chapter 1, fig:chg-millikan-apparatus. Millikan's apparatus in cross-section, as in the still program
   figs/E1/e1-01-millikan-apparatus.py: one unit of the drawing is 10 mm, the plates are 16.00 mm apart and the
   cross-hairs 10 mm apart, and a battery of 3400 V drives the plates through a switch. The drop is drop 46 of the
   text: with the switch open it falls the 10 mm in t_g = 25.909 s; with the switch closed and n units of charge it
   rises in t_F, where 1/t_g + 1/t_F = n u and u = 0.007165 per second. The arrow on the drop is its velocity. With the
   switch open it is the still picture. */
phbFigure("millikan-drop", (function () {
  var TG = 25.909, U = 0.007165, ELL = 10;   // ELL: the distance of the cross-hairs, mm
  var W = 350, H = 256, S = 38, OX = 168, TOP = 3.2;
  var UP = 0.5, LO = UP - 1.6, PT = 0.12, YD = (UP + LO) / 2, H1 = YD + 0.5, H2 = YD - 0.5;
  var XW = 2.6, YB = -1.75, YT = 2.25, XP = 2.2, HOLE = 0.07, YC = -2.45;
  var VS = 25;   // px of the arrow for 1 mm/s
  var WORDS = {
    en: { plate: "plate", atom: "atomizer", drop: "oil drop", hairs: "cross-hairs", lamp: "lamp", mic: "microscope",
      xray: "X-ray tube", sw: "switch" },
    vi: { plate: "bản kim loại", atom: "bình phun sương", drop: "giọt dầu", hairs: "vạch chuẩn", lamp: "đèn",
      mic: "kính hiển vi", xray: "ống tia X", sw: "công tắc" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return OX + S * x; }
  function Y(y) { return 14 + S * (TOP - y); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(X(x1)) + '" y1="' + f(Y(y1)) + '" x2="' + f(X(x2)) + '" y2="' +
      f(Y(y2)) + '"/>';
  }
  function tx(c, x, y, s, anchor, dy) {
    return '<text class="' + c + '" x="' + f(X(x)) + '" y="' + f(Y(y) + (dy || 0)) + '" text-anchor="' +
      (anchor || "middle") + '">' + s + "</text>";
  }
  function poly(c, pts, closed) {
    return "<" + (closed === false ? "polyline" : "polygon") + ' class="' + c + '" points="' + pts.map(function (p) {
      return f(X(p[0])) + "," + f(Y(p[1]));
    }).join(" ") + '"/>';
  }
  function box(c, x0, y0, x1, y1, r) {
    return '<rect class="' + c + '" x="' + f(X(x0)) + '" y="' + f(Y(y1)) + '" width="' + f(S * (x1 - x0)) +
      '" height="' + f(S * (y1 - y0)) + '"' + (r ? ' rx="' + f(S * r) + '"' : "") + "/>";
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(X(x)) + '" cy="' + f(Y(y)) + '" r="' + f(r) + '"/>';
  }
  function tube(c, p, q, w) {
    var dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy), nx = -dy / L * w / 2, ny = dx / L * w / 2;
    return poly(c, [[p[0] + nx, p[1] + ny], [q[0] + nx, q[1] + ny], [q[0] - nx, q[1] - ny], [p[0] - nx, p[1] - ny]]);
  }
  // the class of an arrow head: the classes of thin lines have no fill, so their heads take the ink or the accent
  function headClass(c) {
    if (/vel|force|fill/.test(c)) return c + " head";
    return (/path/.test(c) ? "fill-a" : "fill-ink") + " head";
  }
  function arrow(c, x1, y1, x2, y2, both) {   // in px
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(5, 0.6 * n), w = 2.4;
    function head(xa, ya, sx, sy) {
      var bx = xa - sx * h, by = ya - sy * h;
      return '<polygon class="' + headClass(c) + '" points="' + f(xa) + "," + f(ya) + " " + f(bx - sy * w) + "," +
        f(by + sx * w) + " " + f(bx + sy * w) + "," + f(by - sx * w) + '"/>';
    }
    if (n < 0.5) return "";
    return '<line class="' + c + '" x1="' + f(both ? x1 + ux * h : x1) + '" y1="' + f(both ? y1 + uy * h : y1) +
      '" x2="' + f(x2 - ux * h) + '" y2="' + f(y2 - uy * h) + '"/>' + head(x2, y2, ux, uy) +
      (both ? head(x1, y1, -ux, -uy) : "");
  }
  function speed(v) {   // the upward velocity, mm/s
    return v.s > 0.5 ? ELL * (v.n * U - 1 / TG) : -ELL / TG;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tF = 1 / (v.n * U - 1 / TG), up = v.s > 0.5;
      return { t: up ? tF : TG, v: up ? ELL / tF : ELL / TG, sum: v.n * U, n: v.n, say: up ? "rise" : "fall" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, a = -25 * Math.PI / 180;
      // the light beam, the chamber and its side windows
      out.push(poly("fill-soft", [[-3.35, YD - 0.16], [0.25, YD - 0.1], [0.25, YD + 0.1], [-3.35, YD + 0.16]]));
      out.push(box("line", -XW, YB, XW, YT, 0.15));
      [-XW, XW].forEach(function (x) { out.push(box("body", x - 0.06, YD - 0.38, x + 0.06, YD + 0.38)); });
      // the plates, the upper one with a hole
      out.push(box("fill-grid", -XP, UP, -HOLE, UP + PT), box("fill-grid", HOLE, UP, XP, UP + PT),
        box("fill-grid", -XP, LO - PT, XP, LO));
      out.push(box("muted", -XP, UP, -HOLE, UP + PT), box("muted", HOLE, UP, XP, UP + PT),
        box("muted", -XP, LO - PT, XP, LO));
      out.push(tx("num", 1.5, UP + PT, w.plate, "middle", -4), tx("num", 1.5, LO - PT, w.plate, "middle", 11));
      // the atomizer and its mist
      out.push(circ("fill-grid", -3.55, 2.65, 0.28 * S), circ("muted", -3.55, 2.65, 0.28 * S));
      out.push(tube("body", [-3.3, 2.5], [-2.25, 1.85], 0.1));
      out.push(tx("num", -3.98, 2.95, w.atom, "start", -4));
      [[-2.0, 1.75], [-1.75, 1.55], [-1.8, 1.9], [-1.45, 1.75], [-1.5, 1.35], [-1.2, 1.55], [-1.1, 1.9], [-0.95, 1.2],
        [-0.8, 1.65], [-0.6, 1.4], [-0.45, 1.8], [-0.3, 1.1], [-0.15, 1.5], [0.1, 1.25], [0.3, 1.65], [0.45, 1.05],
        [0.6, 1.45], [-0.7, 0.95], [0.05, 0.85]].forEach(function (p) { out.push(circ("fill-ink", p[0], p[1], 1)); });
      out.push(ln("ref", 0, 0.85, 0, UP + PT));
      // the cross-hairs, the distances and the drop with its velocity
      [H1, H2].forEach(function (y) { out.push(ln("ref", -0.4, y, 0.4, y)); });
      out.push(arrow("line", X(-0.55), Y(H2), X(-0.55), Y(H1), true));
      out.push(tx("num", -0.68, H2 + 0.12, "≈ 1 cm", "end"));
      out.push(arrow("line", X(-2.0), Y(LO), X(-2.0), Y(UP), true));
      out.push(tx("num", -1.9, UP - 0.3, t.num(16, 2) + " mm", "start"));
      var vy = speed(v);
      out.push(arrow("vel", X(0), Y(YD) + (vy > 0 ? -4 : 4), X(0), Y(YD) - VS * vy + (vy > 0 ? -4 : 4)));
      out.push(circ("dot-a", 0, YD, 3.2));
      out.push(tx("num", 0.15, YD, w.drop, "start", 3.5));
      out.push(tx("num", 0.44, H1, w.hairs, "start", 3.5));
      // the lamp, the microscope and the X-ray tube
      out.push(box("body", -3.95, YD - 0.32, -3.35, YD + 0.32, 0.08));
      out.push(tx("num", -3.65, YD - 0.32, w.lamp, "middle", 11));
      var p0 = [XW + 0.12, YD - 0.22], p1 = [p0[0] + 1.3 * Math.cos(a), p0[1] + 1.3 * Math.sin(a)];
      var p2 = [p1[0] + 0.3 * Math.cos(a), p1[1] + 0.3 * Math.sin(a)];
      out.push(tube("body", p0, p1, 0.2), tube("body", p1, p2, 0.3));
      out.push(tx("num", p2[0] - 0.45, p2[1] - 0.2, w.mic, "middle", 11));
      out.push('<ellipse class="body" cx="' + f(X(3.6)) + '" cy="' + f(Y(1.45)) + '" rx="' + f(0.55 * S) + '" ry="' +
        f(0.28 * S) + '"/>');
      out.push(tx("num", 3.6, 1.73, w.xray, "middle", -4));
      var s0 = [3.3, 1.22], e0 = [XW + 0.1, YD + 0.2], dx = e0[0] - s0[0], dy = e0[1] - s0[1], L = Math.hypot(dx, dy);
      for (k = -1; k <= 1; k++) {
        var o = [-dy / L * 0.09 * k, dx / L * 0.09 * k];
        out.push(ln("ref", s0[0] + o[0], s0[1] + o[1], e0[0] + o[0], e0[1] + o[1]));
      }
      // the circuit: the upper plate, the switch, the battery, the lower plate
      out.push(poly("line", [[-XP, UP + PT / 2], [-2.95, UP + PT / 2], [-2.95, YC], [-2.05, YC]], false));
      out.push(circ("dot", -2.05, YC, 2.2), circ("dot", -1.45, YC, 2.2));
      out.push(v.s > 0.5 ? ln("line", -2.05, YC, -1.45, YC) : ln("line", -2.05, YC, -1.5, YC + 0.3));
      out.push(tx("num", -1.75, YC - 0.08, w.sw, "middle", 11));
      out.push(ln("line", -1.45, YC, -0.12, YC));
      [[-0.12, 0.26, "line"], [-0.02, 0.13, "line"], [0.08, 0.26, "line"], [0.18, 0.13, "line"]].forEach(function (b) {
        out.push(ln(b[2], b[0], YC - b[1], b[0], YC + b[1]));
      });
      out.push(tx("num", 0.03, YC - 0.28, "3400 V", "middle", 11));
      out.push(poly("line", [[0.18, YC], [0.6, YC], [0.6, LO - PT]], false));
      return out.join("");
    },
  };
})());
