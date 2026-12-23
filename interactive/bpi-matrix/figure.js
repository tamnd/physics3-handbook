/* F1, chapter 5, fig:bpi-matrix. The dimension matrix of the pendulum, as figs/F1/f1-05-matrix.py: a column for
   each quantity of the list, T, L, m, g and theta_0 (eq:bpi-pendulum-matrix), and a row for each of L, M and T, in
   brackets, with the rank r at the right. Under the line is a basis of the null space, one exponent vector in the
   accent for each group, in the same columns, and the group that it gives at its right. The reader puts each
   quantity on the list or takes it off, and may add the density rho and the viscosity eta of the air. The model finds
   the rank by elimination, the count k = n - r, and a basis as ex:bpi-pendulum-null does: the first independent
   columns are the pivots, each other column gives one vector with its own exponent 1, and the vector is scaled to the
   smallest whole numbers. At the start values, the list T, L, m, g, theta_0, the picture is the still picture: the
   rank 3 and the vectors (2, -1, 0, 1, 0) and (0, 0, 0, 0, 1), the groups T^2 g/L and theta_0. */
phbFigure("bpi-matrix", (function () {
  var W = 340, H = 256, X0 = 66, TOP = 52, STEP = 26;
  // the input, name, exponents of L, M and T
  var Q = [["uT", "T", [0, 0, 1]], ["uL", "L", [1, 0, 0]], ["um", "m", [0, 1, 0]], ["ug", "g", [1, 0, -2]],
    ["ut", "θ0", [0, 0, 0]], ["ur", "ρ", [-3, 1, 0]], ["ue", "η", [-1, 1, -1]]];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, after) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (after || "\u200b") + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function name(s) { return s === "θ0" ? it("θ") + sub("0") : it(s); }
  function int(x) { return x < 0 ? "−" + -x : String(x); }

  // the quantities on the list, the rank and a basis of the null space in whole numbers
  function solve(v) {
    var cols = Q.filter(function (q) { return v[q[0]] === 1; }), n = cols.length, i, j, k;
    var R = [0, 1, 2].map(function (r) { return cols.map(function (q) { return q[2][r]; }); });
    var piv = [], row = 0;
    for (j = 0; j < n && row < 3; j++) {
      var best = row;
      for (i = row + 1; i < 3; i++) if (Math.abs(R[i][j]) > Math.abs(R[best][j])) best = i;
      if (Math.abs(R[best][j]) < 1e-9) continue;
      var tmp = R[row]; R[row] = R[best]; R[best] = tmp;
      var p = R[row][j];
      for (k = 0; k < n; k++) R[row][k] /= p;
      for (i = 0; i < 3; i++) {
        if (i === row) continue;
        var c = R[i][j];
        for (k = 0; k < n; k++) R[i][k] -= c * R[row][k];
      }
      piv.push(j); row++;
    }
    var basis = [];
    for (j = 0; j < n; j++) {
      if (piv.indexOf(j) >= 0) continue;
      var x = cols.map(function () { return 0; });
      x[j] = 1;
      piv.forEach(function (pj, r) { x[pj] = -R[r][j]; });
      for (var s = 1; s <= 60; s++) {
        if (x.every(function (e) { return Math.abs(s * e - Math.round(s * e)) < 1e-9; })) break;
      }
      basis.push(x.map(function (e) { return Math.round(s * e) + 0; }));
    }
    return { cols: cols, n: n, r: piv.length, basis: basis };
  }
  // the group of an exponent vector: the factors with positive powers over those with negative powers
  function group(cols, x) {
    var up = [], down = [];
    x.forEach(function (e, j) {
      if (e === 0) return;
      var s = name(cols[j][1]) + (Math.abs(e) === 1 ? "" : sup(String(Math.abs(e))));
      (e > 0 ? up : down).push(s);
    });
    var top = up.length ? up.join(" ") : "1";
    return down.length === 0 ? top : top + "/" + (down.length > 1 ? "(" + down.join(" ") + ")" : down[0]);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = solve(v), iT = s.cols.map(function (q) { return q[1]; }).indexOf("T");
      var withT = iT >= 0 && s.basis.some(function (x) { return x[iT] !== 0; });
      return { n: s.n, r: s.r, k: s.n - s.r,
        say: s.n - s.r === 0 ? "none" : iT < 0 ? "without-t" : withT ? "count" : "lost" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = solve(v), DX = s.n >= 7 ? 26 : s.n === 6 ? 28 : 30;
      var xs = s.cols.map(function (q, j) { return X0 + DX * j; });
      var last = s.n ? xs[s.n - 1] : X0 - DX / 2;
      s.cols.forEach(function (q, j) { out.push(tx("lab", xs[j], TOP - 26, name(q[1]))); });
      ["L", "M", "T"].forEach(function (b, r) {
        var y = TOP + STEP * r;
        out.push(tx("num", X0 - 34, y + 4, b));
        s.cols.forEach(function (q, j) { out.push(tx("lab", xs[j], y + 4, int(q[2][r]))); });
      });
      // the brackets and the rank
      var yt = TOP - 13, yb = TOP + 2 * STEP + 11, xl = X0 - 16, xr = last + 16;
      out.push('<polyline class="line" style="stroke-width:1" points="' + f(xl + 5) + "," + yt + " " + f(xl) + "," + yt + " " +
        f(xl) + "," + yb + " " + f(xl + 5) + "," + yb + '"/>');
      out.push('<polyline class="line" style="stroke-width:1" points="' + f(xr - 5) + "," + yt + " " + f(xr) + "," + yt + " " +
        f(xr) + "," + yb + " " + f(xr - 5) + "," + yb + '"/>');
      var bx = xr + 9, ym = (yt + yb) / 2;
      out.push('<path class="muted" d="M' + f(bx) + "," + yt + " q4,0 4,6 v" + f(ym - yt - 9) + " q0,3 4,3 q-4,0 -4,3 v" +
        f(yb - ym - 9) + " q0,6 -4,6" + '"/>');
      out.push(tx("lab", bx + 12, ym + 4, it("r") + " = " + s.r, "start"));
      out.push(tx("lab", bx + 12, ym + 20, it("n") + " = " + s.n, "start"));
      // the line and the basis of the groups
      var y0 = TOP + 2 * STEP + 28;
      out.push(ln("grid", X0 - 44, y0, W - 10, y0));
      if (s.basis.length === 0) {
        out.push(tx("lab", X0 - 44, y0 + 22, en ? "no group: k = 0" : "không có nhóm: k = 0", "start"));
      }
      s.basis.forEach(function (x, i) {
        var y = y0 + 22 + 24 * i;
        out.push(tx("lab a", X0 - 34, y, "<tspan style=\"font-weight:700\">x</tspan>" + sub(String(i + 1))));
        x.forEach(function (e, j) { out.push(tx("lab a", xs[j], y, int(e))); });
        out.push(tx("lab", Math.max(xr + 8, X0 + DX * 4.6), y, "Π" + sub(String(i + 1), " = " + group(s.cols, x)), "start"));
      });
      return out.join("");
    },
  };
})());
