/* S14, chapter 11, fig:drg-steps (sec:drg-terminal). The step-by-step computation of the fall of the shuttlecock,
   m = 5.0 g and b = 1.0e-3 kg/m (step_rows of figs/S14/_s14_11a.py), from rest, down positive. In each step the drag
   b v^2 at the start, the net force m g - b v^2, a = F_net / m taken as constant within the step, and the speed at
   the end v + a dt, which starts the next step. The reader takes n steps of dt. Top: the table of the text with the
   same columns, the forces in mN; it shows the last ROWS rows, the newest one in the accent colour. Below: the bars of
   the still figs/S14/s14-11-steps.py, one over each step taken, each as high as the weight and split into the net
   force (grey, below) and the drag of the air at the start of the step (red tint, on top), with the dashed weight
   line and a key. The time axis runs over twenty steps of dt. At the start values, six steps of 0.1 s, the table is
   the one of the text. */
phbFigure("drg-steps", (function () {
  var G = 9.81, M = 5.0e-3, B = 1.0e-3, NMAX = 20, ROWS = 7;
  var W = 520, H = 372;
  var CX = [42, 122, 204, 286, 366, 448], TY = 16, RH = 15;          // the table: column middles, top, row height
  var X0 = 58, X1 = 438, Y0 = 334, Y1 = 196, FM = 60;               // the bars: force from 0 to 60 mN
  var HEAD = [
    [["<tspan class=\"it\">t</tspan>", "(s)"], ["<tspan class=\"it\">t</tspan>", "(s)"]],
    [["<tspan class=\"it\">v</tspan> at the start", "(m/s)"], ["<tspan class=\"it\">v</tspan> đầu bước", "(m/s)"]],
    [["F_D", "(mN)"], ["F_D", "(mN)"]],
    [["F_net", "(mN)"], ["F_net", "(mN)"]],
    [["<tspan class=\"it\">a</tspan>", "(m/s²)"], ["<tspan class=\"it\">a</tspan>", "(m/s²)"]],
    [["<tspan class=\"it\">v</tspan> at the end", "(m/s)"], ["<tspan class=\"it\">v</tspan> cuối bước", "(m/s)"]]
  ];
  var NAMES = {
    net: ["net force", "hợp lực"],
    drag: ["drag of the air", "lực cản của không khí"],
    weight: ["weight", "trọng lượng"],
    none: ["Move the first slider to take a step.", "Kéo thanh trượt thứ nhất để tính một bước."]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(Math.max(w, 0)) + '" height="' +
      f(Math.max(h, 0)) + '"' + (extra || "") + "/>";
  }
  function sym(s, i) {
    return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function head(s) { return s === "F_D" ? sym("F", "D") : s === "F_net" ? sym("F", "net") : s; }
  var THIN = ' style="stroke:var(--ink, #1a1a1a);stroke-width:0.6"';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), dt = v.dt, u = 0, rows = [], out = {}, i;
      for (i = 0; i < n; i++) {
        var fd = B * u * u, fn = M * G - fd, a = fn / M, u1 = u + a * dt;
        rows.push({ t: i * dt, v: u, D: fd * 1000, N: fn * 1000, a: a, w: u1 });
        u = u1;
      }
      rows.forEach(function (r, k) {
        if (k < 6) ["t", "v", "D", "N", "a", "w"].forEach(function (c) { out["r" + k + c] = r[c]; });
      });
      var fd2 = B * u * u, fn2 = M * G - fd2;
      out.rows = rows;
      out.n = n;
      out.dt = dt;
      out.t = n * dt;
      out.v = u;
      out.FD = fd2 * 1000;
      out.Fnet = fn2 * 1000;
      out.a = fn2 / M;
      out.Fg = M * G * 1000;
      out.say = n === 0 ? "start" : "steps";
      return out;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, td = Math.abs(m.dt * 10 - Math.round(m.dt * 10)) < 1e-9 ? 1 : 2;
      // the table: the header, then the last ROWS rows
      for (k = 0; k < 6; k++) {
        out.push(tx("lab", CX[k], TY, head(HEAD[k][vi][0])), tx("num", CX[k], TY + 13, HEAD[k][vi][1]));
      }
      out.push(ln("axis", 6, TY + 19, W - 6, TY + 19));
      var first = Math.max(0, m.n - ROWS);
      if (m.n === 0) out.push(tx("num", W / 2, TY + 19 + RH, NAMES.none[vi]));
      for (k = first; k < m.n; k++) {
        var r = m.rows[k], y = TY + 19 + RH * (k - first + 1) - 4, c = k === m.n - 1 ? "num a" : "num";
        [t.num(r.t, td), t.num(r.v, 2), t.num(r.D, 2), t.num(r.N, 2), t.num(r.a, 2), t.num(r.w, 2)].forEach(function (s, j) {
          out.push(tx(c, CX[j], y, s));
        });
      }
      out.push(ln("grid", 6, TY + 19 + RH * ROWS + 2, W - 6, TY + 19 + RH * ROWS + 2));
      // the bars, one over each step taken
      var T = Math.round(NMAX * m.dt * 100) / 100, dx = T <= 1 ? 0.2 : T <= 3 ? 0.5 : 1;
      function PX(s) { return X0 + (X1 - X0) * s / T; }
      function PY(F) { return Y0 - (Y0 - Y1) * F / FM; }
      for (k = 0; k <= FM - 10; k += 10) out.push(tx("num", X0 - 5, PY(k) + 3.5, t.num(k, 0), "end"), ln("tick", X0 - 4, PY(k), X0, PY(k)));
      for (k = 0; k <= T + 1e-9; k += dx) {
        out.push(ln("tick", PX(k), Y0, PX(k), Y0 + 4), tx("num", PX(k), Y0 + 15, t.num(k, dx < 1 ? 1 : 0)));
      }
      m.rows.forEach(function (r, j) {
        var x0 = PX(r.t + 0.12 * m.dt), x1 = PX(r.t + 0.88 * m.dt), wd = j === m.n - 1 ? ' style="stroke-width:1.6"' : "";
        out.push(rect("ground", x0, PY(r.N), x1 - x0, Y0 - PY(r.N), THIN));
        if (r.D > 0.05) out.push(rect("soft", x0, PY(m.Fg), x1 - x0, PY(r.N) - PY(m.Fg), wd));
      });
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y1 - 6));
      out.push(ln("ref", X0, PY(m.Fg), X1, PY(m.Fg), ' style="stroke:var(--ink, #1a1a1a)"'));
      out.push(tx("lab", X1 + 5, PY(m.Fg) + 4, NAMES.weight[vi], "start"));
      out.push(tx("lab", X0 - 4, Y1 - 14, "<tspan class=\"it\">F</tspan> (mN)"));
      out.push(tx("lab", (X0 + X1) / 2, Y0 + 32, '<tspan class="it">t</tspan> (s)'));
      // the key above the bars
      out.push(rect("ground", X0 + 12, Y1 - 4, 14, 10, THIN), tx("lab", X0 + 32, Y1 + 5, NAMES.net[vi], "start"));
      out.push(rect("soft", X0 + 170, Y1 - 4, 14, 10), tx("lab", X0 + 190, Y1 + 5, NAMES.drag[vi], "start"));
      return out.join("");
    }
  };
})());
