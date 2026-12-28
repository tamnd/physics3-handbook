/* E3, chapter 12, fig:grt-spectrometer. A phone spectrometer: a slit in the focal plane of a collimator of focal
   length f_c = 333 mm (a lens of reading glasses, +3 dioptres), a grating lit square on by its parallel light and a
   camera turned by theta_c, computed, not simulated. First order, sin(theta) = lambda / d (eq:grt-equation with
   theta_i = 0).
   The camera has the focal length f = 3014 pixels and a row of 4032 pixels with its axis at x0 = 2016 (the phone of
   Chapter 4, f = 4.25 mm, pixels 1.41 micrometres apart, f/1.8 so a pupil D = 2.36 mm). A direction theta lands at x
   = x0 + f tan(psi), psi = theta - theta_c, if |psi| < atan(2016 / 3014) = 33.77 degrees.
   Each line on the row is the image of the slit, a rectangle of angular width (w / f_c) / cos(theta)
   (eq:grt-slit-angle with theta_i = 0 and Delta theta_i = w / f_c), so s = f (w / f_c) / (cos(theta) cos^2 psi)
   pixels, convolved with the blur of the pupil, sinc^2 with its first zero at b = f lambda / (D cos^2 psi) pixels
   (the angle lambda / D taken to pixels like any other angle; the factor 1 / cos^2 psi is 1.002 at the D lines with
   theta_c = 50 degrees), and with the pixel, a box of 1 pixel. A pixel reads weight x (rectangle of height 1 * box *
   blur) at its centre, so a slit wider than a pixel and the blur gives the full weight, and a narrower slit gives
   less light. The blur is summed on 121 points over +- 6 b and normalised to 1.
   The step in wavelength from one pixel to the next is d cos(theta) cos^2(psi) / f (eq:grt-pixel with the factor
   cos^2 psi of a pixel off the axis), the slit width in nanometres is d w / f_c (eq:grt-slit-width with m = 1 and
   theta_i = 0), the same at every angle of the camera.
   Gratings: a DVD (d = 740 nm), 1000 and 600 lines per millimetre, a CD (d = 1600 nm). Lamps, air wavelengths from
   the NIST Atomic Spectra Database (Kramida et al., read 22 December 2026): mercury from data/Q1/nist-hg-lines,
   sodium and helium from data/A1/nist-lines, hydrogen (the Balmer lines) from data/Q1/nist-h-lines. The weights are
   the relative intensities of NIST over the strongest line of the lamp, a rough guide only (NIST says they are not
   calibrated, and a lamp differs). The inset zooms on a pair: the D lines of sodium (D2 588.995 nm, D1 589.592 nm)
   and the yellow lines of mercury (576.961 and 579.067 nm); for helium on the line 587.562 nm and for hydrogen on
   H-alpha, 656.279 nm. The pair is split when the light along the row between and around its two lines has two tops,
   on a grid of 400 steps refined by golden sections (two tops whose dip is less than 0.5 percent count as one).
   (a) Top view: the grating, the parallel light from the collimator (a small lens) along its normal, the zero order
   dashed, the first order of 400 to 700 nm in colour (every 5 nm, faint) with the lines of the lamp drawn bright,
   and the camera with its field shaded. The camera may be dragged around the grating (touch-action: none on its
   handle only; a mouse or a pen may also press anywhere on the top view). (b) The row: a strip of colour (each line
   as wide as its slit image and a pixel, as bright as its top pixel), the brightness of each pixel under it, the
   wavelengths on top and the pixels below. (c) The inset: the light of the row around the pair (solid), each line by
   itself (dashed), and the pixels (dots).
   At the start values, a DVD, sodium, theta_c = 50 degrees and w = 0.10 mm, the numbers are those of
   ex:grt-phone-dispersion: D lines at 52.75 and 52.82 degrees, 4.0 pixels apart, 0.148 nm per pixel, the slit 0.222
   nm or 1.5 pixels, the pupil 0.75 pixels. */
phbFigure("grt-spectrometer", (function () {
  "use strict";
  var W = 400, H = 296;
  var F = 3014, NX = 4032, X0 = 2016, FC = 333, DP = 2.36, HALF = Math.atan(X0 / F);
  var GX = 30, GY = 156, RF = 112, RC = 126;                // (a): the grating and the radii of the fan and camera
  var IX0 = 192, IX1 = 390, IT = 38, IB = 148;              // (c): the inset
  var SX0 = 20, SX1 = 388, ST = 198, SB = 211, PB = 260, PH = 42;   // (b): the strip and the plot under it
  var GRATINGS = [740, 1000, 1e6 / 600, 1600];
  var LAMPS = [
    { lines: [[404.6565, 1], [407.7837, 1000 / 12000], [435.8335, 1], [546.075, 0.5], [567.581, 0.05],
      [576.961, 1000 / 12000], [579.067, 900 / 12000], [580.3782, 400 / 12000], [671.634, 0.05],
      [690.746, 1000 / 12000]], pair: [5, 6] },
    { lines: [[588.995095, 1], [589.592424, 0.5]], pair: [0, 1] },
    { lines: [[388.8648, 1], [402.61914, 0.1], [447.14802, 0.4], [501.56783, 0.2], [587.5621, 1],
      [667.8151, 0.2]], pair: [4] },
    { lines: [[656.279, 1], [486.135, 0.36], [434.0472, 0.18], [410.1734, 0.14], [397.0075, 0.06],
      [388.9064, 0.14], [383.5397, 0.06]], pair: [0] },
  ];
  var WORDS = {
    en: { a: "(a) top view", b: "(b) one row of the sensor", px: "pixel", off: "off the sensor",
      inset: ["(c) the yellow lines of mercury", "(c) the D lines of sodium", "(c) the line 587.56 nm of helium",
        "(c) H\u03b1, 656.28 nm"], apart: " px apart", slit: "slit ", pupil: "pupil ",
      grat: ["DVD", "1000 lines/mm", "600 lines/mm", "CD"] },
    vi: { a: "(a) nhìn từ trên xuống", b: "(b) một hàng điểm ảnh của cảm biến", px: "điểm ảnh", off: "ngoài cảm biến",
      inset: ["(c) hai vạch vàng của thủy ngân", "(c) hai vạch D của natri", "(c) vạch 587,56 nm của heli",
        "(c) H\u03b1, 656,28 nm"], apart: " điểm ảnh", slit: "khe ", pupil: "con ngươi ",
      grat: ["DVD", "1000 vạch/mm", "600 vạch/mm", "CD"] },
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
  function deg(x) { return x * 180 / Math.PI; }
  function rad(x) { return x * Math.PI / 180; }
  function inputs(v) {
    return { tc: Math.round(10 * clamp(v.tc, 20, 75)) / 10, w: Math.round(100 * clamp(v.w, 0.02, 0.5)) / 100,
      g: Math.round(clamp(v.g, 0, 3)), lamp: Math.round(clamp(v.lamp, 0, 3)) };
  }

  // one line on the row: its angle, pixel, slit image s and blur b (pixels), and the weights of the blur
  function info(lam, wt, d, v) {
    if (lam >= d) return null;
    var th = Math.asin(lam / d), psi = th - rad(v.tc), c2 = Math.cos(psi) * Math.cos(psi);
    var o = { lam: lam, wt: wt, th: th, psi: psi, on: Math.abs(psi) < HALF, xc: X0 + F * Math.tan(psi),
      s: F * (v.w / FC) / (Math.cos(th) * c2), b: F * lam * 1e-6 / (DP * c2) };
    return o;
  }
  var BT = [], BW = [];                                     // the blur, on 121 points over +- 6 (in units of b)
  (function () {
    var k, tot = 0;
    for (k = 0; k <= 120; k++) {
      var t = -6 + k / 10, x = Math.PI * t, p = Math.abs(x) < 1e-9 ? 1 : Math.pow(Math.sin(x) / x, 2);
      p *= (k === 0 || k === 120) ? 0.5 : 1;
      BT.push(t); BW.push(p); tot += p;
    }
    for (k = 0; k <= 120; k++) BW[k] /= tot;
  })();
  // what a pixel centred at x reads from one line
  function val(o, x) {
    var k, sum = 0, h = o.s / 2;
    for (k = 0; k <= 120; k++) {
      var u = x - o.xc - BT[k] * o.b, T = Math.min(h, u + 0.5) - Math.max(-h, u - 0.5);
      if (T > 0) sum += T * BW[k];
    }
    return o.wt * sum;
  }
  function reach(o) { return o.s / 2 + 0.5 + 6 * o.b; }
  function light(L, x) {
    var k, s = 0;
    for (k = 0; k < L.length; k++) if (L[k] && Math.abs(x - L[k].xc) < reach(L[k])) s += val(L[k], x);
    return s;
  }
  function golden(g, lo, hi, sign) {
    var k, r = (Math.sqrt(5) - 1) / 2;
    for (k = 0; k < 50; k++) {
      var p = hi - r * (hi - lo), q = lo + r * (hi - lo);
      if (sign * g(p) > sign * g(q)) hi = q; else lo = p;
    }
    return (lo + hi) / 2;
  }
  // the tops of the light between and around the two lines of the pair: two (split) or one (merged)
  function tops(L, A, B) {
    var lo = A.xc - 1, hi = B.xc + 1, n = 400, h = (hi - lo) / n, ys = [], i, t = [];
    function g(x) { return light(L, x); }
    for (i = 0; i <= n; i++) ys.push(g(lo + i * h));
    for (i = 1; i < n; i++) if (ys[i] > ys[i - 1] && ys[i] >= ys[i + 1]) t.push({ i: i, x: golden(g, lo + (i - 1) * h,
      lo + (i + 1) * h, 1) });
    t.forEach(function (p) { p.y = g(p.x); });
    var keep = [];
    t.forEach(function (p) {                                // a dip of less than 0.5 percent is no dip
      if (!keep.length) { keep.push(p); return; }
      var q = keep[keep.length - 1], j, low = Infinity;
      for (j = q.i; j <= p.i; j++) low = Math.min(low, ys[j]);
      if (low > 0.995 * Math.min(p.y, q.y)) { if (p.y > q.y) keep[keep.length - 1] = p; } else keep.push(p);
    });
    return keep.length;
  }

  function model(v0) {
    var v = inputs(v0), d = GRATINGS[v.g], lamp = LAMPS[v.lamp];
    var L = lamp.lines.map(function (p) { return info(p[0], p[1], d, v); });
    var key = lamp.pair.map(function (k) { return L[k]; });
    var lm = key.reduce(function (a, o) { return a + o.lam; }, 0) / key.length, K = info(lm, 1, d, v);
    var on = key.every(function (o) { return o.on; }), pair = key.length === 2, sep = null, split = null, say;
    if (pair) sep = key[1].xc - key[0].xc;
    if (pair && on) split = tops(L, key[0], key[1]) >= 2 ? "two" : "one";
    var c2 = Math.cos(K.psi) * Math.cos(K.psi);
    if (!on) say = "away";
    else if (!pair) say = "single";
    else if (sep < 3) say = "close";
    else say = split === "two" ? "split" : "merged";
    return { tc: v.tc, w: v.w, g: v.g, lamp: v.lamp, d: d, th: deg(K.th), thA: deg(key[0].th),
      thB: pair ? deg(key[1].th) : null, k: d * Math.cos(K.th) * c2 / F, sn: d * v.w / FC, sp: K.s, pu: K.b,
      sep: sep, split: split, seen: on ? 1 : 0, lo: v.tc - deg(HALF), hi: v.tc + deg(HALF), say: say };
  }

  // the colour of a wavelength: the piecewise linear (r, g, b) of Bruton (1996), dimmed towards 380 and 780 nm,
  // raised to the power 0.8 (wl_lin and mix_hex of figs/E3/_e3_12b.py)
  function colour(w) {
    var r = 0, g = 0, b = 0, k = 1;
    if (w < 380 || w > 780) return "#000000";
    if (w < 440) { r = (440 - w) / 60; b = 1; } else if (w < 490) { g = (w - 440) / 50; b = 1; }
    else if (w < 510) { g = 1; b = (510 - w) / 20; } else if (w < 580) { r = (w - 510) / 70; g = 1; }
    else if (w < 645) { r = 1; g = (645 - w) / 65; } else r = 1;
    if (w < 420) k = 0.3 + 0.7 * (w - 380) / 40; else if (w > 700) k = 0.3 + 0.7 * (780 - w) / 80;
    function hx(c) { var s = Math.round(255 * Math.pow(Math.min(1, k * c), 0.8)).toString(16); return s.length < 2 ? "0" + s : s; }
    return "#" + hx(r) + hx(g) + hx(b);
  }
  function nice(span, most) {
    var s = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000], k;
    for (k = 0; k < s.length; k++) if (span / s[k] <= most) return s[k];
    return 1000;
  }

  function draw(v0, m, t) {
    var w = WORDS[t.lang] || WORDS.en, out = [], k, v = inputs(v0), d = m.d, lamp = LAMPS[v.lamp];
    function num(x, dg) { return mn(t.num(x, dg)); }
    function dir(th, r) { return [GX + r * Math.sin(th), GY - r * Math.cos(th)]; }
    var L = lamp.lines.map(function (p) { return info(p[0], p[1], d, v); });
    out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
    // (a) the top view
    out.push(tx("num", 10, 14, w.a));
    var tc = rad(v.tc), a1 = tc - HALF, a2 = Math.min(tc + HALF, Math.PI / 2), p1 = dir(a1, RF), p2 = dir(a2, RF);
    out.push('<path d="M' + f(GX) + "," + f(GY) + " L" + f(p1[0]) + "," + f(p1[1]) + " A" + RF + "," + RF + " 0 0 1 " +
      f(p2[0]) + "," + f(p2[1]) + ' Z" fill="#9ca3af" fill-opacity="0.22" stroke="none"/>');
    var fan = [];
    for (k = 400; k <= 700; k += 5) {
      if (k >= d) break;
      var e = dir(Math.asin(k / d), RF);
      fan.push(ln("line", GX, GY, e[0], e[1], ' style="stroke:' + colour(k) + ';stroke-opacity:0.35;stroke-width:1"'));
    }
    out.push(fan.join(""));
    L.forEach(function (o) {
      if (!o) return;
      var e = dir(o.th, RF + 6);
      out.push(ln("line", GX, GY, e[0], e[1], ' style="stroke:' + colour(o.lam) + ';stroke-width:1.4"'));
    });
    var z = dir(0, RF);
    out.push(ln("alt", GX, GY, z[0], z[1]), tx("num", GX + 5, z[1] + 4, "0"));
    out.push(ln("axis", GX - 12, GY, GX + 14, GY, ' style="stroke-width:2.6"'));
    out.push('<ellipse class="body" cx="' + f(GX) + '" cy="' + f(GY + 15) + '" rx="7" ry="2"/>');   // the collimator
    out.push(ln("line", GX, GY + 24, GX, GY + 7), '<polygon class="fill-ink head" points="' + f(GX) + "," + f(GY + 2) +
      " " + f(GX - 3) + "," + f(GY + 8) + " " + f(GX + 3) + "," + f(GY + 8) + '"/>');
    // the camera: its axis, its body square to the axis, and the handle
    var c = dir(tc, RC), ca = dir(tc, RC - 9);
    out.push(ln("ref", GX, GY, ca[0], ca[1]));
    out.push('<rect class="body" x="' + f(c[0] - 4.5) + '" y="' + f(c[1] - 8) + '" width="9" height="16" rx="1.5" ' +
      'transform="rotate(' + f(v.tc - 90) + " " + f(c[0]) + " " + f(c[1]) + ')"/>');
    out.push('<circle class="dot-a" cx="' + f(ca[0]) + '" cy="' + f(ca[1]) + '" r="3"/>');
    out.push('<circle class="grs-grab" cx="' + f(c[0]) + '" cy="' + f(c[1]) + '" r="13" fill="#000000" ' +
      'fill-opacity="0" style="touch-action:none;cursor:grab"/>');
    out.push(tx("num", 44, GY + 16, sym("θ", "c") + " = " + num(m.tc, 1) + "\u00b0,  " + w.grat[v.g]));
    // (c) the inset
    out.push(tx("num", IX0, 14, w.inset[v.lamp]));
    var key = lamp.pair.map(function (q) { return L[q]; }), pair = key.length === 2;
    if (!m.seen) {
      out.push(ln("axis", IX0, IB, IX1, IB));
      out.push(tx("num", (IX0 + IX1) / 2, (IT + IB) / 2, w.off + ", " + num(m.th, 2) + "\u00b0", "middle"));
    } else {
      var A = key[0], B = key[key.length - 1], xm = (A.xc + B.xc) / 2;
      var hw = Math.max(8, (B.xc - A.xc) / 2 + Math.max(A.s, B.s) / 2 + 3 * A.b + 3);
      var x0 = xm - hw, x1 = xm + hw, ip, pts = [], top = 0, dots = [];
      var near = L.filter(function (o) { return o && Math.abs(o.xc - xm) < hw + reach(o); });
      for (ip = 0; ip <= 300; ip++) { var xx = x0 + (x1 - x0) * ip / 300, yy = light(near, xx); pts.push([xx, yy]); top = Math.max(top, yy); }
      for (ip = Math.ceil(x0); ip <= Math.floor(x1); ip++) { var yd = light(near, ip); dots.push([ip, yd]); top = Math.max(top, yd); }
      top = top > 0 ? top : 1;
      var IXs = function (x) { return IX0 + (IX1 - IX0) * (x - x0) / (x1 - x0); };
      var IYs = function (y) { return IB - (IB - IT) * y / (1.08 * top); };
      out.push(ln("axis", IX0, IB, IX1, IB));
      var st = nice(x1 - x0, 5);
      for (ip = Math.ceil(x0 / st); ip * st <= x1; ip++) {
        var xt = IXs(ip * st);
        if (xt < IX0 + 10 || xt > IX1 - 10) continue;
        out.push(ln("tick", xt, IB, xt, IB + 3), tx("num", xt, IB + 12, num(ip * st, 0), "middle"));
      }
      out.push(tx("num", IX1, IB + 24, it("x") + " (" + w.px + ")", "end"));
      if (pair) key.forEach(function (o) {
        var q = [];
        for (ip = 0; ip <= 300; ip++) { var xq = x0 + (x1 - x0) * ip / 300; q.push(f(IXs(xq)) + "," + f(IYs(val(o, xq)))); }
        out.push('<polyline class="alt" points="' + q.join(" ") + '"/>');
      });
      out.push('<polyline class="path" style="stroke-width:1.4" points="' + pts.map(function (p) {
        return f(IXs(p[0])) + "," + f(IYs(p[1]));
      }).join(" ") + '"/>');
      dots.forEach(function (p) { out.push('<circle class="dot" cx="' + f(IXs(p[0])) + '" cy="' + f(IYs(p[1])) + '" r="1.8"/>'); });
      var line2 = w.slit + num(m.sp, 2) + " px,  " + w.pupil + num(m.pu, 2) + " px";
      if (pair) line2 = "\u0394" + it("x") + " = " + num(m.sep, 2) + " px,  " + line2;
      out.push(tx("num", IX0, 28, line2));
    }
    // (b) the row: wavelengths on top, the strip, the brightness of each pixel, the pixels below
    function SXp(x) { return SX0 + (SX1 - SX0) * x / NX; }
    var lams = [], step, lab = [], steps = [50, 100, 200], si;
    for (si = 0; si < steps.length; si++) {
      step = steps[si];
      lab = [];
      for (k = Math.ceil(380 / step) * step; k <= 760; k += step) {
        var o = info(k, 1, d, v);
        if (o && o.on && o.xc >= 0 && o.xc <= NX) lab.push([k, SXp(o.xc)]);
      }
      var ok = true;
      for (k = 1; k < lab.length; k++) if (lab[k][1] - lab[k - 1][1] < 30) ok = false;
      if (ok) break;
    }
    lams = lab;
    lams.forEach(function (p, i) {
      out.push(ln("tick", p[1], ST - 3, p[1], ST), tx("num", p[1], ST - 5, num(p[0], 0) + (i === lams.length - 1 ? " nm" : ""), "middle"));
    });
    out.push('<rect x="' + SX0 + '" y="' + ST + '" width="' + (SX1 - SX0) + '" height="' + (SB - ST) +
      '" fill="#000000" stroke="none"/>');
    var ncol = Math.round(2 * (SX1 - SX0)), cols = [], i;
    for (i = 0; i <= ncol; i++) cols.push(0);
    var pix = {};
    L.forEach(function (o) {
      if (!o || !o.on) return;
      var r = reach(o), i0 = Math.max(0, Math.ceil(o.xc - r)), i1 = Math.min(NX - 1, Math.floor(o.xc + r)), pk = 0;
      for (i = i0; i <= i1; i++) { var y = val(o, i); pix[i] = (pix[i] || 0) + y; pk = Math.max(pk, y); }
      var wd = Math.max(1.2, (o.s + 1) * (SX1 - SX0) / NX);
      out.push('<rect x="' + f(SXp(o.xc) - wd / 2) + '" y="' + ST + '" width="' + f(wd) + '" height="' + (SB - ST) +
        '" fill="' + colour(o.lam) + '" fill-opacity="' + f(Math.min(1, Math.pow(pk, 0.8))) + '" stroke="none"/>');
    });
    Object.keys(pix).forEach(function (q) {
      var cc = Math.min(ncol, Math.floor(ncol * (Number(q) + 0.5) / NX));
      cols[cc] = Math.max(cols[cc], pix[q]);
    });
    var pl = [];
    for (i = 0; i <= ncol; i++) pl.push(f(SX0 + i / 2) + "," + f(PB - PH * Math.min(cols[i], 1.05)));
    out.push(ln("axis", SX0, PB, SX1, PB));
    out.push('<polyline class="path" style="stroke-width:1" points="' + pl.join(" ") + '"/>');
    if (m.seen) {
      var xk = SXp((key[0].xc + key[key.length - 1].xc) / 2);
      out.push('<polygon class="fill-a head" points="' + f(xk) + "," + f(SB + 7) + " " + f(xk - 3.5) + "," + f(SB + 1.5) +
        " " + f(xk + 3.5) + "," + f(SB + 1.5) + '"/>');
    }
    for (k = 0; k <= 4000; k += 1000) {
      out.push(ln("tick", SXp(k), PB, SXp(k), PB + 3), tx("num", SXp(k), PB + 13, num(k, 0), "middle"));
    }
    out.push(tx("num", 10, PB + 30, w.b), tx("num", SX1, PB + 30, it("x") + " (" + w.px + ")", "end"));
    return out.join("");
  }

  // the drag of the camera (in a browser only): it sets the slider theta_c of the figure and sends it an input
  // event, at most once a frame
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    var drag = null, queued = null;
    function fire() {
      if (!queued) return;
      var e = queued; queued = null;
      e.dispatchEvent(new Event("input", { bubbles: true }));
    }
    function local(svg, e) {
      var pt = svg.createSVGPoint();
      pt.x = e.clientX; pt.y = e.clientY;
      return pt.matrixTransform(svg.getScreenCTM().inverse());
    }
    function place(e) {
      var q = local(drag.svg, e);
      var a = clamp(deg(Math.atan2(q.x - GX, GY - q.y)), 20, 75);
      drag.el.value = String(Math.round(10 * a) / 10);
      if (queued) return;
      queued = drag.el;
      if (window.requestAnimationFrame) window.requestAnimationFrame(fire);
      setTimeout(fire, 40);                               // where frames do not come (a page in the background)
    }
    document.addEventListener("pointerdown", function (e) {
      var tg = e.target && e.target.closest ? e.target : null;
      var svg = tg ? tg.closest("svg.fig-grt-spectrometer") : null;
      if (!svg) return;
      var grab = tg.closest(".grs-grab"), q = local(svg, e);
      var top = q.x < IX0 - 12 && q.y > 20 && q.y < GY + 24;   // a mouse or a pen anywhere on the top view
      if (!grab && !(top && e.pointerType !== "touch")) return;
      var fig = svg.closest("figure"), el = fig ? fig.querySelector('.fig-controls input[data-key="tc"]') : null;
      if (!el) return;
      e.preventDefault();
      drag = { svg: svg, el: el, id: e.pointerId };
      if (svg.setPointerCapture) { try { svg.setPointerCapture(e.pointerId); } catch (err) { /* no capture */ } }
      place(e);
    });
    document.addEventListener("pointermove", function (e) { if (drag && e.pointerId === drag.id) place(e); });
    function stop(e) { if (drag && e.pointerId === drag.id) { drag = null; fire(); } }
    document.addEventListener("pointerup", stop);
    document.addEventListener("pointercancel", stop);
    // a finger on the camera turns it and does not scroll the page; anywhere else it scrolls as usual. The handle
    // carries touch-action: none in the markup, and since browsers differ on touch-action inside an svg, a touch
    // that starts on it is also stopped here
    document.addEventListener("touchstart", function (e) {
      var tg = e.target && e.target.closest ? e.target : null;
      if (tg && e.cancelable && tg.closest(".grs-grab") && tg.closest("svg.fig-grt-spectrometer")) e.preventDefault();
    }, { passive: false });
  }
  hook();

  return { view: "0 0 " + W + " " + H, model: model, draw: draw };
})());
