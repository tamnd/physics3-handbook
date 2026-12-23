/* B1, chapter 3, fig:bnc-spring-damper. The spring and damper model of a bounce, eq:bnc-spring-damper, for the model
   tennis ball of figs/B1/_b1_03.py: a ball of m = 57.7 g that reaches the floor at v = sqrt(2 g 2.54 m) = 7.06 m/s.
   The reader sets the stiffness k and the damping b. While the ball touches the floor, x(t) =
   (v/w_d) exp(-gamma t/2) sin(w_d t), with w_0 = sqrt(k/m), gamma = b/m and w_d = sqrt(w_0^2 - gamma^2/4); the
   force of the floor is F = k x + b dx/dt. Over the slider ranges gamma < 2 w_0, so the motion is always under
   damped. The readout gives e = exp(-pi gamma/(2 w_d)) (eq:bnc-damper-e), the contact time t_c = pi/w_d
   (eq:bnc-contact-time), the peak force and the largest squash, all in closed form: the peak of F is where
   tan(w_d t + phi) = 2 w_d/gamma, or at the touch when that point comes before it. Left: the model at its largest
   squash; right: F against t, with the same spring and no damper dashed. At 24.6 kN/m and 6.9 N s/m it is the still
   picture: t_c = 4.83 ms, e = 0.75, a peak of 236 N and a squash of 9.4 mm. */
phbFigure("bnc-spring-damper", (function () {
  var G = 9.81, M = 0.0577, V = Math.sqrt(2 * G * 2.54);
  var W = 480, H = 240, GY = 212, HR = 100, SQ = 2.2, SX = 46, DX = 122, BX = 84, BR = 30;   // the model, left
  var X0 = 214, X1 = 466, YT = 30, YB = 200, TM = 14, F0 = -100, F1 = 400;                 // the force, right
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function PX(t) { return X0 + (X1 - X0) * t / TM; }
  function PY(F) { return YB - (YB - YT) * (F - F0) / (F1 - F0); }
  function solve(k, b) {      // k in N/m, b in N s/m
    var w0 = Math.sqrt(k / M), g = b / M, wd = Math.sqrt(w0 * w0 - g * g / 4), th = Math.atan2(2 * wd, g);
    var tm = th / wd, phi = Math.atan2(b, (k - b * g / 2) / wd), tp = Math.max(0, (th - phi) / wd);
    function F(t) {
      var E = Math.exp(-g * t / 2), s = Math.sin(wd * t), c = Math.cos(wd * t);
      return k * V / wd * E * s + b * V * E * (c - g / (2 * wd) * s);
    }
    return { tc: Math.PI / wd, e: Math.exp(-Math.PI * g / (2 * wd)), tp: tp, fp: F(tp),
      xm: V / wd * Math.exp(-g * tm / 2) * Math.sin(wd * tm), F: F };
  }
  function spring(x, y0, y1) {    // a zigzag spring from the floor at y0 up to y1
    var n = 12, w = 9, s = [f(x) + "," + f(y0), f(x) + "," + f(y0 - 6)], k;
    for (k = 1; k < n; k++) s.push(f(x + (k % 2 ? -w : w)) + "," + f(y0 - 6 - (y0 - y1 - 12) * k / n));
    s.push(f(x) + "," + f(y1 + 6), f(x) + "," + f(y1));
    return '<polyline class="line" style="stroke-width:1.2" fill="none" points="' + s.join(" ") + '"/>';
  }
  function damper(x, y0, y1) {    // a cup on a rod from the floor and a piston on a rod from the plate
    var mid = (y0 + y1) / 2, w = 9;
    return ln("line", x, y0, x, mid + 9) +
      '<polyline class="line" style="stroke-width:1.2" fill="none" points="' + f(x - w) + "," + f(mid - 9) + " " +
      f(x - w) + "," + f(mid + 9) + " " + f(x + w) + "," + f(mid + 9) + " " + f(x + w) + "," + f(mid - 9) + '"/>' +
      ln("line", x - w + 3, mid + 2, x + w - 3, mid + 2) + ln("line", x, mid + 2, x, y1);
  }
  function arrow(x, y1, y2) {    // a vertical dimension line with a head at each end
    var d = y2 > y1 ? 1 : -1, s = [ln("axis", x, y1, x, y2)];
    if (Math.abs(y2 - y1) > 7) {
      s.push('<path class="fill-ink" d="M ' + f(x) + " " + f(y1) + " l -2.5 " + f(5 * d) + " h 5 z\"/>");
      s.push('<path class="fill-ink" d="M ' + f(x) + " " + f(y2) + " l -2.5 " + f(-5 * d) + " h 5 z\"/>");
    }
    return s.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = solve(1000 * v.k, v.b);
      return { e: s.e, tc: 1000 * s.tc, fp: s.fp, xm: 1000 * s.xm, loss: 1 - s.e * s.e, say: v.b > 0 ? "run" : "elastic" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      var s = solve(1000 * v.k, v.b), s0 = solve(1000 * v.k, 0);
      // the model at its largest squash, over the plate at the touch (dashed)
      var top = GY - HR, plate = top + SQ * m.xm;
      out.push('<rect class="ground" x="14" y="' + GY + '" width="140" height="8"/>');
      out.push(ln("ref", 26, top, 146, top));
      out.push('<circle class="ref" cx="' + BX + '" cy="' + f(top - BR - 2) + '" r="' + BR + '"/>');
      out.push(spring(SX, GY, plate), damper(DX, GY, plate));
      out.push('<rect class="fill-ink" x="' + (SX - 16) + '" y="' + f(plate - 2) + '" width="' + (DX - SX + 32) + '" height="4"/>');
      out.push('<circle class="body" cx="' + BX + '" cy="' + f(plate - BR - 2) + '" r="' + BR + '"/>');
      out.push(tx("lab", BX, plate - BR + 2, it("m")));
      out.push(tx("lab", SX - 14, (GY + plate) / 2 + 4, it("k"), "end"));
      out.push(tx("lab", DX + 13, (GY + plate) / 2 + 4, it("b"), "start"));
      if (SQ * m.xm > 9) out.push(arrow(150, top, plate));
      out.push(tx("lab", 152, plate + 15, it("x") + sub("m"), "middle"));
      out.push(tx("num", 14, 18, vi ? "ở độ nén lớn nhất" : "at the largest squash", "start"));

      // the force of the floor against the time
      for (k = 0; k <= 4; k++) out.push(ln("grid", X0, PY(100 * k), X1, PY(100 * k)));
      for (k = 0; k <= 4; k++) out.push(tx("num", X0 - 4, PY(100 * k) + 3.5, String(100 * k), "end"));
      for (k = 0; k <= 7; k++) {
        out.push(ln("tick", PX(2 * k), YB, PX(2 * k), YB + 3));
        out.push(tx("num", PX(2 * k), YB + 13, String(2 * k)));
      }
      out.push(ln("muted", X0, PY(0), X1, PY(0)));
      var a = [], d = [];
      for (k = 0; k <= 200; k++) {
        var t0 = s0.tc * k / 200, t1 = s.tc * k / 200;
        a.push(f(PX(1000 * t0)) + "," + f(PY(s0.F(t0))));
        d.push(f(PX(1000 * t1)) + "," + f(PY(s.F(t1))));
      }
      if (v.b > 0) out.push('<polyline class="alt" points="' + a.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + d.join(" ") + '"/>');
      out.push(ln("ref", PX(m.tc), YB, PX(m.tc), YT));
      out.push(tx("lab", PX(m.tc) + 4, YB - 6, it("t") + sub("c"), "start"));
      if (v.b > 0) {
        out.push('<circle class="dot-a" cx="' + f(PX(0)) + '" cy="' + f(PY(v.b * V)) + '" r="3"/>');
        out.push(tx("lab", PX(0) + 6, PY(v.b * V) + 13, it("bv"), "start"));
      }
      out.push('<circle class="dot-a" cx="' + f(PX(1000 * s.tp)) + '" cy="' + f(PY(m.fp)) + '" r="3.5"/>');
      out.push(tx("lab a", PX(1000 * s.tp) + 7, PY(m.fp) - 5, t.num(m.fp, 0) + "\u00a0N", "start"));
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("lab", X0 + 4, YT - 10, it("F") + " (N)", "start"));
      out.push(tx("lab", X1, YB + 28, it("t") + " (ms)", "end"));
      return out.join("");
    },
  };
})());
