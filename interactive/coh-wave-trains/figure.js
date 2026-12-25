/* E3, chapter 8, fig:coh-fade. The fringes of the model with random jumps (eq:coh-mean-cos, eq:coh-model-fringes),
   computed, not simulated. The phase of the light jumps to a new random value at random moments, on average once in
   the time tau0, so two equal beams of irradiance I_1 with the delay tau between them give
     I / (2 I_1) = 1 + exp(-|tau|/tau0) cos(2 pi nu0 tau),
   with the visibility V = exp(-|tau|/tau0) and the delay in coherence times r = |tau|/tau0. The reader sets tau0
   from 2/nu0 to 40/nu0 and the delay nu0 tau from 0 to 80 periods. The sentence says "strong" for V >= 0.5
   (r <= ln 2 = 0.693), "fading" for 0.05 <= V < 0.5 and "gone" for V < 0.05 (r > ln 20 = 2.996, about 3 tau0).
   The picture: I / (2 I_1) against nu0 tau from 0 to 80, sampled 24 times in each period, with the envelope
   1 +- exp(-tau/tau0) dashed, grey lines at tau0, 2 tau0 and 3 tau0, a dot at the reader's delay, and on the right a
   bar of height V (full height 1) with its value. At the start values, tau0 = 10/nu0 and nu0 tau = 0, the curve is
   the right half (0 to 40 periods) of the still picture e3-08-fade (a), drawn from -40 to 40 with tau0 = 10/nu0,
   and runs on to 80 periods. */
phbFigure("coh-wave-trains", (function () {
  var W = 400, H = 250, DM = 80;                        // the end of the delay axis, in periods 1/nu0
  var PX = [40, 328], PT = 40, PB = 196, YM = 2;        // the plot: I / (2 I_1) from 0 to 2
  var BX = 354, BW = 14;                                // the bar of the visibility
  var WORDS = {
    en: { delay: "delay" },
    vi: { delay: "độ trễ" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) { return { tau0: clamp(v.tau0, 2, 40), d: clamp(v.d, 0, DM) }; }
  function vis(d, tau0) { return Math.exp(-Math.abs(d) / tau0); }

  function plot(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], k, n = DM * 24;
    function X(q) { return x0 + (x1 - x0) * q / DM; }
    function Y(y) { return PB - (PB - PT) * y / YM; }
    out.push(tx("lab", 10, 16, it("I") + "/2" + sym("I", "1")));
    // text with a subscript is placed from its start (an estimate of its width), not by its end or middle
    out.push(tx("lab", x1 - 62, 16, sym("τ", "0") + " = " + t.num(v.tau0, 0) + "/" + sym("ν", "0")));
    // grey lines at tau0, 2 tau0 and 3 tau0, named above the plot when they are far enough apart
    var gap = (x1 - x0) * v.tau0 / DM, names = ["", "2", "3"];
    for (k = 1; k <= 3 && k * v.tau0 <= DM; k++) {
      out.push(ln("grid", X(k * v.tau0), PT, X(k * v.tau0), PB));
      if (k === 1 || gap >= 24) out.push(tx("lab", X(k * v.tau0) - (k === 1 ? 6 : 11), PT - 6, names[k - 1] + sym("τ", "0")));
    }
    for (k = 0; k <= YM; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k), x1, Y(k)));
      out.push(tx("num", x0 - 4, Y(k) + 3.5, t.num(k, 0), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = 0; k <= DM; k += 20) {
      out.push(ln("tick", X(k), PB, X(k), PB - 4), tx("num", X(k), PB + 13, t.num(k, 0), "middle"));
    }
    out.push(tx("lab", (x0 + x1) / 2 - (t.lang === "vi" ? 26 : 24), PB + 30, w.delay + " " + sym("ν", "0") + it("τ")));
    var up = [], dn = [], pts = [];
    for (k = 0; k <= 200; k++) {
      var q = DM * k / 200, e = vis(q, v.tau0);
      up.push(f(X(q)) + "," + f(Y(1 + e)));
      dn.push(f(X(q)) + "," + f(Y(1 - e)));
    }
    out.push('<polyline class="alt" points="' + up.join(" ") + '"/>');
    out.push('<polyline class="alt" points="' + dn.join(" ") + '"/>');
    for (k = 0; k <= n; k++) {
      var p = DM * k / n;
      pts.push(f(X(p)) + "," + f(Y(1 + vis(p, v.tau0) * Math.cos(2 * Math.PI * p))));
    }
    out.push('<polyline class="path" style="stroke-width:1" points="' + pts.join(" ") + '"/>');
    out.push('<circle class="dot-a" cx="' + f(X(v.d)) + '" cy="' + f(Y(m.I)) + '" r="3.5"/>');
    return out.join("");
  }

  // the bar of the visibility: full height for V = 1
  function bar(v, m, t) {
    var out = [], h = (PB - PT) * m.V;
    out.push(tx("lab", BX + BW / 2 - 4, PT - 6, it("V")));
    out.push('<rect class="fill-a" x="' + f(BX) + '" y="' + f(PB - h) + '" width="' + BW + '" height="' + f(h) + '"/>');
    out.push('<rect class="muted" x="' + f(BX) + '" y="' + f(PT) + '" width="' + BW + '" height="' + f(PB - PT) + '"/>');
    out.push(tx("num", BX + BW + 4, PT + 3.5, t.num(1, 0)), tx("num", BX + BW + 4, PB + 3.5, t.num(0, 0)));
    out.push(tx("num", BX + BW / 2, PB + 16, t.num(m.V, 2), "middle"));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), V = vis(v.d, v.tau0);
      var say = V >= 0.5 ? "strong" : V >= 0.05 ? "fading" : "gone";
      return { V: V, r: v.d / v.tau0, I: 1 + V * Math.cos(2 * Math.PI * v.d), say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + plot(v, m, t, w) + bar(v, m, t);
    },
  };
})());
