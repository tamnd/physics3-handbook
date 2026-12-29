/* S15, chapter 11, fig:moi-dumbbell (01-moi-mass-and-place.md, ex:moi-dumbbell), the moving version of the still
   figs/S15/s15-11-dumbbell.py. Two small masses of 1.0 kg sit on a light rod 0.60 m long, each at the distance x
   from the middle of the rod that the reader sets (0.02 to 0.30 m). The axis is at right angles to the page, through
   the middle of the rod (axis 0) or through its left end (axis 1). About the middle both masses are x from the axis;
   about the end, mass 1 is 0.30 m - x and mass 2 is 0.30 m + x from it. Then I = m r1^2 + m r2^2 (eq:moi-sum). A
   fixed torque of 0.10 N m (DB_TAU of _s15_11a.py) turns the dumbbell counterclockwise from rest: alpha = tau / I,
   and a quarter turn takes t = sqrt(2 (pi/2) / alpha). The time slider t gives the angle turned, alpha t^2 / 2, up to
   the quarter turn, where the clock stops; a time within 0.005 s of the quarter turn counts as the quarter turn. The
   play button runs t at the true rate and stops at the quarter turn.
   The drawing, to scale (300 px for each metre): the rod with the masses 1 and 2 and their 1.0 kg, the axis end on,
   a curved arrow for the torque that turns with the rod, the distance of mass 2 from the axis, and the start place of
   the rod as a dashed line once it has turned. On the right: the axis, tau, m, r1 and r2, I, alpha, the time of a
   quarter turn, t and theta, and the play button. At the start values (0.30 m, the middle, t = 0) it shows the still
   (a): the masses at the ends, 0.30 m, I = 0.18 kg m^2; with axis 1 it shows the still (b), 0.60 m and 0.36 kg m^2. */
phbFigure("moi-dumbbell", (function () {
  var TOL = 1e-9, PI = Math.PI, M = 1.0, HALF = 0.30, TAU = 0.10, TMAX = 3.4;
  var SW = 560, SH = 330, K = 300, AX = 125, AY = 215, RB = 12, RA = 30, DIM = 52, PX = 352;
  var WORDS = {
    axis: [["axis through the middle", "tr\u1ee5c quay \u1edf gi\u1eefa thanh"],
      ["axis through one end", "tr\u1ee5c quay \u1edf m\u1ed9t \u0111\u1ea7u thanh"]],
    quarter: ["a quarter turn takes", "m\u1ed9t ph\u1ea7n t\u01b0 v\u00f2ng m\u1ea5t"],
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
  // the distances of the masses from the axis, I, alpha and the time of a quarter turn
  function setup(x, axis) {
    var ax = axis >= 0.5 ? 1 : 0, r1 = ax ? Math.abs(HALF - x) : x, r2 = ax ? HALF + x : x;
    var I = M * r1 * r1 + M * r2 * r2;
    return { ax: ax, r1: r1, r2: r2, I: I, al: TAU / I, tq: Math.sqrt(2 * (PI / 2) * I / TAU) };
  }

  // the play button (in a browser only): it runs the time slider t at the true rate, by an input event on that slider
  // once a frame, and stops at the quarter turn. Pressed at or after the quarter turn, it starts again from 0. The
  // reset button of the figure stops the play.
  var live = { on: false, t: 0, shown: -1, prev: 0, input: null, fig: null };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function end() {
      var x = live.fig.querySelector('.fig-controls input[data-key="x"]');
      var a = live.fig.querySelector('.fig-controls input[data-key="axis"]');
      return Math.min(TMAX, setup(Number(x.value), Number(a.value)).tq);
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
      var svg = b ? b.closest("svg.fig-moi-dumbbell") : null;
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
      var fig = b ? b.closest('figure[data-figure="moi-dumbbell"]') : null;
      if (!fig || !live.on) return;
      live.on = false;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var s = setup(v.x, v.axis), t = Math.max(0, v.t);
      if (Math.abs(t - s.tq) < 0.005 || t > s.tq) t = s.tq;
      var mid = setup(v.x, 0);
      var m = { x: v.x, axis: s.ax, m: M, r1: s.r1, r2: s.r2, I: s.I, al: s.al, tq: s.tq, t: t,
        th: t >= s.tq ? PI / 2 : s.al * t * t / 2, tau: TAU, Im: mid.I, tm: mid.tq };
      if (s.ax === 0) m.say = v.x < 0.05 - TOL ? "near" : "mid";
      else m.say = v.x > HALF - TOL ? "endon" : "end";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], segs = [], boxes = [];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"', k;
      var th = m.th, c = Math.cos(th), s = Math.sin(th);
      // the place of a point u metres along the rod from the axis; up and down across the rod
      function P(u) { return [AX + K * u * c, AY - K * u * s]; }
      var up = [-s, -c], dn = [s, c];
      function seg(x1, y1, x2, y2) { segs.push([x1, y1, x2, y2]); }
      // a label of width w near (x, y): the first free place along the directions g, off px from the point
      // (the box clears the point by off at least, whatever the direction; farther places are tried next)
      function place(x, y, w, str, cls, dirs, off) {
        var offs = [off, off + 8, off + 18, off + 30];
        for (var o = 0; o < offs.length; o++) {
          for (var j = 0; j < dirs.length; j++) {
            var g = dirs[j], D = offs[o] + (w / 2 + 1) * Math.abs(g[0]) + 7 * Math.abs(g[1]);
            var cx = x + g[0] * D, cy = y + g[1] * D;
            var b = [cx - w / 2 - 1, cy - 7, cx + w / 2 + 1, cy + 6], ok = true, q;
            if (b[0] < 3 || b[2] > PX - 6 || b[1] < 3 || b[3] > SH - 3) continue;
            for (q = 0; q < boxes.length && ok; q++) if (meets(b, boxes[q])) ok = false;
            for (q = 0; q < segs.length && ok; q++) if (clip(b, segs[q])) ok = false;
            if (ok) { boxes.push(b); out.push(tx(cls, cx, cy + 3.5, str)); return true; }
          }
        }
        return false;
      }
      function around(g) {
        var a = Math.atan2(g[1], g[0]), r = [];
        [0, 0.6, -0.6, 1.2, -1.2, 1.9, -1.9, PI].forEach(function (d) { r.push([Math.cos(a + d), Math.sin(a + d)]); });
        return r;
      }
      var u0 = m.axis ? 0 : -HALF, u1 = m.axis ? 2 * HALF : HALF;
      var um = [m.axis ? HALF - m.x : -m.x, m.axis ? HALF + m.x : m.x];
      // the masses are drawn smaller when they come close, so that they never cover each other; about the middle they
      // keep clear of the axis too, and its ring is left out when they come near it (the dot stays)
      var rb = Math.min(RB, K * m.x - 0.5), ring = true;
      if (!m.axis) { rb = Math.max(3, Math.min(rb, K * m.x - 5)); ring = K * m.x - rb >= 8; }
      // the start place of the rod, once it has turned
      if (th > 0.005) {
        var s0 = [AX + K * u0, AY], s1 = [AX + K * u1, AY];
        out.push(ln("ref", s0[0], s0[1], s1[0], s1[1]));
        seg(s0[0], s0[1], s1[0], s1[1]);
      }
      // the rod
      var e0 = P(u0), e1 = P(u1);
      out.push(ln("line", e0[0], e0[1], e1[0], e1[1], ' style="stroke-width:2.5"'));
      seg(e0[0], e0[1], e1[0], e1[1]);
      // the curved arrow of the torque under the rod, counterclockwise, turning with the rod
      var a0 = (210 * PI / 180) + th, a1 = (325 * PI / 180) + th, ah = a1 - 9 / RA;
      function Q(a, r) { return [AX + r * Math.cos(a), AY - r * Math.sin(a)]; }
      var q0 = Q(a0, RA), q1 = Q(ah, RA), tip = Q(a1, RA), b1 = Q(ah, RA - 4), b2 = Q(ah, RA + 4);
      out.push('<path class="line" d="M ' + f(q0[0]) + " " + f(q0[1]) + " A " + RA + " " + RA + " 0 0 0 " + f(q1[0]) +
        " " + f(q1[1]) + '" style="fill:none;stroke-width:1.3"/>');
      out.push(pg("fill-ink head", [tip, b1, b2]));
      for (k = 0; k < 8; k++) {
        var g1 = Q(a0 + (a1 - a0) * k / 8, RA), g2 = Q(a0 + (a1 - a0) * (k + 1) / 8, RA);
        seg(g1[0], g1[1], g2[0], g2[1]);
      }
      // the distance of mass 2 from the axis, under the rod
      var pm2 = P(um[1]), d0 = [AX + DIM * dn[0], AY + DIM * dn[1]], d1 = [pm2[0] + DIM * dn[0], pm2[1] + DIM * dn[1]];
      var dl = K * m.r2;
      out.push(ln("muted", AX + 8 * dn[0], AY + 8 * dn[1], d0[0] + 4 * dn[0], d0[1] + 4 * dn[1], ' style="stroke-dasharray:2 2"'));
      out.push(ln("muted", pm2[0] + (rb + 3) * dn[0], pm2[1] + (rb + 3) * dn[1], d1[0] + 4 * dn[0], d1[1] + 4 * dn[1],
        ' style="stroke-dasharray:2 2"'));
      out.push(ln("tick", d0[0], d0[1], d1[0], d1[1]));
      seg(d0[0], d0[1], d1[0], d1[1]);
      seg(AX + 8 * dn[0], AY + 8 * dn[1], d0[0] + 4 * dn[0], d0[1] + 4 * dn[1]);
      seg(pm2[0] + (rb + 3) * dn[0], pm2[1] + (rb + 3) * dn[1], d1[0] + 4 * dn[0], d1[1] + 4 * dn[1]);
      if (dl > 16) {
        var ux = [c, -s], hw = 2.8, hl = 6;
        out.push(pg("fill-ink head", [d0, [d0[0] + hl * ux[0] + hw * up[0], d0[1] + hl * ux[1] + hw * up[1]],
          [d0[0] + hl * ux[0] - hw * up[0], d0[1] + hl * ux[1] - hw * up[1]]]));
        out.push(pg("fill-ink head", [d1, [d1[0] - hl * ux[0] + hw * up[0], d1[1] - hl * ux[1] + hw * up[1]],
          [d1[0] - hl * ux[0] - hw * up[0], d1[1] - hl * ux[1] - hw * up[1]]]));
      }
      // the masses 1 and 2, and the axis on top
      var pm = [P(um[0]), pm2];
      for (k = 0; k < 2; k++) {
        out.push(circ("body", pm[k][0], pm[k][1], rb, ' style="fill:var(--grid0, #e4e4e4);stroke-width:1.4"'));
        if (rb >= 9) out.push(tx(A, pm[k][0], pm[k][1] + 3.5, String(k + 1)));
        boxes.push([pm[k][0] - rb, pm[k][1] - rb, pm[k][0] + rb, pm[k][1] + rb]);
      }
      if (ring) out.push(circ("body", AX, AY, 5, ' style="stroke-width:1.2"'));
      out.push(circ("dot", AX, AY, 1.6));
      boxes.push(ring ? [AX - 6, AY - 6, AX + 6, AY + 6] : [AX - 2, AY - 2, AX + 2, AY + 2]);
      // the labels: the masses above the rod, the distance under its line, the torque by its arrow
      var mk = t.num(M, 1) + " kg", wm = 6.2 * mk.length;
      for (k = 1; k >= 0; k--) place(pm[k][0], pm[k][1], wm, mk, "lab", around(up), rb + 4);
      var rs = t.num(m.r2, 2) + " m", wr = 6.2 * rs.length, dm = [(d0[0] + d1[0]) / 2, (d0[1] + d1[1]) / 2];
      place(dm[0], dm[1], wr, rs, "lab", around(dn), 4);
      var am = (a0 + a1) / 2, qt = Q(am, RA);
      place(qt[0], qt[1], 8, it("lab", "\u03c4"), "lab", around([Math.cos(am), -Math.sin(am)]), 5);
      // the numbers on the right
      var y = 34, dy = 19;
      out.push(tx(A, PX, y, WORDS.axis[m.axis][vi], "start", big));
      out.push(tx(A, PX, y + dy, it(A, "\u03c4") + sp(A, " = " + t.num(TAU, 2) + " N m"), "start", big));
      out.push(tx(A, PX, y + 2 * dy, sym(A, "m", "1") + sp(A, " = ") + sym(A, "m", "2") + sp(A, " = " + t.num(M, 1) + " kg"),
        "start", big));
      out.push(tx(A, PX, y + 3 * dy, sym(A, "r", "1") + sp(A, " = " + t.num(m.r1, 2) + " m, ") + sym(A, "r", "2") +
        sp(A, " = " + t.num(m.r2, 2) + " m"), "start", big));
      out.push(tx(A, PX, y + 4 * dy, it(A, "I") + sp(A, " = " + t.num(m.I, 4) + " kg m\u00b2"), "start", big));
      out.push(tx(A, PX, y + 5 * dy, it(A, "\u03b1") + sp(A, " = " + t.num(m.al, 3) + " rad/s\u00b2"), "start", big));
      out.push(tx(A, PX, y + 6 * dy, sp(A, WORDS.quarter[vi] + " " + t.num(m.tq, 3) + " s"), "start", big));
      out.push(tx(A, PX, y + 7.6 * dy, it(A, "t") + sp(A, " = " + t.num(m.t, 2) + " s"), "start", big));
      out.push(tx(A, PX, y + 8.6 * dy, it(A, "\u03b8") + sp(A, " = " + t.num(m.th, 2) + " rad"), "start", big));
      // the play button
      var bw = vi ? 92 : 70, by0 = SH - 34;
      out.push('<g class="moi-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + PX + '" y="' + by0 + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, PX + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      return out.join("");
    }
  };
})());
