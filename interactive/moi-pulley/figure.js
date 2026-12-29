/* S15, chapter 11, fig:moi-pulley (03-moi-second-law.md, ex:moi-pulley, eq:moi-pulley), the moving version of the
   still figs/S15/s15-11-pulley.py. A mass m hangs from a light string wound on the rim of a wheel, a solid disc of
   mass M and radius R = 0.10 m on a fixed axle with no friction. The reader sets M (0 to 5.0 kg) and m (0.05 to
   0.50 kg). Then I = M R^2 / 2, the extra mass is I / R^2, and the second law for the mass and the wheel gives
   a = m g / (m + I / R^2), F_T = m (g - a) and alpha = a / R, with g = 9.81 m/s^2. Let go from rest, the mass falls
   with this steady a through 0.80 m to the floor, in t_f = sqrt(2 (0.80 m) / a), and stops there with the wheel. The
   time slider t gives s = a t^2 / 2 and v = a t up to the floor; a time within 0.005 s of t_f counts as t_f. The play
   button runs t at the true rate and stops at the floor.
   The drawing, to scale (240 px for each metre): the beam and the bracket, the wheel with a mark that turns with it
   (clockwise, by s / R) and a curved arrow alpha, the string down from the right edge of the wheel, the block m, the
   floor 0.80 m below the start of the block; on the left an arrow a beside a dashed arrow g (12 px for each m/s^2);
   in the middle the forces on the mass while it falls, F_T up and m g down (24 px for each newton), with the positive
   axis down. On the right: M, R, I, I / R^2, m, a, F_T and m g, alpha, t, s and v, and the play button. At the start
   values (M = 1.0 kg, m = 0.20 kg, t = 0) it shows the still: a = 2.80 m/s^2, F_T = 1.40 N and m g = 1.96 N. */
phbFigure("moi-pulley", (function () {
  var TOL = 1e-9, PI = Math.PI, G = 9.81, R = 0.10, D = 0.80, TMAX = 3;
  var SW = 560, SH = 345, K = 240, WX = 90, WY = 70, RW = K * R, Y0 = 104, BH = 26, BW = 30;
  var KA = 12, KF = 24, FX = 236, FY = 205, PX = 338, CY = 16;
  var SX = WX + RW, FLOOR = Y0 + BH + K * D;
  var WORDS = {
    fbd: ["forces on the mass while it falls", "l\u1ef1c l\u00ean v\u1eadt treo khi \u0111ang r\u01a1i"],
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
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sp(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  function sq(c) { return '<tspan class="' + c + '">\u00b2</tspan>'; }
  // an arrow down or up along x from y1 to y2, with its head at y2
  function varrow(lc, hc, x, y1, y2, extra) {
    var d = y2 > y1 ? 1 : -1, hl = 7, hw = 3.6;
    return ln(lc, x, y1, x, y2 - d * hl, extra) + pg(hc, [[x, y2], [x - hw, y2 - d * hl], [x + hw, y2 - d * hl]]);
  }
  // I, the extra mass, a, the tension, the weight, alpha and the time to reach the floor
  function setup(M, m) {
    var I = 0.5 * M * R * R, IR = I / (R * R), a = m * G / (m + IR);
    return { I: I, IR: IR, a: a, T: m * (G - a), W: m * G, al: a / R, tf: Math.sqrt(2 * D / a) };
  }

  // the play button (in a browser only): it runs the time slider t at the true rate, by an input event on that slider
  // once a frame, and stops when the mass reaches the floor. Pressed then, it starts again from 0. The reset button of
  // the figure stops the play.
  var live = { on: false, t: 0, shown: -1, prev: 0, input: null, fig: null };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function end() {
      var M = live.fig.querySelector('.fig-controls input[data-key="M"]');
      var m = live.fig.querySelector('.fig-controls input[data-key="m"]');
      return Math.min(TMAX, setup(Number(M.value), Number(m.value)).tf);
    }
    function frame(now) {
      if (!live.on || !live.input) return;
      var dt = live.prev ? Math.min(0.1, (now - live.prev) / 1000) : 0, e = end();
      live.prev = now;
      var cur = Number(live.input.value);
      if (Math.abs(cur - live.shown) > 0.004) live.t = cur;
      live.t += dt;
      if (live.t >= e) { live.t = e; live.on = false; }
      live.input.value = live.t.toFixed(2);
      live.shown = Number(live.input.value);
      fire();
      if (live.on) window.requestAnimationFrame(frame);
    }
    document.addEventListener("pointerdown", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".moi-play") : null;
      var svg = b ? b.closest("svg.fig-moi-pulley") : null;
      var fig = svg ? svg.closest("figure") : null;
      var input = fig ? fig.querySelector('.fig-controls input[data-key="t"]') : null;
      if (!input) return;
      e.preventDefault();
      live.input = input; live.fig = fig;
      live.on = !live.on;
      if (live.on) {
        if (Number(input.value) >= end() - 0.005) input.value = "0";
        live.t = Number(input.value); live.shown = live.t; live.prev = 0;
        window.requestAnimationFrame(frame);
      }
      fire();
    });
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = b ? b.closest('figure[data-figure="moi-pulley"]') : null;
      if (!fig || !live.on) return;
      live.on = false;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var s = setup(v.M, v.m), t = Math.max(0, v.t), down = false;
      if (Math.abs(t - s.tf) < 0.005 || t > s.tf) { t = s.tf; down = true; }
      var m = { M: v.M, m: v.m, R: R, g: G, I: s.I, IR: s.IR, a: s.a, T: s.T, W: s.W, al: s.al, tf: s.tf, t: t,
        s: down ? D : s.a * t * t / 2, v: s.a * t, down: down ? 1 : 0 };
      m.say = v.M < TOL ? "light" : (down ? "landed" : "fall");
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"', k;
      // the beam and the bracket
      out.push(ln("line", WX - 40, CY, WX + 40, CY, ' style="stroke-width:1.6"'));
      for (k = 0; k < 9; k++) out.push(ln("muted", WX - 38 + 9 * k, CY, WX - 32 + 9 * k, CY - 7));
      out.push(ln("line", WX - 10, CY, WX, WY, ' style="stroke-width:1.4"'), ln("line", WX + 10, CY, WX, WY,
        ' style="stroke-width:1.4"'));
      // the wheel: grey for a disc with mass, a dashed outline for a wheel of no mass; the mark turns clockwise by s / R
      var full = m.M > TOL, ph = m.s / R;
      out.push(circ("body", WX, WY, RW, full ? ' style="fill:var(--grid0, #e4e4e4);stroke-width:1.4"' :
        ' style="fill:none;stroke-width:1.2;stroke-dasharray:3 2"'));
      var mx = WX + RW * Math.sin(ph), my = WY - RW * Math.cos(ph);
      out.push(ln("line", WX, WY, mx, my, ' style="stroke-width:1.6"'), circ("dot", mx, my, 1.8));
      out.push(circ("body", WX, WY, 3.5, ' style="stroke-width:1.2"'), circ("dot", WX, WY, 1.3));
      // the curved arrow alpha, clockwise, above and right of the wheel
      var ra = RW + 9, a0 = 68 * PI / 180, a1 = 14 * PI / 180, ah = a1 + 8 / ra;
      function Q(a, r) { return [WX + r * Math.cos(a), WY - r * Math.sin(a)]; }
      var q0 = Q(a0, ra), q1 = Q(ah, ra), tip = Q(a1, ra), b1 = Q(ah, ra - 3.6), b2 = Q(ah, ra + 3.6);
      out.push('<path class="line" d="M ' + f(q0[0]) + " " + f(q0[1]) + " A " + f(ra) + " " + f(ra) + " 0 0 1 " +
        f(q1[0]) + " " + f(q1[1]) + '" style="fill:none;stroke-width:1.3"/>');
      out.push(pg("fill-ink head", [tip, b1, b2]));
      var qa = Q(41 * PI / 180, ra + 10);
      out.push(tx("lab", qa[0] + 2, qa[1] + 2, it("lab", "\u03b1"), "start"));
      // the string and the block, and the floor 0.80 m below the start of the block
      var yb = Y0 + K * m.s;
      out.push(ln("line", SX, WY, SX, yb, ' style="stroke-width:1.2"'));
      out.push('<rect class="body" x="' + f(SX - BW / 2) + '" y="' + f(yb) + '" width="' + BW + '" height="' + BH +
        '" style="fill:var(--grid0, #e4e4e4);stroke-width:1.4"/>');
      out.push(tx(A, SX, yb + BH / 2 + 4, it(A, "m"), "middle", big));
      out.push(ln("line", SX - 32, FLOOR, SX + 32, FLOOR, ' style="stroke-width:1.6"'));
      for (k = 0; k < 7; k++) out.push(ln("muted", SX - 30 + 9 * k, FLOOR + 7, SX - 24 + 9 * k, FLOOR));
      // the drop of 0.80 m, from the start of the bottom of the block to the floor
      var dx = SX + 34, ys = Y0 + BH;
      out.push(ln("muted", SX + BW / 2 + 3, ys, dx + 5, ys, ' style="stroke-dasharray:2 2"'));
      out.push(varrow("tick", "fill-ink head", dx, (ys + FLOOR) / 2, ys), varrow("tick", "fill-ink head", dx, (ys + FLOOR) / 2, FLOOR));
      out.push(tx("lab", dx + 5, (ys + FLOOR) / 2 + 4, t.num(D, 2) + " m", "start"));
      // a beside g, to scale, on the left
      var ax = 60, gx = 38, ay = 112;
      out.push(varrow("ref", "fill-ink head", gx, ay, ay + KA * G), tx("lab", gx, ay + KA * G + 14, it("lab", "g")));
      out.push(varrow("path", "fill-a head", ax, ay, ay + KA * m.a, ' style="stroke-width:2"'),
        tx("lab", ax + 1, ay + KA * m.a + 14, it("lab", "a")));
      // the forces on the mass while it falls, to scale, with the positive axis down
      out.push(tx(A, FX, 40, WORDS.fbd[vi], "middle", big));
      out.push(circ("dot", FX, FY, 2.2));
      var lt = KF * m.T, lw = KF * m.W;
      var tl = sym(A, "F", "T") + sp(A, " = " + t.num(m.T, 2) + " N");
      if (lt > 8) {
        out.push(varrow("force", "force head", FX, FY, FY - lt, ' style="stroke-width:1.8"'));
        out.push(tx(A, FX + 9, Math.min(FY - lt / 2 + 4, FY - 8), tl, "start", big));
      } else out.push(tx(A, FX + 9, FY - 8, tl, "start", big));
      out.push(varrow("force", "force head", FX, FY, FY + lw, ' style="stroke-width:1.8"'));
      out.push(tx(A, FX + 9, Math.max(FY + lw / 2 + 4, FY + 18), it(A, "m") + it(A, "g") + sp(A, " = " + t.num(m.W, 2) + " N"), "start", big));
      out.push(varrow("line", "fill-ink head", FX - 24, FY - 16, FY + 16, ' style="stroke-width:1"'));
      out.push(tx(A, FX - 24, FY + 30, "+", "middle", big));
      // the numbers on the right
      var y = 30, dy = 19;
      out.push(tx(A, PX, y, it(A, "M") + sp(A, " = " + t.num(m.M, 1) + " kg, ") + it(A, "R") +
        sp(A, " = " + t.num(R, 2) + " m"), "start", big));
      out.push(tx(A, PX, y + dy, it(A, "I") + sp(A, " = ") + it(A, "M") + it(A, "R") + sq(A) + sp(A, "/2 = " +
        t.num(m.I, 4) + " kg m\u00b2"), "start", big));
      out.push(tx(A, PX, y + 2 * dy, it(A, "I") + sp(A, "/") + it(A, "R") + sq(A) + sp(A, " = " + t.num(m.IR, 2) +
        " kg"), "start", big));
      out.push(tx(A, PX, y + 3 * dy, it(A, "m") + sp(A, " = " + t.num(m.m, 2) + " kg"), "start", big));
      out.push(tx(A, PX, y + 4 * dy, it(A, "a") + sp(A, " = " + t.num(m.a, 2) + " m/s\u00b2, ") + it(A, "g") +
        sp(A, " = " + t.num(G, 2) + " m/s\u00b2"), "start", big));
      out.push(tx(A, PX, y + 5 * dy, sym(A, "F", "T") + sp(A, " = " + t.num(m.T, 2) + " N, ") + it(A, "m") + it(A, "g") +
        sp(A, " = " + t.num(m.W, 2) + " N"), "start", big));
      out.push(tx(A, PX, y + 6 * dy, it(A, "\u03b1") + sp(A, " = " + t.num(m.al, 1) + " rad/s\u00b2"), "start", big));
      out.push(tx(A, PX, y + 7.6 * dy, it(A, "t") + sp(A, " = " + t.num(m.t, 2) + " s"), "start", big));
      out.push(tx(A, PX, y + 8.6 * dy, it(A, "s") + sp(A, " = " + t.num(m.s, 2) + " m, ") + it(A, "v") +
        sp(A, " = " + t.num(m.v, 2) + " m/s"), "start", big));
      // the play button
      var bw = vi ? 92 : 70, by0 = SH - 34;
      out.push('<g class="moi-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + PX + '" y="' + by0 + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, PX + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      return out.join("");
    }
  };
})());
