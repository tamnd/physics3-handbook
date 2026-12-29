/* S15, chapter 10, fig:rot-disc (02-rot-angular-velocity.md, ex:rot-record), the moving version of the still
   figs/S15/s15-10-disc.py. A record of radius 12 cm seen from above, turning clockwise at a rate the reader sets in
   turns per minute (0 to 45 rpm, in steps of a third, so that 33 1/3 rpm is exact). Its angular velocity is
   omega = -2 pi n / 60 (eq:rot-period; clockwise seen from above is negative). Three points A, B and C sit on three
   radii at distances the reader sets (0 to 12 cm); each moves along the tangent to its circle at the speed
   v = |omega| r (eq:rot-speed). The time slider t (0 to 10 s) gives the angle turned, Delta theta = omega t, the same
   for every point; the play button runs t at the true rate and starts again from 0 after 10 s. At 45 rpm the disc
   makes 0.75 turns each second, slow enough to watch, so the drawing turns at the true rate.
   The drawing: the disc with its label and a solid mark line, the axis end on, the three points on dashed radii with
   their velocity arrows along the tangents, 0.24 m of the drawing for each m/s as in the still, each with its speed
   at the tip. On the right, seen from above, a curved arrow for the clockwise turn, omega, the rate, each point with
   its distance and speed, the time and the angle turned, and the play button. At the start values (33 1/3 rpm,
   points at 4, 8 and 12 cm, t = 0) it shows the still: the arrows of 0.14, 0.28 and 0.42 m/s. */
phbFigure("rot-disc", (function () {
  var TOL = 1e-9, PI = Math.PI, TMAX = 10;
  var SW = 560, SH = 320, CX = 172, CY = 160, RD = 0.12, KM = 85 / 0.12, KV = 0.24 * KM, PX = 362;
  var A0 = [90, -30, 210], MARK = 150, NAMES = ["A", "B", "C"];
  var WORDS = {
    above: ["seen from above", "nh\u00ecn t\u1eeb tr\u00ean xu\u1ed1ng"],
    rpm: ["rpm", "v\u00f2ng/ph\u00fat"],
    play: ["\u25b6 play", "\u25b6 ch\u1ea1y"],
    pause: ["\u275a\u275a pause", "\u275a\u275a t\u1ea1m d\u1eebng"],
    rate: ["drawn at the true rate", "v\u1ebd v\u1edbi t\u1ed1c \u0111\u1ed9 th\u1eadt"]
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
  // the place of a label: a box of width w around (x, y) with the anchor a; free when it meets no box and no line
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
  function anchor(ux) { return ux > 0.35 ? "start" : ux < -0.35 ? "end" : "middle"; }

  // the play button (in a browser only): it runs the time slider t at the true rate, by an input event on that slider
  // once a frame, and starts again from 0 after TMAX. A move of the slider by the reader carries on from there; the
  // reset button of the figure stops the play.
  var live = { on: false, t: 0, shown: -1, prev: 0, input: null };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function frame(now) {
      if (!live.on || !live.input) return;
      var dt = live.prev ? Math.min(0.1, (now - live.prev) / 1000) : 0;
      live.prev = now;
      var cur = Number(live.input.value);
      if (Math.abs(cur - live.shown) > 0.004) live.t = cur;
      live.t += dt;
      if (live.t > TMAX) live.t -= TMAX;
      live.input.value = live.t.toFixed(2);
      live.shown = Number(live.input.value);
      fire();
      window.requestAnimationFrame(frame);
    }
    document.addEventListener("pointerdown", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".rot-play") : null;
      var svg = b ? b.closest("svg.fig-rot-disc") : null;
      var input = svg ? svg.closest("figure").querySelector('.fig-controls input[data-key="t"]') : null;
      if (!input) return;
      e.preventDefault();
      live.input = input;
      live.on = !live.on;
      if (live.on) {
        live.t = Number(input.value); live.shown = live.t; live.prev = 0;
        window.requestAnimationFrame(frame);
      }
      fire();
    });
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = b ? b.closest('figure[data-figure="rot-disc"]') : null;
      if (!fig || !live.on) return;
      live.on = false;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var n = Math.round(Math.max(0, v.rpm) * 3) / 3, w = 2 * PI * n / 60, r = [v.rA, v.rB, v.rC], spd = [], i, j;
      for (i = 0; i < 3; i++) spd.push(w * r[i] / 100);
      var m = { rpm: n, w: -w + 0, rA: r[0], rB: r[1], rC: r[2], vA: spd[0], vB: spd[1], vC: spd[2], t: v.t, dth: -w * v.t + 0,
        vf: Math.max(spd[0], spd[1], spd[2]) };
      if (n < TOL) m.say = "rest";
      else {
        for (i = 0; i < 3 && !m.say; i++) if (r[i] < TOL) { m.say = "axis"; m.ax = NAMES[i]; }
        // below 0.005 m/s every speed shows as 0.00 m/s; the case of a point twice as far as another needs speeds
        // of 0.05 m/s or more, so that their values to two decimals show the ratio 2
        if (!m.say && m.vf < 0.005) m.say = "slow";
        for (i = 0; i < 3 && !m.say; i++) {
          for (j = 0; j < 3 && !m.say; j++) {
            if (i !== j && Math.abs(r[j] - 2 * r[i]) < TOL && spd[i] >= 0.05) {
              m.say = "double"; m.pn = NAMES[i]; m.pf = NAMES[j]; m.vn = spd[i]; m.vfar = spd[j];
            }
          }
        }
        if (!m.say) m.say = "other";
      }
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'], segs = [], boxes = [];
      var vi = t.lang === "vi" ? 1 : 0, R = KM * RD, th = m.dth, i, k;
      var r = [m.rA, m.rB, m.rC], spd = [m.vA, m.vB, m.vC];
      function seg(x1, y1, x2, y2) { segs.push([x1, y1, x2, y2]); }
      function place(cs, w, s, c) {
        for (var j = 0; j < cs.length; j++) {
          var p = cs[j], b = box(p[0], p[1], w, p[2]), ok = true, q;
          if (b[0] < 3 || b[2] > PX - 8 || b[1] < 3 || b[3] > SH - 3) continue;
          for (q = 0; q < boxes.length && ok; q++) if (meets(b, boxes[q])) ok = false;
          for (q = 0; q < segs.length && ok; q++) if (clip(b, segs[q])) ok = false;
          if (ok) { boxes.push(b); out.push(tx(c, p[0], p[1], s, p[2])); return true; }
        }
        return false;
      }
      // a point at the distance d (px) from the axis, at the angle a (radians, counterclockwise from the right)
      function at(d, a) { return [CX + d * Math.cos(a), CY - d * Math.sin(a)]; }
      // the disc, its label, the mark line that turns with it, and the axis
      out.push(circ("body", CX, CY, R, ' style="fill:var(--grid0, #e4e4e4);stroke-width:1.5"'));
      for (k = 0; k < 64; k++) {
        var r1 = at(R, 2 * PI * k / 64), r2 = at(R, 2 * PI * (k + 1) / 64);
        seg(r1[0], r1[1], r2[0], r2[1]);
        var l1 = at(0.03 * KM, 2 * PI * k / 64), l2 = at(0.03 * KM, 2 * PI * (k + 1) / 64);
        seg(l1[0], l1[1], l2[0], l2[1]);
      }
      out.push(circ("body", CX, CY, 0.03 * KM, ' style="stroke-width:.8;stroke:var(--ink-3, #6b6b6b)"'));
      var am = MARK * PI / 180 + th, q1 = at(0.03 * KM, am), q2 = at(R, am);
      out.push(ln("line", q1[0], q1[1], q2[0], q2[1], ' style="stroke-width:1.6"'));
      out.push(circ("body", CX, CY, 4, ' style="stroke-width:1.2"'), circ("dot", CX, CY, 1.3));
      // the points: the dashed radius, the velocity along the tangent (clockwise), the dot
      var P = [], U = [], L = [];
      for (i = 0; i < 3; i++) {
        var a = A0[i] * PI / 180 + th, d = KM * r[i] / 100, p = at(d, a), u = [Math.cos(a - PI / 2), -Math.sin(a - PI / 2)];
        P.push(p); U.push(u); L.push(KV * spd[i]);
        if (d > 6) {
          var p0 = at(5, a);
          out.push(ln("muted", p0[0], p0[1], p[0], p[1], ' style="stroke-dasharray:4 3;stroke-width:1"'));
          seg(p0[0], p0[1], p[0], p[1]);
        }
      }
      for (i = 0; i < 3; i++) {
        var p1 = P[i], u1 = U[i], len = L[i];
        if (len > 2) {
          var hh = Math.min(10, 0.6 * len), ww = 4, tip = [p1[0] + len * u1[0], p1[1] + len * u1[1]];
          var bx = tip[0] - hh * u1[0], by = tip[1] - hh * u1[1];
          out.push(ln("path", p1[0], p1[1], bx, by, ' style="stroke-width:2"'));
          out.push(pg("fill-a head", [tip, [bx - u1[1] * ww, by + u1[0] * ww], [bx + u1[1] * ww, by - u1[0] * ww]]));
          seg(p1[0], p1[1], tip[0], tip[1]);
        }
      }
      for (i = 0; i < 3; i++) { out.push(circ("dot", P[i][0], P[i][1], 3)); boxes.push([P[i][0] - 3, P[i][1] - 3, P[i][0] + 3, P[i][1] + 3]); }
      boxes.push([CX - 5, CY - 5, CX + 5, CY + 5]);
      // the names of the points behind their dots (against the motion), then beside them
      for (i = 0; i < 3; i++) {
        var pp = P[i], uu = U[i], nx = pp[0] - CX, ny = pp[1] - CY, nd = Math.sqrt(nx * nx + ny * ny), cs = [];
        if (nd > 1) { nx /= nd; ny /= nd; } else { nx = Math.cos(A0[i] * PI / 180 + th); ny = -Math.sin(A0[i] * PI / 180 + th); }
        [[-uu[0], -uu[1]], [nx, ny], [-nx, -ny], [uu[0] * 0.7 + nx * 0.7, uu[1] * 0.7 + ny * 0.7],
          [-uu[0] * 0.7 + nx * 0.7, -uu[1] * 0.7 + ny * 0.7], [-uu[0] * 0.7 - nx * 0.7, -uu[1] * 0.7 - ny * 0.7]].forEach(function (g) {
          [11, 17, 25, 33].forEach(function (e) { cs.push([pp[0] + e * g[0], pp[1] + e * g[1] + 4, "middle"]); });
        });
        place(cs, 8, NAMES[i], "lab");
      }
      // each speed at the tip of its arrow, or beside the tip, or beside the dot when the disc is at rest
      for (i = 0; i < 3; i++) {
        // a point on the axis gets no speed label: it does not move, and the panel gives v = 0
        if ([m.rA, m.rB, m.rC][i] === 0) continue;
        // points at the same place share one label
        if (i > 0 && P.slice(0, i).some(function (o) { return Math.abs(o[0] - P[i][0]) + Math.abs(o[1] - P[i][1]) < 1; })) continue;
        var pq = P[i], uq = U[i], lq = L[i], s = t.num(spd[i], 2) + " m/s", wd = 6.2 * s.length, c2 = [];
        var tq = [pq[0] + lq * uq[0], pq[1] + lq * uq[1]];
        [6, 12].forEach(function (e) {
          c2.push([tq[0] + e * uq[0], tq[1] + e * uq[1] + 4 - 5 * uq[1] * (Math.abs(uq[0]) < 0.35 ? -1 : 0), anchor(uq[0])]);
        });
        [[-uq[1], uq[0]], [uq[1], -uq[0]]].forEach(function (g) {
          [10, 16].forEach(function (e) {
            c2.push([tq[0] + e * g[0], tq[1] + e * g[1] + 4, anchor(g[0])]);
            c2.push([pq[0] + 0.5 * lq * uq[0] + e * g[0], pq[1] + 0.5 * lq * uq[1] + e * g[1] + 4, anchor(g[0])]);
          });
        });
        // then a ring round the tip, and a wider one
        [12, 20, 30, 42, 54].forEach(function (e) {
          for (var g = 0; g < 12; g++) {
            var ga = 2 * PI * g / 12, gx = Math.cos(ga), gy = -Math.sin(ga);
            c2.push([tq[0] + e * gx, tq[1] + e * gy + 4, anchor(gx)]);
          }
        });
        place(c2, wd, s, "lab");
      }
      // the panel on the right
      var A = "num", y = 34, dy = 19, big = ' style="font-size:11px"';
      out.push(tx(A, PX, y, WORDS.above[vi], "start", big));
      // a curved arrow for the clockwise turn, when the disc turns
      var ix = PX + 9, iy = y + dy + 1;
      if (m.rpm > TOL) {
        var s0 = [ix + 8 * Math.cos(2.6), iy - 8 * Math.sin(2.6)], s1 = [ix + 8 * Math.cos(0.1), iy - 8 * Math.sin(0.1)];
        out.push('<path class="line" d="M ' + f(s0[0]) + " " + f(s0[1]) + " A 8 8 0 0 1 " + f(s1[0]) + " " + f(s1[1]) +
          '" style="fill:none;stroke-width:1.3"/>');
        out.push(pg("fill-ink head", [[s1[0] + 1.5, s1[1] + 5], [s1[0] - 3.4, s1[1] - 1], [s1[0] + 3.6, s1[1] - 1.6]]));
      }
      out.push(tx(A, PX + 24, y + dy + 4, it(A, "\u03c9") + sp(A, " = " + t.num(m.w, 2) + " rad/s"), "start", big));
      out.push(tx(A, PX + 24, y + 2 * dy + 4, sp(A, t.num(m.rpm, 1) + " " + WORDS.rpm[vi]), "start", big));
      for (k = 0; k < 3; k++) {
        out.push(tx(A, PX, y + (3.4 + k) * dy, sp(A, NAMES[k] + ": ") + it(A, "r") + sp(A, " = " + t.num(r[k], 0) +
          " cm, ") + it(A, "v") + sp(A, " = " + t.num(spd[k], 2) + " m/s"), "start", big));
      }
      out.push(tx(A, PX, y + 6.8 * dy, it(A, "t") + sp(A, " = " + t.num(m.t, 2) + " s"), "start", big));
      out.push(tx(A, PX, y + 7.8 * dy, sp(A, "\u0394") + it(A, "\u03b8") + sp(A, " = " + t.num(m.dth, 2) + " rad"), "start", big));
      out.push(tx(A, PX, y + 9 * dy, WORDS.rate[vi], "start"));
      // the play button
      var bw = vi ? 92 : 70, by0 = y + 10 * dy;
      out.push('<g class="rot-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + PX + '" y="' + by0 + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, PX + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      return out.join("");
    }
  };
})());
