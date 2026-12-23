/* S14, chapter 13, fig:nla-table-pulley (sec:nla-table-pulley, ex:nla-table, eq:nla-table, eq:nla-table-start). A
   block m1 on a level table is joined by a light string that does not stretch, over a light smooth pulley at the edge,
   to a hanging mass m2; no air drag, g = 9.81 m/s^2. The reader sets m1, m2, mu_s and mu_k. From rest the block
   starts when m2 > mu_s m1 (eq:nla-table-start); then kinetic friction mu_k m1 g acts against the motion, so
   a = (m2 - mu_k m1) g / (m1 + m2) and F_T = m2 (g - a) (eq:nla-table). While it stays, a = 0, the tension is m2 g
   and static friction balances it. Kinetic friction is never more than the limit of static friction, so a mu_k above
   mu_s is taken as mu_s (the say sentence tells the reader). As the still figs/S14/s14-13-table-pulley.py: (a) the
   set-up, with an open arrow for each acceleration while the system moves (longer for a larger a); (b) the
   free-body diagram of the block and (c) that of the hanging mass, both to one scale (K px for each newton). Weight
   in ink, the pull of the string in the accent colour, the normal force and friction in grey, as the figures of
   chapter 10. The start values, 2.0 kg,
   1.0 kg, mu_k = 0.20 and mu_s = 0.30, are ex:nla-table and fig:nla-table-start: a = 1.962 m/s^2, F_T = 7.848 N. */
phbFigure("nla-table-pulley", (function () {
  var G = 9.81, TOL = 1e-9;
  var W = 600, H = 310;
  var FY = 270, TY = 150, TX0 = 12, TX1 = 150, SLAB = 9;          // (a): the floor, the table top and its ends
  var BW = 60, BH = 26, BX = 46;                                  // the block, as in (b)
  var PCX = 163, PR = 9, PCY = TY - BH / 2 + PR, HX = PCX + PR, HY = 206, HS = 28;   // the pulley, the hanging mass
  var A0 = 12, KA = 7;                                            // the open arrows: 12 px and 7 px for each m/s^2
  var CB = 352, CY = 140, CC = 520, K = 3.5;                      // (b) and (c): middles; px for each newton
  var NAMES = {
    cap: [["(a) the set-up", "(b) on the block", "(c) on the hanging mass"],
          ["(a) bố trí thí nghiệm", "(b) lên khối", "(c) lên vật treo"]],
    moves: ["the block slides", "khối trượt"],
    stays: ["the block stays at rest", "khối đứng yên"],
    edge: ["on the point of moving", "khối sắp trượt"]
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
  // an acceleration: an open arrow, an outline with a white inside, as open_arrow of figs/S14/_s14_02a.py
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
  function mg(i) { return sym("m", i) + '<tspan class="it">g</tspan>'; }
  var WIDE = ' style="stroke-width:1.9"';
  var GREY = ' style="stroke-width:1.5;stroke:var(--ink-3, #6b6b6b);fill:var(--ink-3, #6b6b6b)"';
  var EDGE = ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.3"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m1 = v.m1, m2 = v.m2, mus = v.mus, mk = Math.min(v.muk, v.mus);
      var FN = m1 * G, W2 = m2 * G, lim = mus * FN, d = m2 - mus * m1, a, FT, Ff, say;
      if (d <= TOL) {                    // static friction holds the block: a = 0, F_T = m2 g = F_f
        a = 0;
        FT = W2;
        Ff = W2;
        say = d < -TOL ? "stays" : "edge";
      } else {                           // the block slides: kinetic friction against the motion
        a = (m2 - mk * m1) * G / (m1 + m2);
        FT = m2 * (G - a);
        Ff = mk * FN;
        say = mus <= TOL ? "smooth" : v.muk > v.mus + TOL ? "capped" : "moves";
      }
      return { m1: m1, m2: m2, mus: mus, muk: v.muk, mk: mk, FN: FN, W1: FN, W2: W2, lim: lim, a: a, FT: FT, Ff: Ff,
        say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, moving = m.a > 0, top = TY - BH, ry = TY - BH / 2;
      // (a) the set-up: the floor, the table with two legs, the block, the pulley at the edge and the hanging mass
      out.push(ln("line", 6, FY, 214, FY));
      for (k = 0; k < 17; k++) out.push(ln("tick", 12 + 12 * k, FY, 6 + 12 * k, FY + 6));
      out.push(rect("ground", 30, TY + SLAB, 6, FY - TY - SLAB), rect("ground", TX1 - 24, TY + SLAB, 6, FY - TY - SLAB));
      out.push(rect("ground", TX0, TY, TX1 - TX0, SLAB, EDGE));
      out.push(ln("line", TX1, TY + SLAB / 2, PCX, PCY, ' style="stroke-width:1.2"'));
      out.push('<path class="line" d="M ' + f(BX + BW) + " " + f(ry) + " L " + f(PCX) + " " + f(ry) + " A " + f(PR) +
        " " + f(PR) + " 0 0 1 " + f(HX) + " " + f(PCY) + " L " + f(HX) + " " + f(HY) + '" style="stroke-width:1.2"/>');
      out.push('<circle class="ground" cx="' + f(PCX) + '" cy="' + f(PCY) + '" r="' + f(PR) + '"' + EDGE + "/>");
      out.push('<circle class="dot" cx="' + f(PCX) + '" cy="' + f(PCY) + '" r="1.6"/>');
      out.push(rect("ground", BX, top, BW, BH, EDGE), tx("lab", BX + BW / 2, ry + 4, sym("m", "1")));
      out.push(rect("ground", HX - HS / 2, HY, HS, HS, EDGE), tx("lab", HX, HY + HS / 2 + 4, sym("m", "2")));
      if (moving) {
        var al = A0 + KA * m.a;
        out.push(open(BX + 10, top - 12, BX + 10 + al, top - 12));
        out.push(tx("lab", BX + 10 + al + 5, top - 8, '<tspan class="it">a</tspan>', "start"));
        out.push(open(HX + 26, HY, HX + 26, HY + al));
        out.push(tx("lab", HX + 33, HY + al / 2 + 4, '<tspan class="it">a</tspan>', "start"));
      }
      out.push(tx(moving ? "lab a" : "lab", 110, top - 40, NAMES[moving ? "moves" : m.say === "edge" ? "edge" : "stays"][vi]));
      // (b) the block alone: its weight from its middle, the normal force from its bottom face, the pull of the
      // string from its right side, friction along its bottom face, all to one scale
      var bl = CB - BW / 2, bt = CY - BH / 2, bb = CY + BH / 2;
      out.push(rect("ground", bl, bt, BW, BH, EDGE));
      var nx = CB - 9, ny = bb - K * m.FN;
      out.push(arrow("vel", nx, bb, nx, ny, GREY));
      if (ny < bt - 12) out.push(tx("lab", nx - 5, ny + 4, sym("F", "N"), "end"));
      else out.push(tx("lab", bl - 5, bt + 6, sym("F", "N"), "end"));
      out.push(arrow("vel", CB, CY, CB, CY + K * m.W1, WIDE));
      out.push('<circle class="dot" cx="' + f(CB) + '" cy="' + f(CY) + '" r="2"/>');
      out.push(tx("lab", CB + 6, CY + K * m.W1 + 4, mg("1"), "start"));
      out.push(arrow("force", bl + BW, CY, bl + BW + K * m.FT, CY));
      out.push(tx("lab a", bl + BW + K * m.FT + 5, CY + 4, sym("F", "T"), "start"));
      if (m.Ff > TOL) {
        out.push(arrow("vel", bl, bb + 2, bl - K * m.Ff, bb + 2, GREY));
        out.push(tx("lab", bl - K * m.Ff - 5, bb + 6, sym("F", "f"), "end"));
      }
      // (c) the hanging mass alone: its weight from its middle, the pull of the string from its top face
      out.push(rect("ground", CC - HS / 2, CY - HS / 2, HS, HS, EDGE));
      out.push(arrow("force", CC, CY - HS / 2, CC, CY - HS / 2 - K * m.FT));
      out.push(tx("lab a", CC + 6, CY - HS / 2 - K * m.FT + 8, sym("F", "T"), "start"));
      out.push(arrow("vel", CC, CY, CC, CY + K * m.W2, WIDE));
      out.push('<circle class="dot" cx="' + f(CC) + '" cy="' + f(CY) + '" r="2"/>');
      out.push(tx("lab", CC + 6, CY + K * m.W2 + 4, mg("2"), "start"));
      // the names of the panels
      [110, CB, CC].forEach(function (x, i) { out.push(tx("lab", x, H - 12, NAMES.cap[vi][i])); });
      return out.join("");
    }
  };
})());
