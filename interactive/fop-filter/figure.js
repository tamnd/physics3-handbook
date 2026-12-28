/* E3, chapter 11, fig:fop-lowpass. Cards in the Fourier plane of a 4f system, and the image that the dots they pass
   make (eq:fop-filter), computed, not simulated.
   The mask is the mesh of the chapter: period d = 0.10 mm, open squares a = 0.07 mm; red light of 650 nm, f_1 = f_2 =
   200 mm. Its transform is a grid of dots at X = lambda f m/d = 1.3 m mm, Y = 1.3 n mm, each with the amplitude
   c_m c_n of the square-wave series, c_0 = a/d = 0.7 and c_m = sin(pi m a/d)/(pi m). The dots of |m|, |n| <= 6 are
   kept (169 dots, enough for a sharp mesh); the frame from -4.5 to 4.5 mm shows those of |m|, |n| <= 3 (49 dots),
   and the dots beyond it follow the card (an open card passes them, an iris of D <= 9 mm stops them all).
   Left: the Fourier plane, each dot a small disc shaded by (c_m c_n / c_0^2)^2 on the log scale of the still figures
   (1e-4 and below black, 1 white, 16 equal steps of log10), the card greyed. Right: the image over 4 x 4 periods
   (0.40 mm square, 80 x 80 samples), E(x, y) = sum over the passed dots of c_m c_n e^{-i 2 pi (m x + n y)/d}, with
   the squares centred at (k + 1/2) d (a factor (-1)^(m+n)), and the irradiance |E|^2 in a linear grey scale where 1
   (white) is the brightest sample of the full mesh (1.29 = 1.137^2, the overshoot of the series at the edges), so
   that a card can darken the image; brighter samples are clipped to white.
   Inputs: k, the card: 0 all pass, 1 an iris of diameter D (it passes the dots with sqrt(X^2 + Y^2) <= D/2), 2 a slot
   along x and 3 along y (0.9 mm wide: the middle row or column), 4 a slot along the diagonal m = n (0.9 mm wide),
   5 a dark spot 0.5 mm across on the middle dot, 6 clear (all blocked). D: 0.5 to 9 mm. The reader also taps or
   clicks a dot of the frame to block or pass it; the choice starts from the dots on the screen, it is kept in this
   file (the runtime has inputs only), and it is dropped when k or D moves or the reset button is pressed. A tap
   does not drag, so the figure blocks no scrolling: a finger anywhere on it scrolls the page as usual.
   Readouts: for the iris, the cut-off f_c = D/(2 lambda f) (eq:fop-lowpass) and the finest period 1/f_c; for the
   other cards and the reader's own choice, f_c = null (no round stop) and 1/f_c = 0; the number of the dots that
   pass, of all 169; and the brightest sample of the image, in units of the full mesh.
   The model also gives per, the period of the image along x: d/g, where g is the greatest common divisor of the
   differences of m between the passed dots (null for one dot, an even image), and rng, the spread of the samples
   (max - min) over the top of the full mesh.
   At the start: the iris with D = 3.0 mm, f_c = 11.5 mm^-1; it passes the middle dot and the four nearest (1.3 mm
   out) and stops the diagonal ones (1.84 mm out), and the image keeps the period 0.10 mm with soft edges (panel (b) of
   the still figure e3-11-lowpass). With D = 2.0 mm, f_c = 7.7 mm^-1, only the middle dot passes and the image is even.
   The dark spot was computed as the text asks: it takes c_0^2 = 0.49 from the field everywhere, the open squares and
   the wires come out about equally grey (0.18 and 0.17 of the top on average), and the edges of the squares become
   dark lines (0.07 to 0.09) with bright fringes beside them: the squares show as outlines. */
phbFigure("fop-filter", (function () {
  "use strict";
  var W = 400, H = 268;
  var LAM = 650e-6, F = 200, D0 = 0.1, A0 = 0.07;   // mm
  var LF = LAM * F / D0;                            // 1.3 mm, the step of the dots
  var MM = 6, NM = 2 * MM + 1, MV = 3;               // the dots kept, and those in the frame
  var XM = 4.5;                                      // the frame of the Fourier plane, mm
  var GX = 34, GY = 36, GS = 160, SC = GS / (2 * XM);  // the Fourier plane on the screen (units per mm)
  var PX = 232, PY = 36, PS = 160;                   // the image on the screen
  var NI = 80, HALF = 0.2, DX = 2 * HALF / NI;       // the samples of the image, mm
  var STEPS = 16, LO = -4, LEVELS = 24;
  var SLOT = 0.45, SPOT = 0.25, DOT = 3.6;           // half-widths in mm, and the radius of a dot on the screen
  var WORDS = {
    en: { four: "(a) Fourier plane: tap a dot", img: "(b) image, linear scale", mine: "your choice",
      names: ["all pass", "iris", "slot along x", "slot along y", "slot along a diagonal", "dark spot", "clear: all blocked"],
      wide: "width", across: "diameter", top: "1: top of the full mesh" },
    vi: { four: "(a) mặt phẳng Fourier: chạm một chấm", img: "(b) ảnh, thang tuyến tính", mine: "bạn tự chọn",
      names: ["cho qua hết", "màn chắn sáng", "khe hở dọc x", "khe hở dọc y", "khe hở dọc đường chéo", "chấm tối",
        "chặn hết"],
      wide: "bề rộng", across: "đường kính", top: "1: đỉnh của cả lưới" },
  };
  var SAY = ["all", "iris", "slotx", "sloty", "diag", "spot", "clear"];

  // the reader's choice of dots (1 pass, 0 blocked, index (n + MM) * NM + m + MM), the card and D it began from,
  // and the dots on the screen at the last call of the model
  var live = { pass: null, k: -1, D: -1, shown: null };

  function f(x) { return Number(x).toFixed(2); }
  function mn(s) { return String(s).replace(/-/g, "\u2212"); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function sym(a, k) {
    return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) {
    return { k: Math.round(clamp(v.k, 0, 6)), D: Math.round(10 * clamp(v.D, 0.5, 9)) / 10 };
  }
  function idx(m, n) { return (n + MM) * NM + m + MM; }

  // the amplitudes of the dots, and the phase that puts the squares at (k + 1/2) d
  var C = [];
  for (var q = -MM; q <= MM; q++) C.push(q === 0 ? A0 / D0 : Math.sin(Math.PI * q * A0 / D0) / (Math.PI * q) * (q % 2 ? -1 : 1));
  function cm(m) { return C[m + MM]; }

  // the dots that a card passes
  function card(k, D) {
    var p = new Uint8Array(NM * NM), m, n;
    for (n = -MM; n <= MM; n++) {
      for (m = -MM; m <= MM; m++) {
        var X = m * LF, Y = n * LF, on;
        if (k === 0) on = true;
        else if (k === 1) on = Math.sqrt(X * X + Y * Y) <= D / 2 + 1e-9;
        else if (k === 2) on = Math.abs(Y) < SLOT;
        else if (k === 3) on = Math.abs(X) < SLOT;
        else if (k === 4) on = Math.abs(X - Y) / Math.SQRT2 < SLOT;
        else if (k === 5) on = Math.sqrt(X * X + Y * Y) > SPOT;
        else on = false;
        p[idx(m, n)] = on ? 1 : 0;
      }
    }
    return p;
  }

  // |E|^2 on the samples, row 0 at the top (y = +0.2 mm), column 0 at x = -0.2 mm
  var CS = [], SN = [];   // cos and sin of 2 pi m x / d on the samples (the same for y)
  for (q = -MM; q <= MM; q++) {
    var cr = new Float64Array(NI), sr = new Float64Array(NI);
    for (var s = 0; s < NI; s++) {
      var u = 2 * Math.PI * q * (-HALF + (s + 0.5) * DX) / D0;
      cr[s] = Math.cos(u); sr[s] = Math.sin(u);
    }
    CS.push(cr); SN.push(sr);
  }
  function image(p) {
    var I = new Float64Array(NI * NI), m, n, i, j;
    var RR = [], RI = [], ns = [];
    for (n = -MM; n <= MM; n++) {
      var rr = new Float64Array(NI), ri = new Float64Array(NI), any = false;
      for (m = -MM; m <= MM; m++) {
        if (!p[idx(m, n)]) continue;
        any = true;
        var a = cm(m) * cm(n), co = CS[m + MM], si = SN[m + MM];
        for (i = 0; i < NI; i++) { rr[i] += a * co[i]; ri[i] -= a * si[i]; }   // e^{-i 2 pi m x/d}
      }
      if (any) { RR.push(rr); RI.push(ri); ns.push(n); }
    }
    for (j = 0; j < NI; j++) {
      var jy = NI - 1 - j;                    // row j is y = +0.2 - (j + 1/2) DX, the sample NI - 1 - j of the table
      for (i = 0; i < NI; i++) {
        var er = 0, ei = 0;
        for (var t = 0; t < ns.length; t++) {
          var co2 = CS[ns[t] + MM][jy], si2 = -SN[ns[t] + MM][jy];
          er += RR[t][i] * co2 - RI[t][i] * si2; ei += RR[t][i] * si2 + RI[t][i] * co2;
        }
        I[j * NI + i] = er * er + ei * ei;
      }
    }
    return I;
  }
  var ALL = card(0, 0), TOP = 0;
  (function () { var I = image(ALL); for (var r = 0; r < I.length; r++) if (I[r] > TOP) TOP = I[r]; })();

  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }

  // the taps (in a browser only): a tap on a dot of the frame blocks or passes it, and the figure is drawn again
  // through an input event on its first slider. A click event comes after a tap, never after a scroll, so the page
  // scrolls as usual under a finger.
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function redraw(fig) {
      var el = fig.querySelector('.fig-controls input[data-key="k"]');
      if (el) el.dispatchEvent(new Event("input", { bubbles: true }));
    }
    document.addEventListener("click", function (e) {
      var tg = e.target && e.target.closest ? e.target : null;
      if (!tg) return;
      var b = tg.closest(".fig-reset"), fig;
      if (b) {
        fig = b.closest('figure[data-figure="fop-filter"]');
        if (fig) { live.pass = null; live.k = -1; redraw(fig); }
        return;
      }
      var svg = tg.closest("svg.fig-fop-filter");
      if (!svg || !live.shown) return;
      var pt = svg.createSVGPoint();
      pt.x = e.clientX; pt.y = e.clientY;
      var p = pt.matrixTransform(svg.getScreenCTM().inverse());
      var m = Math.round(((p.x - GX) / SC - XM) / LF), n = Math.round((XM - (p.y - GY) / SC) / LF);
      if (Math.abs(m) > MV || Math.abs(n) > MV) return;
      var dx = p.x - (GX + (m * LF + XM) * SC), dy = p.y - (GY + (XM - n * LF) * SC);
      if (dx * dx + dy * dy > Math.pow(0.5 * LF * SC, 2)) return;
      fig = svg.closest("figure");
      var kin = fig.querySelector('.fig-controls input[data-key="k"]');
      var din = fig.querySelector('.fig-controls input[data-key="D"]');
      var v = inputs({ k: kin ? kin.value : 1, D: din ? din.value : 3 });
      if (!live.pass) { live.pass = Uint8Array.from(live.shown); live.k = v.k; live.D = v.D; }
      live.pass[idx(m, n)] = live.pass[idx(m, n)] ? 0 : 1;
      redraw(fig);
    });
  }
  hook();

  function model(v0) {
    var v = inputs(v0), m, n;
    if (live.pass && (live.k !== v.k || live.D !== v.D)) { live.pass = null; live.k = -1; }
    var mine = !!live.pass, p = mine ? live.pass : card(v.k, v.D);
    live.shown = p;
    var cnt = 0, ms = [], mid = false;
    for (n = -MM; n <= MM; n++) for (m = -MM; m <= MM; m++) if (p[idx(m, n)]) { cnt++; ms.push(m); if (!m && !n) mid = true; }
    var g = 0;
    for (var r = 1; r < ms.length; r++) g = gcd(g, ms[r] - ms[0]);
    var I = image(p), hi = 0, lo = Infinity;
    for (r = 0; r < I.length; r++) { if (I[r] > hi) hi = I[r]; if (I[r] < lo) lo = I[r]; }
    var five = cnt === 5 && mid && p[idx(1, 0)] && p[idx(-1, 0)] && p[idx(0, 1)] && p[idx(0, -1)];
    var say = cnt === 0 ? "clear" : cnt === 1 && mid ? "uniform" : mine ? "mine" : five ? "five" : SAY[v.k];
    var fc = !mine && v.k === 1 ? v.D / (2 * LAM * F) : null;
    return { k: v.k, D: v.D, mine: mine, n: cnt, fc: fc, pm: fc ? 1 / fc : 0, top: hi / TOP, per: g ? D0 / g : null,
      rng: (hi - lo) / TOP, X1: LF, Xd: Math.SQRT2 * LF, pass: p, I: I, say: say };
  }

  function draw(v0, m, t) {
    var v = inputs(v0), w = WORDS[t.lang] || WORDS.en, out = [], i, j, k, a, b;
    function num(x, d) { return mn(t.num(x, d)); }
    function FX(X) { return GX + (X + XM) * SC; }
    function FY(Y) { return GY + (XM - Y) * SC; }
    function shade(x) {
      var s = x <= 1e-4 ? 0 : Math.min(STEPS - 1, Math.floor(STEPS * (Math.log(x) / Math.LN10 - LO) / -LO));
      var gv = Math.round(255 * Math.max(0, s) / (STEPS - 1)), hx = (gv < 16 ? "0" : "") + gv.toString(16);
      return "#" + hx + hx + hx;
    }
    out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
    out.push(tx("num", 10, 14, w.four), tx("num", 206, 14, w.img));
    // (a) the Fourier plane: black, the card greyed, the dots of the frame
    out.push('<rect x="' + GX + '" y="' + GY + '" width="' + GS + '" height="' + GS + '" fill="#000000"/>');
    var x0 = FX(-XM), x1 = FX(XM), y0 = FY(XM), y1 = FY(-XM), frame = "M" + f(x0) + " " + f(y0) + "H" + f(x1) +
      "V" + f(y1) + "H" + f(x0) + "Z", hole = "", edge = "";
    function circ(r) {
      return "M" + f(FX(0) - r) + " " + f(FY(0)) + "a" + f(r) + " " + f(r) + " 0 1 0 " + f(2 * r) + " 0a" + f(r) + " " +
        f(r) + " 0 1 0 " + f(-2 * r) + " 0Z";
    }
    function poly(pts) {
      return pts.map(function (q, s) { return (s ? "L" : "M") + f(FX(q[0])) + " " + f(FY(q[1])); }).join("") + "Z";
    }
    if (!m.mine) {
      var c2 = SLOT * Math.SQRT2;
      if (v.k === 1) { hole = circ(v.D / 2 * SC); edge = hole; }
      else if (v.k === 2) { hole = poly([[-XM, -SLOT], [XM, -SLOT], [XM, SLOT], [-XM, SLOT]]); edge = hole; }
      else if (v.k === 3) { hole = poly([[-SLOT, -XM], [SLOT, -XM], [SLOT, XM], [-SLOT, XM]]); edge = hole; }
      else if (v.k === 4) {
        hole = poly([[-XM, -XM], [-XM + c2, -XM], [XM, XM - c2], [XM, XM], [XM - c2, XM], [-XM, -XM + c2]]);
        edge = hole;
      }
      if (v.k >= 1 && v.k <= 4) out.push('<path fill="#808080" fill-opacity="0.45" fill-rule="evenodd" d="' + frame + hole + '"/>');
      if (v.k === 5) { edge = circ(SPOT * SC); out.push('<path fill="#808080" fill-opacity="0.45" d="' + edge + '"/>'); }
      if (v.k === 6) out.push('<path fill="#808080" fill-opacity="0.45" d="' + frame + '"/>');
    }
    for (b = -MV; b <= MV; b++) {
      for (a = -MV; a <= MV; a++) {
        var cx = FX(a * LF), cy = FY(b * LF), on = m.pass[idx(a, b)];
        var e = Math.pow(cm(a) * cm(b) / (cm(0) * cm(0)), 2);
        out.push('<circle cx="' + f(cx) + '" cy="' + f(cy) + '" r="' + DOT + '" fill="' + (on ? shade(e) : "#000000") +
          '" style="stroke:#7a7a7a;stroke-width:.6"/>');
        if (!on) {
          var h = 2.4;
          out.push('<path style="stroke:#d0d0d0;stroke-width:1;fill:none" d="M' + f(cx - h) + " " + f(cy - h) + "l" +
            f(2 * h) + " " + f(2 * h) + "M" + f(cx - h) + " " + f(cy + h) + "l" + f(2 * h) + " " + f(-2 * h) + '"/>');
        }
      }
    }
    if (edge) out.push('<path style="fill:none;stroke:#ffffff;stroke-width:.9;stroke-dasharray:3 2" d="' + edge + '"/>');
    out.push('<rect class="line" x="' + GX + '" y="' + GY + '" width="' + GS + '" height="' + GS + '" style="fill:none"/>');
    // a clear cover over the plane, where a tap lands (no touch-action: a finger still scrolls the page)
    out.push('<rect x="' + GX + '" y="' + GY + '" width="' + GS + '" height="' + GS +
      '" fill="#000000" fill-opacity="0" style="cursor:pointer"/>');
    for (k = -4; k <= 4; k += 2) {
      out.push(ln("axis", FX(k), GY + GS, FX(k), GY + GS + 3), tx("num", FX(k), GY + GS + 13, num(k, 0), "middle"));
      out.push(ln("axis", GX - 3, FY(k), GX, FY(k)), tx("num", GX - 5, FY(k) + 3.5, num(k, 0), "end"));
    }
    out.push(tx("num", GX + GS / 2, GY + GS + 27, it("X") + " (mm)", "middle"));
    out.push(tx("num", GX - 5, GY - 4, it("Y"), "end"));
    out.push(tx("num", 10, GY + GS + 46, m.mine ? w.mine : w.names[v.k]));
    var line2 = "";
    if (!m.mine && v.k === 1) {
      line2 = it("D") + " = " + num(v.D, 1) + " mm, " + sym("f", "c") + " = " + num(m.fc, 1) + " mm\u207b\u00b9";
    } else if (!m.mine && v.k >= 2 && v.k <= 4) line2 = w.wide + " " + num(2 * SLOT, 1) + " mm";
    else if (!m.mine && v.k === 5) line2 = w.across + " " + num(2 * SPOT, 1) + " mm";
    if (line2) out.push(tx("num", 10, GY + GS + 62, line2));
    // (b) the image: one path for each grey, runs of equal grey along each row of samples
    out.push('<rect x="' + PX + '" y="' + PY + '" width="' + PS + '" height="' + PS + '" fill="#000000"/>');
    var paths = [], BS = PS / NI;
    for (k = 0; k < LEVELS; k++) paths.push([]);
    for (j = 0; j < NI; j++) {
      var prev = -1, start = 0;
      for (i = 0; i <= NI; i++) {
        var s = -1;
        if (i < NI) s = Math.round(Math.min(1, m.I[j * NI + i] / TOP) * (LEVELS - 1));
        if (s !== prev) {
          if (prev > 0) paths[prev].push("M" + start + " " + j + "h" + (i - start));
          prev = s; start = i;
        }
      }
    }
    var grey = [];
    for (k = 1; k < LEVELS; k++) {
      if (!paths[k].length) continue;
      var gv = Math.round(255 * k / (LEVELS - 1)), hx = (gv < 16 ? "0" : "") + gv.toString(16);
      grey.push('<path style="fill:none;stroke:#' + hx + hx + hx + ';stroke-width:1" d="' + paths[k].join("") + '"/>');
    }
    if (grey.length) out.push('<g shape-rendering="crispEdges" transform="translate(' + PX + "," + f(PY + BS / 2) + ") scale(" +
      BS + ')">' + grey.join("") + "</g>");
    out.push('<rect class="line" x="' + PX + '" y="' + PY + '" width="' + PS + '" height="' + PS + '" style="fill:none"/>');
    function IX(x) { return PX + (x + HALF) / (2 * HALF) * PS; }
    function IY(y) { return PY + (HALF - y) / (2 * HALF) * PS; }
    for (k = -2; k <= 2; k++) {
      var xv = k * 0.1, lab = Math.abs(k) === 1 || k === 0;
      out.push(ln("axis", IX(xv), PY + PS, IX(xv), PY + PS + 3), ln("axis", PX - 3, IY(xv), PX, IY(xv)));
      if (lab) out.push(tx("num", IX(xv), PY + PS + 13, num(xv, 1), "middle"), tx("num", PX - 5, IY(xv) + 3.5, num(xv, 1), "end"));
    }
    out.push(tx("num", PX + PS / 2, PY + PS + 27, it("x") + " (mm)", "middle"));
    out.push(tx("num", PX - 5, PY - 4, it("y"), "end"));
    // the grey scale: 0 black, 1 the top of the full mesh
    var cw = PS / LEVELS;
    for (k = 0; k < LEVELS; k++) {
      var gk = Math.round(255 * k / (LEVELS - 1)), hk = (gk < 16 ? "0" : "") + gk.toString(16);
      out.push('<rect x="' + f(PX + k * cw) + '" y="' + (PY + PS + 36) + '" width="' + f(cw + 0.3) + '" height="7" fill="#' +
        hk + hk + hk + '"/>');
    }
    out.push('<rect class="line" x="' + PX + '" y="' + (PY + PS + 36) + '" width="' + PS + '" height="7" style="fill:none"/>');
    out.push(tx("num", PX, PY + PS + 55, "0"), tx("num", PX + PS / 2, PY + PS + 55, w.top, "middle"));
    return out.join("");
  }

  return { view: "0 0 " + W + " " + H, model: model, draw: draw };
})());
