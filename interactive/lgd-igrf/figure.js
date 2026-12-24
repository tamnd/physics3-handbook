/* F4, chapter 9, fig:lgd-degrees. The field of the Earth in 2025 from the coefficients of eq:lgd-igrf up to the
   degree N that the reader sets, from 1 to 13. The numbers are the coefficients of the IGRF of 2025 in nT (G for g,
   HC for h, row n from 1 to 13, entry m from 0 to n), the same as figs/F4/data/igrf14.csv. The field is computed on
   the sphere r = a at the centres of cells of 2 x 2 degrees, with the Schmidt functions and their derivatives by
   the recurrence of figs/F4/_f4_09.py schmidt(). (a) The strength to degree N, in grey steps of 5 microtesla from
   20 (class fill-ink, darker where stronger), with the lines 30, 40, 50 and 60 microtesla. (b) The miss, the whole
   model minus the field to degree N, with the lines 5 and 10 microtesla (accent, the whole model stronger) and -5
   and -10 (grey dashed, weaker). The lines come from marching squares on the grid of centres, with the longitude
   wrapped and each line cut where it crosses the edge at 180 degrees. The dot is Hanoi, 21.03 N, 105.85 E. The
   readout gives the root mean square of the miss over the sphere (the cells weighted by their area), the strength
   at Hanoi and the number N(N + 2) of coefficients used. At the start, N = 2: the still picture
   figs/F4/f4-09-degrees.py, which uses cells of 1 degree. */
phbFigure("lgd-igrf", (function () {
  var W = 400, H = 430;
  var X0 = 36, X1 = 386, TA = 22, TB = 236, MH = 175;        // the two maps, 350 x 175
  var NR = 90, NC = 180;                                    // rows of latitude, columns of longitude
  var HANOI = [105.85, 21.03];
  var G = [
    [-29350.0, -1410.3],
    [-2556.2, 2950.9, 1648.7],
    [1360.9, -2404.2, 1243.8, 453.4],
    [894.7, 799.6, 55.8, -281.1, 12.0],
    [-232.9, 369.0, 187.2, -138.7, -141.9, 20.9],
    [64.3, 63.8, 76.7, -115.7, -40.9, 14.9, -60.8],
    [79.6, -76.9, -8.8, 59.3, 15.8, 2.5, -11.2, 14.3],
    [23.1, 10.9, -17.5, 2.0, -21.8, 16.9, 14.9, -16.8, 1.0],
    [4.7, 8.0, 3.0, -0.2, -2.5, -13.1, 2.4, 8.6, -8.7, -12.8],
    [-1.3, -6.4, 0.2, 2.0, -1.0, -0.5, -0.9, 1.5, 0.9, -2.6, -3.9],
    [3.0, -1.4, -2.5, 2.4, -0.6, 0.0, -0.6, -0.1, 1.1, -1.0, -0.1, 2.6],
    [-2.0, -0.1, 0.4, 1.2, -1.2, 0.6, 0.5, 0.5, -0.1, -0.5, -0.2, -1.2, -0.7],
    [0.2, -0.9, 0.6, 0.7, -0.2, 0.5, 0.1, 0.7, 0.0, 0.3, 0.2, 0.4, -0.5, -0.4]];
  var HC = [
    [0, 4545.5],
    [0, -3133.6, -814.2],
    [0, -56.9, 237.6, -549.6],
    [0, 278.6, -134.0, 212.0, -375.4],
    [0, 45.3, 220.0, -122.9, 42.9, 106.2],
    [0, -18.4, 16.8, 48.9, -59.8, 10.9, 72.8],
    [0, -48.9, -14.4, -1.0, 23.5, -7.4, -25.1, -2.2],
    [0, 7.2, -12.6, 11.5, -9.7, 12.7, 0.7, -5.2, 3.9],
    [0, -24.8, 12.1, 8.3, -3.4, -5.3, 7.2, -0.6, 0.8, 9.8],
    [0, 3.3, 0.1, 2.5, 5.4, -9.0, 0.4, -4.2, -3.8, 0.9, -9.0],
    [0, 0.0, 2.8, -0.6, 0.1, 0.5, -0.3, -1.2, -1.7, -2.9, -1.8, -2.3],
    [0, -1.2, 0.6, 1.0, -1.5, 0.0, 0.6, -0.2, 0.8, 0.1, -0.9, 0.1, 0.2],
    [0, -0.9, 0.7, 1.2, -0.3, -1.3, -0.1, 0.2, -0.2, 0.5, 0.6, -0.6, -0.3, -0.5]];

  var cache = null;

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function degree(v) {
    var x = Math.round(Number(v.N));
    return isNaN(x) ? 2 : Math.max(1, Math.min(13, x));
  }
  // P[n][m] and dP[n][m], the Schmidt functions of cos th and their derivatives in th, as _f4_09.py schmidt()
  function schmidt(th) {
    var c = Math.cos(th), s = Math.sin(th), P = [[1]], dP = [[0]], n, m, k, a, b;
    for (n = 1; n <= 13; n++) {
      P.push([]); dP.push([]);
      for (m = 0; m <= n; m++) {
        if (m === n) {
          k = n === 1 ? 1 : Math.sqrt(1 - 1 / (2 * n));
          P[n][n] = k * s * P[n - 1][n - 1];
          dP[n][n] = k * (s * dP[n - 1][n - 1] + c * P[n - 1][n - 1]);
        } else {
          a = (2 * n - 1) / Math.sqrt(n * n - m * m);
          b = n > 1 && m <= n - 2 ? Math.sqrt(((n - 1) * (n - 1) - m * m) / (n * n - m * m)) : 0;
          P[n][m] = a * c * P[n - 1][m] - (b ? b * P[n - 2][m] : 0);
          dP[n][m] = a * (c * dP[n - 1][m] - s * P[n - 1][m]) - (b ? b * dP[n - 2][m] : 0);
        }
      }
    }
    return { P: P, dP: dP, s: s };
  }
  // the three components on r = a added up degree by degree: out[n] holds [br, bt, bp] to degree n, in nT
  function cumulative(th, ph) {
    var S = schmidt(th), out = [[0, 0, 0]], br = 0, bt = 0, bp = 0, n, m, cm, sm, q, s = Math.max(S.s, 1e-12);
    for (n = 1; n <= 13; n++) {
      for (m = 0; m <= n; m++) {
        cm = Math.cos(m * ph); sm = Math.sin(m * ph);
        q = G[n - 1][m] * cm + HC[n - 1][m] * sm;
        br += (n + 1) * q * S.P[n][m];
        bt -= q * S.dP[n][m];
        bp += m * (G[n - 1][m] * sm - HC[n - 1][m] * cm) * S.P[n][m] / s;
      }
      out.push([br, bt, bp]);
    }
    return out;
  }
  function size(b) { return Math.sqrt(b[0] * b[0] + b[1] * b[1] + b[2] * b[2]) / 1000; }
  function lat(i) { return -89 + 2 * i; }
  function lon(j) { return -179 + 2 * j; }
  // F[n][i][j], the strength to degree n at the centre of each cell, in microtesla, computed once
  function grid() {
    var F = [], n, i, j, c;
    if (cache) { return cache; }
    for (n = 0; n <= 13; n++) { F.push([]); for (i = 0; i < NR; i++) { F[n].push(new Array(NC)); } }
    for (i = 0; i < NR; i++) {
      for (j = 0; j < NC; j++) {
        c = cumulative((90 - lat(i)) * Math.PI / 180, lon(j) * Math.PI / 180);
        for (n = 1; n <= 13; n++) { F[n][i][j] = size(c[n]); }
      }
    }
    cache = F;
    return F;
  }
  function hanoi(N) {
    return size(cumulative((90 - HANOI[1]) * Math.PI / 180, HANOI[0] * Math.PI / 180)[N]);
  }
  function rms(N) {
    var F = grid(), s = 0, w = 0, i, j, c, d;
    for (i = 0; i < NR; i++) {
      c = Math.cos(lat(i) * Math.PI / 180);
      for (j = 0; j < NC; j++) { d = F[13][i][j] - F[N][i][j]; s += c * d * d; w += c; }
    }
    return Math.sqrt(s / w);
  }
  function PX(lo) { return X0 + (X1 - X0) * (lo + 180) / 360; }
  function PY(top, la) { return top + MH * (90 - la) / 180; }
  // the lines where the grid A equals lev, as runs of [lon, lat], from marching squares with the longitude wrapped
  function contour(A, lev) {
    var pts = {}, link = {}, i, j, k, runs = [];
    function cut(i1, j1, i2, j2) {
      var a = A[i1][j1 % NC] - lev, b = A[i2][j2 % NC] - lev, t;
      if ((a < 0) === (b < 0)) { return null; }
      t = a / (a - b);
      return [lon(j1) + 2 * (j2 - j1) * t, lat(i1) + 2 * (i2 - i1) * t];
    }
    function edge(id, p) { if (p) { pts[id] = p; } return p ? id : null; }
    function join(u, v) { (link[u] = link[u] || []).push(v); (link[v] = link[v] || []).push(u); }
    for (i = 0; i < NR - 1; i++) {
      for (j = 0; j < NC; j++) {
        var e = [edge("h" + i + "," + j, cut(i, j, i, j + 1)),
          edge("v" + i + "," + ((j + 1) % NC), cut(i, j + 1, i + 1, j + 1)),
          edge("h" + (i + 1) + "," + j, cut(i + 1, j, i + 1, j + 1)), edge("v" + i + "," + j, cut(i, j, i + 1, j))];
        var on = e.filter(function (x) { return x; });
        if (on.length === 2) { join(on[0], on[1]); }
        else if (on.length === 4) {
          var mid = (A[i][j] + A[i][(j + 1) % NC] + A[i + 1][j] + A[i + 1][(j + 1) % NC]) / 4 - lev;
          if ((mid < 0) === (A[i][j] - lev < 0)) { join(e[0], e[1]); join(e[2], e[3]); }
          else { join(e[0], e[3]); join(e[1], e[2]); }
        }
      }
    }
    var seen = {};
    function walk(start) {
      var run = [start], prev = null, cur = start, next;
      seen[start] = true;
      for (;;) {
        next = (link[cur] || []).filter(function (x) { return x !== prev && !seen[x]; })[0];
        if (!next) { break; }
        seen[next] = true; run.push(next); prev = cur; cur = next;
      }
      if ((link[cur] || []).indexOf(start) >= 0 && run.length > 2) { run.push(start); }
      return run.map(function (id) { return pts[id]; });
    }
    Object.keys(link).forEach(function (id) { if (link[id].length === 1 && !seen[id]) { runs.push(walk(id)); } });
    Object.keys(link).forEach(function (id) { if (!seen[id]) { runs.push(walk(id)); } });
    return runs;
  }
  // a run of [lon, lat] as polylines on the map, cut where it crosses the edge at 180 degrees
  function draw(c, run, top) {
    var out = [], cur = [], k, p, q, lo, t, off = 0, norm;
    function put(lo, la) { cur.push(f(PX(lo)) + "," + f(PY(top, la))); }
    function flush() {
      if (cur.length > 1) { out.push('<polyline class="' + c + '" points="' + cur.join(" ") + '"/>'); }
      cur = [];
    }
    norm = function (x) { return x > 180 ? x - 360 : x < -180 ? x + 360 : x; };
    p = [norm(run[0][0]), run[0][1]];
    put(p[0], p[1]);
    for (k = 1; k < run.length; k++) {
      q = [run[k][0], run[k][1]];
      lo = q[0];
      while (lo - p[0] > 180) { lo -= 360; }
      while (lo - p[0] < -180) { lo += 360; }
      if (lo > 180 || lo < -180) {
        var e = lo > 180 ? 180 : -180;
        t = (e - p[0]) / (lo - p[0]);
        put(e, p[1] + (q[1] - p[1]) * t); flush(); put(-e, p[1] + (q[1] - p[1]) * t);
        lo = norm(lo);
      }
      put(lo, q[1]);
      p = [lo, q[1]];
    }
    flush();
    return out.join("");
  }
  function shade(A, top) {
    var d = [], i, j, q, k, out = [];
    for (k = 0; k < 10; k++) { d.push(""); }
    function step(b) { return Math.min(Math.max(Math.floor((b - 20) / 5), 0), 9); }
    for (i = 0; i < NR; i++) {
      j = 0;
      while (j < NC) {
        k = step(A[i][j]); q = j + 1;
        while (q < NC && step(A[i][q]) === k) { q++; }
        d[k] += "M" + f(PX(lon(j) - 1)) + "," + f(PY(top, lat(i) + 1)) + "H" + f(PX(lon(q - 1) + 1)) +
          "V" + f(PY(top, lat(i) - 1)) + "H" + f(PX(lon(j) - 1)) + "Z";
        j = q;
      }
    }
    for (k = 0; k < 10; k++) {
      if (d[k]) {
        out.push('<path class="fill-ink" fill-opacity="' + (0.07 + 0.086 * k).toFixed(3) + '" d="' + d[k] + '"/>');
      }
    }
    return out.join("");
  }
  function frame(top) {
    var out = [], x;
    for (x = -120; x < 180; x += 60) { out.push(ln("grid", PX(x), top, PX(x), top + MH)); }
    [-60, -30, 0, 30, 60].forEach(function (y) { out.push(ln("grid", X0, PY(top, y), X1, PY(top, y))); });
    return out.join("");
  }
  function border(top) {
    var out = ['<rect class="line" x="' + X0 + '" y="' + top + '" width="' + (X1 - X0) + '" height="' + MH + '"/>'];
    [-180, 0, 180].forEach(function (x) {
      out.push(ln("tick", PX(x), top + MH, PX(x), top + MH - 4),
        tx("num", PX(x), top + MH + 12, minus(String(x)) + "°"));
    });
    [-90, 0, 90].forEach(function (y) {
      out.push(ln("tick", X0, PY(top, y), X0 + 4, PY(top, y)),
        tx("num", X0 - 4, PY(top, y) + 3.5, minus(String(y)) + "°", "end"));
    });
    out.push('<circle class="bg" cx="' + f(PX(HANOI[0])) + '" cy="' + f(PY(top, HANOI[1])) + '" r="2.6"/>',
      '<circle class="dot" cx="' + f(PX(HANOI[0])) + '" cy="' + f(PY(top, HANOI[1])) + '" r="1.6"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var N = degree(v);
      var say = N === 1 ? "dipole" : N === 13 ? "whole" : "part";
      return { rms: rms(N), hanoi: hanoi(N), count: N * (N + 2), say: say };
    },
    draw: function (v, m, tr) {
      var N = degree(v), F = grid(), miss = [], i, j, vi = tr && tr.lang === "vi";
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (i = 0; i < NR; i++) {
        miss.push([]);
        for (j = 0; j < NC; j++) { miss[i].push(F[13][i][j] - F[N][i][j]); }
      }
      out.push(frame(TA), shade(F[N], TA));
      [30, 40, 50, 60].forEach(function (lev) {
        contour(F[N], lev).forEach(function (r) { out.push(draw("path", r, TA)); });
      });
      out.push(border(TA));
      out.push(frame(TB));
      if (N < 13) {
        [-10, -5, 5, 10].forEach(function (lev) {
          contour(miss, lev).forEach(function (r) { out.push(draw(lev > 0 ? "path" : "alt", r, TB)); });
        });
      }
      out.push(border(TB));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", 8, TB - 8, "(b)", "start"));
      out.push(tx("lab", (X0 + X1) / 2, 14, (vi ? "đến bậc " : "to degree ") + it("N") + " = " + N));
      out.push(tx("lab", (X0 + X1) / 2, TB - 8, (vi ? "cả mô hình trừ bậc " : "the whole model minus degree ") +
        it("N") + " = " + N));
      return out.join("");
    },
  };
})());
