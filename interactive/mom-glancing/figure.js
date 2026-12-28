/* S15, chapter 7, fig:mom-pool (06-mom-two-dimensions.md, ex:mom-pool), the moving version of the still
   figs/S15/s15-07-pool.py. A pool table seen from above, x to the right and y up. Ball 1 rolls at v_1 = 2.0 m/s
   along +x and hits an equal ball 2 at rest; the collision is elastic. The reader sets the angle phi of the line
   through the centres at the hit, below the x axis (phi = 0 is head-on). Ball 2 leaves along that line, at
   theta_2 = -phi with the speed v_1 cos(phi); ball 1 leaves at theta_1 = 90 - phi with the speed v_1 sin(phi), so
   the paths make 90 degrees (a small square marks it where the two path lines meet, at the centre of ball 1 at the
   hit). The drawing is the still: (a) before, with ball 1, its path, the place of the hit (dashed circle), the line
   through the centres and ball 2; (b) after, with the two balls a short time later (KP px for each m/s of speed from
   the place of the hit), open arrows of velocity (KA px for each m/s, at least 14 px long) and the two angles. A
   label stays clear of the arrows: it moves to another side of its arrow as the directions change. At the start
   (phi = 60) it shows the still: v_1' = 1.73 m/s at 30 degrees and v_2' = 1.0 m/s at 60 degrees below the x axis. */
phbFigure("mom-glancing", (function () {
  var TOL = 1e-9, V1 = 2.0, D2R = Math.PI / 180;
  var SW = 560, SH = 212, PX = [0, 290], PW = 270, TY0 = 4, TY1 = 186, R = 10, KP = 28, KA = 24, MIN = 14;
  var HA = [165, 90], HB = [62, 90];
  var WORDS = {
    a: ["(a) before", "(a) tr\u01b0\u1edbc va ch\u1ea1m"],
    b: ["(b) after", "(b) sau va ch\u1ea1m"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function dash(x1, y1, x2, y2) { return ln("muted", x1, y1, x2, y2, ' stroke-dasharray="4 3"'); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function clean(x) { return Math.abs(x) < TOL ? 0 : x; }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline; pr adds a
  // prime after the letter, before the subscript
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sym(c, s, i, pr) {
    return it(c, s) + (pr ? '<tspan class="' + c + '">\u2032</tspan>' : "") +
      (i ? '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>' : "");
  }
  // one digit when the value is a whole number of tenths, as the still writes 2.0 m/s, else two
  function dg(x) { return Math.abs(x * 10 - Math.round(x * 10)) < 1e-6 ? 1 : 2; }
  function vlab(i, pr, v, t) {
    return sym("num", "v", i, pr) + " = " + (Math.abs(v) < 0.005 ? "0" : t.num(v, dg(v)) + " m/s");
  }
  // a pool ball seen from above, its number inside
  function ball(p, i) {
    return circ("ground", p[0], p[1], R, ' style="stroke:var(--ink, #1a1a1a);stroke-width:1"') +
      tx("num", p[0], p[1] + 4, String(i));
  }
  function ghost(p) { return circ("muted", p[0], p[1], R, ' style="fill:none" stroke-dasharray="3 2.5"'); }
  // an open arrow (paper fill, ink outline) from p along the unit vector u (screen), a px long
  function oarrow(p, u, a) {
    var n = [-u[1], u[0]], h = Math.min(9, a);
    var q = [[0, -3], [a - h, -3], [a - h, -7], [a, 0], [a - h, 7], [a - h, 3], [0, 3]];
    return pg("body", q.map(function (s) { return [p[0] + u[0] * s[0] + n[0] * s[1], p[1] + u[1] * s[0] + n[1] * s[1]]; }),
      ' style="stroke-width:1.1;stroke-linejoin:miter"');
  }
  function add(p, u, s) { return [p[0] + u[0] * s, p[1] + u[1] * s]; }
  // what a label of an angle must not touch: k 0 a box [x0, y0, x1, y1], k 1 a disc, k 2 a segment of half width w
  var RA = 15, LW = 7.2, LH = 4.2, MG = 1.2;
  function seg(a, b, w) { return { k: 2, a: a, b: b, w: w }; }
  function pbox(p, bx) {
    var dx = Math.max(bx[0] - p[0], 0, p[0] - bx[2]), dy = Math.max(bx[1] - p[1], 0, p[1] - bx[3]);
    return Math.sqrt(dx * dx + dy * dy);
  }
  function hits(bx, o) {
    if (o.k === 0) return bx[0] < o.b[2] + MG && o.b[0] < bx[2] + MG && bx[1] < o.b[3] + MG && o.b[1] < bx[3] + MG;
    if (o.k === 1) return pbox(o.c, bx) < o.r + MG;
    var n = Math.max(2, Math.ceil(Math.hypot(o.b[0] - o.a[0], o.b[1] - o.a[1]) / 1.5));
    for (var i = 0; i <= n; i++) {
      var p = [o.a[0] + (o.b[0] - o.a[0]) * i / n, o.a[1] + (o.b[1] - o.a[1]) * i / n];
      if (pbox(p, bx) < o.w + MG) return true;
    }
    return false;
  }
  // an arc of radius r about c from the direction 0 to the angle a (degrees, up positive), and its label
  function arc(c, r, a) {
    var e = [c[0] + r * Math.cos(a * D2R), c[1] - r * Math.sin(a * D2R)];
    return '<path class="muted" style="fill:none" d="M' + f(c[0] + r) + "," + f(c[1]) + " A" + f(r) + "," + f(r) +
      " 0 0 " + (a > 0 ? 0 : 1) + " " + f(e[0]) + "," + f(e[1]) + '"/>';
  }
  // the small axes at the lower left of a panel
  function axes(x0) {
    var o = [x0 + 16, TY1 - 10];
    return ln("line", o[0], o[1], o[0] + 22, o[1]) + pg("fill-ink head", [[o[0] + 28, o[1]], [o[0] + 22, o[1] - 2.6],
      [o[0] + 22, o[1] + 2.6]]) + ln("line", o[0], o[1], o[0], o[1] - 22) + pg("fill-ink head", [[o[0], o[1] - 28],
      [o[0] - 2.6, o[1] - 22], [o[0] + 2.6, o[1] - 22]]) + tx("num", o[0] + 32, o[1] + 4, it("num", "x"), "start") +
      tx("num", o[0], o[1] - 32, it("num", "y"));
  }
  function table(x0) {
    return '<rect class="muted" style="fill:none" x="' + f(x0 + 4) + '" y="' + f(TY0) + '" width="' + f(PW - 8) +
      '" height="' + f(TY1 - TY0) + '" rx="6"/>';
  }
  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var phi = v.phi, r = phi * D2R, v1p = V1 * Math.sin(r), v2p = V1 * Math.cos(r);
      // at phi = 0 ball 1 stops and has no direction; th1 and gap are then their limits for phi -> 0, 90 and 90
      var th1 = 90 - phi, th2 = -phi, a1 = (90 - phi) * D2R, a2 = th2 * D2R;
      var pxa = v1p * Math.cos(a1) + v2p * Math.cos(a2), pya = v1p * Math.sin(a1) + v2p * Math.sin(a2);
      return {
        v1p: clean(v1p), th1: clean(th1), v2p: clean(v2p), th2: clean(th2),
        gap: clean(th1 - th2), px0: V1, pxa: clean(pxa), py0: 0, pya: clean(pya), K0: V1 * V1 / 2,
        Ka: clean((v1p * v1p + v2p * v2p) / 2), say: phi < TOL ? "headon" : "glancing"
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, phi = v.phi, out = [], X = [1, 0];
      var E2 = [Math.cos(phi * D2R), Math.sin(phi * D2R)];                 // screen, y down
      var d1 = 90 - phi, E1 = [Math.cos(d1 * D2R), -Math.sin(d1 * D2R)];
      // (a) before
      var xa = PX[0], H = [xa + HA[0], HA[1]], B2 = add(H, E2, 2 * R), s = [H[0] - 90, H[1]];
      out.push(table(xa), axes(xa));
      out.push(dash(s[0] + R, s[1], H[0] - R, H[1]));
      out.push(ball(s, 1), oarrow([s[0] + R + 3, s[1]], X, KA * V1));
      out.push(tx("num", s[0] + R + 3 + KA * V1 / 2, s[1] - 12, vlab("1", false, V1, t)));
      out.push(ghost(H), dash(H[0], H[1], B2[0], B2[1]), ball(B2, 2));
      out.push(tx("num", B2[0], B2[1] + R + 13, vlab("2", false, 0, t)));
      // (b) after. ob collects what is drawn there, so that a label of an angle can be put where it touches nothing
      var xb = PX[1], G = [xb + HB[0], HB[1]], C2 = add(G, E2, 2 * R), ob = [], top = [];
      function vput(x, y, s, anchor, v) {
        var w = 4.2 * (Math.abs(v) < 0.005 ? 7 : 10 + t.num(v, dg(v)).length);
        var x0 = anchor === "end" ? x - w : anchor === "start" ? x : x - w / 2;
        top.push(tx("num", x, y, s, anchor));
        ob.push({ k: 0, b: [x0, y - 9, x0 + w, y + 4] });
      }
      out.push(table(xb), axes(xb));
      out.push(ghost(G), ghost(C2));
      out.push(dash(G[0] - 40, G[1], G[0] + 90, G[1]), dash(C2[0] + R, C2[1], C2[0] + 60, C2[1]));
      ob.push(seg([G[0] - 40, G[1]], [G[0] + 90, G[1]], 0.6), seg([C2[0] + R, C2[1]], [C2[0] + 60, C2[1]], 0.6),
        { k: 1, c: G, r: R }, { k: 1, c: C2, r: R }, { k: 0, b: [xb + 10, TY1 - 52, xb + 62, TY1] });
      // ball 2: along the line through the centres
      var p2 = add(C2, E2, KP * m.v2p), a2 = Math.max(KA * m.v2p, MIN), q2 = add(p2, E2, R + 3), tip2 = add(q2, E2, a2);
      if (KP * m.v2p > 2 * R) {
        var s2 = [C2[0] + E2[0] * R, C2[1] + E2[1] * R], e2 = [p2[0] - E2[0] * R, p2[1] - E2[1] * R];
        out.push(dash(s2[0], s2[1], e2[0], e2[1]));
        ob.push(seg(s2, e2, 0.6));
      }
      top.push(ball(p2, 2), oarrow(q2, E2, a2));
      ob.push({ k: 1, c: p2, r: R }, seg(q2, tip2, 7));
      var l2 = vlab("2", true, m.v2p, t);
      if (phi < 40) vput(tip2[0] - 4, tip2[1] + 22 - 8 * phi / 40, l2, "end", m.v2p);
      else if (phi < 70) vput(tip2[0] + 6, tip2[1] + 4, l2, "start", m.v2p);
      else vput(tip2[0], tip2[1] + 16, l2, "middle", m.v2p);
      if (phi > TOL) { out.push(arc(C2, RA, -phi)); arcob(C2, phi, 1); }
      // ball 1: at a right angle to ball 2, or stopped at the place of the hit
      if (m.v1p < TOL) {
        top.push(ball(G, 1));
        vput(G[0], G[1] - R - 6, vlab("1", true, 0, t), "middle", 0);
      } else {
        var p1 = add(G, E1, KP * m.v1p), a1 = Math.max(KA * m.v1p, MIN), q1 = add(p1, E1, R + 3), tip1 = add(q1, E1, a1);
        if (KP * m.v1p > 2 * R) {
          var s1 = [G[0] + E1[0] * R, G[1] + E1[1] * R], e1 = [p1[0] - E1[0] * R, p1[1] - E1[1] * R];
          out.push(dash(s1[0], s1[1], e1[0], e1[1]));
          ob.push(seg(s1, e1, 0.6));
        }
        top.push(ball(p1, 1), oarrow(q1, E1, a1));
        ob.push({ k: 1, c: p1, r: R }, seg(q1, tip1, 7));
        var l1 = vlab("1", true, m.v1p, t);
        if (d1 >= 60) vput(tip1[0] + 10, tip1[1] + 4, l1, "start", m.v1p);
        else vput(tip1[0] - 4, tip1[1] - 8 - (d1 < 30 ? 8 * (30 - d1) / 30 : 0), l1, "end", m.v1p);
        out.push(arc(G, RA, d1));
        arcob(G, d1, -1);
        // the right angle between the two path lines, which meet at the centre of ball 1 at the hit
        out.push('<polyline class="line" style="fill:none;stroke-width:0.8" points="' +
          pts([add(G, E1, 7), add(add(G, E1, 7), E2, 7), add(G, E2, 7)]) + '"/>');
      }
      // the balls, arrows and labels over the lines; the labels of the two angles last, when all else is in ob
      out.push.apply(out, top);
      if (phi >= 15) angLab(C2, phi, 1);
      if (m.v1p >= TOL && d1 >= 15) angLab(G, d1, -1);
      function arcob(c, a, sg) {
        for (var k = 0; k <= 8; k++) {
          var b = a * k / 8 * D2R;
          ob.push({ k: 1, c: [c[0] + RA * Math.cos(b), c[1] + sg * RA * Math.sin(b)], r: 0.6 });
        }
      }
      // the first place, inside the angle near its arc, else outside it, where the label touches nothing
      function angLab(c, a, sg) {
        var cand = [], dr, i;
        for (dr = 10; dr <= 26; dr += 2) {
          [0.5, 0.4, 0.6, 0.3, 0.7, 0.2, 0.8].forEach(function (u) { cand.push([u * a, RA + dr]); });
        }
        for (dr = 10; dr <= 22; dr += 4) {
          [a + 25, -25, a + 40, -40].forEach(function (b) { cand.push([b, RA + dr]); });
        }
        for (i = 0; i < cand.length; i++) {
          var b = cand[i][0] * D2R, r = cand[i][1], x = c[0] + r * Math.cos(b), y = c[1] + sg * r * Math.sin(b);
          var bx = [x - LW, y - LH, x + LW, y + LH];
          if (clear(bx)) {
            out.push(tx("num", x, y + 4, t.num(a, 0) + "\u00b0"));
            ob.push({ k: 0, b: bx });
            return;
          }
        }
      }
      function clear(bx) {
        if (bx[0] < xb + 6 || bx[2] > xb + PW - 6 || bx[1] < TY0 + 3 || bx[3] > TY1 - 3) return false;
        for (var i = 0; i < ob.length; i++) if (hits(bx, ob[i])) return false;
        return true;
      }
      out.push(tx("lab", xa + PW / 2, SH - 6, WORDS.a[vi]), tx("lab", xb + PW / 2, SH - 6, WORDS.b[vi]));
      return out.join("");
    }
  };
})());
