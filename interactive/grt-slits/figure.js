/* E3, chapter 12, fig:grt-n-slits. The pattern of a grating of N slits of width a and period d, computed, not
   simulated: I / I_0 = (sin beta / beta)^2 (sin(N phi / 2) / (N sin(phi / 2)))^2 (eq:grt-pattern), with
   phi = 2 pi u (eq:grt-phase-step) and beta = pi (a / d) u, where u = d sin(theta) / lambda is sin(theta) in units of
   lambda / d. The orders lie at whole u for every N.
   Inputs: N (1 to 40), a / d (0.10 to 1.00) and the place u of the marker (-5 to 5); the reader sets u with its
   slider, or drags the marker along the axis. The phase step is used brought into -180 to 180 degrees: u minus the
   nearest whole number m, times 360 degrees, which changes no length. The sum of the N phasors of length 1 has the
   length |S| = |sin(N phi / 2) / sin(phi / 2)| (eq:grt-sum), and N at phi = 2 pi m (the chain is straight); |S| / N
   is the field of the array in units of its value at an order, and its square is the array factor. The envelope is
   1 at beta = 0. An order m is missing where m a / d is a whole number: there the envelope is zero. The width of an
   order, from its top to its first zero, is 1 / N in u. The highest weak top of the array factor is its largest
   value between 1 / N and 2 / N, found on a scan of 400 steps and refined by golden sections; 0 for N < 3, which has
   no weak top. The sentences take 1 / N and the highest weak top as text, 1 / N with three decimals and the top
   with four, duE and topE in English, duV and topV with a decimal comma in Vietnamese, since these two are not in
   the readout under the figure: for N = 1 there is no order and for N < 3 no weak top, and a number there would
   mean nothing. The picture gives 1 / N, or the words "no orders" for N = 1.
   (a) I / I_0 against u from -5 to 5. The curve is sampled at 16 points per fringe, at least 400 per unit of u, so
   that each zero k / N and each order is a sample (6400 points for N = 40); the points are then thinned to the
   lowest and the highest in each half unit of the picture, so no zero is lost. The envelope is dashed. The orders
   are the whole numbers under the axis; a missing order has a small open circle on the axis and the word "missing"
   under its number (for a = d, where all ten are missing, one sentence instead).
   (b) The chain of the N phasors at the marker, head to tail, each turned by phi from the one before, turned as a
   whole so that the sum lies along x (to the right, or to the left where sin(N phi / 2) / sin(phi / 2) < 0). Each
   phasor has the length |sin beta / beta| / N of a straight chain 170 units long, so a chain at an
   order has the length of the envelope there, and the sum (thick, the accent colour) has the length
   170 |sin beta / beta| |S| / N. When the chain bends, the circle through its corners (radius 1 / (2 sin(phi / 2))
   times the length of a phasor, der:grt-polygon) is dotted, if it fits.
   Only the marker takes a finger: touch-action: none on a clear strip over it, and a touchstart there is stopped,
   so a finger anywhere else scrolls the page. A mouse or a pen may also press anywhere on the plot to move it.
   At the start values, N = 5, a / d = 0.25 and u = 0.3, the plot is panel (b) of the still figure e3-12-n-slits,
   and the marker stands on the first weak top beside the order 0: phi = 108 degrees, |S| = 1.236. */
phbFigure("grt-slits", (function () {
  "use strict";
  var W = 400, H = 312, UR = 5;
  var PX0 = 36, PX1 = 388, SX = (PX1 - PX0) / (2 * UR);    // (a): u from -5 to 5
  var PB = 166, PT = 34, SY = 120;                          // the axis, the top, and the height of I / I_0 = 1
  var BX0 = 10, BX1 = 206, BY0 = 230, BY1 = 306, LC = 170;  // (b): the box of the chain, a straight chain
  var RX = 218;                                             // the numbers beside the chain
  var WORDS = {
    en: { env: "envelope", miss: "missing", all: "every order but 0 is missing", pha: "(b) phasors at the marker",
      none: "no orders" },
    vi: { env: "đường bao", miss: "bị khuyết", all: "mọi bậc trừ bậc 0 đều bị khuyết",
      pha: "(b) chuỗi phasor tại vạch đánh dấu", none: "không có bậc" },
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
    return { n: Math.round(clamp(v.n, 1, 40)), r: Math.round(100 * clamp(v.r, 0.1, 1)) / 100, u: clamp(v.u, -UR, UR) };
  }
  // u minus its nearest whole number, in (-1/2, 1/2]
  function frac(u) {
    var q = u - Math.round(u);
    return q <= -0.5 + 1e-12 ? q + 1 : q;
  }
  // |S| = |sin(N phi / 2) / sin(phi / 2)|, N on an order
  function sum(n, u) {
    var q = frac(u), s = Math.sin(Math.PI * q);
    return Math.abs(s) < 1e-12 ? n : Math.abs(Math.sin(n * Math.PI * q) / s);
  }
  function sinc(b) { return b === 0 ? 1 : Math.sin(b) / b; }
  function env(r, u) { var s = sinc(Math.PI * r * u); return s * s; }
  function af(n, u) { var a = sum(n, u) / n; return a * a; }
  // the highest weak top of the array factor: its largest value between 1/N and 2/N
  function top(n) {
    if (n < 3) return 0;
    var k, best = 1, bv = -1, h = 1 / (400 * n);
    for (k = 1; k < 400; k++) { var x = af(n, 1 / n + k * h); if (x > bv) { bv = x; best = k; } }
    var lo = 1 / n + (best - 1) * h, hi = 1 / n + (best + 1) * h, g = (Math.sqrt(5) - 1) / 2;
    for (k = 0; k < 100; k++) {
      var p = hi - g * (hi - lo), q = lo + g * (hi - lo);
      if (af(n, p) > af(n, q)) hi = q; else lo = p;
    }
    return af(n, (lo + hi) / 2);
  }
  // the missing orders on the plot: m a / d a whole number, m from -5 to 5 but not 0
  function missing(n, r) {
    var out = [];
    if (n < 2) return out;
    for (var m = -UR; m <= UR; m++) if (m !== 0 && Math.abs(m * r - Math.round(m * r)) < 1e-9) out.push(m);
    return out;
  }

  function model(v0) {
    var v = inputs(v0), n = v.n, r = v.r, u = v.u, q = frac(u), S = sum(n, u), E = env(r, u), A = S / n;
    var m = Math.round(u), Em = env(r, m), nq = n * Math.abs(q), k = Math.round(nq), say;
    var miss = missing(n, r), isMiss = miss.indexOf(m) >= 0;
    if (n === 1) say = "one";
    else if (r >= 1) say = "touch";
    else if (nq < 0.2) say = m === 0 ? "centre" : isMiss ? "missing" : Em < 0.02 ? "faint" : "order";
    else if (n === 2) say = "two";
    else if (Math.abs(nq - k) < 0.05) say = k === 1 ? "first" : "zero";
    else say = "weak";
    var tp = top(n), duE = (1 / n).toFixed(3), topE = (Math.round(1e4 * tp + 1e-6) / 1e4).toFixed(4);
    return { n: n, r: r, u: u, phid: 360 * q, S: S, A: A, E: E, I: E * A * A, du: 1 / n, top: tp,
      duE: duE, duV: duE.replace(".", ","), topE: topE, topV: topE.replace(".", ","),
      m: m, mo: mn(m), Em: Em, mr: isMiss ? Math.abs(Math.round(m * r)) : Math.abs(m) * r,
      k: k, z: n - 1, t: n - 2, miss: miss, say: say };
  }

  // the curve of I / I_0, thinned to the lowest and highest point in each half unit of the picture
  function curve(n, r, X, Y) {
    var per = n * Math.max(16, Math.ceil(400 / n)), tot = 2 * UR * per, pts = [], j, col = -1, lo = null, hi = null;
    function flush() {
      if (lo === null) return;
      if (lo[2] <= hi[2]) { pts.push(lo); if (hi !== lo) pts.push(hi); } else { pts.push(hi); pts.push(lo); }
    }
    for (j = 0; j <= tot; j++) {
      var u = -UR + j / per, y = env(r, u) * af(n, u), x = X(u), c = Math.floor(2 * (x - PX0)), p = [x, Y(y), j];
      if (c !== col) { flush(); col = c; lo = hi = p; }
      else { if (p[1] > lo[1]) lo = p; if (p[1] < hi[1]) hi = p; }   // lo: the lowest on the page (largest y)
    }
    flush();
    return pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ");
  }

  // a head of an arrow at (x, y), pointing along (ux, uy), in the class c
  function head(c, x, y, ux, uy, L, w) {
    var bx = x - ux * L, by = y - uy * L;
    return '<polygon class="' + c + '" points="' + f(x) + "," + f(y) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  function chain(m) {
    var out = [], n = m.n, j, q = frac(m.u), ph = 2 * Math.PI * q, l = LC * Math.abs(sinc(Math.PI * m.r * m.u)) / n;
    // the corners, y upwards; the phasor j (from 0) points at (j - (N - 1)/2) phi, so the sum lies along x
    var a0 = -(n - 1) * ph / 2, px = [0], py = [0];
    for (j = 0; j < n; j++) { px.push(px[j] + l * Math.cos(a0 + j * ph)); py.push(py[j] + l * Math.sin(a0 + j * ph)); }
    var x1 = Math.min.apply(null, px), x2 = Math.max.apply(null, px), y1 = Math.min.apply(null, py), y2 = Math.max.apply(null, py);
    // the circle through the corners: centre -l e^{i a0} / (e^{i phi} - 1), radius l / |e^{i phi} - 1|
    var ca = Math.cos(ph) - 1, cb = Math.sin(ph), cd = ca * ca + cb * cb, circ = null;
    if (n >= 3 && l > 0 && cd > 1e-3 && 2 * l / Math.sqrt(cd) <= BY1 - BY0 - 4) {
      var c0 = -l * ca / cd, c1 = l * cb / cd;
      circ = [c0 * Math.cos(a0) - c1 * Math.sin(a0), c0 * Math.sin(a0) + c1 * Math.cos(a0), l / Math.sqrt(cd)];
      x1 = Math.min(x1, circ[0] - circ[2]); x2 = Math.max(x2, circ[0] + circ[2]);
      y1 = Math.min(y1, circ[1] - circ[2]); y2 = Math.max(y2, circ[1] + circ[2]);
    }
    var sy = y2 - y1 < 3 ? 7 : 0;                            // a straight chain would hide the sum: it goes 7 below
    // the chain stays within (1 - cos(t/2)) / t of its length in height for a total turn t, at most 0.36 of 170;
    // should it not fit, it is drawn smaller
    var sc = Math.min(1, (BX1 - BX0) / Math.max(1e-9, x2 - x1), (BY1 - BY0 - sy) / Math.max(1e-9, y2 - y1));
    var ox = (BX0 + BX1) / 2 - sc * (x1 + x2) / 2, oy = (BY0 + BY1) / 2 + sc * (y1 + y2) / 2 - sy / 2;
    function X(x) { return ox + sc * x; }
    function Y(y) { return oy - sc * y; }
    if (circ) {
      out.push('<circle class="ref" style="stroke-dasharray:1.5 2.5" cx="' + f(X(circ[0])) + '" cy="' + f(Y(circ[1])) +
        '" r="' + f(sc * circ[2]) + '"/>');
    }
    if (l * n < 1) {                                         // a missing order: every phasor has the length 0
      out.push('<circle class="dot" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="2.2"/>');
      return out.join("");
    }
    var pts = [];
    for (j = 0; j <= n; j++) pts.push(f(X(px[j])) + "," + f(Y(py[j])));
    out.push('<polyline class="line" style="stroke-width:1" points="' + pts.join(" ") + '"/>');
    if (sc * l >= 7) {
      var hl = Math.min(5, 0.35 * sc * l);
      for (j = 1; j <= n; j++) {
        var dx = Math.cos(a0 + (j - 1) * ph), dy = -Math.sin(a0 + (j - 1) * ph);
        out.push(head("fill-ink head", X(px[j]), Y(py[j]), dx, dy, hl, hl * 0.4));
      }
    }
    out.push('<circle class="dot" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="1.8"/>');
    // the sum, from the tail of the first phasor to the head of the last
    var ex = X(px[n]), ey = Y(py[n]) + sy, sx = X(0), s0 = Y(0) + sy, d = Math.sqrt((ex - sx) * (ex - sx) + (ey - s0) * (ey - s0));
    if (d > 9) {
      var ux = (ex - sx) / d, uy = (ey - s0) / d;
      out.push(ln("force", sx, s0, ex - 6 * ux, ey - 6 * uy), head("fill-a head", ex, ey, ux, uy, 7, 3));
    } else {
      out.push('<circle class="dot-a" cx="' + f(ex) + '" cy="' + f(ey) + '" r="2.6"/>');
    }
    return out.join("");
  }

  function draw(v0, m, t) {
    var w = WORDS[t.lang] || WORDS.en, out = [], k;
    function num(x, d) { return mn(t.num(x, d)); }
    function X(u) { return PX0 + SX * (u + UR); }
    function Y(i) { return PB - SY * i; }
    out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
    // (a) the pattern
    out.push(tx("num", 10, 16, "(a) " + it("I") + "/" + sym("I", "0") + ",  " + it("N") + " = " + m.n + ",  " +
      it("a") + "/" + it("d") + " = " + num(m.r, 2)));
    out.push(ln("alt", 300, 12.5, 320, 12.5), tx("num", 325, 16, w.env));
    for (k = 1; k <= 2; k++) out.push(ln("grid", PX0, Y(k / 2), PX1, Y(k / 2)));
    for (k = 0; k <= 2; k++) out.push(tx("num", PX0 - 8, Y(k / 2) + 3.5, num(k / 2, k === 1 ? 1 : 0), "end"));
    out.push(ln("axis", PX0, PB, PX1, PB), ln("axis", PX0, PB, PX0, PT - 4));
    for (k = -UR; k <= UR; k++) {
      out.push(ln("tick", X(k), PB, X(k), PB + 3));
      out.push(tx("num", X(k), PB + 13, num(k, 0), "middle"));
    }
    out.push(tx("num", PX1 - 44, PB + 37, it("d") + " sin " + it("θ") + "/" + it("λ")));
    var ep = [];
    for (k = 0; k <= 600; k++) { var ue = -UR + 2 * UR * k / 600; ep.push(f(X(ue)) + "," + f(Y(env(m.r, ue)))); }
    out.push('<polyline class="alt" points="' + ep.join(" ") + '"/>');
    out.push('<polyline class="path" style="stroke-width:1.2" points="' + curve(m.n, m.r, X, Y) + '"/>');
    // the missing orders
    m.miss.forEach(function (o) {
      out.push('<circle class="body" style="stroke-width:1.1" cx="' + f(X(o)) + '" cy="' + f(PB) + '" r="3"/>');
      if (m.miss.length <= 4) out.push(tx("num", clamp(X(o), 30, W - 26), PB + 25, w.miss, "middle"));
    });
    if (m.miss.length > 4) out.push(tx("num", X(0), PB + 25, w.all, "middle"));
    // the marker: a mouse may press anywhere on the plot, a finger only on the strip over the marker
    var xm = X(m.u);
    out.push('<rect class="grt-plot" x="' + PX0 + '" y="' + (PT - 6) + '" width="' + (PX1 - PX0) + '" height="' +
      (PB - PT + 14) + '" fill="#000000" fill-opacity="0" style="cursor:crosshair"/>');
    out.push(ln("ref", xm, PB, xm, Y(1.08)));
    out.push('<circle class="dot-a" cx="' + f(xm) + '" cy="' + f(Y(m.I)) + '" r="3.2"/>');
    out.push('<circle class="dot-a" style="stroke:#ffffff;stroke-width:1" cx="' + f(xm) + '" cy="' + f(PB) + '" r="5"/>');
    out.push('<rect class="grt-grab" x="' + f(xm - 11) + '" y="' + (PT - 6) + '" width="22" height="' + (PB - PT + 14) +
      '" fill="#000000" fill-opacity="0" style="touch-action:none;cursor:ew-resize"/>');
    // (b) the chain at the marker, and its numbers
    out.push(tx("num", 10, 222, w.pha));
    out.push(chain(m));
    out.push(tx("num", RX, 240, it("φ") + " = " + num(m.phid, 1) + "\u00b0"));
    out.push(tx("num", RX, 256, "|" + it("S") + "| = " + num(m.S, 3) + ",  |" + it("S") + "|/" + it("N") + " = " +
      num(m.A, 3)));
    out.push(tx("num", RX, 272, "(sin " + it("β") + "/" + it("β") + ")\u00b2 = " + num(m.E, 3)));
    out.push(tx("num", RX, 288, it("I") + "/" + sym("I", "0") + " = " + num(m.I, 4)));
    out.push(tx("num", RX, 304, "δ" + it("u") + (m.n === 1 ? ": " + w.none : " = 1/" + it("N") + " = " + num(m.du, 3))));
    return out.join("");
  }

  // the drag of the marker (in a browser only): it sets the slider u of the figure and sends it an input event, at
  // most once a frame; near a whole number (within 2.5 units of the picture and a quarter of 1/N) it snaps to it
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    var drag = null, queued = null;
    function fire() {
      if (!queued) return;
      var e = queued; queued = null;
      e.dispatchEvent(new Event("input", { bubbles: true }));
    }
    function place(e) {
      var svg = drag.svg, pt = svg.createSVGPoint();
      pt.x = e.clientX; pt.y = e.clientY;
      var q = pt.matrixTransform(svg.getScreenCTM().inverse());
      var u = clamp((q.x - PX0) / SX - UR, -UR, UR), n = drag.n ? Math.round(clamp(drag.n.value, 1, 40)) : 1;
      if (Math.abs(u - Math.round(u)) < Math.min(2.5 / SX, 0.25 / n)) u = Math.round(u);
      drag.el.value = String(Math.round(1000 * u) / 1000);
      if (queued) return;
      queued = drag.el;
      if (window.requestAnimationFrame) window.requestAnimationFrame(fire);
      setTimeout(fire, 40);                               // where frames do not come (a page in the background)
    }
    document.addEventListener("pointerdown", function (e) {
      var tg = e.target && e.target.closest ? e.target : null;
      var svg = tg ? tg.closest("svg.fig-grt-slits") : null;
      if (!svg) return;
      var grab = tg.closest(".grt-grab"), plot = tg.closest(".grt-plot");
      if (!grab && !(plot && e.pointerType !== "touch")) return;
      var fig = svg.closest("figure"), el = fig ? fig.querySelector('.fig-controls input[data-key="u"]') : null;
      if (!el) return;
      e.preventDefault();
      drag = { svg: svg, el: el, n: fig.querySelector('.fig-controls input[data-key="n"]'), id: e.pointerId };
      if (svg.setPointerCapture) { try { svg.setPointerCapture(e.pointerId); } catch (err) { /* no capture */ } }
      place(e);
    });
    document.addEventListener("pointermove", function (e) { if (drag && e.pointerId === drag.id) place(e); });
    function stop(e) { if (drag && e.pointerId === drag.id) { drag = null; fire(); } }
    document.addEventListener("pointerup", stop);
    document.addEventListener("pointercancel", stop);
    // a finger on the marker drags it and does not scroll the page; anywhere else it scrolls as usual. The strip
    // carries touch-action: none in the markup, and since browsers differ on touch-action inside an svg, a touch
    // that starts on it is also stopped here
    document.addEventListener("touchstart", function (e) {
      var tg = e.target && e.target.closest ? e.target : null;
      if (tg && e.cancelable && tg.closest(".grt-grab") && tg.closest("svg.fig-grt-slits")) e.preventDefault();
    }, { passive: false });
  }
  hook();

  return { view: "0 0 " + W + " " + H, model: model, draw: draw };
})());
