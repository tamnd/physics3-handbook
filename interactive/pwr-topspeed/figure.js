/* S15, chapter 5, fig:pwr-topspeed (02-pwr-force-times-velocity.md, ex:pwr-topspeed), the moving version of the
   still figs/S15/s15-05-topspeed.py. The car of _s15_05a.py (TS_*): b = 0.40 kg/m, and the slider P sets the power
   that reaches the wheels, 50 kW at the start, from a small car of 20 kW to a fast car of 130 kW (the advert of the
   opening has 110 kW). At the top speed on a level road the forward push equals the drag b v^2, so P = F v = b v^3
   and v = (P / b)^(1/3), with no rolling resistance and no losses in the drive. The drawing: (a) the car at its top
   speed, with the forward push F (from the front wheel, where the road pushes) and the drag F_D of the same
   length, drawn to one scale of force, and the open arrow of its velocity, drawn to one scale of speed; (b) the power b v^3 against the speed on the axes of the
   still, with the two points of the example (50 kW at 50.0 m/s and 100 kW at 63.0 m/s) and their dashed lines, and
   the point of the slider in the accent colour, with a dashed line down to the speed axis. At the start the point
   of the slider sits on the point of 50 kW, as in the still. */
phbFigure("pwr-topspeed", (function () {
  var B = 0.40, P0 = 50, P2 = 100, TOL = 1e-9;
  var V0 = Math.cbrt(P0 * 1000 / B), V2 = Math.cbrt(P2 * 1000 / B);
  var SW = 560, SH = 228, GY = 150, XF = 150, S = 95, KF = 0.05, KV = 66 / 50;
  var X0 = 292, XS = 3, FY = 178, YT = 28, YS = 1;
  var WORDS = {
    a: ["(a) at the top speed", "(a) \u1edf t\u1ed1c \u0111\u1ed9 t\u1ed1i \u0111a"],
    b: ["(b) power and top speed", "(b) c\u00f4ng su\u1ea5t v\u00e0 t\u1ed1c \u0111\u1ed9 t\u1ed1i \u0111a"],
    sep: [", ", "; "]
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
  function circ(c, x, y, r) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, i) {
    return it(s) + '<tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function head(c, x2, y2, ux, uy) {
    var h = 7, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return pg(c, [[x2, y2], [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  // a car seen from the side, facing right, as car() of figs/S15/_s15_03a.py: its front at XF, its wheels on GY
  function car() {
    var C = function (a, b) { return [XF + S * a, GY - S * b]; };
    var body = [[-1.0, 0.1], [0.0, 0.1], [0.0, 0.25], [-0.08, 0.3], [-0.3, 0.33], [-0.42, 0.5], [-0.78, 0.5],
      [-0.9, 0.33], [-1.0, 0.3]];
    var win = [[-0.45, 0.35], [-0.58, 0.46], [-0.76, 0.46], [-0.84, 0.35]];
    return pg("ground", body.map(function (q) { return C(q[0], q[1]); }), ' style="stroke:var(--ink,#1a1a1a);stroke-width:1.5"') +
      pg("body", win.map(function (q) { return C(q[0], q[1]); }), ' style="stroke-width:1"') +
      circ("body", XF - 0.78 * S, GY - 0.1 * S, 0.1 * S) + circ("body", XF - 0.22 * S, GY - 0.1 * S, 0.1 * S);
  }
  // an open arrow from (x, y) to the right, L long: a white shaft with a head, outlined in thin ink
  function openArrow(x, y, L) {
    var w = 2.6, h = 9.5, bw = 6.6, b = x + L - h;
    return pg("body", [[x, y - w], [b, y - w], [b, y - bw], [x + L, y], [b, y + bw], [b, y + w], [x, y + w]],
      ' style="stroke-width:1"');
  }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var vt = Math.cbrt(v.P * 1000 / B), say;
      if (Math.abs(v.P - P0) < TOL) say = "start";
      else say = v.P > P0 ? "more" : "less";
      return { P: v.P, v: vt, vk: 3.6 * vt, F: B * vt * vt, rP: v.P / P0, rv: vt / V0, k2: Math.cbrt(2), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, i, q;
      // (a) the road, the car, and its velocity, push and drag at the top speed
      out.push(ln("line", 8, GY, 232, GY));
      for (q = 12; q <= 228; q += 8) out.push(ln("muted", q, GY, q - 5, GY + 6));
      out.push(car());
      var Lv = KV * m.v;
      out.push(openArrow(XF - 0.93 * S, GY - 0.7 * S, Lv));
      out.push(tx("lab", XF - 0.93 * S + Lv / 2, GY - 0.7 * S - 10, it("v"), "middle"));
      var L = KF * m.F, yF = GY - 0.06 * S, xF = XF - 0.22 * S, yD = GY - 0.25 * S;
      out.push(ln("vel", xF, yF, xF + L - 6, yF));
      out.push(head("fill-ink head", xF + L, yF, 1, 0));
      out.push(tx("lab", Math.max(xF + L, XF + 4) + 3, yF - 4, it("F")));
      out.push(ln("force", XF, yD, XF - L + 6, yD));
      out.push(head("fill-a head", XF - L, yD, -1, 0));
      out.push(tx("lab a", XF - L - 4, yD + 4, sub("F", "D"), "end"));
      out.push(tx("lab", XF - 0.5 * S, GY + 28, it("P") + " = " + it("F") + " " + it("v"), "middle"));
      out.push(tx("lab", 118, SH - 6, WORDS.a[vi], "middle"));
      // (b) the power b v^3 against the speed, on the axes of the still
      var X = function (s) { return X0 + XS * s; }, Y = function (p) { return FY - YS * p; };
      for (i = 10; i <= 70; i += 10) out.push(ln("grid", X(i), FY, X(i), Y(150)));
      for (i = 50; i <= 150; i += 50) out.push(ln("grid", X0, Y(i), X(70), Y(i)));
      out.push(pl("axis", [[X0, YT - 8], [X0, FY], [X(72), FY]]));
      for (i = 0; i <= 70; i += 10) {
        out.push(ln("tick", X(i), FY, X(i), FY + 4));
        out.push(tx("num", X(i), FY + 14, t.num(i, 0), "middle"));
      }
      for (i = 0; i <= 150; i += 50) {
        out.push(ln("tick", X0 - 4, Y(i), X0, Y(i)));
        out.push(tx("num", X0 - 6, Y(i) + 3.5, t.num(i, 0), "end"));
      }
      out.push(tx("lab", X0 + 6, YT - 6, it("P") + " (kW)"));
      out.push(tx("lab", X(72) + 4, FY + 4, it("v") + " (m/s)"));
      var c = [];
      for (q = 0; q <= 71.5 + TOL; q += 0.5) c.push([X(q), Y(B * q * q * q / 1000)]);
      out.push(pl("line", c));
      out.push(tx("lab", X(71.5) + 4, Y(B * Math.pow(71.5, 3) / 1000) + 6,
        it("P") + " = " + it("b") + it("v") + '<tspan class="sup" dy="-4">3</tspan><tspan dy="4">\u200b</tspan>'));
      // the two points of the example, as in the still
      [[P0, V0], [P2, V2]].forEach(function (p) {
        out.push(pl("ref", [[X(p[1]), FY], [X(p[1]), Y(p[0])], [X0, Y(p[0])]]));
        out.push(circ("dot", X(p[1]), Y(p[0]), 2.6));
        out.push(tx("lab", X(p[1]) - 5, Y(p[0]) - 5,
          t.num(p[0], 0) + " kW" + WORDS.sep[vi] + t.num(p[1], 0) + " m/s", "end"));
      });
      // the point of the slider, with a dashed line down to the speed axis
      out.push(ln("ref", X(m.v), FY, X(m.v), Y(m.P), ' style="stroke:var(--accent,#a1381b)"'));
      out.push(circ("dot-a", X(m.v), Y(m.P), 3.4));
      out.push(tx("lab", X(35), SH - 6, WORDS.b[vi], "middle"));
      return out.join("");
    }
  };
})());
