/* M2, chapter 10, fig:dsp-two-waves. Two waves y1 = cos(k1 x - w1 t) and y2 = cos(k2 x - w2 t) with k1 = 1.1 k and
   k2 = 0.9 k (x in mean wavelengths, k = 2 pi), in step at x = 5 at t = 0. Their sum is
   2 cos(Dk (x - 5 - v_g t)/2) cos(k (x - 5 - v_p t)), eq:dsp-two-wave-sum: the carrier moves at v_p and the envelope
   at v_g = Dw/Dk. The reader sets the time t/t_1 and the ratio v_g/v_p; in the time t_1 a crest moves 2.5 mean
   wavelengths, so the envelope moves 2.5 v_g/v_p. Top: the two waves at the time t (k1 in the accent, k2 dashed).
   Bottom: the sum at t = 0 (grey) and at t (accent), the envelope dashed, and the arrows of the moves v_g t and v_p t
   from x = 5. At the start values, t = t_1 and v_g/v_p = 1/2, the picture is the still picture,
   figs/M2/m2-10-two-waves.py. The names of the curves sit in the right margin at the height where each curve ends,
   at least 12 px apart. */
phbFigure("dsp-two-waves", (function () {
  var W = 340, H = 232, X0 = 12, XS = 26, YA = 34, SA = 14, YB = 150, SB = 22;
  var K = 2 * Math.PI, DK = 0.2 * K, DP1 = 2.5;      // DP1: the move of a crest in the time t_1

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x) { return X0 + XS * x; }
  function curve(c, fn, y0, s) {
    var pts = [];
    for (var i = 0; i <= 600; i++) { var x = 10 * i / 600; pts.push(f(X(x)) + "," + f(y0 - s * fn(x))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function arrow(c, x1, x2, y) {
    return ln(c, x1, y, x2, y) + '<path class="' + c + ' head" d="M' + f(x2) + "," + f(y) + " L" + f(x2 - 5) + "," +
      f(y - 3) + " L" + f(x2 - 5) + "," + f(y + 3) + ' Z"/>';
  }
  function sym(s, sub) {
    return '<tspan class="it">' + s + "</tspan>" + (sub ? '<tspan class="sub" dy="3">' + sub + "</tspan>" : "");
  }
  function vt(sub) { return sym("v", sub) + '<tspan class="it" dy="-3">t</tspan>'; }
  function env(x, dg) { return 2 * Math.cos(DK * (x - 5 - dg) / 2); }
  function total(x, dg, dp) { return env(x, dg) * Math.cos(K * (x - 5 - dp)); }
  // the names at the right ends, at least 14 px apart and inside the band from top to bottom
  function names(list, top, bottom) {
    list.sort(function (a, b) { return a.y - b.y; });
    for (var k = 1; k < list.length; k++) if (list[k].y - list[k - 1].y < 14) list[k].y = list[k - 1].y + 14;
    if (list[0].y < top) { var d = top - list[0].y; list.forEach(function (n) { n.y += d; }); }
    var over = list[list.length - 1].y - bottom;
    if (over > 0) list.forEach(function (n) { n.y -= over; });
    return list.map(function (n) { return tx(n.c, X(10) + 6, n.y + 4, n.s, "start"); }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dp = DP1 * v.t, dg = v.r * dp;
      var say = v.t === 0 ? "start" : v.r === 1 ? "equal" : v.r === 0 ? "fixed" : v.r < 1 ? "slower" : "faster";
      return { dp: dp, dg: dg, ycrest: total(5 + dp, dg, dp), say: say };
    },
    draw: function (v, m, t) {
      var dp = m.dp, dg = m.dg, k;
      var p1 = K * dp + 0.1 * K * dg, p2 = K * dp - 0.1 * K * dg;      // w1 t and w2 t
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (k = 0; k <= 10; k += 2) {
        out.push(ln("grid", X(k), YA - SA * 1.1, X(k), YA + SA * 1.1), ln("grid", X(k), YB - SB * 2.1, X(k), YB + SB * 2.1));
        out.push(tx("num", X(k), YB + SB * 2 + 14, String(k)));
      }
      out.push(ln("axis", X(0), YA, X(10), YA), ln("axis", X(0), YB, X(10), YB));
      out.push(tx("lab", W - 4, YB + SB * 2 + 28, sym("x") + "/" + sym("λ"), "end"));
      // the top: the two waves at the time t
      function y1(x) { return Math.cos(1.1 * K * (x - 5) - p1); }
      function y2(x) { return Math.cos(0.9 * K * (x - 5) - p2); }
      out.push(curve("alt", y2, YA, SA), curve("path", y1, YA, SA));
      out.push(names([{ y: YA - SA * y1(10), s: sym("k", "1"), c: "lab a" },
        { y: YA - SA * y2(10), s: sym("k", "2"), c: "lab" }], YA - SA - 4, YA + SA + 4));
      // the bottom: the sum at t = 0 (grey) and at t (accent), and the envelope at t
      var list = [];
      if (dp > 0) {
        out.push(curve("muted", function (x) { return total(x, 0, 0); }, YB, SB));
        list.push({ y: YB - SB * total(10, 0, 0), s: sym("t") + " = 0", c: "lab" });
      }
      out.push(curve("ref", function (x) { return Math.abs(env(x, dg)); }, YB, SB),
        curve("ref", function (x) { return -Math.abs(env(x, dg)); }, YB, SB));
      out.push(curve("path", function (x) { return total(x, dg, dp); }, YB, SB));
      list.push({ y: YB - SB * total(10, dg, dp), s: sym("t") + " = " + t.num(v.t, 2) + " " + sym("t", "1"), c: "lab a" });
      out.push(names(list, YB - SB * 2 + 8, YB + SB * 2 - 4));
      // the moves of the envelope peak and of one crest from x = 5, with dotted marks as in the still
      var ya = YB - SB * 2.95, yg = YB - SB * 2.35;
      out.push(ln("ref", X(5), YB, X(5), YB - SB * 3.0));
      if (dg > 0.05) {
        out.push(ln("ref", X(5 + dg), YB - SB * 2.0, X(5 + dg), yg), arrow("vel", X(5), X(5 + dg), yg));
      }
      out.push(tx("lab", X(5 + dg) + 4, yg + 4, vt("g"), "start"));
      if (dp > 0.05) {
        out.push(ln("ref", X(5 + dp), YB - SB * 1.0, X(5 + dp), ya), arrow("force", X(5), X(5 + dp), ya));
      }
      out.push(tx("lab a", X(5 + dp) + 4, ya + 4, vt("p"), "start"));
      return out.join("");
    },
  };
})());
