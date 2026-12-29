/* S15, chapter 12, fig:amo-skater (03-amo-spin-energy.md, ex:amo-skater-energy, eq:amo-krot; ex:amo-skater of
   02-amo-conservation.md), the moving version of the still figs/S15/s15-12-skater.py. The skater spins on one skate,
   seen from above, with no outside net torque about the axis of the spin. The reader sets the moment of inertia I
   itself, from 3.5 kg m^2 (the arms out) down to 1.0 kg m^2 (the arms in), in steps of 0.1 kg m^2. The angular
   momentum stays L = 3.5 kg m^2 x 2 pi x 1.00 rad/s = 21.99 kg m^2/s (22.0 in the text, SK_L of _s15_12b.py) at every
   setting, so omega = L / I, the turns each second are omega / (2 pi), and K_rot = L^2 / (2 I) (eq:amo-krot). The
   hands sit at the distance r from the axis given by the body-and-hands model of _s15_12b.py, I = ARM_IB + ARM_C r^2,
   from 0.78 m (arms out) to 0.20 m (arms in), and swing round to the front of the chest as they come in; the
   arms in are bent as in the still (b).
   The play button turns the skater counterclockwise at the current omega, at the true rate; moving the slider while it
   plays changes omega at once, and L stays the same. The reset button of the figure stops the play and turns the
   skater back to the start.
   The drawing: on the left the skater from above (125 px for each metre), the shoulders, the head with the axis at
   its centre, the arms and the hands, and a fixed curved arrow for the counterclockwise turn. On the right the bars of
   I, omega, L and K_rot to the scales of the still (BAR_LEN of _s15_12b.py), each with a dashed outline of its value
   with the arms out; the bar of L never changes. Under the bars: the turns each second, I omega = L and
   K_rot = L^2 / (2 I), and the play button. The bar labels give omega and K_rot to three figures, as the text does.
   At the start (I = 3.5 kg m^2) it shows the still (a): 6.28 rad/s, 22.0 kg m^2/s and 69.1 J. */
phbFigure("amo-skater", (function () {
  var TOL = 1e-9, PI = Math.PI, I1 = 3.5, I2 = 1.0, W1 = 2 * PI * 1.00, L = I1 * W1;
  var R0 = 0.78, R1 = 0.20, C = (I1 - I2) / (R0 * R0 - R1 * R1), IB = I1 - C * R0 * R0;
  var SHO = 0.19, HEAD = 0.10, HAND = 0.035, TURN_IN = 74 * PI / 180;
  // the upper arm and the forearm: 0.27 and 0.32 m with the arms out (straight, 0.19 + 0.59 = 0.78 m), and the
  // 0.17 and 0.22 m of the still with the arms in, a drawing of the shape, not to scale
  var UA0 = 0.27, FA0 = 0.32, UA1 = 0.17, FA1 = 0.218;
  var SW = 560, SH = 300, K = 125, SCX = 138, SCY = 138, RA = 0.9 * K;
  var PX = 292, BX = 334, BU = 150 / 1.05, BH = 16;
  var ROWS = [["I", 0.85 / I1, 40], ["w", 1.05 / (L / I2), 80], ["L", 0.75 / L, 120], ["K", 1.05 / (L * L / (2 * I2)), 160]];
  var WORDS = {
    out: ["arms out", "dang tay"],
    mid: ["arms partly in", "tay kh\u00e9p m\u1ed9t ph\u1ea7n"],
    inn: ["arms in", "kh\u00e9p tay"],
    above: ["seen from above", "nh\u00ecn t\u1eeb tr\u00ean xu\u1ed1ng"],
    turn: [" turn each second", " v\u00f2ng m\u1ed7i gi\u00e2y"],
    turns: [" turns each second", " v\u00f2ng m\u1ed7i gi\u00e2y"],
    play: ["\u25b6 play", "\u25b6 ch\u1ea1y"],
    pause: ["\u275a\u275a pause", "\u275a\u275a t\u1ea1m d\u1eebng"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sp(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  function sq(c) { return '<tspan class="' + c + '">\u00b2</tspan>'; }
  // three figures, as the text gives omega and K_rot: 6.28 and 22.0 rad/s, 69.1 and 242 J
  function d3(x) { return x >= 99.95 ? 0 : (x >= 9.995 ? 1 : 2); }
  // the hands: their distance from the axis for the moment of inertia I, from the model I = ARM_IB + ARM_C r^2
  function hand(I) { return Math.sqrt(Math.max(R1 * R1, (I - IB) / C)); }

  // the play button (in a browser only): it turns the skater at the current omega, at the true rate, by an input event
  // on the slider I once a frame, so that the figure draws again with the new angle. The reset button of the figure
  // stops the play and turns the skater back to the start.
  var live = { on: false, ph: 0, prev: 0, input: null };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function frame(now) {
      if (!live.on || !live.input) return;
      var dt = live.prev ? Math.min(0.1, (now - live.prev) / 1000) : 0;
      live.prev = now;
      live.ph = (live.ph + (L / Math.max(I2, Number(live.input.value))) * dt) % (2 * PI);
      fire();
      window.requestAnimationFrame(frame);
    }
    document.addEventListener("pointerdown", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".amo-play") : null;
      var svg = b ? b.closest("svg.fig-amo-skater") : null;
      var fig = svg ? svg.closest("figure") : null;
      var input = fig ? fig.querySelector('.fig-controls input[data-key="I"]') : null;
      if (!input) return;
      e.preventDefault();
      live.input = input;
      live.on = !live.on;
      if (live.on) { live.prev = 0; window.requestAnimationFrame(frame); }
      fire();
    });
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = b ? b.closest('figure[data-figure="amo-skater"]') : null;
      if (!fig) return;
      live.on = false; live.ph = 0;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var I = v.I, w = L / I, Kr = L * L / (2 * I);
      var m = { I: I, w: w, n: w / (2 * PI), L: I * w, K: Kr, KI: Kr * I, f: I1 / I, r: hand(I) };
      m.say = I > I1 - TOL ? "out" : (I < I2 + TOL ? "in" : "mid");
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"', k;
      var ph = live.ph, c = Math.cos(ph), s = Math.sin(ph);
      // a point of the body (metres, the front toward +y) turned by the angle ph, on the page
      function P(x, y) { return [SCX + K * (x * c - y * s), SCY - K * (x * s + y * c)]; }
      // the fixed curved arrow of the counterclockwise turn, from 40 to 140 degrees
      function Q(a, r) { return [SCX + r * Math.cos(a), SCY - r * Math.sin(a)]; }
      var a0 = 40 * PI / 180, a1 = 140 * PI / 180, ah = a1 - 9 / RA;
      var q0 = Q(a0, RA), q1 = Q(ah, RA), tip = Q(a1, RA), b1 = Q(ah, RA - 4), b2 = Q(ah, RA + 4);
      out.push('<path class="line" d="M ' + f(q0[0]) + " " + f(q0[1]) + " A " + f(RA) + " " + f(RA) + " 0 0 0 " +
        f(q1[0]) + " " + f(q1[1]) + '" style="fill:none;stroke-width:1.3"/>');
      out.push(pg("fill-ink head", [tip, b1, b2]));
      // the shoulders, an oval
      var ov = [];
      for (k = 0; k < 60; k++) { var a = 2 * PI * k / 60; ov.push(P(0.21 * Math.cos(a), 0.11 * Math.sin(a))); }
      out.push(pg("body", ov, ' style="fill:var(--grid0, #e4e4e4);stroke-width:1.4"'));
      // the arms: each hand at the distance r from the axis, turned toward the front as it comes in; the elbow from
      // the lengths of the upper arm and the forearm, on the outer side
      var r = m.r, q = (R0 - r) / (R0 - R1), g = TURN_IN * q, UA = UA0 + (UA1 - UA0) * q, FA = FA0 + (FA1 - FA0) * q, sd;
      for (sd = -1; sd <= 1; sd += 2) {
        var sx = sd * SHO, hx = sd * r * Math.cos(g), hy = r * Math.sin(g);
        var dx = hx - sx, dy = hy, d = Math.min(UA + FA - 1e-6, Math.max(Math.abs(UA - FA) + 1e-6, Math.hypot(dx, dy)));
        var al = (UA * UA - FA * FA + d * d) / (2 * d), hh = Math.sqrt(Math.max(0, UA * UA - al * al));
        var ux = dx / Math.hypot(dx, dy), uy = dy / Math.hypot(dx, dy), nx = sd * uy, ny = -sd * ux;
        var ex = sx + al * ux + hh * nx, ey = al * uy + hh * ny;
        var p0 = P(sx, 0), p1 = P(ex, ey), p2 = P(hx, hy);
        out.push('<polyline class="line" points="' + pts([p0, p1, p2]) + '" style="fill:none;stroke-width:2.2;' +
          'stroke-linejoin:round;stroke-linecap:round"/>');
        out.push(circ("body", p2[0], p2[1], K * HAND, ' style="fill:var(--paper, #fff);stroke-width:1.2"'));
      }
      // the head, with the axis at its centre
      out.push(circ("body", SCX, SCY, K * HEAD, ' style="fill:var(--paper, #fff);stroke-width:1.4"'));
      var nose = P(0, HEAD + 0.025);
      out.push(pg("fill-ink", [nose, P(-0.03, HEAD - 0.005), P(0.03, HEAD - 0.005)]));
      out.push(circ("dot", SCX, SCY, 1.8));
      // the state of the arms, and the view
      var st = m.say === "out" ? WORDS.out : (m.say === "in" ? WORDS.inn : WORDS.mid);
      out.push(tx(A, SCX, SH - 30, st[vi], "middle", big));
      out.push(tx(A, SCX, SH - 14, WORDS.above[vi], "middle", big));
      // the bars, with a dashed outline of the value with the arms out
      var vals = { I: [m.I, I1], w: [m.w, W1], L: [m.L, L], K: [m.K, L * L / (2 * I1)] };
      var lab = {
        I: [it(A, "I"), t.num(m.I, 1) + " kg m\u00b2"],
        w: [it(A, "\u03c9"), t.num(m.w, d3(m.w)) + " rad/s"],
        L: [it(A, "L"), t.num(m.L, 1) + " kg m\u00b2/s"],
        K: [sym(A, "K", "rot"), t.num(m.K, d3(m.K)) + " J"]
      };
      var fills = {
        I: "fill:var(--ink-3, #888);fill-opacity:0.35", w: "fill:var(--accent, #a1381b);fill-opacity:0.55",
        L: "fill:var(--ink, #1a1a1a);fill-opacity:0.22", K: "fill:var(--accent, #a1381b);fill-opacity:0.25"
      };
      ROWS.forEach(function (row) {
        var key = row[0], y = row[2], len = BU * row[1] * vals[key][0], len0 = BU * row[1] * vals[key][1];
        out.push(rect("body", BX, y - BH / 2, len, BH, ' style="' + fills[key] + ';stroke-width:1"'));
        out.push(rect("ref", BX, y - BH / 2, len0, BH, ' style="fill:none;stroke-dasharray:3 2"'));
        out.push(tx(A, BX - 6, y + 4, lab[key][0], "end", big));
        out.push(tx(A, BX + Math.max(len, len0) + 5, y + 4, sp(A, lab[key][1]), "start", big));
      });
      out.push(ln("axis", BX, 24, BX, 176));
      // the numbers under the bars
      var y0 = 204, dy = 19, nn = t.num(m.n, 2);
      out.push(tx(A, PX, y0, it(A, "\u03c9") + sp(A, "/(2\u03c0) = " + nn + (nn === t.num(1, 2) ? WORDS.turn : WORDS.turns)[vi]),
        "start", big));
      out.push(tx(A, PX, y0 + dy, it(A, "I") + it(A, "\u03c9") + sp(A, " = " + t.num(m.I, 1) + " \u00d7 " +
        t.num(m.w, d3(m.w)) + " = " + t.num(m.L, 1) + " kg m\u00b2/s = ") + it(A, "L"), "start", big));
      out.push(tx(A, PX, y0 + 2 * dy, sym(A, "K", "rot") + sp(A, " = ") + it(A, "L") + sq(A) + sp(A, "/(2") + it(A, "I") +
        sp(A, ") = " + t.num(m.L, 1) + "\u00b2/(2 \u00d7 " + t.num(m.I, 1) + ") = " + t.num(m.K, d3(m.K)) + " J"),
        "start", big));
      // the play button
      var bw = vi ? 92 : 70, by0 = SH - 34;
      out.push('<g class="amo-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + PX + '" y="' + by0 + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, PX + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      return out.join("");
    }
  };
})());
