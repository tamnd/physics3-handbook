/* S14, chapter 8, fig:trd-two-blocks (sec:trd-systems, ex:trd-blocks). Two blocks A and B side by side on a smooth
   floor, as in the still figs/S14/s14-08-two-blocks.py. A hand pushes A to the right with F when F > 0, or B to the
   left with -F when F < 0; the axis points to the right. Both blocks move together with a = F/(m_A + m_B). The push
   between the blocks is m_B |a| when the hand pushes A, and m_A |a| when it pushes B. Three rows, three choices of
   the system: (a) both blocks, (b) block B, (c) block A. Left: the scene, with the blocks drawn larger for larger
   masses, the short ink arrow of the hand and the dashed boundary of the system. Right: the forces along the floor
   on the system, from a dot, 5.5 px per newton, and beside them the mass m of the system and its m a, which is the
   net force of the arrows. The push of A on B and the push of B on A carry one small stroke each. */
phbFigure("trd-systems", (function () {
  var W = 600, H = 292, TOL = 1e-9, X0 = 108, DX = 322, K = 5.5, TX = 448;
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
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // a level arrow from x1 to x2 at the height y, with a full head
  function harrow(c, x1, x2, y, hd) {
    var n = Math.abs(x2 - x1);
    if (n < 0.5) return "";
    var s = x2 > x1 ? 1 : -1, h = Math.min(hd, n), bx = x2 - s * h;
    return ln(c, x1, y, bx, y) + poly(c + " head", [[x2, y], [bx, y - hd * 0.4], [bx, y + hd * 0.4]]);
  }
  function mark(x1, x2, y) {
    if (Math.abs(x2 - x1) < 14) return "";
    var xm = x1 + (x2 - x1) * 0.45;
    return ln("force", xm, y - 4.5, xm, y + 4.5, ' style="stroke-width:1.1"');
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.F / (v.mA + v.mB), fc = (v.F > 0 ? v.mB : v.mA) * Math.abs(a), say;
      if (Math.abs(v.F) < TOL) say = "none";
      else if (Math.abs(v.mA - v.mB) < 1e-6) say = "equal";
      else say = v.F > 0 ? "on-a" : "on-b";
      return { a: a, Fc: fc, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var F = v.F, a = m.a, fc = m.Fc, right = F > TOL, left = F < -TOL, r;
      var wA = 18 + 7 * v.mA, wB = 18 + 7 * v.mB, hA = 18 + 4 * v.mA, hB = 18 + 4 * v.mB;
      var hand = vi ? "lực đẩy của tay, " : "push of the hand, ";
      var ofA = vi ? "lực đẩy của A, " : "push of A, ", ofB = vi ? "lực đẩy của B, " : "push of B, ";
      var on = vi ? ["lên A và B", "lên B", "lên A"] : ["on A and B", "on B", "on A"];
      function nn(x) { return t.num(x, 1) + " N"; }
      for (r = 0; r < 3; r++) {
        var y0 = 8 + 94 * r, gy = y0 + 64, ym = y0 + 40, sys = [[v.mA + v.mB], [v.mB], [v.mA]][r][0];
        // the scene: the floor, the blocks, the hand and the boundary of the system
        out.push(tx("lab", 8, y0 + 12, ["(a)", "(b)", "(c)"][r]));
        out.push(rect("ground", 14, gy, 190, 6));
        out.push(rect("body", X0 - wA, gy - hA, wA, hA), rect("body", X0, gy - hB, wB, hB));
        out.push(tx("lab", X0 - wA / 2, gy - hA / 2 + 4, "A", "middle"), tx("lab", X0 + wB / 2, gy - hB / 2 + 4, "B", "middle"));
        if (right) out.push(harrow("vel", X0 - wA - 30, X0 - wA - 2, gy - hA / 2, 6));
        if (left) out.push(harrow("vel", X0 + wB + 30, X0 + wB + 2, gy - hB / 2, 6));
        var bx1 = r === 1 ? X0 - 4 : X0 - wA - 5, bx2 = r === 2 ? X0 + 4 : X0 + wB + 5;
        var bh = (r === 0 ? Math.max(hA, hB) : r === 1 ? hB : hA) + 7;
        out.push(rect("ref", bx1, gy - bh, bx2 - bx1, bh + 4, ' rx="6"'));
        // the forces along the floor on the system, from the dot
        var arrows = [];
        if (r === 0 && (right || left)) arrows.push([F, hand + nn(Math.abs(F)), 0]);
        if (r === 1) {
          if (left) arrows.push([F, hand + nn(-F), 0]);
          if (right || left) arrows.push([fc, ofA + nn(fc), 1]);
        }
        if (r === 2) {
          if (right) arrows.push([F, hand + nn(F), 0]);
          if (right || left) arrows.push([-fc, ofB + nn(fc), 1]);
        }
        arrows.forEach(function (q) {
          var x2 = DX + K * q[0];
          out.push(harrow("force", DX, x2, ym, 7));
          if (q[2]) out.push(mark(DX, x2, ym));
          if (q[0] > 0) out.push(tx("lab", (DX + x2) / 2, ym - 9, q[1], "middle"));
          else out.push(tx("lab", (DX + x2) / 2, ym + 18, q[1], "middle"));
        });
        out.push(circ("dot", DX, ym, 2.6));
        // the mass of the system and its m a, the net force of the arrows
        out.push(tx("lab", TX, ym - 3, on[r]));
        out.push(tx("num", TX, ym + 12, it("m") + " = " + t.num(sys, 1) + " kg, " + it("m a") + " = " + nn(sys * a)));
      }
      return out.join("");
    }
  };
})());
