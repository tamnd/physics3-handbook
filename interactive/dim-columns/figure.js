/* F1, chapter 3, fig:dim-columns. The dimensions of ten quantities of mechanics as columns of the exponents of L, M
   and T, in two rows of five, as figs/F1/f1-03-columns.py with QUANTITIES of figs/F1/_f1_03.py: three bars for each
   quantity, up for a positive exponent and down for a negative one. The reader picks two of the ten quantities by
   their place, 0 to 9 from the top left, and multiplies or divides them. The bottom row draws the two columns and
   their sum or difference (sec Products add the columns). The readouts give the column of the result, and the text
   names it when it is one of the ten. At the start values, a force times a length, the result is the column of an
   energy, as in the text. */
phbFigure("dim-columns", (function () {
  var W = 380, H = 316, STEP = 14, BAR = 9, U = 7;
  var Q = [["length", [1, 0, 0]], ["volume", [3, 0, 0]], ["mass", [0, 1, 0]], ["time", [0, 0, 1]],
    ["frequency", [0, 0, -1]], ["speed", [1, 0, -1]], ["acceleration", [1, 0, -2]], ["force", [1, 1, -2]],
    ["energy", [2, 1, -2]], ["power", [2, 1, -3]]];
  var VI = { length: "độ dài", volume: "thể tích", mass: "khối lượng", time: "thời gian", frequency: "tần số",
    speed: "tốc độ", acceleration: "gia tốc", force: "lực", energy: "năng lượng", power: "công suất" };
  // the base lines of the two rows of ten and of the bottom row, and the lowest exponent that each row holds
  var Y1 = 40, LOW1 = -1, Y2 = 112, LOW2 = -3, Y3 = 232, LOW3 = -6;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function col(v) { return [Q[v.a][1], Q[v.b][1]]; }
  function result(v) {
    var c = col(v), s = v.op === 1 ? 1 : -1;
    return [c[0][0] + s * c[1][0], c[0][1] + s * c[1][1], c[0][2] + s * c[1][2]];
  }
  // a column of three bars with its base line at y, centred at x, the numbers on the bars, the letters under the
  // lowest bar of its row and the name under them
  function bars(out, x, y, c, name, low, cls, ncls, t) {
    var i, e, xi;
    out.push(ln("axis", x - STEP - BAR, y, x + STEP + BAR, y));
    for (i = 0; i < 3; i++) {
      e = c[i];
      xi = x + (i - 1) * STEP;
      if (e) {
        out.push('<rect class="' + cls + '" x="' + f(xi - BAR / 2) + '" y="' + f(e > 0 ? y - e * U : y) + '" width="' + BAR +
          '" height="' + f(Math.abs(e) * U) + '"/>');
      }
      out.push(tx("num", xi, (e > 0 ? y - e * U : y) - 2.5, t.num(e, 0)));
      out.push(tx("muted", xi, y - low * U + 11, ["L", "M", "T"][i]));
    }
    out.push(tx(ncls, x, y - low * U + 24, name));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = result(v), say = "other";
      if (!r[0] && !r[1] && !r[2]) say = "none";
      Q.forEach(function (q) { if (q[1][0] === r[0] && q[1][1] === r[1] && q[1][2] === r[2]) say = q[0]; });
      return { rl: r[0], rm: r[1], rt: r[2], say: say };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      function name(k) { return en ? Q[k][0] : VI[Q[k][0]]; }
      for (i = 0; i < 10; i++) {
        var on = i === v.a || i === v.b;
        bars(out, 46 + 72 * (i % 5), i < 5 ? Y1 : Y2, Q[i][1], name(i), i < 5 ? LOW1 : LOW2, on ? "fill-a" : "fill-soft",
          on ? "lab a" : "lab", t);
      }
      // the bottom row: the first column, the sign, the second column, the equals sign and the result
      out.push(ln("grid", 8, Y2 - LOW2 * U + 34, W - 8, Y2 - LOW2 * U + 34));
      bars(out, 70, Y3, Q[v.a][1], name(v.a), LOW3, "fill-a", "lab", t);
      out.push(tx("lab", 130, Y3 + 4, v.op === 1 ? "×" : "÷"));
      bars(out, 190, Y3, Q[v.b][1], name(v.b), LOW3, "fill-a", "lab", t);
      out.push(tx("lab", 250, Y3 + 4, "="));
      var r = [m.rl, m.rm, m.rt], rn = "", k;
      for (k = 0; k < 10; k++) if (Q[k][0] === m.say) rn = name(k);
      if (m.say === "none") rn = en ? "pure number" : "số thuần túy";
      if (m.say === "other") rn = "?";
      bars(out, 310, Y3, r, rn, LOW3, "fill-ink", "lab a", t);
      return out.join("");
    },
  };
})());
