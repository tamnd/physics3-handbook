/* S15, chapter 13, fig:flu-torricelli (04-flu-bernoulli.md, der:flu-torricelli, eq:flu-torricelli, ex:flu-hole,
   ex:flu-jet), the moving version of the still figs/S15/s15-13-torricelli.py. A round bottle 0.10 m across stands on a
   box 0.40 m high; water leaves a small hole 5.0 mm across (a choice) in its right side, H = 0.45 m above the floor.
   The reader sets the starting depth h0 of the hole below the surface (0.05 to 0.25 m) and the time t (0 to 100 s).
   At each moment the jet leaves level at v = sqrt(2 g h) (eq:flu-torricelli), falls in sqrt(2 H / g) and lands
   R = 2 sqrt(h H) from the hole (ex:flu-jet), with g = 9.81 m/s^2. The level falls at (a / A) v by continuity, with
   a / A = (5.0 mm / 0.10 m)^2 = 1/400. The program uses the exact result of stepping this rule in small time steps,
   sqrt(h) = sqrt(h0) - (a / A) sqrt(g / 2) t, until the level reaches the hole at t_e = (A / a) sqrt(2 h0 / g); a
   time within 0.05 s of t_e counts as t_e, and after it the level stays at the hole and the jet stops. The model leaves
   out friction and the narrowing of the jet. The play button runs t 10 times as fast as the real bottle and stops when
   the level reaches the hole.
   The drawing, to scale (260 px for each metre), as the still: the floor, the box, the bottle with its water and the
   hole, the jet as a horizontal launch at v, the dimensions h, H and R, and, once the level has fallen, the jet of the
   start as a dashed curve. On the right: the bottle and the hole, H and h0, t, h, v, R, v^2 / h, the speed of the
   level and the time when the level reaches the hole, and the play button. At the start values (h0 = 0.20 m, t = 0)
   it shows the still: h = 0.20 m, v = 1.98 m/s, R = 0.60 m. */
phbFigure("flu-torricelli", (function () {
  var TOL = 1e-9, G = 9.81, H = 0.45, BOX = 0.40, BOXW = 0.16, BW = 0.10, BH = 0.30, DB = 0.10, DH = 0.005;
  var RA = (DH / DB) * (DH / DB), TMAX = 100, RATE = 10;
  var SW = 600, SH = 292, K = 260, OX = 152, OY = 222, PX = 384;
  var X0 = -BW - 0.02, X1 = -0.02;
  var WORDS = {
    bottle: ["the bottle, ", "chai, \u0111\u01b0\u1eddng k\u00ednh "],
    hole: ["the hole, ", "l\u1ed7, \u0111\u01b0\u1eddng k\u00ednh "],
    across: [" across", ""],
    level: ["the level falls at ", "m\u1ef1c n\u01b0\u1edbc h\u1ea1 v\u1edbi "],
    reach: ["the level reaches the hole at ", "m\u1ef1c n\u01b0\u1edbc t\u1edbi l\u1ed7 l\u00fac "],
    note1: ["Play runs the time 10 times as fast as in a real bottle. Dashed: the jet at the start.",
      "Khi b\u1ea5m ch\u1ea1y, th\u1eddi gian tr\u00f4i nhanh g\u1ea5p 10 l\u1ea7n th\u1ef1c t\u1ebf. N\u00e9t \u0111\u1ee9t: tia n\u01b0\u1edbc l\u00fac \u0111\u1ea7u."],
    note2: ["The model leaves out friction and the narrowing of the jet.",
      "M\u00f4 h\u00ecnh b\u1ecf qua ma s\u00e1t v\u00e0 s\u1ef1 thu h\u1eb9p c\u1ee7a tia n\u01b0\u1edbc."],
    play: ["\u25b6 play", "\u25b6 ch\u1ea1y"],
    pause: ["\u275a\u275a pause", "\u275a\u275a t\u1ea1m d\u1eebng"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return OX + K * x; }
  function Y(y) { return OY - K * y; }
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
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sp(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  function sq(c) { return '<tspan class="' + c + '">\u00b2</tspan>'; }
  // a double arrow between two points on a vertical or a horizontal line (px)
  function dim(x1, y1, x2, y2) {
    var L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L, hl = 6, hw = 3;
    if (L < 2 * hl + 2) return ln("tick", x1, y1, x2, y2);
    return ln("tick", x1 + ux * hl, y1 + uy * hl, x2 - ux * hl, y2 - uy * hl) +
      pg("fill-ink head", [[x1, y1], [x1 + ux * hl - uy * hw, y1 + uy * hl + ux * hw], [x1 + ux * hl + uy * hw, y1 + uy * hl - ux * hw]]) +
      pg("fill-ink head", [[x2, y2], [x2 - ux * hl - uy * hw, y2 - uy * hl + ux * hw], [x2 - ux * hl + uy * hw, y2 - uy * hl - ux * hw]]);
  }
  // the time when the level reaches the hole, from the starting depth h0
  function tEnd(h0) { return Math.sqrt(2 * h0 / G) / RA; }
  // the path of the jet in px, from the hole to the floor, for the depth h
  function jet(h) {
    var v = Math.sqrt(2 * G * h), t1 = Math.sqrt(2 * H / G), p = [], i, s;
    for (i = 0; i <= 40; i++) { s = t1 * i / 40; p.push([X(X1 + v * s), Y(H - 0.5 * G * s * s)]); }
    return p;
  }

  // the play button (in a browser only): it runs the time slider t at 10 times the true rate, by an input event on
  // that slider once a frame, and stops when the level reaches the hole. Pressed then, it starts again from 0. The
  // reset button of the figure stops the play.
  var live = { on: false, t: 0, shown: -1, prev: 0, input: null, fig: null };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function end() {
      var h0 = live.fig.querySelector('.fig-controls input[data-key="h0"]');
      return Math.min(TMAX, tEnd(Number(h0.value)));
    }
    function frame(now) {
      if (!live.on || !live.input) return;
      var dt = live.prev ? Math.min(0.1, (now - live.prev) / 1000) : 0, e = end();
      live.prev = now;
      var cur = Number(live.input.value);
      if (Math.abs(cur - live.shown) > 0.04) live.t = cur;
      live.t += RATE * dt;
      if (live.t >= e) { live.t = e; live.on = false; }
      live.input.value = live.t.toFixed(1);
      live.shown = Number(live.input.value);
      fire();
      if (live.on) window.requestAnimationFrame(frame);
    }
    document.addEventListener("pointerdown", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".flu-play") : null;
      var svg = b ? b.closest("svg.fig-flu-torricelli") : null;
      var fig = svg ? svg.closest("figure") : null;
      var input = fig ? fig.querySelector('.fig-controls input[data-key="t"]') : null;
      if (!input) return;
      e.preventDefault();
      live.input = input; live.fig = fig;
      live.on = !live.on;
      if (live.on) {
        if (Number(input.value) >= end() - 0.05) input.value = "0";
        live.t = Number(input.value); live.shown = live.t; live.prev = 0;
        window.requestAnimationFrame(frame);
      }
      fire();
    });
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = b ? b.closest('figure[data-figure="flu-torricelli"]') : null;
      if (!fig || !live.on) return;
      live.on = false;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var h0 = v.h0, te = tEnd(h0), t = Math.max(0, v.t), empty = false, h, root;
      if (Math.abs(t - te) < 0.05 || t > te) { t = te; empty = true; }
      root = Math.sqrt(h0) - RA * Math.sqrt(G / 2) * t;
      h = empty ? 0 : Math.max(0, root * root);
      var sp0 = Math.sqrt(2 * G * h);
      var m = { h0: h0, H: H, g: G, t: t, te: te, h: h, v: sp0, R: 2 * Math.sqrt(h * H),
        k: h > TOL ? sp0 * sp0 / h : 2 * G, tf: Math.sqrt(2 * H / G), u: 1000 * RA * sp0, v0: Math.sqrt(2 * G * h0),
        R0: 2 * Math.sqrt(h0 * H), empty: empty ? 1 : 0 };
      m.say = empty ? "empty" : (t < TOL ? "start" : (h >= 0.001 ? "fall" : "low"));
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"', k;
      var level = H + m.h, top = BOX + BH;
      // the floor
      out.push(ln("line", X(-0.42), Y(0), X(0.76), Y(0), ' style="stroke-width:1.6"'));
      for (k = 0; k < 31; k++) out.push(ln("muted", X(-0.42) + 4 + 9.6 * k, Y(0) + 7, X(-0.42) + 10 + 9.6 * k, Y(0)));
      // the box
      out.push('<rect class="ground" x="' + f(X(-BOXW)) + '" y="' + f(Y(BOX)) + '" width="' + f(K * BOXW) +
        '" height="' + f(K * BOX) + '" style="stroke-width:1.4"/>');
      // the water, its surface and the bottle with the hole in its right wall
      out.push('<rect class="fill-soft" x="' + f(X(X0)) + '" y="' + f(Y(level)) + '" width="' + f(K * BW) +
        '" height="' + f(K * (level - BOX)) + '"/>');
      out.push(ln("line", X(X0), Y(level), X(X1), Y(level), ' style="stroke-width:1.2;stroke:var(--accent, #a1381b)"'));
      out.push(pl("line", [[X(X0), Y(top)], [X(X0), Y(BOX)], [X(X1), Y(BOX)], [X(X1), Y(H) + 2.2]],
        ' style="stroke-width:1.8"'));
      out.push(ln("line", X(X1), Y(H) - 2.2, X(X1), Y(top), ' style="stroke-width:1.8"'));
      // the jet of the start, dashed, once the level has fallen; then the jet now and where it lands
      if (m.h0 - m.h > 1e-4) {
        out.push(pl("alt", jet(m.h0)));
        out.push(ln("muted", X(X1 + m.R0), Y(0) - 4, X(X1 + m.R0), Y(0) + 4));
      }
      if (m.h > TOL) {
        out.push(pl("path", jet(m.h)));
        out.push(circ("dot-a", X(X1 + m.R), Y(0), 2.6));
      }
      // h: from the surface down to the hole, beside the bottle
      var hx = X(X0 - 0.07), hpx = K * m.h;
      out.push(ln("ref", X(X0) - 3, Y(level), hx - 8, Y(level)));
      if (hpx > 3) out.push(dim(hx, Y(level), hx, Y(H)));
      var hy = m.h >= 0.08 ? (Y(level) + Y(H)) / 2 + 4 : Y(level) - 5;
      out.push(tx(A, hx - 4, hy, it(A, "h") + sp(A, " = " + t.num(m.h, m.h < 0.1 ? 3 : 2) + " m"), "end", big));
      // H: from the floor up to the hole, on the left
      var Hx = X(-0.3);
      out.push(ln("ref", X(X0) - 3, Y(H), Hx - 8, Y(H)));
      out.push(dim(Hx, Y(0), Hx, Y(H)));
      out.push(tx(A, Hx - 5, Y(H / 2) + 4, it(A, "H") + sp(A, " = " + t.num(H, 2) + " m"), "end", big));
      // R: along the floor, from below the hole to where the jet lands; a short R has its label under the floor
      var ry = Y(0.07), rpx = K * m.R, rl = it(A, "R") + sp(A, " = " + t.num(m.R, 2) + " m");
      out.push(ln("ref", X(X1), Y(BOX) + 2, X(X1), ry + 6));
      if (rpx > 3) out.push(dim(X(X1), ry, X(X1 + m.R), ry));
      if (rpx > 70) out.push(tx(A, X(X1 + m.R / 2), ry - 5, rl, "middle", big));
      else out.push(tx(A, X(X1) - 2, Y(0) + 21, rl, "start", big));
      // the numbers on the right
      var y = 26, dy = 19;
      out.push(tx(A, PX, y, it(A, "A") + sp(A, ": " + WORDS.bottle[vi] + t.num(DB, 2) + " m" + WORDS.across[vi]),
        "start", big));
      out.push(tx(A, PX, y + dy, it(A, "a") + sp(A, ": " + WORDS.hole[vi] + t.num(1000 * DH, 1) + " mm" +
        WORDS.across[vi]), "start", big));
      out.push(tx(A, PX, y + 2 * dy, it(A, "H") + sp(A, " = " + t.num(H, 2) + " m, ") + sym(A, "h", "0") +
        sp(A, " = " + t.num(m.h0, 2) + " m"), "start", big));
      out.push(tx(A, PX, y + 3.6 * dy, it(A, "t") + sp(A, " = " + t.num(m.t, 1) + " s"), "start", big));
      out.push(tx(A, PX, y + 4.6 * dy, it(A, "h") + sp(A, " = " + t.num(m.h, 3) + " m"), "start", big));
      out.push(tx(A, PX, y + 5.6 * dy, it(A, "v") + sp(A, " = \u221a(2") + it(A, "g") + it(A, "h") +
        sp(A, ") = " + t.num(m.v, 2) + " m/s"), "start", big));
      out.push(tx(A, PX, y + 6.6 * dy, it(A, "R") + sp(A, " = 2\u221a(") + it(A, "h") + it(A, "H") +
        sp(A, ") = " + t.num(m.R, 2) + " m"), "start", big));
      out.push(tx(A, PX, y + 7.6 * dy, it(A, "v") + sq(A) + sp(A, "/") + it(A, "h") + sp(A, " = " + t.num(m.k, 2) +
        " m/s\u00b2 = 2") + it(A, "g"), "start", big));
      out.push(tx(A, PX, y + 8.6 * dy, sp(A, WORDS.level[vi] + "(") + it(A, "a") + sp(A, "/") + it(A, "A") + sp(A, ")") +
        it(A, "v") + sp(A, " = " + t.num(m.u, 2) + " mm/s"), "start", big));
      out.push(tx(A, PX, y + 9.6 * dy, sp(A, WORDS.reach[vi]) + it(A, "t") + sp(A, " = " + t.num(m.te, 1) + " s"),
        "start", big));
      // the play button
      var bw = vi ? 92 : 70, by0 = y + 10.4 * dy;
      out.push('<g class="flu-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + PX + '" y="' + f(by0) + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, PX + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      // the notes
      out.push(tx(A, 10, SH - 24, WORDS.note1[vi], "start", big));
      out.push(tx(A, 10, SH - 9, WORDS.note2[vi], "start", big));
      return out.join("");
    }
  };
})());
