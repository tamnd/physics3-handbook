/* S15, chapter 8, fig:cmo-two-masses (01-cmo-finding.md), the moving version of the still
   figs/S15/s15-08-two-masses.py. Two small masses on a light rod 1.2 m long, the origin O at the left end of the rod
   and the x axis to the right. The reader sets the masses m_1 and m_2 and their positions x_1 and x_2; mass 1 stays
   on the left half of the rod and mass 2 on the right, so that they cannot pass through each other. The centre of
   mass is eq:cmo-line, x_cm = (m_1 x_1 + m_2 x_2) / (m_1 + m_2), d_1 = x_cm - x_1 and d_2 = x_2 - x_cm are its
   distances from the masses, and d_1 / d_2 = m_2 / m_1.
   The drawing is the still: the rod, the two blocks (the side of a block grows as the cube root of its mass, as a
   block of one material does), the masses below them, a pivot under the centre of mass with its sign on the rod, the
   distances d_1 and d_2 above the rod and the x axis with ticks every 0.20 m. A distance label that does not fit over
   its own stretch moves aside, away from the centre; the label x_cm stands left of the pivot, or right of it when a
   block is in the way, or under the masses when both sides are taken. At the start (1.0 kg at 0.20 m and 3.0 kg at
   1.00 m) it shows x_cm = 0.80 m, d_1 = 0.60 m and d_2 = 0.20 m, as the still does. */
phbFigure("cmo-two-masses", (function () {
  var TOL = 1e-9, NEAR = 5;
  var SW = 560, SH = 176, X0 = 44, K = 370, Y = 80, YD = 30, YA = 152, LW = 34, XE = X0 + 1.3125 * K;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + (i ? '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c +
      '" dy="-3">\u200b</tspan>' : "");
  }
  function X(x) { return X0 + K * x; }
  function half(m) { return 12 * Math.cbrt(m); }
  // the sign of a centre of mass: a circle with two opposite quarters filled
  function cmMark(x, y, r) {
    var q = ' style="fill:var(--ink, #1a1a1a)"/>';
    return '<circle class="body" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '" style="stroke-width:1.2"/>' +
      '<path d="M ' + f(x) + " " + f(y) + " L " + f(x + r) + " " + f(y) + " A " + f(r) + " " + f(r) + " 0 0 0 " +
      f(x) + " " + f(y - r) + ' Z"' + q +
      '<path d="M ' + f(x) + " " + f(y) + " L " + f(x - r) + " " + f(y) + " A " + f(r) + " " + f(r) + " 0 0 0 " +
      f(x) + " " + f(y + r) + ' Z"' + q;
  }
  // a distance from xa to xb on the line YD, with a head at each end when there is room for both
  function dim(xa, xb) {
    var out = "";
    if (xb - xa >= 18) {
      out += ln("muted", xa + 5, YD, xb - 5, YD, ' style="stroke-width:1"');
      out += pg("fill-ink head", [[xa, YD], [xa + 6, YD - 2.6], [xa + 6, YD + 2.6]]);
      out += pg("fill-ink head", [[xb, YD], [xb - 6, YD - 2.6], [xb - 6, YD + 2.6]]);
    } else if (xb - xa > 0.5) {
      out += ln("muted", xa, YD, xb, YD, ' style="stroke-width:1"');
    }
    return out;
  }
  function overlap(a, b) { return a[0] < b[2] && b[0] < a[2] && a[1] < b[3] && b[1] < a[3]; }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var M = v.m1 + v.m2, xcm = (v.m1 * v.x1 + v.m2 * v.x2) / M, d1 = xcm - v.x1, d2 = v.x2 - xcm, say;
      if (Math.abs(v.m1 - v.m2) < TOL) say = "equal";
      else if (v.m2 >= NEAR * v.m1 - TOL) say = "near2";
      else if (v.m1 >= NEAR * v.m2 - TOL) say = "near1";
      else say = v.m2 > v.m1 ? "heavy2" : "heavy1";
      return { m1: v.m1, x1: v.x1, m2: v.m2, x2: v.x2, xcm: xcm, d1: d1, d2: d2, r: d1 / d2, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var xa = X(v.x1), xb = X(v.x2), xc = X(m.xcm), h1 = half(v.m1), h2 = half(v.m2), i;
      // the x axis, with a tick every 0.20 m
      out.push(ln("axis", X0 - 8, YA, XE, YA), pg("fill-ink head", [[XE + 6, YA], [XE, YA - 2.6], [XE, YA + 2.6]]));
      out.push(tx("num", XE + 9, YA + 4, it("num", "x"), "start"));
      for (i = 0; i <= 6; i++) {
        out.push(ln("axis", X(0.2 * i), YA, X(0.2 * i), YA + 3));
        out.push(tx("num", X(0.2 * i), YA + 14, i ? t.num(0.2 * i, 2) : "O"));
      }
      out.push(tx("num", XE, YA + 14, "(m)"));
      // the rod, the pivot under the centre of mass and the two blocks with their masses below
      out.push(ln("line", X0, Y, X(1.2), Y, ' style="stroke-width:2"'));
      out.push(pg("ground", [[xc, Y + 1], [xc - 15, Y + 28], [xc + 15, Y + 28]]));
      out.push(rect("ground", xa - h1, Y - h1, 2 * h1, 2 * h1, ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.1"'));
      out.push(rect("ground", xb - h2, Y - h2, 2 * h2, 2 * h2, ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.1"'));
      out.push(tx("num", xa, Y + 40, t.num(v.m1, 1) + " kg"), tx("num", xb, Y + 40, t.num(v.m2, 1) + " kg"));
      out.push(cmMark(xc, Y, 6.5));
      // the label x_cm: left of the pivot, else right of it, else under the masses
      var blocks = [[xa - h1, Y - h1, xa + h1, Y + h1], [xb - h2, Y - h2, xb + h2, Y + h2]];
      var left = [xc - 38, Y + 13, xc - 17, Y + 28], right = [xc + 17, Y + 13, xc + 38, Y + 28];
      var free = function (b) { return !overlap(b, blocks[0]) && !overlap(b, blocks[1]); };
      var lab = sym("num", "x", "cm");
      if (free(left)) out.push(tx("num", xc - 18, Y + 24, lab, "end"));
      else if (free(right)) out.push(tx("num", xc + 18, Y + 24, lab, "start"));
      else out.push(tx("num", xc, Y + 58, lab));
      // the distances d_1 and d_2 above the rod: lines up from the blocks and the sign, and a label over each
      // stretch, moved aside, away from the centre, when it does not fit
      [[xa, h1], [xb, h2]].forEach(function (b) { out.push(ln("muted", b[0], Y - b[1] - 3, b[0], YD - 3)); });
      var top = Y - 9;
      [[xa, h1], [xb, h2]].forEach(function (b) { if (Math.abs(xc - b[0]) < b[1] + 1) top = Math.min(top, Y - b[1] - 3); });
      out.push(ln("muted", xc, top, xc, YD - 3));
      out.push(dim(xa, xc), dim(xc, xb));
      var c1 = Math.min((xa + xc) / 2, xc - 2 - LW / 2), c2 = Math.max((xc + xb) / 2, xc + 2 + LW / 2);
      out.push(tx("num", c1, YD - 6, t.num(m.d1, 2) + " m"), tx("num", c2, YD - 6, t.num(m.d2, 2) + " m"));
      return out.join("");
    }
  };
})());
