/* S15, chapter 6, fig:imp-pulse (03-imp-crashes.md, ex:imp-person), the moving version of the still
   figs/S15/s15-06-pulse.py. The person of _s15_06b.py (P*): m = 70 kg in the Camry of NHTSA test 10146, forward
   positive, stopped from the impact speed 57.09 km/h = 15.858 m/s to rest, so Delta p = -1110.08 kg m/s. The net
   force on the person has the shape pulse() of _s15_06b.py, F = 2 F_avg sin^2(pi t / Delta t) for 0 <= t <= Delta t,
   with F_avg = Delta p / Delta t: its peak is twice its mean, as for the Camry, and its area is F_avg Delta t =
   Delta p. The slider sets Delta t, from the 10 ms of the stop with no belt to 120 ms, the end of the time axis of
   the still; the belt of the example gives 100 ms. The area is found as the text finds areas, by adding 200 strips
   of the pulse, and stays -1110 N s at every Delta t. The drawing is the graph of the still, F_net in kN against t
   in ms on the same axes: the pulse of the slider shaded in the accent colour with the dashed line of its mean, and
   the two pulses of the example (no belt, 10 ms, and belt, 100 ms) as dashed outlines with their mean lines. At the
   start, 10 ms, the pulse of the slider lies on the pulse with no belt, as in the still. */
phbFigure("imp-pulse", (function () {
  var PM = 70.0, V0 = 57.09 / 3.6, G = 9.81, N = 200, T1 = 10, T2 = 100, TOL = 1e-9;
  var PP = PM * V0;
  var SW = 560, SH = 232, X0 = 62, XS = 3.6, YT = 24, FB = 208, YS = (FB - YT) / 260;
  var WORDS = {
    nobelt: ["no belt", "kh\u00f4ng c\u00f3 d\u00e2y"],
    belt: ["belt", "c\u00f3 d\u00e2y"],
    mean: ["mean", "trung b\u00ecnh"],
    pos1: ["forward is positive,", "chi\u1ec1u d\u01b0\u01a1ng h\u01b0\u1edbng v\u1ec1 ph\u00eda tr\u01b0\u1edbc,"],
    pos2: ["so the net force is negative", "n\u00ean h\u1ee3p l\u1ef1c mang d\u1ea5u \u00e2m"],
    area: ["area of the pulse = ", "di\u1ec7n t\u00edch c\u1ee7a xung = "]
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
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  var X = function (q) { return X0 + XS * q; }, Y = function (q) { return YT + YS * (20 - q); };
  // the points of a pulse with the mean force fa (kN) over dt (ms), as pulse() of _s15_06b.py
  function shape(fa, dt) {
    var p = [], k;
    for (k = 0; k <= 120; k++) p.push([X(dt * k / 120), Y(2 * fa * Math.pow(Math.sin(Math.PI * k / 120), 2))]);
    return p;
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var Fa = -PP / v.dt, s = 0, i, say;             // kN, with dt in ms
      for (i = 0; i < N; i++) s += 2 * Fa * Math.pow(Math.sin(Math.PI * (i + 0.5) / N), 2);
      if (Math.abs(v.dt - T1) < TOL) say = "nobelt";
      else if (Math.abs(v.dt - T2) < TOL) say = "belt";
      else say = v.dt < T2 ? "mid" : "long";
      return { dt: v.dt, v0: V0, dp: -PP, Fa: Fa, Fp: 2 * Fa, J: s * v.dt / N, w: -Fa * 1000 / (PM * G), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, i, L = "lab";
      // the axes of the still: t from 0 to 120 ms, F_net from -240 to 20 kN, and the line of zero force
      out.push(pl("axis", [[X0, YT - 8], [X0, FB], [X(124), FB]]));
      for (i = 0; i <= 120; i += 20) {
        out.push(ln("tick", X(i), FB, X(i), FB + 4));
        out.push(tx("num", X(i), FB + 14, t.num(i, 0), "middle"));
      }
      for (i = -200; i <= 0; i += 50) {
        out.push(ln("tick", X0 - (i % 100 ? 2.5 : 4), Y(i), X0, Y(i)));
        if (i % 100 === 0) out.push(tx("num", X0 - 6, Y(i) + 3.5, t.num(i, 0), "end"));
      }
      out.push(ln("muted", X0, Y(0), X(124), Y(0)));
      out.push(tx("num", X0 + 6, YT - 8, sym("num", "F", "net") + " (kN)"));
      out.push(tx("num", X(124) + 4, FB + 4, it("num", "t") + " (ms)"));
      // the pulse of the slider, shaded; then the two pulses of the example, dashed, with their means
      var p = shape(m.Fa, m.dt);
      out.push(pg("fill-soft", p));
      [T1, T2].forEach(function (d) {
        out.push(pl("alt", shape(-PP / d, d)));
        out.push(ln("ref", X(0), Y(-PP / d), X(d), Y(-PP / d)));
      });
      out.push(pl("path", p, ' style="stroke-width:1.6"'));
      out.push(ln("ref", X(0), Y(m.Fa), X(m.dt), Y(m.Fa), ' style="stroke:var(--ink,#1a1a1a)"'));
      // the label of the mean sits beside the end of its line; from 37 ms on, the outline and the mean of the belt
      // pass there, so it goes under the line
      out.push(tx(L, X(m.dt + 3), Y(m.Fa) + (m.dt < 37 ? 4 : 12), WORDS.mean[vi]));
      out.push(tx(L, X(8) + 4, Y(-200) + 4, WORDS.nobelt[vi]));
      out.push(tx(L, X(50), Y(0) - 5, WORDS.belt[vi], "middle"));      // above the line of zero, where nothing moves
      // the sign and the area, in the empty corner at the lower right
      out.push(tx(L, X(60), Y(-140), WORDS.pos1[vi]));
      out.push(tx(L, X(60), Y(-140) + 14, WORDS.pos2[vi]));
      out.push(tx("lab a", X(60), Y(-140) + 34, WORDS.area[vi] + t.num(m.J, 0) + " N s"));
      return out.join("");
    }
  };
})());
