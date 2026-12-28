/* S15, chapter 10, fig:rot-slowdown (03-rot-angular-acceleration.md, ex:rot-fan), the moving version of the still
   figs/S15/s15-10-slowdown.py. A fan turns counterclockwise at the start rate n0 the reader sets (300 to 1800 rpm),
   so omega0 = 2 pi n0 / 60, and slows at a steady rate to rest at the stopping time ts (2 to 12 s). The angular
   acceleration is alpha = -omega0 / ts, the slope of the line on the graph of omega against t. The angle turned up to
   the time t is the area under the line, Delta theta = omega0 t + alpha t^2 / 2, and after ts it stays omega0 ts / 2,
   the mean omega times the time (eq:rot-theta-mean). The turns are N = Delta theta / (2 pi) = (n0 / 60)(t - t^2 / (2 ts)),
   computed from n0 so that 80 turns is exact. A time within 0.005 s of ts / 2 counts as ts / 2, and one within 0.005 s
   of ts as ts.
   The drawing: the graph with fixed axes (t from 0 to 12 s, omega from 0 to 200 rad/s), the line from omega0 to 0 at
   ts, the whole triangle under it shaded light, the slope triangle from ts / 4 to 3 ts / 4 with Delta t and Delta
   omega, and Delta theta of the whole triangle. The time t adds the part of the area up to t in the accent colour, a
   dashed line and a dot at the present omega. On the right, the fan turning through Delta theta / 40 (drawn 40 times
   slower than the real fan, which would only blur), omega0, alpha, t, omega, Delta theta and N, and the play button,
   which runs t at the true rate and stops when the fan stops. At the start values (1200 rpm, 8.0 s, t = 0) the graph
   shows the still: 125.7 rad/s falling to zero at 8.0 s, Delta t = 4.0 s, Delta omega = -62.8 rad/s, 503 rad. */
phbFigure("rot-slowdown", (function () {
  var TOL = 1e-9, PI = Math.PI, TMAX = 12, SLOW = 40;
  var SW = 560, SH = 310, OX = 54, OY = 270, KT = 25, KW = 1.2, PX = 396;
  var WORDS = {
    slow: ["drawn 40 times slower", "v\u1ebd ch\u1eadm h\u01a1n 40 l\u1ea7n"],
    turns: ["turns", "v\u00f2ng"],
    rpm: ["rpm", "v\u00f2ng/ph\u00fat"],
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
  // the tspans of a label carry the class of their text
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sp(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  function box(x, y, w, a) {
    var x0 = a === "end" ? x - w : a === "middle" ? x - w / 2 : x;
    return [x0 - 1, y - 10, x0 + w + 1, y + 3];
  }
  function meets(b, c) { return b[0] < c[2] && c[0] < b[2] && b[1] < c[3] && c[1] < b[3]; }
  function clip(b, s) {
    var t0 = 0, t1 = 1, dx = s[2] - s[0], dy = s[3] - s[1], p = [-dx, dx, -dy, dy];
    var q = [s[0] - b[0], b[2] - s[0], s[1] - b[1], b[3] - s[1]];
    for (var i = 0; i < 4; i++) {
      if (Math.abs(p[i]) < TOL) { if (q[i] < 0) return null; }
      else {
        var r = q[i] / p[i];
        if (p[i] < 0) { if (r > t1) return null; if (r > t0) t0 = r; }
        else { if (r < t0) return null; if (r < t1) t1 = r; }
      }
    }
    return [t0, t1];
  }

  // the play button (in a browser only): it runs the time slider t at the true rate, by an input event on that slider
  // once a frame, and stops when t reaches the stopping time. Pressed at or after the stop, it starts again from 0.
  var live = { on: false, t: 0, shown: -1, prev: 0, input: null, stop: null };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function frame(now) {
      if (!live.on || !live.input) return;
      var dt = live.prev ? Math.min(0.1, (now - live.prev) / 1000) : 0, end = Math.min(TMAX, Number(live.stop.value));
      live.prev = now;
      var cur = Number(live.input.value);
      if (Math.abs(cur - live.shown) > 0.004) live.t = cur;
      live.t += dt;
      if (live.t >= end) { live.t = end; live.on = false; }
      live.input.value = live.t.toFixed(2);
      live.shown = Number(live.input.value);
      fire();
      if (live.on) window.requestAnimationFrame(frame);
    }
    document.addEventListener("pointerdown", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".rot-play") : null;
      var svg = b ? b.closest("svg.fig-rot-slowdown") : null;
      var fig = svg ? svg.closest("figure") : null;
      var input = fig ? fig.querySelector('.fig-controls input[data-key="t"]') : null;
      var stop = fig ? fig.querySelector('.fig-controls input[data-key="ts"]') : null;
      if (!input || !stop) return;
      e.preventDefault();
      live.input = input; live.stop = stop;
      live.on = !live.on;
      if (live.on) {
        if (Number(input.value) >= Number(stop.value) - 0.005) input.value = "0";
        live.t = Number(input.value); live.shown = live.t; live.prev = 0;
        window.requestAnimationFrame(frame);
      }
      fire();
    });
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = b ? b.closest('figure[data-figure="rot-slowdown"]') : null;
      if (!fig || !live.on) return;
      live.on = false;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var n0 = v.n0, ts = v.ts, w0 = 2 * PI * n0 / 60, al = -w0 / ts, t = v.t, w, N;
      if (Math.abs(t - ts / 2) < 0.005) t = ts / 2;
      if (Math.abs(t - ts) < 0.005) t = ts;
      if (t < ts) { w = w0 + al * t; N = n0 / 60 * (t - t * t / (2 * ts)); }
      else { w = 0; N = n0 / 60 * ts / 2; }
      var NT = n0 / 60 * ts / 2;
      var m = { n0: n0, ts: ts, w0: w0, al: al, da: -al, t: t, w: w, th: 2 * PI * N, N: N, NT: NT, thT: 2 * PI * NT,
        wm: w0 / 2 };
      m.say = t < TOL ? "start" : t >= ts ? "stopped" : t === ts / 2 ? "half" : t < ts / 2 ? "first" : "second";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], segs = [], boxes = [];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"', k;
      function X(s) { return OX + KT * s; }
      function Y(w) { return OY - KW * w; }
      function seg(x1, y1, x2, y2) { segs.push([x1, y1, x2, y2]); }
      // lead: [from, targets]; a label put by a candidate at index from or later gets a thin line to a target
      function place(cs, w, s, lead) {
        for (var j = 0; j < cs.length; j++) {
          var p = cs[j], b = box(p[0], p[1], w, p[2]), ok = true, q, L = null;
          if (b[0] < OX + 2 || b[2] > PX - 10 || b[1] < 3 || b[3] > OY - 2) continue;
          for (q = 0; q < boxes.length && ok; q++) if (meets(b, boxes[q])) ok = false;
          for (q = 0; q < segs.length && ok; q++) if (clip(b, segs[q])) ok = false;
          if (ok && lead && j >= lead[0]) {
            for (var u = 0; u < lead[1].length && !L; u++) {
              var g = lead[1][u], cx = Math.max(b[0], Math.min(b[2], g[0])), cy = Math.max(b[1], Math.min(b[3], g[1]));
              var d = Math.sqrt((g[0] - cx) * (g[0] - cx) + (g[1] - cy) * (g[1] - cy));
              if (d < 6) continue;
              var c = [cx + 2 * (g[0] - cx) / d, cy + 2 * (g[1] - cy) / d, g[0], g[1]], fine = true;
              for (q = 0; q < boxes.length && fine; q++) if (clip(boxes[q], c)) fine = false;
              if (fine) L = c;
            }
            if (!L) ok = false;
          }
          if (ok) {
            boxes.push(b);
            if (L) out.push(ln("tick", L[0], L[1], L[2], L[3]));
            out.push(tx(A, p[0], p[1], s, p[2], big));
            return true;
          }
        }
        return false;
      }
      // the axes, the grid and the ticks
      for (k = 0; k <= TMAX; k += 2) {
        if (k > 0) out.push(ln("grid", X(k), Y(0), X(k), Y(200)));
        out.push(ln("tick", X(k), OY, X(k), OY + 4), tx(A, X(k), OY + 15, t.num(k, 0)));
      }
      for (k = 0; k <= 200; k += 50) {
        if (k > 0) out.push(ln("grid", X(0), Y(k), X(TMAX), Y(k)));
        out.push(ln("tick", OX - 4, Y(k), OX, Y(k)), tx(A, OX - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      }
      out.push(ln("axis", OX, OY, X(TMAX) + 8, OY), ln("axis", OX, OY, OX, Y(200) - 10));
      out.push(pg("fill-ink head", [[X(TMAX) + 14, OY], [X(TMAX) + 6, OY - 3.5], [X(TMAX) + 6, OY + 3.5]]));
      out.push(pg("fill-ink head", [[OX, Y(200) - 16], [OX - 3.5, Y(200) - 8], [OX + 3.5, Y(200) - 8]]));
      out.push(tx(A, X(TMAX) + 18, OY + 4, it(A, "t") + sp(A, " (s)"), "start", big));
      out.push(tx(A, OX + 8, Y(200) - 8, it(A, "\u03c9") + sp(A, " (rad/s)"), "start", big));
      boxes.push([X(TMAX) + 16, OY - 8, X(TMAX) + 50, OY + 6], [OX + 6, Y(200) - 19, OX + 66, Y(200) - 5]);
      // the whole triangle under the line, then the part up to t
      var x0 = X(0), y0 = Y(m.w0), xs = X(m.ts);
      out.push(pg("fill-grid", [[x0, OY], [x0, y0], [xs, OY]]));
      if (m.t > TOL) {
        var xt = X(m.t), yt = Y(m.w), part = m.t < m.ts ? [[x0, OY], [x0, y0], [xt, yt], [xt, OY]] : [[x0, OY], [x0, y0], [xs, OY]];
        out.push(pg("fill-a", part, ' style="fill-opacity:.22"'));
      }
      out.push(ln("path", x0, y0, xs, OY), ln("path", xs, OY, X(TMAX), OY, ' style="stroke-width:1.4"'));
      seg(x0, y0, xs, OY); seg(OX, OY, X(TMAX), OY); seg(OX, OY, OX, Y(200));
      // the slope triangle from ts/4 to 3 ts/4
      var t1 = m.ts / 4, t2 = 3 * m.ts / 4, w1 = m.w0 + m.al * t1, w2 = m.w0 + m.al * t2;
      out.push('<path class="ref" d="M ' + f(X(t1)) + " " + f(Y(w1)) + " L " + f(X(t2)) + " " + f(Y(w1)) + " L " +
        f(X(t2)) + " " + f(Y(w2)) + '" style="stroke:var(--ink, #1a1a1a);stroke-dasharray:4 3"/>');
      seg(X(t1), Y(w1), X(t2), Y(w1)); seg(X(t2), Y(w1), X(t2), Y(w2));
      // the present time: a dashed line up to the line, and a dot on it
      var pt = [X(m.t), Y(m.w)];
      if (m.t > TOL) {
        out.push(ln("alt", pt[0], OY, pt[0], pt[1]));
        seg(pt[0], OY, pt[0], pt[1]);
      }
      out.push(circ("dot", pt[0], pt[1], 3.2));
      boxes.push([pt[0] - 4, pt[1] - 4, pt[0] + 4, pt[1] + 4]);
      // the labels of the slope triangle and of the area
      var sDt = sp(A, "\u0394") + it(A, "t") + sp(A, " = " + t.num(t2 - t1, 1) + " s");
      var sDw = sp(A, "\u0394") + it(A, "\u03c9") + sp(A, " = " + t.num(w2 - w1, 1) + " rad/s");
      var sDth = sp(A, "\u0394") + it(A, "\u03b8") + sp(A, " = " + t.num(m.th, 1) + " rad");
      var wDt = 34 + 6.2 * t.num(t2 - t1, 1).length, wDw = 64 + 6.2 * t.num(w2 - w1, 1).length;
      var wDth = 46 + 6.2 * t.num(m.th, 1).length, xm = X((t1 + t2) / 2), ym = Y((w1 + w2) / 2);
      place([[xm, Y(w1) - 5, "middle"], [X(t1), Y(w1) - 5, "start"], [X(t2), Y(w1) - 5, "end"], [xm, Y(w1) - 18, "middle"],
        [X(t1) - 4, Y(w1) + 4, "end"], [X(t2) + 5, Y(w1) - 5, "start"], [X(t2) + 5, Y(w1) - 18, "start"]], wDt, sDt);
      place([[X(t2) + 5, ym + 4, "start"], [X(t2) + 5, Y(w1) + 13, "start"], [X(t2) + 5, Y(w2) - 4, "start"],
        [X(t2) + 5, Y(w1) - 5, "start"]], wDw, sDw);
      // the area up to t (the shaded part) is the angle turned so far; outside it, the label gets a thin line to it
      var te = Math.min(m.t, m.ts), xe = X(te);
      function hw(s) { return m.w0 + m.al * s; }
      if (xe - OX >= 10) {
        var cin = [], cout, fr2 = [0.5, 0.35, 0.65];
        for (k = 0; k < 3; k++) cin.push([X(fr2[k] * te), Math.min(Y(0.35 * hw(fr2[k] * te)) + 4, OY - 6), "middle"],
          [X(fr2[k] * te), OY - 6, "middle"]);
        cin.push([OX + 6, OY - 6, "start"]);
        cout = [[xe + 8, OY - 8, "start"], [xe + 8, OY - 24, "start"], [xe + 8, OY - 40, "start"],
          [xe + 8, Y(hw(te)) - 8, "start"], [OX + 8, Y(m.w0) - 16, "start"], [OX + 30, Y(m.w0) - 22, "start"],
          [xs + 8, OY - 8, "start"], [xs + 8, OY - 24, "start"], [xs + 8, OY - 40, "start"], [xs + 30, OY - 56, "start"],
          [xs + 50, OY - 72, "start"], [X(0.5 * m.ts) + 10, Y(0.5 * m.w0) - 10, "start"]];
        place(cin.concat(cout), wDth, sDth, [cin.length,
          [[0.5, 0.35], [0.3, 0.5], [0.7, 0.3], [0.2, 0.2], [0.8, 0.15], [0.5, 0.1]].map(function (g) {
            return [X(g[0] * te), Y(g[1] * hw(g[0] * te))]; })]);
      }
      // the fan, turning through Delta theta / 40, counterclockwise
      var fx = PX + 40, fy = 62, fr = 32, a0 = m.th / SLOW;
      // a point of a blade at the angle a: r along the blade, d across it (counterclockwise side positive)
      function bp(a, r, d) { var c = Math.cos(a), s = Math.sin(a); return [fx + r * c - d * s, fy - r * s - d * c]; }
      out.push(circ("body", fx, fy, fr + 4, ' style="fill:none;stroke-width:1;stroke-dasharray:2 3"'));
      for (k = 0; k < 3; k++) {
        var a = a0 + k * 2 * PI / 3;
        var p1 = bp(a, 6, -4), p2 = bp(a, fr, -9), p3 = bp(a, fr + 1, 0), p4 = bp(a, fr, 7), p5 = bp(a, 6, 4);
        out.push('<path class="soft" d="M ' + f(p1[0]) + " " + f(p1[1]) + " L " + f(p2[0]) + " " + f(p2[1]) + " Q " +
          f(p3[0]) + " " + f(p3[1]) + " " + f(p4[0]) + " " + f(p4[1]) + " L " + f(p5[0]) + " " + f(p5[1]) + ' Z"/>');
      }
      out.push(circ("body", fx, fy, 7, ' style="stroke-width:1.2"'), circ("dot", fx, fy, 1.6));
      out.push(tx(A, PX, fy + fr + 22, WORDS.slow[vi], "start"));
      // the numbers
      var y = fy + fr + 46, dy = 19;
      out.push(tx(A, PX, y, sym(A, "\u03c9", "0") + sp(A, " = " + t.num(m.w0, 2) + " rad/s"), "start", big));
      out.push(tx(A, PX, y + dy, it(A, "\u03b1") + sp(A, " = " + t.num(m.al, 2) + " rad/s\u00b2"), "start", big));
      out.push(tx(A, PX, y + 2 * dy, it(A, "t") + sp(A, " = " + t.num(m.t, 2) + " s"), "start", big));
      out.push(tx(A, PX, y + 3 * dy, it(A, "\u03c9") + sp(A, " = " + t.num(m.w, 2) + " rad/s"), "start", big));
      out.push(tx(A, PX, y + 4 * dy, sp(A, "\u0394") + it(A, "\u03b8") + sp(A, " = " + t.num(m.th, 1) + " rad"), "start", big));
      out.push(tx(A, PX, y + 5 * dy, it(A, "N") + sp(A, " = " + t.num(m.N, 2) + " " + WORDS.turns[vi]), "start", big));
      // the play button
      var bw = vi ? 92 : 70, by0 = SH - 34;
      out.push('<g class="rot-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + PX + '" y="' + by0 + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, PX + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      return out.join("");
    }
  };
})());
