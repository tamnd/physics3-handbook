/* E1, chapter 13, fig:emw-fdtd. A pulse computed with the method of Yee meets a slab, as in figs/E1/e1-13-fdtd.py
   and yee() in figs/E1/_e1_13.py: 1600 cells (c = 1, cells of length 1, c dt/dz = 1/2), the slab from cell 900 on, the
   pulse exp(-((z - 300)/30)^2) along +z, with B half a step later, and the snapshots at the steps 600, 1260 and 2400.
   The reader sets the relative permittivity eps_r of the slab. The model gives n = sqrt(eps_r), the height
   (1 - n)/(1 + n) of the pulse that goes back, the height 2/(1 + n) of the pulse in the slab and its length 1/n; the
   drawing steps the grid. The live curves are in the accent, and those for eps_r = 4 (the still picture) are grey
   when eps_r is not 4. */
phbFigure("maxwell1d", (function () {
  var N = 1600, SLAB = 900, Z0 = 300, CO = 0.5, STEPS = [600, 1260, 2400];
  var W = 430, H = 300, PH = 66, Y0 = -0.6, Y1 = 1.1;
  var cache = {};
  function XZ(z) { return 40 + 356 * z / N; }
  function YE(k, e) { return 14 + 96 * k + PH * (Y1 - e) / (Y1 - Y0); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function pulse(s) { return Math.exp(-(s / 30) * (s / 30)); }
  // the snapshots of E_x for the slab eps_r, stepped as yee() steps them
  function yee(er) {
    if (cache[er]) return cache[er];
    var ex = new Float64Array(N), by = new Float64Array(N - 1), out = [], i, step, q = CO / er;
    for (i = 0; i < N; i++) ex[i] = pulse(i - Z0);
    for (i = 0; i < N - 1; i++) by[i] = pulse(i + 0.5 - Z0 - 0.5 * CO);
    for (step = 0; step <= STEPS[2]; step++) {
      if (STEPS.indexOf(step) >= 0) out.push(Float64Array.from(ex));
      for (i = 1; i < N - 1; i++) ex[i] -= (i >= SLAB ? q : CO) * (by[i] - by[i - 1]);
      for (i = 0; i < N - 1; i++) by[i] -= CO * (ex[i + 1] - ex[i]);
    }
    cache[er] = out;
    return out;
  }
  function curve(c, k, e) {
    var p = [], i;
    for (i = 0; i < N; i += 2) p.push(f(XZ(i)) + "," + f(YE(k, e[i])));
    return '<polyline class="' + c + '" points="' + p.join(" ") + '"/>';
  }
  function frac(x, t) {
    if (Math.abs(x + 1 / 3) < 1e-9) return "\u22121/3";
    if (Math.abs(x - 2 / 3) < 1e-9) return "2/3";
    if (Math.abs(x - Math.round(x)) < 1e-9) return String(Math.round(x));
    return t.num(x, 2).replace("-", "\u2212");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.sqrt(v.er);
      return { er: v.er, n: n, r: (1 - n) / (1 + n), tr: 2 / (1 + n), w: 1 / n, rabs: (n - 1) / (1 + n),
        say: v.er === 1 ? "none" : "slab" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], live = yee(v.er), k;
      var ref = v.er === 4 ? null : yee(4), eps;
      eps = v.er === 1 ? "" : (v.er % 1 === 0 ? String(v.er) : t.num(v.er, 1));
      for (k = 0; k < 3; k++) {
        out.push('<rect class="fill-grid" x="' + f(XZ(SLAB)) + '" y="' + f(YE(k, Y1)) + '" width="' + f(XZ(N) - XZ(SLAB)) +
          '" height="' + f(YE(k, Y0) - YE(k, Y1)) + '"/>');
        // light lines at the two heights of the formulas, with their values
        [[m.r, Math.abs(m.r) > 0.2], [m.tr, true]].forEach(function (q) {
          if (Math.abs(q[0]) < 1e-9) return;
          out.push(ln("grid", XZ(0), YE(k, q[0]), XZ(N), YE(k, q[0])));
          if (q[1]) out.push(tx("num", XZ(0) - 5, YE(k, q[0]) + 3.5, frac(q[0], t), "end"));
        });
        out.push(tx("num", XZ(0) - 5, YE(k, 0) + 3.5, "0", "end"));
        out.push(ln("axis", XZ(0), YE(k, Y0), XZ(N) + 14, YE(k, Y0)), ln("axis", XZ(0), YE(k, Y0), XZ(0), YE(k, Y1) - 6));
        out.push('<polygon class="fill-ink" points="' + f(XZ(N) + 18) + "," + f(YE(k, Y0)) + " " + f(XZ(N) + 12) + "," +
          f(YE(k, Y0) - 2.5) + " " + f(XZ(N) + 12) + "," + f(YE(k, Y0) + 2.5) + '"/>');
        out.push('<polygon class="fill-ink" points="' + f(XZ(0)) + "," + f(YE(k, Y1) - 10) + " " + f(XZ(0) - 2.5) + "," +
          f(YE(k, Y1) - 4) + " " + f(XZ(0) + 2.5) + "," + f(YE(k, Y1) - 4) + '"/>');
        out.push(tx("lab it", XZ(N) + 22, YE(k, Y0) + 4, "z", "start"));
        out.push(tx("lab", XZ(0) + 6, YE(k, Y1) - 2, '<tspan class="it">E</tspan><tspan class="sub it" dy="2">x</tspan>',
          "start"));
        if (ref) out.push(curve("alt", k, ref[k]));
        out.push(curve("path", k, live[k]));
        out.push(tx("num", (XZ(0) + XZ(N)) / 2, YE(k, Y0) + 15, "(" + "abc"[k] + ")"));
      }
      out.push(tx("num", (XZ(SLAB) + XZ(N)) / 2, YE(0, 0.85) + 4, '<tspan class="it">ε</tspan> = ' + eps +
        '<tspan class="it">ε</tspan><tspan class="sub" dy="2">0</tspan>'));
      return out.join("");
    },
  };
})());
