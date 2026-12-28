/* S15, chapter 7, fig:mom-collide (03-mom-elastic.md, ex:mom-elastic-carts), the moving version of the still
   figs/S15/s15-07-collide.py. Two carts on a level track, cart 1 behind cart 2, the positive direction to the right.
   The reader sets m_1, m_2, the signed velocities v_1 and v_2 and the coefficient of restitution e of
   @eq:mom-restitution. With M = m_1 + m_2 and p = m_1 v_1 + m_2 v_2, the velocities after the hit are
   v_1' = (p - m_2 e (v_1 - v_2)) / M and v_2' = (p + m_1 e (v_1 - v_2)) / M, so the total momentum stays p and the
   carts separate at e times the speed of approach; e = 0 gives @eq:mom-sticky, and e = 1 with v_2 = 0 gives
   @eq:mom-elastic-1 and @eq:mom-elastic-2. If v_1 is not above v_2, cart 1 never reaches cart 2: no collision.
   The drawing is the still: (a) before and (b) after, each with the two carts (the length of a cart grows with its
   mass), their velocities as open arrows (14 px for each m/s, signed, at least 16 px long), and below them the bars
   of momentum (below the base line when negative) and of kinetic energy, on scales that fill the room, the same
   before and after. A dashed line marks the
   total before in each group; when e < 1 a dashed outline on the bar K' shows the kinetic energy that the hit takes.
   At the start (2.0 kg at 3.0 m/s on 1.0 kg at rest, e = 1) it shows v_1' = 1.0 m/s, v_2' = 4.0 m/s and the bars
   of the still: p_total = 6.0 kg m/s and K = 9.0 J before and after. */
phbFigure("mom-collide", (function () {
  var TOL = 1e-9;
  var SW = 560, SH = 280, PX = [0, 285], PW = 275;
  var YT = 84, YV = 42, CH = 16, KV = 14, YB = 196, UP = 66, DN = 46, YG = 117;
  var C1 = 70, C2 = 195, BW = 22, DX = [0, 32, 80], GP = 22, GK = 152;
  var WORDS = {
    pos: ["positive", "chi\u1ec1u d\u01b0\u01a1ng"],
    p: ["momentum", "\u0111\u1ed9ng l\u01b0\u1ee3ng"],
    k: ["kinetic energy", "\u0111\u1ed9ng n\u0103ng"],
    a: ["(a) before", "(a) tr\u01b0\u1edbc va ch\u1ea1m"],
    b: ["(b) after", "(b) sau va ch\u1ea1m"],
    none1: ["no collision:", "kh\u00f4ng c\u00f3 va ch\u1ea1m:"],
    none2: ["cart 1 never reaches cart 2", "xe l\u0103n 1 kh\u00f4ng ch\u1ea1m t\u1edbi xe l\u0103n 2"]
  };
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
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function clean(x) { return Math.abs(x) < TOL ? 0 : x; }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline; pr adds a
  // prime after the letter, before the subscript
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sym(c, s, i, pr) {
    return it(c, s) + (pr ? '<tspan class="' + c + '">\u2032</tspan>' : "") +
      (i ? '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>' : "");
  }
  // one digit when the value is a whole number of tenths, as the still writes 3.0 m/s, else two
  function dg(x) { return Math.abs(x * 10 - Math.round(x * 10)) < 1e-6 ? 1 : 2; }
  // a cart of mass m, its middle at x, its wheels on the track: a grey body with the name inside, the mass below
  function cart(x, m, i, t) {
    var w = 26 + 16 * m, r = Math.max(3.5, 0.1 * w), yb = YT - 2 * r, out = "";
    out += rect("ground", x - w / 2, yb - CH, w, CH, ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.1"');
    out += circ("body", x - w / 2 + 1.6 * r, YT - r, r) + circ("body", x + w / 2 - 1.6 * r, YT - r, r);
    out += tx("num", x, yb - 4, sym("num", "m", i));
    return out + tx("num", x, YT + 14, t.num(m, 1) + " kg");
  }
  // a velocity on the line: an open arrow (paper fill, ink outline) of KV px for each m/s (at least 16 px), centred
  // over the cart, with its label above; a cart at rest gets the label only
  function vel(x, v, name, pr, t) {
    var s = v < 0 ? -1 : 1, a = Math.max(KV * Math.abs(v), 16), L = s * a, h = 9, x0 = x - L / 2, x1 = x + L / 2;
    var lab = sym("num", "v", name, pr) + " = ";
    if (Math.abs(v) < 0.005) return tx("num", x, YV + 4, lab + "0");
    var xb = x1 - s * h, p = [[x1, YV], [xb, YV - 7], [xb, YV - 3]];
    if (a > h) p.push([x0, YV - 3], [x0, YV + 3]);
    p.push([xb, YV + 3], [xb, YV + 7]);
    return pg("body", p, ' style="stroke-width:1.1;stroke-linejoin:miter"') +
      tx("num", x, YV - 11, lab + t.num(v, dg(v)).replace("-", "\u2212") + " m/s");
  }
  // a bar of the value val on the base line YB, its middle at x, k px for each unit, with its label under the bar
  // (or under the base line when the bar is up or missing)
  function bar(x, val, k, strong, label) {
    if (Math.abs(val) < TOL) val = 0;
    var h = k * val, out = "";
    if (Math.abs(h) > 0.4) {
      out += rect("soft", x - BW / 2, Math.min(YB, YB - h), BW, Math.abs(h),
        strong ? ' style="fill:var(--accent, #a1381b);fill-opacity:0.5"' : "");
    }
    return out + tx("num", x, YB + Math.max(0, h < 0 ? -h : 0) + 13, label);
  }
  function group(x0, g, vals, k, names, total) {
    var out = "", i;
    for (i = 0; i < 3; i++) out += bar(x0 + g + BW / 2 + DX[i], vals[i], k, i === 2, names[i]);
    out += ln("axis", x0 + g - 6, YB, x0 + g + DX[2] + BW + 6, YB);
    out += ln("ref", x0 + g - 6, YB - k * total, x0 + g + DX[2] + BW + 6, YB - k * total);
    return out;
  }
  function panel(x0, m1, m2, w1, w2, pr, t) {
    var out = ln("line", x0 + 6, YT, x0 + PW - 6, YT);
    out += cart(x0 + C1, m1, "1", t) + cart(x0 + C2, m2, "2", t);
    return out + vel(x0 + C1, w1, "1", pr, t) + vel(x0 + C2, w2, "2", pr, t);
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var P = v.m1 * v.v1 + v.m2 * v.v2, K = 0.5 * v.m1 * v.v1 * v.v1 + 0.5 * v.m2 * v.v2 * v.v2;
      if (v.v1 <= v.v2 + TOL) {
        return { app: null, u1: null, u2: null, sep: null, P: clean(P), Pp: null, K: K, Kp: null, dK: null,
          say: "none" };
      }
      var M = v.m1 + v.m2, a = v.v1 - v.v2, say;
      var u1 = (P - v.m2 * v.e * a) / M, u2 = (P + v.m1 * v.e * a) / M;
      var Kp = 0.5 * v.m1 * u1 * u1 + 0.5 * v.m2 * u2 * u2;
      if (v.e < TOL) say = "sticky";
      else if (v.e > 1 - TOL) say = Math.abs(v.m1 - v.m2) < TOL ? "swap" : "elastic";
      else say = "partial";
      return { app: a, u1: clean(u1), u2: clean(u2), sep: clean(u2 - u1), P: clean(P), Pp: clean(v.m1 * u1 + v.m2 * u2),
        K: K, Kp: Kp, dK: clean(Kp - K), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, xa = PX[0], xb = PX[1], A = "num", none = m.say === "none";
      // (a) before: the carts, the positive direction, the bars p_1, p_2, p_total and K_1, K_2, K
      out.push(panel(xa, v.m1, v.m2, v.v1, v.v2, false, t));
      out.push(ln("line", xa + 8, 13, xa + 36, 13, ' style="stroke-width:1"'));
      out.push(pg("fill-ink head", [[xa + 43, 13], [xa + 36, 9.5], [xa + 36, 16.5]]));
      out.push(tx("lab", xa + 48, 17, WORDS.pos[vi], "start"));
      // the scales of the bars: they fill the room (at most 200 px for each unit),
      // the same before and after; the bars of momentum have UP px above the base line and DN px below it
      var pb = [v.m1 * v.v1, v.m2 * v.v2, m.P], kb = [0.5 * v.m1 * v.v1 * v.v1, 0.5 * v.m2 * v.v2 * v.v2, m.K];
      var pa = none ? [] : [v.m1 * m.u1, v.m2 * m.u2, m.Pp], ka = none ? [] : [0.5 * v.m1 * m.u1 * m.u1,
        0.5 * v.m2 * m.u2 * m.u2, m.Kp];
      var hi = Math.max.apply(null, pb.concat(pa, [0])), lo = -Math.min.apply(null, pb.concat(pa, [0]));
      var KP = Math.min(200, hi > TOL ? UP / hi : 200, lo > TOL ? DN / lo : 200), KK = Math.min(200, m.K > TOL ? UP / m.K : 200);
      out.push(group(xa, GP, pb, KP,
        [sym(A, "p", "1"), sym(A, "p", "2"), sym(A, "p", "total")], m.P));
      out.push(group(xa, GK, kb, KK,
        [sym(A, "K", "1"), sym(A, "K", "2"), sym(A, "K")], m.K));
      // (b) after: the same, or the words of no collision
      if (none) {
        out.push(ln("line", xb + 6, YT, xb + PW - 6, YT));
        out.push(tx("lab", xb + PW / 2, YT + 40, WORDS.none1[vi]));
        out.push(tx("lab", xb + PW / 2, YT + 56, WORDS.none2[vi]));
      } else {
        out.push(panel(xb, v.m1, v.m2, m.u1, m.u2, true, t));
        out.push(group(xb, GP, pa, KP,
          [sym(A, "p", "1", 1), sym(A, "p", "2", 1), sym(A, "p", "total", 1)], m.P));
        out.push(group(xb, GK, ka, KK,
          [sym(A, "K", "1", 1), sym(A, "K", "2", 1), sym(A, "K", "", 1)], m.K));
        // the kinetic energy that the hit takes: a dashed outline from K' up to K, named when it is tall enough
        var hl = -KK * m.dK, xk = xb + GK + DX[2];
        if (hl > 0.4) {
          out.push(rect("alt", xk, YB - KK * m.K, BW, hl, ' style="fill:none"'));
          if (hl >= 15) out.push(tx(A, xk + BW / 2, YB - KK * m.K + hl / 2 + 4, "\u0394" + it(A, "K")));
        }
      }
      [xa, xb].forEach(function (x0, i) {
        if (!(i && none)) {
          out.push(tx("num", x0 + GP + 51, YG, WORDS.p[vi]));
          out.push(tx("num", x0 + GK + 51, YG, WORDS.k[vi]));
        }
        out.push(tx("lab", x0 + PW / 2, SH - 5, (i ? WORDS.b : WORDS.a)[vi]));
      });
      return out.join("");
    }
  };
})());
