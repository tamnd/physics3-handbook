/* E3, chapter 11, fig:fop-apertures. An opening that the reader draws, and its far pattern |T(f_x, f_y)|^2
   (eq:fop-transform), computed, not simulated.
   The mask: a box 0.25 mm across, cut into 40 x 40 cells of a = 6.25 um; t = 1 in an open cell and 0 elsewhere.
   The transform: a 2D DFT of the grid zero-padded to 256 x 256 (a radix-2 FFT, first along the rows that hold an
   open cell, then down the 129 columns that are kept). The DFT bin k is the spatial frequency f = k / (256 a) =
   0.625 k mm^-1, so the bins k = -64 to 64 give f_x and f_y from -40 to 40 mm^-1, one bin to a pixel of the plot.
   The pattern is |T|^2 / |T(0, 0)|^2, where |T(0, 0)| is the number of open cells (times a^2), shaded as the still
   figures of chapter 10 (logshade of _e3_10b): 1e-4 and below black, 1 white, 16 equal steps of log10 between.
   For a real mask |T(-f)| = |T(f)|, so only the relative sign of x and y matters: the rows of the grid run down,
   so the DFT along a column is read with f_y = +k * 0.625 mm^-1, and along a row with f_x = -k * 0.625 mm^-1.
   Inputs: p chooses an opening (0 square 0.10 mm, 1 round hole 0.10 mm, 2 equilateral triangle with sides of
   0.10 mm and one side along x (its cells are taken a quarter of a cell below the centre of the box, so that the
   width of the cells along x is a tent with its zero at 20 mm^-1, as for the true shape; centred, it falls at 19.0), 3 two round holes 0.05 mm across with centres 0.15 mm apart along x, 4 slit 0.05 mm
   wide along the whole box, 5 clear), each made of the cells whose centres lie inside the shape; s moves the mask
   sideways by whole cells, held so that no open cell leaves the box (the shift rule then holds exactly: the DFT of
   the moved grid differs only by a phase). The reader also draws on the grid with the mouse, a pen or a finger:
   a press on a closed cell opens the cells it passes over, a press on an open cell closes them. The drawing is kept
   in this file (the runtime has inputs only), it starts from the cells on the screen, and it is dropped when p
   moves or the reset button is pressed. Only the grid takes a finger for drawing (touch-action: none on a clear
   cover over it, and a touchstart there is stopped); a finger anywhere else on the figure scrolls the page.
   Readouts: the open area n a^2 in mm^2 (the value T(0, 0) of the text), the first zero along f_x and the number of
   open cells n. For an opening as chosen, the first zero comes from the formula of the text for the true shape:
   1/a = 10 mm^-1 for the square, 1.2197/D = 12.2 mm^-1 for the round hole (the first zero of J_1 over pi), 2/a =
   20 mm^-1 for the triangle (along f_x the transform is that of its width, a tent of base a), 1/(2d) = 3.33 mm^-1
   for the two holes (the first zero of cos^2(pi d f_x), with the fringes 1/d = 6.67 mm^-1 apart) and 1/w = 20 mm^-1
   for the slit. For a drawing it is the first minimum of |T(f_x, 0)|^2 for f_x from 0 to 80 mm^-1, from the exact
   transform of the cells (a sinc for one cell times the sum over the columns), found on steps of 0.05 mm^-1 and
   refined by golden sections; null when the mask is clear or there is no minimum. At the start, p = 0: the square,
   whose cells make exactly 0.10 mm x 0.10 mm, area 0.0100 mm^2, first zero at 10.0 mm^-1, as panel (a) of the still
   figure e3-11-apertures. */
phbFigure("fop-transform", (function () {
  "use strict";
  var W = 400, H = 268;
  var N = 40, CELL = 0.25 / N;                 // cells across the box, and the side of a cell in mm
  var M = 256, LOGM = 8, DF = 1 / (M * CELL);  // the padded size, and the step of the DFT in mm^-1 (0.625)
  var K = 64, NB = 2 * K + 1;                  // bins kept each side of 0 (64 * 0.625 = 40 mm^-1)
  var GX = 34, GY = 36, CS = 4;                // the grid: its corner and the side of a cell (160 units across)
  var PX = 232, PY = 36, PS = 160, BS = PS / NB;  // the pattern: its corner, its side and the side of a bin
  var STEPS = 16, LO = -4, SMAX = 12;
  var J1Z = 3.8317059702075125;                // the first zero of J_1
  var WORDS = {
    en: { mask: "(a) mask: drag to draw or erase", pat: "(b) pattern, log scale", mine: "your drawing",
      names: ["square 0.10 mm", "round hole 0.10 mm", "triangle, sides 0.10 mm",
        "two round holes 0.05 mm, 0.15 mm apart", "slit 0.05 mm wide", "clear"] },
    vi: { mask: "(a) mặt nạ: kéo để vẽ hoặc xóa", pat: "(b) ảnh nhiễu xạ, thang logarit", mine: "hình bạn vẽ",
      names: ["lỗ vuông 0.10 mm", "lỗ tròn 0.10 mm", "tam giác cạnh 0.10 mm",
        "hai lỗ tròn 0.05 mm, cách nhau 0.15 mm", "khe rộng 0.05 mm", "xóa hết"] },
  };

  // the reader's drawing: the open cells (row by row from the top), the opening p it began from, and the grid on
  // the screen at the last call of the model (with the shift), from which a new drawing starts
  var live = { grid: null, p: -1, shown: null };

  function f(x) { return Number(x).toFixed(2); }
  function mn(s) { return String(s).replace(/-/g, "\u2212"); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function sym(a, k) {
    return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }
  function inputs(v) { return { p: Math.round(clamp(v.p, 0, 5)), s: Math.round(clamp(v.s, -SMAX, SMAX)) }; }

  // the cells of an opening: open where the centre of the cell lies inside the shape
  function preset(p) {
    var g = new Uint8Array(N * N), i, j, h = 0.1 * Math.sqrt(3) / 2;
    for (j = 0; j < N; j++) {
      for (i = 0; i < N; i++) {
        var x = (i - (N - 1) / 2) * CELL, y = ((N - 1) / 2 - j + (p === 2 ? 0.25 : 0)) * CELL, on = false;
        if (p === 0) on = Math.abs(x) < 0.05 && Math.abs(y) < 0.05;
        else if (p === 1) on = x * x + y * y < 0.05 * 0.05;
        else if (p === 2) on = y > -h / 3 && y < 2 * h / 3 && Math.abs(x) < (2 * h / 3 - y) / Math.sqrt(3);
        else if (p === 3) on = (x - 0.075) * (x - 0.075) + y * y < 0.025 * 0.025 ||
          (x + 0.075) * (x + 0.075) + y * y < 0.025 * 0.025;
        else if (p === 4) on = Math.abs(x) < 0.025;
        g[j * N + i] = on ? 1 : 0;
      }
    }
    return g;
  }
  var PRESETS = [0, 1, 2, 3, 4, 5].map(preset);
  // the first zero along f_x of each opening, from the formula of the text for the true shape (mm^-1)
  var ZERO = [1 / 0.1, J1Z / Math.PI / 0.1, 2 / 0.1, 1 / (2 * 0.15), 1 / 0.05, null];

  // the radix-2 FFT in place, e^{-2 pi i n k / M}
  var REV = new Uint16Array(M), CO = new Float64Array(M / 2), SI = new Float64Array(M / 2);
  (function () {
    for (var n = 0; n < M; n++) {
      var r = 0;
      for (var b = 0; b < LOGM; b++) if (n & (1 << b)) r |= 1 << (LOGM - 1 - b);
      REV[n] = r;
    }
    for (var k = 0; k < M / 2; k++) { CO[k] = Math.cos(2 * Math.PI * k / M); SI[k] = -Math.sin(2 * Math.PI * k / M); }
  })();
  function fft(re, im) {
    var n, t, len, i, k;
    for (n = 0; n < M; n++) {
      var r = REV[n];
      if (r > n) { t = re[n]; re[n] = re[r]; re[r] = t; t = im[n]; im[n] = im[r]; im[r] = t; }
    }
    for (len = 2; len <= M; len <<= 1) {
      var half = len >> 1, st = M / len;
      for (i = 0; i < M; i += len) {
        for (k = 0; k < half; k++) {
          var wr = CO[k * st], wi = SI[k * st], a = i + k, b = a + half;
          var xr = re[b] * wr - im[b] * wi, xi = re[b] * wi + im[b] * wr;
          re[b] = re[a] - xr; im[b] = im[a] - xi; re[a] += xr; im[a] += xi;
        }
      }
    }
  }

  // |T|^2 / |T(0,0)|^2 on the bins: I[r * NB + c], r = 0 at f_y = +40 (the top), c = 0 at f_x = -40
  function pattern(g, n) {
    var I = new Float64Array(NB * NB), rows = [], j, i, c, r;
    if (n === 0) return I;
    var re = new Float64Array(M), im = new Float64Array(M);
    var RR = [], RI = [];
    for (j = 0; j < N; j++) {
      var any = false;
      for (i = 0; i < N; i++) if (g[j * N + i]) { any = true; break; }
      if (!any) continue;
      re.fill(0); im.fill(0);
      for (i = 0; i < N; i++) re[i] = g[j * N + i];
      fft(re, im);
      // keep the column of f_x = (c - K) DF, which is the bin k = -(c - K)
      var kr = new Float64Array(NB), ki = new Float64Array(NB);
      for (c = 0; c < NB; c++) { var k = ((K - c) % M + M) % M; kr[c] = re[k]; ki[c] = im[k]; }
      rows.push(j); RR.push(kr); RI.push(ki);
    }
    for (c = 0; c < NB; c++) {
      re.fill(0); im.fill(0);
      for (var q = 0; q < rows.length; q++) { re[rows[q]] = RR[q][c]; im[rows[q]] = RI[q][c]; }
      fft(re, im);
      for (r = 0; r < NB; r++) {
        var kk = ((K - r) % M + M) % M;       // f_y = (K - r) DF, read with the bin +k
        I[r * NB + c] = (re[kk] * re[kk] + im[kk] * im[kk]) / (n * n);
      }
    }
    return I;
  }

  // the exact |T(f_x, 0)|^2 / |T(0, 0)|^2 of the cells: the sinc of one cell times the sum over the columns
  function rowI(cols, n, fx) {
    var sr = 0, si = 0, i, u = Math.PI * CELL * fx, sc = u === 0 ? 1 : Math.sin(u) / u;
    for (i = 0; i < N; i++) {
      if (!cols[i]) continue;
      var ph = 2 * Math.PI * fx * (i - (N - 1) / 2) * CELL;
      sr += cols[i] * Math.cos(ph); si += cols[i] * Math.sin(ph);
    }
    return sc * sc * (sr * sr + si * si) / (n * n);
  }
  function firstMin(g, n) {
    if (n === 0) return null;
    var cols = new Float64Array(N), i, j, h = 0.05, x;
    for (j = 0; j < N; j++) for (i = 0; i < N; i++) cols[i] += g[j * N + i];
    var a = rowI(cols, n, 0), b = rowI(cols, n, h);
    for (x = 2 * h; x <= 80 + 1e-9; x += h) {
      var c = rowI(cols, n, x);
      if (b <= a && b < c) {
        var lo = x - 2 * h, hi = x, gr = (Math.sqrt(5) - 1) / 2;
        var p = hi - gr * (hi - lo), q = lo + gr * (hi - lo), fp = rowI(cols, n, p), fq = rowI(cols, n, q);
        for (var it = 0; it < 60; it++) {
          if (fp < fq) { hi = q; q = p; fq = fp; p = hi - gr * (hi - lo); fp = rowI(cols, n, p); }
          else { lo = p; p = q; fp = fq; q = lo + gr * (hi - lo); fq = rowI(cols, n, q); }
        }
        return (lo + hi) / 2;
      }
      a = b; b = c;
    }
    return null;
  }

  // the events of the drawing (in a browser only): a press opens or closes cells, and the figure is drawn again
  // through an input event on its first slider, at most once a frame
  function hook() {
    if (typeof document === "undefined" || hook.done) return;
    hook.done = true;
    var drag = null, queued = null;
    function redraw(svg) {
      var fig = svg.closest("figure");
      var el = fig ? fig.querySelector('.fig-controls input[data-key="p"]') : null;
      if (!el || queued) return;
      queued = el;
      // on the next frame, or after 40 ms where frames do not come (a page in the background)
      function fire() {
        if (!queued) return;
        var e = queued; queued = null;
        e.dispatchEvent(new Event("input", { bubbles: true }));
      }
      if (window.requestAnimationFrame) window.requestAnimationFrame(fire);
      setTimeout(fire, 40);
    }
    function cellAt(svg, e) {
      var pt = svg.createSVGPoint();
      pt.x = e.clientX; pt.y = e.clientY;
      var q = pt.matrixTransform(svg.getScreenCTM().inverse());
      return [Math.floor((q.x - GX) / CS), Math.floor((q.y - GY) / CS)];
    }
    function inGrid(c) { return c[0] >= 0 && c[0] < N && c[1] >= 0 && c[1] < N; }
    function paint(c) {
      if (c[0] >= 0 && c[0] < N && c[1] >= 0 && c[1] < N) live.grid[c[1] * N + c[0]] = drag.on;
    }
    document.addEventListener("pointerdown", function (e) {
      var svg = e.target && e.target.closest ? e.target.closest("svg.fig-fop-transform") : null;
      if (!svg || !live.shown) return;
      var c = cellAt(svg, e);
      if (!inGrid(c)) return;
      e.preventDefault();
      var fig = svg.closest("figure");
      var pin = fig.querySelector('.fig-controls input[data-key="p"]');
      var sin = fig.querySelector('.fig-controls input[data-key="s"]');
      // the drawing starts from the grid on the screen, with the shift built in
      live.grid = Uint8Array.from(live.shown);
      live.p = Math.round(Number(pin.value));
      if (sin && Number(sin.value) !== 0) sin.value = 0;
      drag = { svg: svg, on: live.grid[c[1] * N + c[0]] ? 0 : 1, last: c, id: e.pointerId };
      if (svg.setPointerCapture) { try { svg.setPointerCapture(e.pointerId); } catch (err) { /* no capture */ } }
      paint(c);
      redraw(svg);
    });
    document.addEventListener("pointermove", function (e) {
      if (!drag || e.pointerId !== drag.id) return;
      var c = cellAt(drag.svg, e), a = drag.last, n = Math.max(Math.abs(c[0] - a[0]), Math.abs(c[1] - a[1]));
      if (n === 0) return;
      for (var k = 1; k <= n; k++) paint([Math.round(a[0] + (c[0] - a[0]) * k / n), Math.round(a[1] + (c[1] - a[1]) * k / n)]);
      drag.last = c;
      redraw(drag.svg);
    });
    function stop(e) { if (drag && e.pointerId === drag.id) drag = null; }
    document.addEventListener("pointerup", stop);
    document.addEventListener("pointercancel", stop);
    // the reset button of the figure drops the drawing (the runtime has set the sliders back already)
    document.addEventListener("click", function (e) {
      var b = e.target && e.target.closest ? e.target.closest(".fig-reset") : null;
      var fig = b ? b.closest('figure[data-figure="fop-transform"]') : null;
      if (!fig) return;
      live.grid = null; live.p = -1;
      var svg = fig.querySelector("svg.fig-fop-transform");
      if (svg) redraw(svg);
    });
    // a finger that lands on the grid draws and does not scroll the page; anywhere else it scrolls as usual. The
    // grid carries touch-action: none in the markup (see draw), and since browsers differ on touch-action inside an
    // svg, a touch that starts on the grid is also stopped here
    document.addEventListener("touchstart", function (e) {
      var svg = e.target && e.target.closest ? e.target.closest("svg.fig-fop-transform") : null;
      var tc = e.changedTouches && e.changedTouches[0];
      if (svg && tc && e.cancelable && inGrid(cellAt(svg, tc))) e.preventDefault();
    }, { passive: false });
  }
  hook();

  function model(v0) {
    var v = inputs(v0), i, j;
    if (live.grid && live.p !== v.p) { live.grid = null; live.p = -1; }
    var mine = !!live.grid, base = mine ? live.grid : PRESETS[v.p];
    // the shift, held so that the opening stays in the box
    var i0 = N, i1 = -1, n = 0;
    for (j = 0; j < N; j++) for (i = 0; i < N; i++) if (base[j * N + i]) { n++; if (i < i0) i0 = i; if (i > i1) i1 = i; }
    var sh = n ? clamp(v.s, -i0, N - 1 - i1) : 0;
    var g = new Uint8Array(N * N);
    for (j = 0; j < N; j++) for (i = 0; i < N; i++) if (base[j * N + i]) g[j * N + i + sh] = 1;
    live.shown = g;
    var fz = mine ? firstMin(g, n) : ZERO[v.p];
    var say = n === 0 ? "clear" : sh !== 0 ? "moved" : mine ? "drawn" :
      ["square", "round", "triangle", "holes", "slit"][v.p];
    return { p: v.p, s: v.s, sh: sh, x0: sh * CELL * 1e3, dx: Math.abs(sh * CELL * 1e3), mine: mine, n: n,
      A: n * CELL * CELL, fz: fz, ff: v.p === 3 && !mine ? 1 / 0.15 : null, g: g, I: pattern(g, n), say: say };
  }

  function draw(v0, m, t) {
    var v = inputs(v0), w = WORDS[t.lang] || WORDS.en, out = [], i, j, r, c, k;
    function num(x, d) { return mn(t.num(x, d)); }
    function FX(fx) { return PX + BS * (fx / DF + K + 0.5); }
    function FY(fy) { return PY + BS * (K - fy / DF + 0.5); }
    out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
    out.push(tx("num", 10, 14, w.mask), tx("num", 206, 14, w.pat));
    // (a) the grid: closed cells black, open cells white, faint lines between the cells
    out.push('<rect x="' + GX + '" y="' + GY + '" width="' + N * CS + '" height="' + N * CS + '" fill="#000000"/>');
    var d = [];
    for (j = 0; j < N; j++) {
      for (i = 0; i < N; i++) {
        if (!m.g[j * N + i]) continue;
        k = i;
        while (k + 1 < N && m.g[j * N + k + 1]) k++;
        d.push("M" + i + " " + j + "h" + (k - i + 1) + "v1h" + (i - k - 1) + "z");
        i = k;
      }
    }
    if (d.length) out.push('<path fill="#ffffff" shape-rendering="crispEdges" transform="translate(' + GX + "," + GY +
      ") scale(" + CS + ')" d="' + d.join("") + '"/>');
    var gl = [];
    for (k = 1; k < N; k++) {
      gl.push("M" + (GX + k * CS) + " " + GY + "v" + N * CS, "M" + GX + " " + (GY + k * CS) + "h" + N * CS);
    }
    out.push('<path class="grid" style="stroke-width:.35;opacity:.45;fill:none" d="' + gl.join("") + '"/>');
    out.push('<rect class="line" x="' + GX + '" y="' + GY + '" width="' + N * CS + '" height="' + N * CS +
      '" style="fill:none"/>');
    // the scales of the mask, x' and y' in mm about the centre of the box
    for (k = -1; k <= 1; k++) {
      var gx = GX + N * CS / 2 + k * 0.1 / CELL * CS, gy = GY + N * CS / 2 - k * 0.1 / CELL * CS;
      out.push(ln("axis", gx, GY + N * CS, gx, GY + N * CS + 3), tx("num", gx, GY + N * CS + 13, num(k * 0.1, 1), "middle"));
      out.push(ln("axis", GX - 3, gy, GX, gy), tx("num", GX - 5, gy + 3.5, num(k * 0.1, 1), "end"));
    }
    // a clear cover over the grid, on top, where a press draws: only here does a finger not scroll the page
    out.push('<rect class="fop-grab" x="' + GX + '" y="' + GY + '" width="' + N * CS + '" height="' + N * CS +
      '" fill="#000000" fill-opacity="0" style="touch-action:none;cursor:crosshair"/>');
    out.push(tx("num", GX + N * CS / 2, GY + N * CS + 27, it("x\u2032") + " (mm)", "middle"));
    out.push(tx("num", GX - 5, GY - 4, it("y\u2032"), "end"));
    var name = m.mine ? w.mine : w.names[v.p].replace(/0\.(\d+)/g, function (all, dd) { return num(Number("0." + dd), dd.length); });
    out.push(tx("num", 10, GY + N * CS + 46, name));
    out.push(tx("num", 10, GY + N * CS + 62, sym("x", "0") + " = " + num(m.x0, 2) + " \u00b5m"));
    // (b) the pattern: one path for each shade, runs of equal shade along each row of bins
    out.push('<rect x="' + PX + '" y="' + PY + '" width="' + PS + '" height="' + PS + '" fill="#000000"/>');
    var paths = [];
    for (k = 0; k < STEPS; k++) paths.push([]);
    for (r = 0; r < NB; r++) {
      var prev = -1, start = 0;
      for (c = 0; c <= NB; c++) {
        var s = -1;
        if (c < NB) {
          var x = m.I[r * NB + c];
          s = x <= 1e-4 ? -1 : Math.min(STEPS - 1, Math.floor(STEPS * (Math.log(x) / Math.LN10 - LO) / -LO));
          if (s === 0) s = -1;                // the lowest step is black, as the floor
        }
        if (s !== prev) {
          if (prev > 0) paths[prev].push("M" + start + " " + r + "h" + (c - start));
          prev = s; start = c;
        }
      }
    }
    var shade = [];
    for (k = 1; k < STEPS; k++) {
      if (!paths[k].length) continue;
      var gv = Math.round(255 * k / (STEPS - 1)), hx = (gv < 16 ? "0" : "") + gv.toString(16);
      shade.push('<path style="fill:none;stroke:#' + hx + hx + hx + ';stroke-width:1" d="' + paths[k].join("") + '"/>');
    }
    // each run is a stroke of width 1 along the middle of its row of bins
    if (shade.length) out.push('<g shape-rendering="crispEdges" transform="translate(' + PX + "," + f(PY + BS / 2) + ") scale(" +
      BS.toFixed(6) + ')">' + shade.join("") + "</g>");
    out.push('<rect class="line" x="' + PX + '" y="' + PY + '" width="' + PS + '" height="' + PS + '" style="fill:none"/>');
    // the first zero along f_x, as two small rings on the axis f_y = 0
    if (m.fz !== null && m.fz <= 40) {
      out.push('<circle class="path" cx="' + f(FX(m.fz)) + '" cy="' + f(FY(0)) + '" r="2.6" style="fill:none;stroke-width:1.2"/>');
      out.push('<circle class="path" cx="' + f(FX(-m.fz)) + '" cy="' + f(FY(0)) + '" r="2.6" style="fill:none;stroke-width:1.2"/>');
    }
    for (k = -40; k <= 40; k += 20) {
      out.push(ln("axis", FX(k), PY + PS, FX(k), PY + PS + 3), tx("num", FX(k), PY + PS + 13, num(k, 0), "middle"));
      out.push(ln("axis", PX - 3, FY(k), PX, FY(k)), tx("num", PX - 5, FY(k) + 3.5, num(k, 0), "end"));
    }
    out.push(tx("num", PX + PS / 2, PY + PS + 27, sym("f", "x") + " (mm\u207b\u00b9)", "middle"));
    out.push(tx("num", PX - 18, PY - 4, sym("f", "y"), "end"));   // left of the tick "40", so the two do not meet
    // the scale of the shades: 16 steps from 1e-4 to 1
    var cw = PS / STEPS;
    for (k = 0; k < STEPS; k++) {
      var gk = Math.round(255 * k / (STEPS - 1)), hk = (gk < 16 ? "0" : "") + gk.toString(16);
      out.push('<rect x="' + f(PX + k * cw) + '" y="' + (PY + PS + 36) + '" width="' + f(cw + 0.3) + '" height="7" fill="#' +
        hk + hk + hk + '"/>');
    }
    out.push('<rect class="line" x="' + PX + '" y="' + (PY + PS + 36) + '" width="' + PS + '" height="7" style="fill:none"/>');
    out.push(tx("num", PX, PY + PS + 55, "10\u207b\u2074"), tx("num", PX + PS, PY + PS + 55, "1", "end"));
    out.push(tx("num", PX + PS / 2, PY + PS + 55, "|" + it("T") + "|\u00b2 / |" + it("T") + "(0, 0)|\u00b2", "middle"));
    return out.join("");
  }

  return { view: "0 0 " + W + " " + H, model: model, draw: draw };
})());
