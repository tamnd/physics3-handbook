/* E3, chapter 12, fig:grt-resolve. Two close lines through a grating, and where the pair merges, computed, not
   simulated. Each line has the shape of eq:grt-pattern near one order, in the form of the still figure
   e3-12-resolve (line of figs/E3/_e3_12.py): I_k(lambda) = w_k sinc^2(pi m N (lambda - lambda_k) / lambda_k), with
   sinc x = sin x / x; the sum of the two lines is drawn solid, each line thin and dashed. The irradiance is in units
   of the top of the weaker line.
   Inputs: the number N of lit lines on a slider of log10 N from 2 to 3.699 (N from 100 to 5000, rounded to a whole
   number; the start 2.9943 gives N = 987), the order m (1, 2 or 3), the step delta lambda between the two lines
   (0.05 to 2.00 nm, the mean kept at 589.29 nm; the start 0.597 nm is the D lines of sodium) and the weights
   (0: the shorter line twice as bright, as D2 against D1; 1: equal). The window of the plot is the mean +- 3 delta
   lambda, at least +- 0.6 nm, sampled at 40 points per half width lambda / (mN), from 1500 to 16000 points, then
   thinned to the lowest and highest point in each half unit of the picture.
   The tops are the local maxima of the sum, above half the weaker weight, between the two lines widened by one half
   width on each side, found on a fine grid and refined by golden sections; the dip is the lowest value between the
   two tops (refined the same way) over the lower top. With one top the pair makes one peak, and the dip is null.
   The sentence says one (one peak), shoulder (dip above 0.9 of the lower top), rayleigh (equal lines, dip from 0.7
   to 0.9), gap (dip below 0.05) or split.
   At the start values, N = 987, m = 1, the D lines and 2 : 1, the plot is panel (b) of the still figure: D1 shows as
   a shoulder after a dip of 1.6 percent. */
phbFigure("grt-resolve", (function () {
  "use strict";
  var W = 400, H = 252, LM = 589.29;
  var PX0 = 44, PX1 = 388, PT = 26, PB = 176, YM = 3.2, SY = (PB - PT) / YM;
  var WORDS = {
    en: { sum: "sum", each: "each line", one: "one peak", dip: "dip: ", ofl: " of the lower top", half: "half width",
      w21: "weights 2 : 1", weq: "equal weights" },
    vi: { sum: "tổng", each: "từng vạch", one: "một đỉnh", dip: "chỗ lõm: ", ofl: " của đỉnh thấp hơn",
      half: "nửa độ rộng", w21: "tỉ lệ 2 : 1", weq: "hai vạch bằng nhau" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function mn(s) { return String(s).replace(/-/g, "\u2212"); }   // a true minus sign
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function sym(a, k) {
    return it(a) + '<tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) {
    var n = Math.round(Math.pow(10, clamp(v.lg, 2, Math.log10(5000))));
    return { n: Math.max(100, Math.min(5000, n)), m: Math.round(clamp(v.m, 1, 3)),
      dl: Math.round(1000 * clamp(v.dl, 0.05, 2)) / 1000, eq: Number(v.eq) >= 0.5 ? 1 : 0 };
  }
  function sinc2(x) { if (Math.abs(x) < 1e-9) return 1; var s = Math.sin(x) / x; return s * s; }

  // the two lines and their sum
  function pair(v) {
    var R = v.m * v.n, l2 = LM - v.dl / 2, l1 = LM + v.dl / 2, w2 = v.eq ? 1 : 2, w1 = 1;
    function one(l, lk) { return sinc2(Math.PI * R * (l - lk) / lk); }
    return { R: R, l2: l2, l1: l1, w2: w2, w1: w1, a: function (l) { return w2 * one(l, l2); },
      b: function (l) { return w1 * one(l, l1); }, s: function (l) { return w2 * one(l, l2) + w1 * one(l, l1); } };
  }

  // golden sections for a top (sign 1) or a bottom (sign -1) of g between lo and hi
  function golden(g, lo, hi, sign) {
    var k, r = (Math.sqrt(5) - 1) / 2;
    for (k = 0; k < 80; k++) {
      var p = hi - r * (hi - lo), q = lo + r * (hi - lo);
      if (sign * g(p) > sign * g(q)) hi = q; else lo = p;
    }
    return (lo + hi) / 2;
  }

  // the tops of the sum and the dip between them
  function tops(P, hw) {
    var lo = P.l2 - hw, hi = P.l1 + hw, h = Math.max(Math.min(hw, P.l1 - P.l2) / 60, (hi - lo) / 20000);
    var n = Math.ceil((hi - lo) / h), ys = [], i, t = [], cut = 0.5 * Math.min(P.w1, P.w2);
    for (i = 0; i <= n; i++) ys.push(P.s(lo + i * h));
    for (i = 1; i < n; i++) {
      if (ys[i] > ys[i - 1] && ys[i] >= ys[i + 1] && ys[i] > cut) {
        var x = golden(P.s, lo + (i - 1) * h, lo + (i + 1) * h, 1);
        t.push({ i: i, x: x, y: P.s(x) });
      }
    }
    if (t.length > 2) t = t.sort(function (a, b) { return b.y - a.y; }).slice(0, 2);
    t.sort(function (a, b) { return a.x - b.x; });
    if (t.length < 2) return { t: t, dip: null, at: null };
    var best = t[0].i;
    for (i = t[0].i; i <= t[1].i; i++) if (ys[i] < ys[best]) best = i;
    var xm = golden(P.s, lo + Math.max(best - 1, t[0].i) * h, lo + Math.min(best + 1, t[1].i) * h, -1);
    var dip = P.s(xm) / Math.min(t[0].y, t[1].y);
    if (dip > 1 - 1e-9) return { t: [t[0].y >= t[1].y ? t[0] : t[1]], dip: null, at: null };
    return { t: t, dip: dip, at: xm };
  }

  function model(v0) {
    var v = inputs(v0), P = pair(v), hw = LM / P.R, T = tops(P, hw), dip = T.dip, say;
    if (dip === null) say = "one";
    else if (dip > 0.9) say = "shoulder";
    else if (v.eq && dip >= 0.7) say = "rayleigh";
    else if (dip < 0.05) say = "gap";
    else say = "split";
    return { n: v.n, m: v.m, dl: v.dl, eq: v.eq, R: P.R, rl: LM / v.dl, hw: hw, l2: P.l2, l1: P.l1,
      nt: T.t.length, dip: dip, dp: dip === null ? null : 100 * (1 - dip), at: T.at, say: say };
  }

  // a step of the ticks for a window of the half width hwin, from 4 to 8 ticks
  function tickStep(hwin) {
    var s = [0.1, 0.2, 0.5, 1, 2], k;
    for (k = 0; k < s.length; k++) if (2 * hwin / s[k] <= 8) return s[k];
    return 2;
  }

  // the sum, sampled finely and thinned to the lowest and highest point in each half unit of the picture
  function curve(g, L0, L1, n, X, Y) {
    var pts = [], j, col = -1, lo = null, hi = null;
    function flush() {
      if (lo === null) return;
      if (lo[2] <= hi[2]) { pts.push(lo); if (hi !== lo) pts.push(hi); } else { pts.push(hi); pts.push(lo); }
    }
    for (j = 0; j <= n; j++) {
      var l = L0 + (L1 - L0) * j / n, x = X(l), c = Math.floor(2 * (x - PX0)), p = [x, Y(g(l)), j];
      if (c !== col) { flush(); col = c; lo = hi = p; }
      else { if (p[1] > lo[1]) lo = p; if (p[1] < hi[1]) hi = p; }
    }
    flush();
    return pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
  }

  function draw(v0, m, t) {
    var w = WORDS[t.lang] || WORDS.en, out = [], k, v = inputs(v0), P = pair(v);
    function num(x, d) { return mn(t.num(x, d)); }
    var hwin = Math.max(3 * m.dl, 0.6), L0 = LM - hwin, L1 = LM + hwin;
    function X(l) { return PX0 + (PX1 - PX0) * (l - L0) / (L1 - L0); }
    function Y(i) { return PB - SY * Math.min(i, YM + 0.05); }
    out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
    out.push(tx("num", 10, 14, it("N") + " = " + m.n + ",  " + it("m") + " = " + m.m + ",  " +
      (m.eq ? w.weq : w.w21)));
    out.push(ln("path", 238, 10.5, 258, 10.5, ' style="stroke-width:1.4"'), tx("num", 262, 14, w.sum));
    out.push(ln("alt", 300, 10.5, 320, 10.5), tx("num", 324, 14, w.each));
    // the axes
    for (k = 1; k <= 3; k++) out.push(ln("grid", PX0, Y(k), PX1, Y(k)));
    for (k = 0; k <= 3; k++) out.push(tx("num", PX0 - 7, Y(k) + 3.5, num(k, 0), "end"));
    out.push(tx("num", PX0 - 7, PT - 2, it("I"), "end"));
    out.push(ln("axis", PX0, PB, PX1, PB), ln("axis", PX0, PB, PX0, PT - 4));
    var st = tickStep(hwin), dg = st < 1 ? 1 : 0;
    for (k = Math.ceil((L0 - 1e-9) / st); k * st <= L1 + 1e-9; k++) {
      var lt = k * st, xt = X(lt);
      if (xt < PX0 + 12 || xt > PX1 - 12) continue;
      out.push(ln("tick", xt, PB, xt, PB + 3), tx("num", xt, PB + 13, num(lt, dg), "middle"));
    }
    out.push(tx("num", PX1, PB + 28, it("λ") + " (nm)", "end"));
    // each line, dashed, and the sum
    var n = Math.max(1500, Math.min(16000, Math.ceil(40 * 2 * hwin / m.hw)));
    out.push('<polyline class="alt" points="' + curve(P.a, L0, L1, n, X, Y) + '"/>');
    out.push('<polyline class="alt" points="' + curve(P.b, L0, L1, n, X, Y) + '"/>');
    out.push('<polyline class="path" style="stroke-width:1.4" points="' + curve(P.s, L0, L1, n, X, Y) + '"/>');
    // the names of the two lines, over the sum at each line, outward
    var named = Math.abs(m.dl - 0.597) < 1e-9;
    var n2 = named ? "D" + '<tspan class="sub" dy="3">2</tspan><tspan dy="-3">\u200b</tspan>' : sym("λ", "1");
    var n1 = named ? "D" + '<tspan class="sub" dy="3">1</tspan><tspan dy="-3">\u200b</tspan>' : sym("λ", "2");
    var gap = X(m.l1) - X(m.l2) < 36;
    out.push(tx("num", X(m.l2) - (gap ? 6 : 4), Math.max(PT + 4, Y(P.s(m.l2)) - 6), n2, "end"));
    out.push(tx("num", X(m.l1) + (gap ? 6 : 4), Math.max(PT + 4, Y(P.s(m.l1)) - 6), n1, "start"));
    // the dip
    if (m.at !== null) out.push('<circle class="dot" cx="' + f(X(m.at)) + '" cy="' + f(Y(P.s(m.at))) + '" r="2.4"/>');
    // the numbers under the plot
    out.push(tx("num", 10, 222, "δ" + it("λ") + " = " + num(m.dl, 3) + " nm,  " + it("λ") + "/δ" + it("λ") + " = " +
      num(m.rl, 1) + ",  ℛ = " + it("m") + it("N") + " = " + m.R));
    out.push(tx("num", 10, 240, w.half + " " + it("λ") + "/(" + it("m") + it("N") + ") = " + num(m.hw, 4) + " nm,  " +
      (m.dip === null ? w.one : w.dip + num(m.dip, 3) + w.ofl)));
    return out.join("");
  }

  return { view: "0 0 " + W + " " + H, model: model, draw: draw };
})());
