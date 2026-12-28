/* S15, chapter 11, fig:moi-race (04-moi-rolling.md, eq:moi-slope-a, ex:moi-board), the moving version of the still
   figs/S15/s15-11-race.py. Four bodies roll from rest, side by side, down a board L = 1.5 m long at the angle theta
   the reader sets (3 to 30 degrees): a full can (I/(m r^2) about 0.04), a solid ball (0.4), an empty can (about 0.9)
   and a ring (1), the RACE_K of _s15_11b.py. Each rolls with the steady a = g sin(theta) / (1 + I/(m r^2)), with
   g = 9.81 m/s^2, so it has gone d = a t^2 / 2 along the board at the time t and reaches the bottom at
   t = sqrt(2 L / a). The mass m of each body (one slider for all four) changes m g h but no time. A time within
   0.005 s of the time of a body counts as that time, and the clock stops when the ring arrives. The play button runs
   the race from the start, at the true rate.
   The drawing: four level lanes, the full can on top, each body drawn with its centre above its distance along the
   board (180 px for each metre) and turned as it rolls; a dashed start line, a finish line, a scale of distance under
   the lanes; beside each body still rolling its distance, and beside the finish line the time of each body that has
   arrived. On the right: a small sketch of the board at theta, and theta, h, m, m g h and t, and the play button. At
   the start values (10 degrees, t = 1.35 s, the time of the full can) it shows the still: the full can at the finish,
   the ball at 1.11 m, the empty can at 0.82 m and the ring at 0.78 m. */
phbFigure("moi-race", (function () {
  var TOL = 1e-9, PI = Math.PI, G = 9.81, L = 1.5, TMAX = 3.5;
  var KS = [0.04, 0.4, 0.9, 1.0], KEYS = ["F", "B", "E", "R"], KIND = ["full", "ball", "empty", "ring"];
  var SW = 560, SH = 268, K = 180, RB = 13, X0 = 120, X1 = X0 + K * L, NX = 100;
  var LY = [68, 120, 172, 224], YA = 240, YT = 34, PX = 440;
  var WORDS = {
    names: [["full can", "ball", "empty can", "ring"], ["lon \u0111\u1ea7y", "qu\u1ea3 c\u1ea7u \u0111\u1eb7c",
      "lon r\u1ed7ng", "v\u00f2ng"]],
    start: ["start", "xu\u1ea5t ph\u00e1t"],
    finish: ["finish", "\u0111\u00edch"],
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
  // the accelerations and the times of the four bodies at the angle th (degrees)
  function setup(th) {
    var sn = Math.sin(th * PI / 180), a = [], tt = [];
    for (var i = 0; i < 4; i++) { a.push(G * sn / (1 + KS[i])); tt.push(Math.sqrt(2 * L / a[i])); }
    return { sn: sn, a: a, t: tt };
  }
  // one body, seen end on, centre (x, y), radius r, turned clockwise by the angle ph (radians) as it rolls; the light
  // spot of the ball stays where it is, the tab of the empty can and the marks of the full can and the ring turn
  function body(kind, x, y, r, ph) {
    var rot = '<g transform="rotate(' + f(ph * 180 / PI) + " " + f(x) + " " + f(y) + ')">', o = "";
    if (kind === "full") {
      o += circ("body", x, y, r, ' style="fill:var(--accent-soft, #f3d9cf);stroke-width:1.4"');
      o += circ("body", x, y, 0.86 * r, ' style="fill:none;stroke-width:0.9"');
      o += rot + ln("line", x, y - 0.86 * r, x, y - 0.5 * r, ' style="stroke-width:1"') + "</g>";
    } else if (kind === "ball") {
      o += circ("body", x, y, r, ' style="fill:var(--ink-3, #999);fill-opacity:0.45;stroke:none"');
      o += circ("body", x - 0.32 * r, y - 0.32 * r, 0.28 * r, ' style="fill:var(--paper, #fff);fill-opacity:0.6;stroke:none"');
      o += circ("body", x, y, r, ' style="fill:none;stroke-width:1.4"');
    } else if (kind === "empty") {
      o += circ("body", x, y, r, ' style="fill:var(--paper, #fff);stroke-width:1.4"');
      o += circ("body", x, y, 0.86 * r, ' style="fill:none;stroke-width:0.9"');
      o += rot + '<rect class="body" x="' + f(x - 0.22 * r) + '" y="' + f(y - 0.55 * r) + '" width="' + f(0.44 * r) +
        '" height="' + f(0.35 * r) + '" rx="' + f(0.08 * r) + '" style="fill:none;stroke-width:0.9"/></g>';
    } else {
      o += circ("body", x, y, r, ' style="fill:var(--ink-3, #999);fill-opacity:0.45;stroke-width:1.4"');
      o += circ("body", x, y, 0.78 * r, ' style="fill:var(--paper, #fff);stroke-width:1.1"');
      o += rot + ln("line", x, y - r, x, y - 0.78 * r, ' style="stroke-width:1.2"') + "</g>";
    }
    return o;
  }

  // the play button (in a browser only): it runs the time slider t at the true rate, by an input event on that slider
  // once a frame, from 0 to the arrival of the ring. Paused by the button and pressed again, it goes on from there;
  // else it starts again from 0. The reset button of the figure stops the play.
  var live = { on: false, paused: false, t: 0, shown: -1, prev: 0, input: null, fig: null };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function end() {
      var th = live.fig.querySelector('.fig-controls input[data-key="th"]');
      return Math.min(TMAX, setup(Number(th.value)).t[3]);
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
      var svg = b ? b.closest("svg.fig-moi-race") : null;
      var fig = svg ? svg.closest("figure") : null;
      var input = fig ? fig.querySelector('.fig-controls input[data-key="t"]') : null;
      if (!input) return;
      e.preventDefault();
      live.input = input; live.fig = fig;
      live.on = !live.on;
      if (live.on) {
        var goOn = live.paused && Math.abs(Number(input.value) - live.shown) < 0.004 && Number(input.value) < end() - 0.005;
        if (!goOn) input.value = "0";
        live.paused = false;
        live.t = Number(input.value); live.shown = live.t; live.prev = 0;
        window.requestAnimationFrame(frame);
      } else live.paused = true;
      fire();
    });
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = b ? b.closest('figure[data-figure="moi-race"]') : null;
      if (!fig) return;
      live.paused = false;
      if (!live.on) return;
      live.on = false;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var s = setup(v.th), t = Math.max(0, v.t), i;
      for (i = 0; i < 4; i++) if (Math.abs(t - s.t[i]) < 0.005) { t = s.t[i]; break; }
      if (t > s.t[3]) t = s.t[3];
      var h = L * s.sn, m = { th: v.th, m: v.m, g: G, L: L, t: t, h: h, E: v.m * G * h };
      for (i = 0; i < 4; i++) {
        m["t" + KEYS[i]] = s.t[i];
        m["a" + KEYS[i]] = s.a[i];
        m["d" + KEYS[i]] = t >= s.t[i] ? L : s.a[i] * t * t / 2;
      }
      m.inorder = s.t[0] < s.t[1] && s.t[1] < s.t[2] && s.t[2] < s.t[3] ? 1 : 0;
      m.say = t < TOL ? "ready" : (t < s.t[0] ? "running" : (t < s.t[3] ? "partway" : "done"));
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"', i;
      var kl = [["\u2248", 2], ["=", 1], ["\u2248", 1], ["=", 0]];
      // the start line, dashed, and the finish line, with their words above
      out.push(ln("muted", X0, YT, X0, YA - 4, ' style="stroke-dasharray:4 3"'));
      out.push(ln("line", X1, YT, X1, YA - 4, ' style="stroke-width:1.3"'));
      out.push(tx(A, X0, YT - 6, WORDS.start[vi], "middle", big), tx(A, X1, YT - 6, WORDS.finish[vi], "middle", big));
      // the four lanes, each with its name, its I/(m r^2), its body, and its distance or its time
      for (i = 0; i < 4; i++) {
        var y = LY[i], d = m["d" + KEYS[i]], ti = m["t" + KEYS[i]], x = X0 + K * d, yc = y - RB;
        out.push(ln("muted", X0, y, X1, y, ' style="stroke-width:1"'));
        out.push(tx(A, NX, yc - 2, WORDS.names[vi][i], "end", big));
        out.push(tx(A, NX, yc + 12, it(A, "I") + sp(A, "/(") + it(A, "m") + sp(A, " ") + it(A, "r") +
          sp(A, "\u00b2) " + kl[i][0] + " " + t.num(KS[i], kl[i][1])), "end", big));
        out.push(body(KIND[i], x, yc, RB, K * d / RB));
        if (d >= L - TOL) out.push(tx(A, X1 + RB + 5, yc + 4, t.num(ti, 2) + " s", "start", big));
        else if (d > TOL) {
          var lab = t.num(d, 2) + " m";
          if (x + RB + 4 + 36 < X1 - 3) out.push(tx(A, x + RB + 4, yc + 4, lab, "start", big));
          else out.push(tx(A, x - RB - 4, yc + 4, lab, "end", big));
        }
      }
      // the scale of distance under the lanes
      out.push(ln("line", X0, YA, X1, YA, ' style="stroke-width:1"'));
      [[0, 0, ""], [0.5, 1, ""], [1, 1, ""], [1.5, 1, " m"]].forEach(function (q) {
        var xs = X0 + K * q[0];
        out.push(ln("line", xs, YA, xs, YA + 4, ' style="stroke-width:1"'));
        out.push(tx(A, xs, YA + 16, t.num(q[0], q[1]) + q[2], "middle", big));
      });
      // the board at theta, a small sketch, with a full can resting near the top
      var fx = 548, fy = 100, bb = 100, tn = Math.tan(m.th * PI / 180), th = m.th * PI / 180;
      out.push(pg("body", [[fx, fy], [fx - bb, fy], [fx - bb, fy - bb * tn]],
        ' style="fill:var(--grid0, #e4e4e4);stroke-width:1.2"'));
      var ra = 30;
      out.push('<path class="line" d="M ' + f(fx - ra) + " " + f(fy) + " A " + f(ra) + " " + f(ra) + " 0 0 1 " +
        f(fx - ra * Math.cos(th)) + " " + f(fy - ra * Math.sin(th)) + '" style="fill:none;stroke-width:1"/>');
      out.push(tx(A, fx - 38, fy + 14, t.num(m.th, 0) + "\u00b0", "middle", big));
      var cx = fx - bb + 15 * Math.cos(th) + 7 * Math.sin(th), cy = fy - bb * tn + 15 * Math.sin(th) - 7 * Math.cos(th);
      out.push(body("full", cx, cy, 7, 0));
      // the numbers on the right
      var yp = 136, dy = 19;
      out.push(tx(A, PX, yp, it(A, "\u03b8") + sp(A, " = " + t.num(m.th, 0) + "\u00b0, ") + it(A, "L") +
        sp(A, " = " + t.num(L, 1) + " m"), "start", big));
      out.push(tx(A, PX, yp + dy, it(A, "h") + sp(A, " = " + t.num(m.h, 2) + " m"), "start", big));
      out.push(tx(A, PX, yp + 2 * dy, it(A, "m") + sp(A, " = " + t.num(m.m, 1) + " kg"), "start", big));
      out.push(tx(A, PX, yp + 3 * dy, it(A, "m") + it(A, "g") + it(A, "h") + sp(A, " = " + t.num(m.E, 2) + " J"),
        "start", big));
      out.push(tx(A, PX, yp + 4.3 * dy, it(A, "t") + sp(A, " = " + t.num(m.t, 2) + " s"), "start", big));
      // the play button
      var bw = vi ? 92 : 70, by0 = SH - 32;
      out.push('<g class="moi-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + PX + '" y="' + by0 + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, PX + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      return out.join("");
    }
  };
})());
