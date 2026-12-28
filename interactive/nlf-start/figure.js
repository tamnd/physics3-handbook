/* F6 Chapter 3, fig:nlf-start. The map of the chi-square of the damped sine of sec:nlf-traps over the amplitude A
   and the frequency f, and the path of the Levenberg-Marquardt method from a start that the sliders set. The model
   is Ring of examples/F6/nlfit, A exp(-t) cos(2 pi f t), and the 61 readings are those of ringData in nlfit_test.go:
   A = 1, f = 2 Hz, t = 0, 0.05, ..., 3 s, u = 0.05, rounded to 0.001. The fit repeats LM of nlfit.go step for step:
   the Jacobian by central differences with the step 6e-6 of each parameter, the step of
   (J^T J + lambda diag J^T J) delta = J^T r by elimination with pivoting, lambda from 1e-3 changed tenfold, and the
   stop when a step would move no parameter by more than 1e-8 of its size. The ends are those of TestRingMap: the true
   minimum near f = 2.007 Hz from starts below 3.18 Hz, false minima near 3.469 and 4.183 Hz above. The map shades
   ln chi-square at the best A of each cell, darker where it is lower. */
phbFigure("nlf-start", (function () {
  var W = 400, H = 300, XL = 44, XR = 388, YT = 34, YB = 222, U = 0.05;
  var F0 = 0.5, F1 = 4.5, A0 = 0, A1 = 1.5;
  var Y = [1.034, 0.85, 0.308, -0.14, -0.653, -0.72, -0.693, -0.268, 0.269, 0.505, 0.724, 0.423, 0.127, -0.202,
    -0.382, -0.477, -0.36, -0.108, 0.187, 0.324, 0.375, 0.242, 0.076, -0.003, -0.284, -0.313, -0.257, -0.129, 0.218,
    0.272, 0.276, 0.137, -0.034, -0.123, -0.176, -0.205, -0.172, -0.148, 0.113, 0.161, 0.142, 0.112, 0.059, -0.07,
    -0.081, -0.15, -0.118, -0.086, 0.014, 0.113, -0.006, 0.043, -0.026, -0.045, -0.042, -0.111, -0.043, 0.021,
    -0.003, 0.033, 0.064];
  var T = [], i;
  for (i = 0; i < 61; i++) T.push(0.05 * i);
  function f2(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f2(x1) + '" y1="' + f2(y1) + '" x2="' + f2(x2) + '" y2="' + f2(y2) + '"/>';
  }
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function ring(t, p) { return p[0] * Math.exp(-t) * Math.cos(2 * Math.PI * p[1] * t); }
  function resid(p) {
    var r = [], k;
    for (k = 0; k < 61; k++) r.push((Y[k] - ring(T[k], p)) / U);
    return r;
  }
  function chi2(p) {
    var r = resid(p), s = 0, k;
    for (k = 0; k < 61; k++) s += r[k] * r[k];
    return s;
  }
  function jacobian(p) {
    var J = [], k, j, h, q = p.slice(), up, down;
    for (k = 0; k < 61; k++) J.push([0, 0]);
    for (j = 0; j < 2; j++) {
      h = 6e-6 * Math.abs(p[j]);
      if (h === 0) h = 6e-6;
      for (k = 0; k < 61; k++) {
        q[j] = p[j] + h;
        up = ring(T[k], q);
        q[j] = p[j] - h;
        down = ring(T[k], q);
        J[k][j] = (up - down) / (2 * h) / U;
      }
      q[j] = p[j];
    }
    return J;
  }
  // the 2 x 2 system of Step and Solve in nlfit.go; null when it is singular
  function step(J, r, lam) {
    var A = [[0, 0, 0], [0, 0, 0]], a, b, k, t, q, x1, x0;
    for (a = 0; a < 2; a++) {
      for (k = 0; k < 61; k++) {
        A[a][2] += J[k][a] * r[k];
        for (b = 0; b < 2; b++) A[a][b] += J[k][a] * J[k][b];
      }
    }
    for (a = 0; a < 2; a++) A[a][a] *= 1 + lam;
    if (Math.abs(A[1][0]) > Math.abs(A[0][0])) { t = A[0]; A[0] = A[1]; A[1] = t; }
    if (A[0][0] === 0 || isNaN(A[0][0])) return null;
    q = A[1][0] / A[0][0];
    for (b = 0; b <= 2; b++) A[1][b] -= q * A[0][b];
    if (A[1][1] === 0 || isNaN(A[1][1])) return null;
    x1 = A[1][2] / A[1][1];
    x0 = (A[0][2] - A[0][1] * x1) / A[0][0];
    return [x0, x1];
  }
  function small(d, p) {
    return Math.abs(d[0]) <= 1e-8 * (Math.abs(p[0]) + 1e-8) && Math.abs(d[1]) <= 1e-8 * (Math.abs(p[1]) + 1e-8);
  }
  function lm(p0) {
    var p = p0.slice(), lam = 1e-3, c = chi2(p), path = [p.slice()], steps = 0, conv = false, J, r, d, q, cq;
    while (steps < 1000 && !conv && lam < 1e20) {
      J = jacobian(p);
      r = resid(p);
      while (lam < 1e20) {
        d = step(J, r, lam);
        if (d === null) { lam *= 10; continue; }
        if (small(d, p)) { conv = true; break; }
        q = [p[0] + d[0], p[1] + d[1]];
        cq = chi2(q);
        if (!(cq < c)) { lam *= 10; continue; }
        p = q;
        c = cq;
        steps++;
        path.push(p.slice());
        lam /= 10;
        break;
      }
    }
    return { p: p, chi2: c, steps: steps, path: path };
  }
  // ln chi-square on a grid of 64 x 24 cells, made once, and its picture, made at the first draw
  var NF = 64, NA = 24, GRID = [], LO = Infinity, HI = -Infinity, ia, jf, v;
  for (ia = 0; ia < NA; ia++) {
    GRID.push([]);
    for (jf = 0; jf < NF; jf++) {
      v = Math.log(chi2([A0 + (ia + 0.5) * (A1 - A0) / NA, F0 + (jf + 0.5) * (F1 - F0) / NF]));
      GRID[ia].push(v);
      LO = Math.min(LO, v);
      HI = Math.max(HI, v);
    }
  }
  var HEAT = null;
  function heat(X, Yp) {
    var out = [], cw = (XR - XL) / NF, ch = (YB - YT) / NA;
    for (ia = 0; ia < NA; ia++) {
      for (jf = 0; jf < NF; jf++) {
        out.push('<rect class="fill-a" fill-opacity="' + (0.85 * (HI - GRID[ia][jf]) / (HI - LO)).toFixed(3) +
          '" x="' + f2(XL + jf * cw) + '" y="' + f2(YB - (ia + 1) * ch) + '" width="' + f2(cw) +
          '" height="' + f2(ch) + '" shape-rendering="crispEdges"/>');
      }
    }
    return out.join("");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = clamp(Math.round(v.a * 10) / 10, 0.1, 1.5), fs = clamp(Math.round(v.f * 20) / 20, 0.5, 4.5);
      var res = lm([a, fs]);
      return { a0: a, f0: fs, path: res.path, A: res.p[0], f: res.p[1], chi2: res.chi2, steps: res.steps,
        say: Math.abs(res.p[1] - 2.0074) < 0.001 ? "found" : "trapped" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], k, x, y, pts = [];
      function X(f) { return XL + (f - F0) / (F1 - F0) * (XR - XL); }
      function Yp(a) { return YB - (a - A0) / (A1 - A0) * (YB - YT); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Bản đồ χ² của hàm sin tắt dần và các bước của LM" :
        "The map of χ² for the damped sine, and the steps of LM", "start"));
      if (HEAT === null) HEAT = heat(X, Yp);
      out.push(HEAT);
      [[1.0398, 2.0074], [0.1277, 3.4693], [0.1525, 4.1826]].forEach(function (q) {
        out.push('<circle class="dot" cx="' + f2(X(q[1])) + '" cy="' + f2(Yp(q[0])) + '" r="2.5"/>');
      });
      for (k = 0; k < m.path.length; k++) {
        x = X(clamp(m.path[k][1], F0, F1));
        y = Yp(clamp(m.path[k][0], A0, A1));
        pts.push(f2(x) + "," + f2(y));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f2(X(m.f0)) + '" cy="' + f2(Yp(m.a0)) + '" r="3"/>');
      out.push(ln("axis", XL, YB, XR, YB), ln("axis", XL, YB, XL, YT));
      for (x = 0.5; x <= 4.51; x += 0.5) {
        out.push(ln("tick", X(x), YB, X(x), YB + 4), tx("num", X(x), YB + 15, t.num(x, 1)));
      }
      for (y = 0; y <= 1.51; y += 0.5) {
        out.push(ln("tick", XL - 4, Yp(y), XL, Yp(y)), tx("num", XL - 6, Yp(y) + 4, t.num(y, 1), "end"));
      }
      out.push(tx("lab", XR, YB + 28, it("f") + " (Hz)", "end"));
      out.push(tx("lab", XL + 4, YT - 6, it("A"), "start"));
      out.push(tx("num", 8, 268, (vi ? "Xuất phát: " : "Start: ") + it("A") + " = " + t.num(m.a0, 1) + ", " + it("f") +
        " = " + t.num(m.f0, 2) + " Hz" + (vi ? ";  kết thúc: " : ";  end: ") + it("A") + " = " + t.num(m.A, 3) + ", " +
        it("f") + " = " + t.num(m.f, 3) + " Hz", "start"));
      out.push(tx("num", 8, 286, "χ² = " + t.num(m.chi2, 1) + (vi ? " sau " : " after ") + t.num(m.steps, 0) +
        (vi ? " bước" : (m.steps === 1 ? " step" : " steps")) + (vi ? ";  chấm: ba cực tiểu" : ";  dots: the three minima"),
        "start"));
      return out.join("");
    },
  };
})());
