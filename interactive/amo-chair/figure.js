/* S15, chapter 12, fig:amo-chair (05-amo-chair-lab.md, lab:amo-chair; eq:amo-conservation of 02, eq:amo-krot of 03),
   the moving version of the still figs/S15/s15-12-chair.py. A person on a swivel chair holds a bottle in each hand
   and pulls the bottles in or pushes them out; no outside net torque acts about the axis of the chair, so L stays the
   same. The reader sets r, the distance of each hand (and bottle) from the axis, from 0.20 m (arms in) to 0.70 m
   (arms out), the range of the arm model, and a switch: no bottles (0) or one in each hand (1).
   The model mirrors chair_i of figs/S15/_s15_12d.py:
     I = CH_I0 + CH_DI_ARMS (r^2 - r_in^2) / (r_out^2 - r_in^2) + 2 CH_M r^2,
   with CH_I0 = 3.0 kg m^2 (person and chair, arms in, no bottles), CH_DI_ARMS = 1.2 kg m^2 more with the arms out, and
   CH_M = 0.52 kg for each bottle (the term is left out with no bottles). What is modelled: the arm term is a simple
   interpolation in step with r^2, 0 at r_in and 1.2 kg m^2 at r_out, and friction in the bearing of the chair is left
   out, so L is exactly the same at every r. (The text estimates Delta I = 1.2 kg m^2 with a rod model of each arm;
   between the two ends the figure uses the simple r^2 interpolation of chair_i.) Each setting of the switch is its
   own run, as the runs with and without bottles of tbl:amo-lab-readings, and starts at
   CH_W0 = 1.50 rad/s with the arms out: L = I(r_out) x 1.50 rad/s, 7.0644 kg m^2/s with bottles and 6.30 without.
   Then omega = L / I (eq:amo-conservation) and K_rot = L^2 / (2 I) (eq:amo-krot), so K_rot I = L^2 / 2 at every r;
   the work of the arms is K_rot less its value with the arms out (2.9 J with bottles, as the text says). With the
   arms in, omega / 1.50 rad/s is the ratio k_b (1.55, with bottles) or k_0 (1.40, without) of eq:amo-chair-i.
   The drawing: on the left the person and the chair seen from the front, as in the still (145 px for each metre),
   with the arms and bottles at r and the marked distance r; in the middle the same seen from above (100 px for each
   metre), with the dashed circle of radius r on which the bottles go round, and a fixed curved arrow for the
   counterclockwise turn; on the right the bars of I, omega, L and K_rot, each with a dashed outline of its value with
   the arms out (the bar of L never changes). Under them: the parts of I, I omega = L, K_rot = L^2 / (2 I), and the
   play button, which turns the view from above counterclockwise at the current omega, at the true rate; moving the
   slider while it plays changes omega at once. The reset button of the figure stops the play and turns the view back.
   At the start (r = 0.70 m, bottles) it shows the still (a): 4.71 kg m^2, 1.50 rad/s, 7.06 kg m^2/s and 5.30 J;
   at r = 0.20 m, 3.04 kg m^2, 2.32 rad/s and 8.20 J. All values are given to 2 decimals, as the text does. */
phbFigure("amo-chair", (function () {
  var TOL = 1e-9, PI = Math.PI;
  var I0 = 3.0, DIA = 1.2, M = 0.52, R_OUT = 0.70, R_IN = 0.20, W0 = 1.5;
  // chair_i of _s15_12d.py, term by term in the same order
  function arms(r) { return DIA * (r * r - R_IN * R_IN) / (R_OUT * R_OUT - R_IN * R_IN); }
  function bott(r, b) { return b ? 2 * M * r * r : 0.0; }
  function chairI(r, b) { return I0 + arms(r) + bott(r, b); }
  function Lof(b) { return chairI(R_OUT, b) * W0; }
  var SW = 660, SH = 345;
  var K = 145, CX = 115, GY = 298, DIM_Y = 1.34, SH_X = 0.17, SH_Y = 1.00;   // the front view
  var K2 = 100, TX = 345, TY = 112, RA = 0.82 * K2;                            // the view from above
  var UA0 = 0.25, FA0 = 0.28, UA1 = 0.17, FA1 = 0.20, TURN_IN = 60 * PI / 180;
  var BX = 482, BH = 16, PX = 262;
  var ROWS = [["I", 85 / chairI(R_OUT, 1), 40], ["w", 90 / (Lof(1) / chairI(R_IN, 1)), 80], ["L", 75 / Lof(1), 120],
    ["K", 90 / (Lof(1) * Lof(1) / (2 * chairI(R_IN, 1))), 160]];
  var WORDS = {
    out: ["arms out", "dang tay"],
    mid: ["arms partly in", "tay kh\u00e9p m\u1ed9t ph\u1ea7n"],
    inn: ["arms in", "kh\u00e9p tay"],
    nob: [", no bottles", ", kh\u00f4ng c\u1ea7m chai"],
    front: ["seen from the front", "nh\u00ecn t\u1eeb ph\u00eda tr\u01b0\u1edbc"],
    above: ["seen from above", "nh\u00ecn t\u1eeb tr\u00ean xu\u1ed1ng"],
    phone: ["phone", "\u0111i\u1ec7n tho\u1ea1i"],
    pc: [" (person, chair)", " (ng\u01b0\u1eddi, gh\u1ebf)"],
    arms: [" (arms)", " (tay)"],
    bot: [" (bottles)", " (chai)"],
    play: ["\u25b6 play", "\u25b6 ch\u1ea1y"],
    pause: ["\u275a\u275a pause", "\u275a\u275a t\u1ea1m d\u1eebng"]
  };
  var ACC = "fill:var(--accent, #a1381b)", GREY = "fill:var(--ink-3, #888);fill-opacity:0.3";
  var SKIN = "fill:var(--grid0, #e4e4e4)", WHITE = "fill:var(--paper, #fff)";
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
  function pl(c, p, extra) { return '<polyline class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function st(fill, w) { return ' style="' + fill + ";stroke-width:" + w + '"'; }
  // an arrow head with its tip at q, pointing from p to q, on the page
  function head(c, p, q, len, half) {
    var dx = q[0] - p[0], dy = q[1] - p[1], d = Math.hypot(dx, dy) || 1, ux = dx / d, uy = dy / d;
    var bx = q[0] - len * ux, by = q[1] - len * uy;
    return pg(c, [q, [bx - half * uy, by + half * ux], [bx + half * uy, by - half * ux]]);
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sp(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  function sq(c) { return '<tspan class="' + c + '">\u00b2</tspan>'; }

  // the play button (in a browser only): it turns the view from above at the current omega, at the true rate, by an
  // input event on the slider r once a frame, so that the figure draws again with the new angle. The reset button of
  // the figure stops the play and turns the view back to the start.
  var live = { on: false, ph: 0, prev: 0, input: null, sw: null };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function frame(now) {
      if (!live.on || !live.input) return;
      var dt = live.prev ? Math.min(0.1, (now - live.prev) / 1000) : 0;
      var r = Math.min(R_OUT, Math.max(R_IN, Number(live.input.value)));
      var b = live.sw ? (Number(live.sw.value) > 0.5 ? 1 : 0) : 1;
      live.prev = now;
      live.ph = (live.ph + (Lof(b) / chairI(r, b)) * dt) % (2 * PI);
      fire();
      window.requestAnimationFrame(frame);
    }
    document.addEventListener("pointerdown", function (e) {
      var bt = e.target && e.target.closest ? e.target.closest(".amo-play") : null;
      var svg = bt ? bt.closest("svg.fig-amo-chair") : null;
      var fig = svg ? svg.closest("figure") : null;
      var input = fig ? fig.querySelector('.fig-controls input[data-key="r"]') : null;
      if (!input) return;
      e.preventDefault();
      live.input = input;
      live.sw = fig.querySelector('.fig-controls input[data-key="b"]');
      live.on = !live.on;
      if (live.on) { live.prev = 0; window.requestAnimationFrame(frame); }
      fire();
    });
    document.addEventListener("click", function (e) {
      var bt = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = bt ? bt.closest('figure[data-figure="amo-chair"]') : null;
      if (!fig) return;
      live.on = false; live.ph = 0;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var r = Math.min(R_OUT, Math.max(R_IN, v.r)), b = v.b > 0.5 ? 1 : 0;
      var L = Lof(b), I = chairI(r, b), w = L / I, Kr = L * L / (2 * I);
      var m = { r: r, Ia: arms(r), Ib: bott(r, b), I: I, w: w, f: w / W0, L: I * w, K: Kr, KI: Kr * I, b: b,
        Wk: Kr - L * L / (2 * chairI(R_OUT, b)) };
      m.say = (r > R_OUT - TOL ? "out" : (r < R_IN + TOL ? "in" : "mid")) + (b ? "" : "0");
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"', k, sd;
      var r = m.r, b = m.b, q = (R_OUT - r) / (R_OUT - R_IN);
      // ---- the front view, as the still: a point (x, y) in metres on the page
      function F(x, y) { return [CX + K * x, GY - K * y]; }
      function frect(x0, y0, x1, y1, rx, style) {
        var a = F(x0, y1);
        return rect("body", a[0], a[1], K * (x1 - x0), K * (y1 - y0), ' rx="' + f(K * rx) + '"' + style);
      }
      out.push(ln("line", CX - K * 0.8, GY, CX + K * 0.8, GY, ' style="stroke-width:1.2"'));
      [-0.30, 0.0, 0.30].forEach(function (x) { var c0 = F(x, 0.035); out.push(circ("body", c0[0], c0[1], K * 0.035, st(WHITE, 1))); });
      out.push(pg("body", [F(-0.32, 0.07), F(0.32, 0.07), F(0.30, 0.10), F(-0.30, 0.10)], st(GREY, 1)));   // the base
      out.push(pg("body", [F(-0.025, 0.10), F(0.025, 0.10), F(0.025, 0.44), F(-0.025, 0.44)], st(GREY, 1)));   // the column
      out.push(frect(-0.21, 0.62, 0.21, 1.02, 0.04, st(GREY, 1)));                       // the back
      out.push(frect(-0.26, 0.44, 0.26, 0.51, 0.025, st(GREY, 1)));                      // the seat
      out.push(frect(-SH_X, 0.50, SH_X, 1.06, 0.06, st(SKIN, 1.4)));                     // the body
      var hc = F(0, 1.17);
      out.push(circ("body", hc[0], hc[1], K * 0.10, st(WHITE, 1.4)));                     // the head
      for (sd = -1; sd <= 1; sd += 2) {
        out.push(frect(Math.min(sd * 0.02, sd * 0.17), 0.49, Math.max(sd * 0.02, sd * 0.17), 0.60, 0.04, st(SKIN, 1.4)));
        out.push(pl("line", [F(sd * 0.10, 0.50), F(sd * 0.11, 0.30), F(sd * 0.09, 0.22), F(sd * 0.15, 0.19)],
          ' style="fill:none;stroke-width:1.6;stroke-linejoin:round"'));                   // a shin and a foot, lifted
      }
      out.push(pg("fill-ink", [F(0.03, 0.60), F(0.17, 0.60), F(0.17, 0.625), F(0.03, 0.625)]));   // the phone
      var z0 = F(0.10, 0.625), z1 = F(0.10, 0.88);
      out.push(ln("line", z0[0], z0[1], z1[0], z1[1] + 5, ' style="stroke:var(--accent, #a1381b);stroke-width:1.3"'));
      out.push(head("fill-a head", z0, z1, 7, 3.2));
      out.push(tx(A, z1[0] + 4, z1[1] + 6, it(A, "z"), "start", big));
      var ph0 = F(0.19, 0.58);
      out.push(tx(A, ph0[0], ph0[1] + 4, WORDS.phone[vi], "start", big));
      // the arms: from the shoulder to the hand at x = r; straight when out, bent as in the still (b) when in
      var hy = 0.99 - 0.06 * q, ex = 0.435 - 0.105 * q, ey = 0.995 - 0.195 * q;
      for (sd = -1; sd <= 1; sd += 2) {
        var hx = sd * r;
        out.push(pl("line", [F(sd * SH_X, SH_Y), F(sd * ex, ey), F(hx, hy)],
          ' style="fill:none;stroke-width:1.6;stroke-linejoin:round;stroke-linecap:round"'));
        if (b) {
          out.push(frect(hx - 0.035, hy - 0.10, hx + 0.035, hy + 0.08, 0.015, st(ACC + ";fill-opacity:0.25", 1)));
          out.push(pg("body", [F(hx - 0.018, hy + 0.08), F(hx + 0.018, hy + 0.08), F(hx + 0.018, hy + 0.11),
            F(hx - 0.018, hy + 0.11)], st(ACC, 1)));
        }
        var hp = F(hx, hy);
        out.push(circ("body", hp[0], hp[1], K * 0.028, st(WHITE, 1)));
      }
      // the axis, dashed, and the curved arrow of the counterclockwise turn round its top
      var a0 = F(0, 0), a1 = F(0, 1.66);
      out.push(ln("muted", a0[0], a0[1], a1[0], a1[1], ' style="stroke-width:1;stroke-dasharray:5 3"'));
      var sa = [];
      for (k = 0; k <= 30; k++) { var an = (205 + 130 * k / 30) * PI / 180; sa.push(F(0.13 * Math.cos(an), 1.58 + 0.04 * Math.sin(an))); }
      out.push(pl("line", sa.slice(0, 28), ' style="fill:none;stroke:var(--accent, #a1381b);stroke-width:1.6"'));
      out.push(head("fill-a head", sa[26], sa[30], 8, 3.5));
      // the distance r, marked as in the still
      var top = hy + (b ? 0.11 : 0.03), d0 = F(0, DIM_Y), d1 = F(r, DIM_Y), tk = F(r, top + 0.02);
      out.push(ln("muted", tk[0], tk[1], d1[0], d1[1], ' style="stroke-width:1"'));
      out.push(ln("line", d0[0] + 6, d0[1], d1[0] - 6, d1[1], ' style="stroke-width:1"'));
      out.push(head("fill-ink head", d1, d0, 7, 3));
      out.push(head("fill-ink head", d0, d1, 7, 3));
      var rl = it(A, "r") + sp(A, " = " + t.num(r, 2) + " m");
      if (r >= 0.40 - TOL) out.push(tx(A, CX + K * Math.max(r / 2 + 0.03, 0.25), d0[1] - 5, rl, "middle", big));
      else out.push(tx(A, d1[0] + 5, d1[1] + 4, rl, "start", big));
      // the state of the arms, and the view
      var stw = m.say.charAt(0) === "o" ? WORDS.out : (m.say.charAt(0) === "i" ? WORDS.inn : WORDS.mid);
      out.push(tx(A, CX, SH - 25, stw[vi] + (b ? "" : WORDS.nob[vi]), "middle", big));
      out.push(tx(A, CX, SH - 10, WORDS.front[vi], "middle", big));

      // ---- the view from above: a point (x, fwd) of the body, turned by the angle ph, on the page
      var ph = live.ph, c = Math.cos(ph), s = Math.sin(ph);
      function P(x, y) { return [TX + K2 * (x * c + y * s), TY - K2 * (x * s - y * c)]; }
      function Q(an, rr) { return [TX + rr * Math.cos(an), TY - rr * Math.sin(an)]; }
      function prect(x0, y0, x1, y1) { return [P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]; }
      var b0 = 40 * PI / 180, b1 = 140 * PI / 180, bh = b1 - 9 / RA;
      var q0 = Q(b0, RA), q1 = Q(bh, RA), tip = Q(b1, RA);
      out.push('<path class="line" d="M ' + f(q0[0]) + " " + f(q0[1]) + " A " + f(RA) + " " + f(RA) + " 0 0 0 " +
        f(q1[0]) + " " + f(q1[1]) + '" style="fill:none;stroke:var(--accent, #a1381b);stroke-width:1.6"/>');
      out.push(head("fill-a head", Q(bh - 4 / RA, RA), tip, 9, 4));
      out.push(circ("muted", TX, TY, K2 * r, ' style="fill:none;stroke-width:1;stroke-dasharray:4 3"'));
      out.push(circ("body", TX, TY, K2 * 0.26, st(GREY, 1)));                            // the seat
      out.push(pg("body", prect(-0.21, -0.20, 0.21, -0.14), st(GREY, 1)));                 // the back of the chair
      for (sd = -1; sd <= 1; sd += 2) out.push(pg("body", prect(Math.min(sd * 0.02, sd * 0.17), 0, Math.max(sd * 0.02, sd * 0.17), 0.42), st(SKIN, 1.2)));
      out.push(pg("fill-ink", prect(0.05, 0.27, 0.15, 0.36)));                            // the phone on a knee
      var ov = [];
      for (k = 0; k < 60; k++) { var ao = 2 * PI * k / 60; ov.push(P(0.21 * Math.cos(ao), 0.11 * Math.sin(ao))); }
      out.push(pg("body", ov, st(SKIN, 1.4)));                                             // the shoulders
      // the arms: each hand at the distance r from the axis, turned toward the front as it comes in; the elbow from
      // the lengths of the upper arm and the forearm, on the outer side
      var g = TURN_IN * q, UA = UA0 + (UA1 - UA0) * q, FA = FA0 + (FA1 - FA0) * q;
      for (sd = -1; sd <= 1; sd += 2) {
        var sx = sd * SH_X, hx2 = sd * r * Math.cos(g), hy2 = r * Math.sin(g);
        var dx = hx2 - sx, dy = hy2, dd = Math.hypot(dx, dy);
        var d = Math.min(UA + FA - 1e-6, Math.max(Math.abs(UA - FA) + 1e-6, dd));
        var al = (UA * UA - FA * FA + d * d) / (2 * d), hh = Math.sqrt(Math.max(0, UA * UA - al * al));
        var ux = dx / dd, uy = dy / dd, nx = sd * uy, ny = -sd * ux;
        var p0 = P(sx, 0), p1 = P(sx + al * ux + hh * nx, al * uy + hh * ny), p2 = P(hx2, hy2);
        out.push(pl("line", [p0, p1, p2], ' style="fill:none;stroke-width:2;stroke-linejoin:round;stroke-linecap:round"'));
        if (b) {
          out.push(circ("body", p2[0], p2[1], K2 * 0.045, st(ACC + ";fill-opacity:0.25", 1)));
          out.push(circ("body", p2[0], p2[1], K2 * 0.018, st(ACC, 0.8)));
        } else {
          out.push(circ("body", p2[0], p2[1], K2 * 0.03, st(WHITE, 1.2)));
        }
      }
      out.push(circ("body", TX, TY, K2 * 0.10, st(WHITE, 1.4)));                          // the head
      out.push(pg("fill-ink", [P(0, 0.125), P(-0.03, 0.095), P(0.03, 0.095)]));            // the nose
      out.push(circ("dot", TX, TY, 1.8));
      out.push(tx(A, TX, 214, WORDS.above[vi], "middle", big));

      // ---- the bars, with a dashed outline of the value with the arms out
      var Lr = m.L, Iout = chairI(R_OUT, b);
      var vals = { I: [m.I, Iout], w: [m.w, W0], L: [m.L, Lr], K: [m.K, Lr * Lr / (2 * Iout)] };
      var lab = {
        I: [it(A, "I"), t.num(m.I, 2) + " kg m\u00b2"],
        w: [it(A, "\u03c9"), t.num(m.w, 2) + " rad/s"],
        L: [it(A, "L"), t.num(m.L, 2) + " kg m\u00b2/s"],
        K: [sym(A, "K", "rot"), t.num(m.K, 2) + " J"]
      };
      var fills = {
        I: "fill:var(--ink-3, #888);fill-opacity:0.35", w: "fill:var(--accent, #a1381b);fill-opacity:0.55",
        L: "fill:var(--ink, #1a1a1a);fill-opacity:0.22", K: "fill:var(--accent, #a1381b);fill-opacity:0.25"
      };
      ROWS.forEach(function (row) {
        var key = row[0], y = row[2], len = row[1] * vals[key][0], len0 = row[1] * vals[key][1];
        out.push(rect("body", BX, y - BH / 2, len, BH, ' style="' + fills[key] + ';stroke-width:1"'));
        out.push(rect("ref", BX, y - BH / 2, len0, BH, ' style="fill:none;stroke-dasharray:3 2"'));
        out.push(tx(A, BX - 6, y + 4, lab[key][0], "end", big));
        out.push(tx(A, BX + Math.max(len, len0) + 5, y + 4, sp(A, lab[key][1]), "start", big));
      });
      out.push(ln("axis", BX, 24, BX, 176));

      // ---- the numbers under the views and the bars
      var y0 = 240, dy = 19;
      var parts = sp(A, " = " + t.num(I0, 2)) + sp(A, WORDS.pc[vi]) + sp(A, " + " + t.num(m.Ia, 2)) + sp(A, WORDS.arms[vi]) +
        (b ? sp(A, " + " + t.num(m.Ib, 2)) + sp(A, WORDS.bot[vi]) : "") + sp(A, " = " + t.num(m.I, 2) + " kg m\u00b2");
      out.push(tx(A, PX, y0, it(A, "I") + parts, "start", big));
      out.push(tx(A, PX, y0 + dy, it(A, "I") + it(A, "\u03c9") + sp(A, " = " + t.num(m.I, 2) + " \u00d7 " +
        t.num(m.w, 2) + " = " + t.num(m.L, 2) + " kg m\u00b2/s = ") + it(A, "L"), "start", big));
      out.push(tx(A, PX, y0 + 2 * dy, sym(A, "K", "rot") + sp(A, " = ") + it(A, "L") + sq(A) + sp(A, "/(2") + it(A, "I") +
        sp(A, ") = " + t.num(m.L, 2) + "\u00b2/(2 \u00d7 " + t.num(m.I, 2) + ") = " + t.num(m.K, 2) + " J"), "start", big));
      // the play button
      var bw = vi ? 92 : 70, by0 = SH - 34;
      out.push('<g class="amo-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + PX + '" y="' + by0 + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, PX + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      return out.join("");
    }
  };
})());
