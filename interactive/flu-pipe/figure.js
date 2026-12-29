/* S15, chapter 13, fig:flu-pipe (03-flu-continuity.md, ex:flu-pipe, eq:flu-continuity; the pressure drop of
   04-flu-bernoulli.md, eq:flu-bernoulli), the moving version of the still figs/S15/s15-13-pipe.py. A level pipe
   narrows from d_1 = 2.0 cm across to d_2, with water (1000 kg/m^3) at v_1 = 0.50 m/s in the wide part (PIPE_* of
   _s15_13b.py), g = 9.81 m/s^2 and no friction. The reader sets d_2, from 2.0 cm (no narrowing) down to 1.0 cm, the
   range of the text; with the first tube at 0.30 m, a pipe much narrower than 0.9 cm would bring the pressure in the
   narrow part below that of the air, and its open tube would draw air in. The model:
     A = pi d^2 / 4;  Q = A_1 v_1, the same at every setting;  v_2 = Q / A_2 (eq:flu-continuity);
     p_1 - p_2 = rho (v_2^2 - v_1^2) / 2 (eq:flu-bernoulli, the same height);
     the water stands PIPE_TUBE1 = 0.30 m above the axis in the first tube and (p_1 - p_2) / (rho g) lower in the
     second.
   The drawing follows the still (100 px for each unit of the still): the widths of the pipe are not to scale, but in
   the ratio d_2 / d_1; the heights in the tubes are to scale with each other (4 units for each metre of water); the
   arrow in each part has a length in proportion to the speed. Under the pipe, Q = A_1 v_1 = A_2 v_2 and the pressure
   drop. The play button moves dots with the water, at 40 px each second for each m/s (not to scale): the dots keep
   the same volume of water between them, so they spread apart where the pipe is narrow. The reset button of the
   figure stops the play and takes the dots away. At the start (d_2 = 1.0 cm) it shows the still and ex:flu-pipe:
   v_2 = 2.00 m/s, Q = 1.57e-4 m^3/s = 9.42 L/min, p_1 - p_2 = 1875 Pa, and the second tube 0.191 m (19 cm) lower. */
phbFigure("flu-pipe", (function () {
  var TOL = 1e-9, PI = Math.PI, G = 9.81, RHO = 1000, D1 = 0.020, V1 = 0.50, TUBE1 = 0.30;
  var A1 = PI * D1 * D1 / 4, Q = A1 * V1;
  var SW = 560, SH = 330, U = 100, OX = 45, OY = 175;
  var KW = 4.0, R1 = 0.30, X0 = -0.2, XA = 1.9, XB = 2.4, X1 = 4.5, T1 = 0.85, T2 = 3.45, TW = 0.07, TOP = 1.45, VA = 0.6;
  var WATER = "fill:#2f7fc1;fill-opacity:0.16", SURF = "stroke:#2f7fc1;stroke-width:1.3";
  var DOTV = 40, GAP = 18, ROWS = [-0.75, -0.4, 0.4, 0.75];
  var WORDS = {
    col: [[", the tubes differ by ", " m"], [", m\u1ef1c n\u01b0\u1edbc \u1edf hai \u1ed1ng ch\u00eanh nhau ", " m"]],
    play: ["\u25b6 play", "\u25b6 ch\u1ea1y"],
    pause: ["\u275a\u275a pause", "\u275a\u275a t\u1ea1m d\u1eebng"],
    scale: ["widths not to scale", "b\u1ec1 r\u1ed9ng kh\u00f4ng theo t\u1ec9 l\u1ec7"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return OX + U * x; }
  function Y(y) { return OY - U * y; }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function pl(c, p, extra) {
    return '<polyline class="' + c + '" points="' + p.map(function (q) { return f(X(q[0])) + "," + f(Y(q[1])); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function pg(p, style) {
    return '<polygon class="bg" points="' + p.map(function (q) { return f(X(q[0])) + "," + f(Y(q[1])); }).join(" ") +
      '" style="' + style + '"/>';
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(7, 0.6 * n), w = 3.4, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  // the tspans of a label carry the class of their text, so that no part of it is drawn as an outline
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function sp(c, s) { return '<tspan class="' + c + '">' + s + "</tspan>"; }
  function sym(c, s, i) {
    return it(c, s) + '<tspan class="' + c + ' sub" dy="3">' + i + '</tspan><tspan class="' + c + '" dy="-3">\u200b</tspan>';
  }
  function pw(c, s) {
    return '<tspan class="' + c + ' sup" dy="-5">' + s + '</tspan><tspan class="' + c + '" dy="5">\u200b</tspan>';
  }
  // the half width of the pipe at x (units of the still) for the narrow half width r2
  function rad(x, r2) { return x <= XA ? R1 : (x >= XB ? r2 : R1 + (r2 - R1) * (x - XA) / (XB - XA)); }
  // the volume of water (in units of the still, for each unit of the width squared) from X0 to x, and back
  function vol(x, r2) {
    if (x <= XA) return R1 * R1 * (x - X0);
    var va = R1 * R1 * (XA - X0), L = XB - XA, xs = Math.min(x, XB), r = rad(xs, r2);
    var vt = Math.abs(r2 - R1) < TOL ? R1 * R1 * (xs - XA) : L * (r * r * r - R1 * R1 * R1) / (3 * (r2 - R1));
    return va + vt + (x > XB ? r2 * r2 * (x - XB) : 0);
  }
  function where(u, r2) {
    var lo = X0, hi = X1, k;
    for (k = 0; k < 40; k++) { var mid = (lo + hi) / 2; if (vol(mid, r2) < u) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }

  // the play button (in a browser only): it moves the dots with the water by an input event on the slider d2 once a
  // frame, so that the figure draws again. The phase is a volume of water, so the dots keep the same volume between
  // them at every setting. The reset button of the figure stops the play and takes the dots away.
  var live = { on: false, ph: 0, prev: 0, input: null, shown: false };
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    function fire() { if (live.input) live.input.dispatchEvent(new Event("input", { bubbles: true })); }
    function frame(now) {
      if (!live.on || !live.input) return;
      var dt = live.prev ? Math.min(0.1, (now - live.prev) / 1000) : 0;
      live.prev = now;
      live.ph = (live.ph + R1 * R1 * V1 * DOTV / U * dt) % (R1 * R1 * GAP / U);
      fire();
      window.requestAnimationFrame(frame);
    }
    document.addEventListener("pointerdown", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".flu-play") : null;
      var svg = b ? b.closest("svg.fig-flu-pipe") : null;
      var fig = svg ? svg.closest("figure") : null;
      var input = fig ? fig.querySelector('.fig-controls input[data-key="d2"]') : null;
      if (!input) return;
      e.preventDefault();
      live.input = input;
      live.on = !live.on;
      live.shown = true;
      if (live.on) { live.prev = 0; window.requestAnimationFrame(frame); }
      fire();
    });
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = b ? b.closest('figure[data-figure="flu-pipe"]') : null;
      if (!fig) return;
      live.on = false; live.ph = 0; live.shown = false;
      fire();
    });
  }
  hook();

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var d2 = v.d2 / 100, A2 = PI * d2 * d2 / 4, v2 = Q / A2, dp = 0.5 * RHO * (v2 * v2 - V1 * V1), col = dp / (RHO * G);
      var m = { d2: v.d2, A1: A1 * 1e4, A2: A2 * 1e4, v1: V1, v2: v2, Q: Q * 1e4, QL: Q * 1000 * 60, Q2: A2 * v2 * 1e4,
                fa: A1 / A2, dp: dp, col: col, h1: TUBE1, h2: TUBE1 - col };
      m.say = v.d2 > 2 - TOL ? "same" : (Math.abs(v.d2 - 1) < TOL ? "half" : "mid");
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var vi = t.lang === "vi" ? 1 : 0, A = "num", big = ' style="font-size:11px"', k;
      var R2 = R1 * m.d2 / 2, H1 = KW * m.h1, H2 = KW * m.h2, wall = ' style="stroke-width:2"';
      // the water in the pipe and in the tubes
      out.push(pg([[X0, R1], [XA, R1], [XB, R2], [X1, R2], [X1, -R2], [XB, -R2], [XA, -R1], [X0, -R1]], WATER));
      [[T1, R1, H1], [T2, R2, H2]].forEach(function (q) {
        out.push(pg([[q[0] - TW, q[1]], [q[0] + TW, q[1]], [q[0] + TW, q[2]], [q[0] - TW, q[2]]], WATER));
        out.push(ln("line", X(q[0] - TW), Y(q[2]), X(q[0] + TW), Y(q[2]), ' style="' + SURF + '"'));
        out.push(ln("line", X(q[0] - TW), Y(q[1]), X(q[0] - TW), Y(TOP), ' style="stroke-width:1.2"'));
        out.push(ln("line", X(q[0] + TW), Y(q[1]), X(q[0] + TW), Y(TOP), ' style="stroke-width:1.2"'));
      });
      // the walls of the pipe, open under the tubes
      out.push(pl("line", [[X0, R1], [T1 - TW, R1]], wall));
      out.push(pl("line", [[T1 + TW, R1], [XA, R1], [XB, R2], [T2 - TW, R2]], wall));
      out.push(pl("line", [[T2 + TW, R2], [X1, R2]], wall));
      out.push(pl("line", [[X0, -R1], [XA, -R1], [XB, -R2], [X1, -R2]], wall));
      // the dots that move with the water, once the play button has been pressed
      if (live.shown) {
        var u, tot = vol(X1, R2), du = R1 * R1 * GAP / U;
        for (u = live.ph; u < tot; u += du) {
          var x = where(u, R2), r = rad(x, R2);
          ROWS.forEach(function (fr) {
            out.push('<circle class="dot" cx="' + f(X(x)) + '" cy="' + f(Y(fr * r)) + '" r="1.5" style="opacity:0.6"/>');
          });
        }
      }
      // the speeds, each arrow in proportion to the speed
      out.push(arrow("vel", X(0.7 - VA * m.v1 / 2), Y(0), X(0.7 + VA * m.v1 / 2), Y(0)));
      out.push(arrow("vel", X(T2 - VA * m.v2 / 2), Y(0), X(T2 + VA * m.v2 / 2), Y(0)));
      // the drop of the water in the second tube
      if (m.col > 5e-4) {
        out.push(ln("ref", X(T1 + TW), Y(H1), X(T2 + 0.45), Y(H1)));
        var xd = X(T2 + 0.35), cm = m.col * 100;
        out.push(ln("ref", X(T2 + TW), Y(H2), xd + 6, Y(H2)));
        if (Y(H2) - Y(H1) > 14) {
          out.push(arrow("vel", xd, (Y(H1) + Y(H2)) / 2, xd, Y(H1)) + arrow("vel", xd, (Y(H1) + Y(H2)) / 2, xd, Y(H2)));
        } else {
          out.push(ln("line", xd, Y(H1), xd, Y(H2), ' style="stroke-width:1.2"'));
        }
        out.push(tx(A, xd + 7, (Y(H1) + Y(H2)) / 2 + 4, t.num(cm, cm >= 9.95 ? 0 : 1) + " cm", "start", big));
      }
      // the labels under the two parts
      var ya = Y(-R1 - 0.05) + 14, dy = 19;
      out.push(tx(A, X(T1), ya, sym(A, "d", "1") + sp(A, " = " + t.num(D1 * 100, 1) + " cm"), "middle", big));
      out.push(tx(A, X(T1), ya + dy, sym(A, "v", "1") + sp(A, " = " + t.num(m.v1, 2) + " m/s"), "middle", big));
      out.push(tx(A, X(T1), ya + 2 * dy, sym(A, "A", "1") + sp(A, " = " + t.num(m.A1, 2) + " cm\u00b2"), "middle", big));
      out.push(tx(A, X(T2), ya, sym(A, "d", "2") + sp(A, " = " + t.num(m.d2, 1) + " cm"), "middle", big));
      out.push(tx(A, X(T2), ya + dy, sym(A, "v", "2") + sp(A, " = " + t.num(m.v2, 2) + " m/s"), "middle", big));
      out.push(tx(A, X(T2), ya + 2 * dy, sym(A, "A", "2") + sp(A, " = " + t.num(m.A2, 3) + " cm\u00b2"), "middle", big));
      out.push(tx(A, SW - 12, 24, WORDS.scale[vi], "end", big));
      // the flow rate and the pressure drop
      var y0 = ya + 3 * dy + 10, xq = X(X0);
      out.push(tx(A, xq, y0, it(A, "Q") + sp(A, " = ") + sym(A, "A", "1") + sym(A, "v", "1") + sp(A, " = ") + sym(A, "A", "2") +
        sym(A, "v", "2") + sp(A, " = " + t.num(m.Q, 2) + " \u00d7 10") + pw(A, t.num(-4, 0)) + sp(A, " m\u00b3/s = " +
        t.num(m.QL, 2) + " L/min"), "start", big));
      out.push(tx(A, xq, y0 + dy + 2, sym(A, "p", "1") + sp(A, " \u2212 ") + sym(A, "p", "2") + sp(A, " = \u00bd") +
        it(A, "\u03c1") + sp(A, "(") + sym(A, "v", "2") + sp(A, "\u00b2 \u2212 ") + sym(A, "v", "1") + sp(A, "\u00b2) = " +
        t.num(m.dp, 0) + " Pa" + WORDS.col[vi][0] + t.num(m.col, 3) + WORDS.col[vi][1]), "start", big));
      // the play button
      var bw = vi ? 92 : 70, bx = SW - bw - 12, by0 = SH - 36;
      out.push('<g class="flu-play" role="button" style="cursor:pointer">' +
        '<rect class="body" x="' + bx + '" y="' + by0 + '" width="' + bw + '" height="24" rx="4" style="stroke-width:1"/>' +
        tx(A, bx + bw / 2, by0 + 16, (live.on ? WORDS.pause : WORDS.play)[vi], "middle", big) + "</g>");
      return out.join("");
    }
  };
})());
