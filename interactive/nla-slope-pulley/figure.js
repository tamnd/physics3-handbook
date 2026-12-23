/* S14, chapter 13, fig:nla-slope-pulley (sec:nla-slope-pulley, ex:nla-slope, eq:nla-slope-rest, eq:nla-slope). A
   block m1 on a slope of rise h and base d = 0.40 m (length L = sqrt(h^2 + d^2)) is joined by a light string that
   does not stretch, parallel to the slope, over a light smooth pulley at the top, to a hanging mass m2; no air drag,
   g = 9.81 m/s^2. F_par = m1 g h / L, F_perp = F_N = m1 g d / L. As slope_a of figs/S14/_s14_13b.py: the block goes
   up the slope when m2 > m1 (h + mu_s d) / L, down when m2 < m1 (h - mu_s d) / L, and stays at rest in between
   (eq:nla-slope-rest; the ends of the band, to within 1e-9 kg, count as rest). While it slides, kinetic friction
   mu_k F_N acts against the motion: a = (m2 - m1 (h +- mu_k d) / L) g / (m1 + m2) up the slope and F_T = m2 (g - a)
   (eq:nla-slope). At rest a = 0, F_T = m2 g, and static friction F_par - m2 g (up the slope when positive) holds the
   block. A mu_k above mu_s is taken as mu_s (the say sentence tells the reader). As the still
   figs/S14/s14-13-slope-pulley.py: (a) the set-up, the friction on the block along its bottom face (KF px for each
   newton), open arrows for the motion, the hanging block larger for a larger mass; (b) the forces on the block along
   the slope on one line, as (b) of figs/S14/s14-13-slope-example.py: up the slope to the right, down to the left, head
   to tail, K px for each newton. The part of the weight in ink, the pull of the string in the accent colour, friction
   in grey, as the figures of chapter 10. The start values, 2.0 kg, 1.8 kg, h = 0.30 m, mu_s = 0.30, mu_k = 0.20, are
   ex:nla-slope with friction and fig:nla-slope-pulley (a): a = 0.7228 m/s^2, F_T = 16.357 N. */
phbFigure("nla-slope-pulley", (function () {
  var G = 9.81, D = 0.40, TOL = 1e-9;
  var W = 600, H = 350;
  var X0 = 30, YB = 248, FY = 316, S = 320, XB = X0 + S * D;   // (a): the foot of the slope, the floor, px for each m
  var BW = 36, BH = 21, SB = 0.48;                            // the block, its middle at 0.48 of the slope
  var PR = 9, OVER = 22;                                      // the pulley and its bar along the slope
  var A0 = 12, KA = 6, KF = 5;                                // open arrows: 12 px and 6 px for each m/s^2; friction
  var X1 = 445, Y1 = 160, Y2 = 192, K = 3.6;                  // (b): the start, the two rows, px for each newton
  var NAMES = {
    cap: [["(a) the set-up", "(b) along the slope"], ["(a) bố trí thí nghiệm", "(b) dọc theo mặt dốc"]],
    up: ["the block goes up the slope", "khối đi lên dốc"],
    down: ["the block slides down the slope", "khối trượt xuống dốc"],
    rest: ["both stay at rest", "cả hai đứng yên"],
    edge: ["on the point of moving", "sắp chuyển động"],
    upward: ["up the slope", "lên dốc"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function poly(c, ps, extra) {
    return '<polygon class="' + c + '" points="' + ps.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  // a force: a filled arrow from (x1, y1) to (x2, y2)
  function arrow(c, x1, y1, x2, y2, extra) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(7, n), w = 3.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  // a motion: an open arrow, an outline with a white inside, as open_arrow of figs/S14/_s14_02a.py
  function open(x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 1) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, nx = -uy, ny = ux, w = 2, hd = Math.min(8, n);
    var bx = x2 - hd * ux, by = y2 - hd * uy;
    return poly("body", [[x1 + w * nx, y1 + w * ny], [bx + w * nx, by + w * ny], [bx + 2.6 * w * nx, by + 2.6 * w * ny],
      [x2, y2], [bx - 2.6 * w * nx, by - 2.6 * w * ny], [bx - w * nx, by - w * ny], [x1 - w * nx, y1 - w * ny]],
      ' style="stroke-width:1"');
  }
  function sym(s, i) {   // an italic symbol with a subscript
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  var WIDE = ' style="stroke-width:1.9"';
  var GREY = ' style="stroke-width:1.5;stroke:var(--ink-3, #6b6b6b);fill:var(--ink-3, #6b6b6b)"';
  var EDGE = ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.3"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m1 = v.m1, m2 = v.m2, h = v.h, mus = v.mus, mk = Math.min(v.muk, v.mus);
      var L = Math.sqrt(h * h + D * D), Fpar = m1 * G * h / L, FN = m1 * G * D / L, W2 = m2 * G, lim = mus * FN;
      var lo = m1 * (h - mus * D) / L, hi = m1 * (h + mus * D) / L, dir, a, FT, Ff, fs, say;
      var capped = v.muk > v.mus + TOL;
      if (m2 > hi + TOL) {               // pulled up the slope: kinetic friction down the slope
        dir = 1;
        a = (m2 - m1 * (h + mk * D) / L) * G / (m1 + m2);
        FT = m2 * (G - a);
        Ff = mk * FN;
        fs = -Ff;
        say = mk <= TOL ? "up-smooth" : capped ? "capped-up" : "up";
      } else if (m2 < lo - TOL) {        // slides down the slope: kinetic friction up the slope
        dir = -1;
        a = (m2 - m1 * (h - mk * D) / L) * G / (m1 + m2);
        FT = m2 * (G - a);
        Ff = mk * FN;
        fs = Ff;
        say = mk <= TOL ? (m2 <= TOL ? "by-itself-smooth" : "down-smooth") : capped ? "capped-down" :
          m2 <= TOL ? "by-itself" : "down";
      } else {                           // static friction holds both at rest
        dir = 0;
        a = 0;
        FT = W2;
        fs = Fpar - W2;
        if (Math.abs(fs) <= TOL) fs = 0;
        Ff = Math.abs(fs);
        say = fs === 0 ? "balance" : Math.abs(m2 - hi) <= TOL ? "edge-up" : Math.abs(m2 - lo) <= TOL ? "edge-down" :
          fs > 0 ? "stays-up" : "stays-down";
      }
      return { m1: m1, m2: m2, h: h, L: L, mus: mus, muk: v.muk, mk: mk, Fpar: Fpar, FN: FN, W2: W2, lim: lim,
        upF: Fpar + lim, dnW: W2 + lim, lo: lo, hi: hi, lo0: Math.max(0, lo), dir: dir, a: a, FT: FT, Ff: Ff, fs: fs,
        say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, Lp = S * m.L, ux = D / m.L, uy = -m.h / m.L, nx = -m.h / m.L, ny = -D / m.L, yt = YB - S * m.h;
      function P(s, y) { return [X0 + s * ux + y * nx, YB + s * uy + y * ny]; }   // along the slope s, above it y
      // (a) the set-up: the floor, the ramp on its stand, the block, the pulley at the top and the hanging mass
      out.push(ln("line", 4, FY, 250, FY));
      for (k = 0; k < 20; k++) out.push(ln("tick", 10 + 12 * k, FY, 4 + 12 * k, FY + 6));
      out.push(poly("ground", [[X0, FY], [X0, YB], [XB, yt], [XB, FY]], EDGE));
      out.push(tx("num", (X0 + XB) / 2, FY - 12, '<tspan class="it">d</tspan> = ' + t.num(D, 2) + " m"));
      var o = P(Lp + OVER, BH / 2 - PR), HX = o[0] + PR, side = 12 + 8 * m.m2, HT = o[1] + 22;
      out.push(ln("line", XB, yt, o[0], o[1], ' style="stroke-width:1.2"'));
      var s0 = SB * Lp - BW / 2, r0 = P(s0 + BW, BH / 2), r1 = P(Lp + OVER, BH / 2);
      out.push('<path class="line" d="M ' + f(r0[0]) + " " + f(r0[1]) + " L " + f(r1[0]) + " " + f(r1[1]) + " A " +
        f(PR) + " " + f(PR) + " 0 0 1 " + f(HX) + " " + f(o[1]) + " L " + f(HX) + " " + f(HT) +
        '" style="stroke-width:1.2"/>');
      out.push('<circle class="ground" cx="' + f(o[0]) + '" cy="' + f(o[1]) + '" r="' + f(PR) + '"' + EDGE + "/>");
      out.push('<circle class="dot" cx="' + f(o[0]) + '" cy="' + f(o[1]) + '" r="1.6"/>');
      out.push(poly("ground", [P(s0, 0), P(s0 + BW, 0), P(s0 + BW, BH), P(s0, BH)], EDGE));
      var bc = P(s0 + BW / 2, BH / 2);
      out.push(tx("lab", bc[0], bc[1] + 4, sym("m", "1")));
      if (m.m2 > TOL) {
        out.push(rect("ground", HX - side / 2, HT, side, side, EDGE));
        if (side >= 22) out.push(tx("lab", HX, HT + side / 2 + 4, sym("m", "2")));
        else out.push(tx("lab", HX, HT + side + 12, sym("m", "2")));
      } else {
        out.push('<circle class="dot" cx="' + f(HX) + '" cy="' + f(HT) + '" r="2"/>');
      }
      // the friction on the block, along its bottom face, against the motion or the start of motion
      if (m.Ff > TOL) {
        var fa = m.fs > 0 ? P(s0 + BW, 2.5) : P(s0, 2.5), fl = (m.fs > 0 ? 1 : -1) * KF * m.Ff;
        var fb = [fa[0] + fl * ux, fa[1] + fl * uy];
        out.push(arrow("vel", fa[0], fa[1], fb[0], fb[1], GREY));
        out.push(tx("lab", fb[0] - 13 * nx, fb[1] - 13 * ny + 4, sym("F", "f")));
      }
      // the motion: open arrows beside the block and the hanging mass
      if (m.dir !== 0) {
        var al = A0 + KA * Math.abs(m.a), c = P(s0 + BW / 2, BH + 14), dl = m.dir * al / 2;
        var p1 = [c[0] - dl * ux, c[1] - dl * uy], p2 = [c[0] + dl * ux, c[1] + dl * uy];
        out.push(open(p1[0], p1[1], p2[0], p2[1]));
        out.push(tx("lab", p2[0] + m.dir * 7 * ux + 7 * nx, p2[1] + m.dir * 7 * uy + 7 * ny + 4, '<tspan class="it">a</tspan>'));
        if (m.m2 > TOL) {
          var hx = HX + side / 2 + 10, hm = HT + side / 2;
          out.push(open(hx, hm - m.dir * al / 2, hx, hm + m.dir * al / 2));
          out.push(tx("lab", hx + 7, hm + 4, '<tspan class="it">a</tspan>', "start"));
        }
      }
      var st = m.dir > 0 ? "up" : m.dir < 0 ? "down" : m.say.indexOf("edge") === 0 ? "edge" : "rest";
      out.push(tx(m.dir !== 0 ? "lab a" : "lab", 10, 18, NAMES[st][vi], "start"));
      // (b) the forces on the block along the slope, on one line: up the slope to the right, down to the left
      out.push(ln("ref", X1, Y1 - 22, X1, Y2 + 12));
      out.push(tx("num", X1 + 4, Y1 - 26, NAMES.upward[vi] + " \u2192", "start"));
      if (m.FT > TOL) {
        out.push(arrow("force", X1, Y1, X1 + K * m.FT, Y1));
        out.push(tx("lab a", X1 + K * m.FT / 2, Y1 - 7, sym("F", "T")));
      }
      if (m.Fpar > TOL) {
        out.push(arrow("vel", X1, Y2, X1 - K * m.Fpar, Y2, WIDE));
        out.push(tx("lab", X1 - K * m.Fpar / 2, Y2 + 16, sym("F", "\u2225")));
      }
      if (m.Ff > TOL) {
        if (m.fs > 0) {
          out.push(arrow("vel", X1 + K * m.FT, Y1, X1 + K * (m.FT + m.Ff), Y1, GREY));
          out.push(tx("lab", X1 + K * (m.FT + m.Ff) + 5, Y1 + 4, sym("F", "f"), "start"));
        } else {
          out.push(arrow("vel", X1 - K * m.Fpar, Y2, X1 - K * (m.Fpar + m.Ff), Y2, GREY));
          out.push(tx("lab", X1 - K * (m.Fpar + m.Ff) - 5, Y2 + 4, sym("F", "f"), "end"));
        }
      }
      // the names of the panels
      [130, X1].forEach(function (x, i) { out.push(tx("lab", x, H - 12, NAMES.cap[vi][i])); });
      return out.join("");
    }
  };
})());
