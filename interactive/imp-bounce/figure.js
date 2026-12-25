/* S15, chapter 6, fig:imp-bounce (02-imp-impulse.md, ex:imp-bounce), the moving version of the still
   figs/S15/s15-06-bounce.py. The ball of _s15_06a.py (BNC_*): m = 0.50 kg hits a wall at 6.0 m/s, the positive
   direction away from the wall (to the right), so v_initial = -6.0 m/s and p_initial = -3.0 kg m/s. The slider sets
   the speed of the bounce, v_final, from 0 (a stop) to 6.0 m/s (back at the full speed, a perfect bounce); the text
   has 4.0 m/s and says that real balls lie between these two limits. Then p_final = m v_final, and by the
   impulse-momentum theorem the impulse of the wall, almost the whole net force in the short contact, is
   J = Delta p = p_final - p_initial. The text gives no time of contact; it says only "if the two contacts last the
   same time". So the contact is held at 10 ms, the time of chk:imp-impulse 3 and 5, where 3.0 kg m/s in 0.010 s
   (the stop of this ball) gives 300 N. The force of the wall is drawn as a triangle over the 10 ms, as the kick of
   ex:imp-kick: its area (1/2) Delta t (2 F_avg) is J, its peak is twice the mean F_avg = J / Delta t. The drawing:
   (a) the three rows of the still, the ball before with p_initial, after with p_final (or p_final = 0 at the wall)
   and the change of momentum Delta p = J, all to one scale, 28 px for each kg m/s, with a dashed mark at the
   Delta p of a stop and the positive direction under them; (b) the force of the wall against time, the shaded
   triangle of this bounce, the dashed outline of the stop for comparison, and the dashed line of the mean force. At
   the start, 4.0 m/s, the rows are those of panel (b) of the still, with the stop of panel (a) as the dashed mark. */
phbFigure("imp-bounce", (function () {
  var M = 0.50, VI = -6.0, DTMS = 10, TOL = 1e-9;
  var PI = M * VI, DPS = -PI, FS = DPS * 1000 / DTMS;   // the stop: 3.0 kg m/s and a mean of 300 N
  var SW = 560, SH = 250, WX = 18, K = 28, R = 10;
  var YB = 60, YA = 125, YC = 180, XB = 175, XF = 60, X3 = 30;
  var X0 = 332, FY = 196, YT = 32, XS = 15, YS = (FY - YT) / 1200;
  var WORDS = {
    stop: ["stop", "d\u1eebng l\u1ea1i"],
    pos: ["positive", "chi\u1ec1u d\u01b0\u01a1ng"],
    area: ["area = ", "di\u1ec7n t\u00edch = "],
    a: ["(a) momentum before and after", "(a) \u0111\u1ed9ng l\u01b0\u1ee3ng tr\u01b0\u1edbc v\u00e0 sau"],
    b: ["(b) force of the wall against time", "(b) l\u1ef1c c\u1ee7a t\u01b0\u1eddng theo th\u1eddi gian"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pl(c, p, extra) { return '<polyline class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  function hd(x2, y2, ux, h) {
    var w = 0.5 * h, bx = x2 - ux * h;
    return [[x2, y2], [bx, y2 + ux * w], [bx, y2 - ux * w]];
  }
  function head(c, x2, y2, ux, uy, h) {
    var w = 0.5 * h, bx = x2 - ux * h, by = y2 - uy * h;
    return pg(c, [[x2, y2], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  // a momentum on the line: an accent arrow from x to x + L (L may be negative) with an open head (paper fill,
  // accent outline) 8 px long or less, as the hollow heads of momentum in the still figures
  function mom(x, y, L) {
    var s = L < 0 ? -1 : 1, a = Math.abs(L), h = Math.min(8, a), out = "";
    if (a < 0.5) return "";
    if (a > h) out += ln("force", x, y, x + s * (a - h + 1), y, ' style="stroke-width:2.4;stroke-linecap:butt"');
    return out + pg("body head", hd(x + L, y, s, h), ' style="stroke:var(--accent, #a1381b);stroke-width:1.3"');
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var pf = M * v.vf, dp = pf - PI, F = dp * 1000 / DTMS, say;
      if (v.vf < TOL) say = "stop";
      else if (v.vf > -VI - TOL) say = "full";
      else say = "bounce";
      return { vf: v.vf, pi: PI, pf: pf, dp: dp, J: dp, r: dp / DPS, dtms: DTMS, F: F, Fpk: 2 * F, Fs: FS, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, i, A = "num a", u = " kg m/s";
      // (a) the wall, then the rows before, after and the change of momentum, 28 px for each kg m/s
      out.push(rect("ground", 6, 26, WX - 6, 172));
      for (i = 34; i <= 190; i += 10) out.push(ln("muted", 7, i, WX - 1, i - 7));
      out.push(circ("body", XB, YB, R));
      out.push(mom(XB, YB - 18, K * m.pi));
      out.push(tx(A, XB + K * m.pi / 2, YB - 26, sym(A, "p", "initial") + " = " + t.num(m.pi, 1) + u, "middle"));
      if (m.pf < TOL) {
        out.push(circ("body", WX + R, YA, R));
        out.push(tx(A, WX + 2 * R + 8, YA + 4, sym(A, "p", "final") + " = 0"));
      } else {
        out.push(circ("body", XF, YA, R));
        out.push(mom(XF, YA - 18, K * m.pf));
        out.push(tx(A, WX + 16, YA - 26, sym(A, "p", "final") + " = " + t.num(m.pf, 1) + u));
      }
      out.push(mom(X3, YC, K * m.dp));
      out.push(tx(A, X3, YC - 8, "\u0394" + it(A, "p") + " = " + it(A, "J") + " = " + t.num(m.dp, 1) + u));
      out.push(ln("ref", X3 + K * DPS, YC - 3, X3 + K * DPS, YC + 12));
      out.push(tx("num", X3 + K * DPS, YC + 23, WORDS.stop[vi], "middle"));
      // the positive direction, away from the wall
      out.push(ln("line", X3, 218, X3 + 40, 218, ' style="stroke-width:1"'));
      out.push(head("fill-ink head", X3 + 46, 218, 1, 0, 7));
      out.push(tx("lab", X3 + 52, 222, WORDS.pos[vi]));
      out.push(tx("lab", 140, SH - 4, WORDS.a[vi], "middle"));
      // (b) the force of the wall against time over the fixed 10 ms of contact
      var X = function (q) { return X0 + XS * q; }, Y = function (q) { return FY - YS * q; };
      out.push(pl("axis", [[X0, YT - 8], [X0, FY], [X(12.4), FY]]));
      for (i = 0; i <= 12; i += 2) {
        out.push(ln("tick", X(i), FY, X(i), FY + 4));
        out.push(tx("num", X(i), FY + 14, t.num(i, 0), "middle"));
      }
      for (i = 0; i <= 1200; i += 400) {
        out.push(ln("tick", X0 - 4, Y(i), X0, Y(i)));
        out.push(tx("num", X0 - 6, Y(i) + 3.5, t.num(i, 0), "end"));
      }
      out.push(tx("num", X0 + 6, YT - 8, it("num", "F") + " (N)"));
      out.push(tx("num", X(12.4) + 4, FY + 4, it("num", "t") + " (ms)"));
      var tri = function (pk) { return [[X(0), FY], [X(DTMS / 2), Y(pk)], [X(DTMS), FY]]; };
      out.push(pg("soft", tri(m.Fpk), ' style="stroke-width:1.6"'));
      out.push(pl("alt", tri(2 * FS)));
      out.push(ln("ref", X(0), Y(m.F), X(DTMS), Y(m.F)));
      out.push(tx("num", X(DTMS) + 5, Y(m.F) + 4, sym("num", "F", "avg")));
      out.push(tx(A, X(DTMS / 2), FY - 0.22 * YS * m.Fpk + 4, WORDS.area[vi] + it(A, "J"), "middle"));
      // the key: the fixed time of contact and the dashed outline of the stop
      out.push(tx("num", X(7.2), Y(1130), "\u0394" + it("num", "t") + " = " + t.num(DTMS, 0) + " ms"));
      out.push(pl("alt", [[X(7.2), Y(1010)], [X(8.6), Y(1010)]]));
      out.push(tx("lab", X(8.6) + 4, Y(1010) + 4, WORDS.stop[vi]));
      out.push(tx("lab", X(6), SH - 4, WORDS.b[vi], "middle"));
      return out.join("");
    }
  };
})());
