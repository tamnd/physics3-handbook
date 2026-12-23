/* F1, chapter 8, fig:bio-lab-ssr. Kleiber's 13 groups of 1932 (data/F1/kleiber-1932, the heat changed to watts with
   4184 J/kcal and 86400 s/day), as figs/F1/_f1_08.py: X = log10(m/kg), Y = log10(P/W). The reader sets the slope
   alpha of a line. Its best intercept is a = mean(Y - alpha X), the line through the mean point, and its residuals are
   Y - a - alpha X (sec:bio-kleiber-lab). On the left the residuals of the 13 groups against the mass, the birds as
   hollow dots; on the right the sum S of their squares against alpha, as figs/F1/f1-08-lab-ssr.py: the parabola from
   0.625 to 0.855, the black dots at 2/3 and 3/4 and the dot of the fit in the accent, with a ring at the alpha of
   the reader. The readouts give S, the power of the line at 1 kg, 10^a, and the distance of alpha from the slope of
   the fit in standard uncertainties of that slope, sqrt(S_min/11/S_XX). At the start value, 3/4, the right panel is
   the still picture with the ring on the dot of 3/4. */
phbFigure("bio-kleiber-fit", (function () {
  var W = 420, H = 236, LX0 = 48, LX1 = 178, RX0 = 238, RX1 = 410, YT = 24, YB = 196;
  var LXR = [-1, 3], LYR = [-0.35, 0.35], RXR = [0.62, 0.86], RYR = [0, 0.35];
  // group, mass (kg), heat (kcal/day), bird: Kleiber (1932), Table 1
  var ROWS = [[1, 679, 8274, 0], [2, 342, 6255, 0], [3, 388, 6421, 0], [4, 64.1, 1632, 0], [5, 56.5, 1349, 0],
    [6, 45.6, 1219.9, 0], [7, 15.5, 525, 0], [8, 11.6, 443, 0], [9, 1.96, 106, 1], [10, 0.3, 30.8, 1],
    [11, 0.226, 25.5, 0], [12, 0.173, 20.2, 0], [13, 0.15, 19.5, 1]];
  function lg(x) { return Math.log(x) / Math.LN10; }
  var XS = ROWS.map(function (r) { return lg(r[1]); });
  var YS = ROWS.map(function (r) { return lg(r[2] * 4184 / 86400); });
  var N = XS.length, MX = 0, MY = 0, SXX = 0, SXY = 0, i;
  for (i = 0; i < N; i++) { MX += XS[i] / N; MY += YS[i] / N; }
  for (i = 0; i < N; i++) { SXX += (XS[i] - MX) * (XS[i] - MX); SXY += (XS[i] - MX) * (YS[i] - MY); }
  var B = SXY / SXX;                                   // the slope of the fit, 0.738
  // the best intercept of the fixed slope al, the residuals and their sum of squares
  function fixed(al) {
    var a = MY - al * MX, res = XS.map(function (x, j) { return YS[j] - a - al * x; });
    return [a, res, res.reduce(function (s, r) { return s + r * r; }, 0)];
  }
  var SMIN = fixed(B)[2], UB = Math.sqrt(SMIN / (N - 2) / SXX);

  function f(x) { return Number(x).toFixed(2); }
  function LX(x) { return LX0 + (LX1 - LX0) * (x - LXR[0]) / (LXR[1] - LXR[0]); }
  function LY(y) { return YB - (YB - YT) * (y - LYR[0]) / (LYR[1] - LYR[0]); }
  function RX(x) { return RX0 + (RX1 - RX0) * (x - RXR[0]) / (RXR[1] - RXR[0]); }
  function RY(y) { return YB - (YB - YT) * (y - RYR[0]) / (RYR[1] - RYR[0]); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function circle(c, x, y, r, style) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = fixed(v.al), z = (v.al - B) / UB;
      return { al: v.al, S: r[2], C: Math.pow(10, r[0]), z: z, za: Math.abs(z), b: B, smin: SMIN,
        say: z < -2.201 ? "flat" : z > 2.201 ? "steep" : "near" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var r = fixed(v.al);
      // the residuals against the mass
      [-1, 0, 1, 2, 3].forEach(function (k) {
        out.push(ln("grid", LX(k), YB, LX(k), YT), ln("tick", LX(k), YB, LX(k), YB + 4));
        out.push(tx("num", LX(k), YB + 15, k === 0 ? "1" : k === 1 ? "10" : "10" + sup(k < 0 ? "−" + -k : String(k))));
      });
      [-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3].forEach(function (y) {
        out.push(ln("grid", LX0, LY(y), LX1, LY(y)), ln("tick", LX0 - 4, LY(y), LX0, LY(y)));
        out.push(tx("num", LX0 - 7, LY(y) + 3.5, t.num(y, 1), "end"));
      });
      out.push(ln("axis", LX0, YB, LX1, YB), ln("axis", LX0, YB, LX0, YT), ln("line", LX0, LY(0), LX1, LY(0), "stroke-width:.8"));
      out.push(tx("lab", LX1, YB + 31, it("m") + " (kg)", "end"));
      out.push(tx("lab", LX0 - 30, YT - 10, en ? "residual" : "phần dư", "start"));
      XS.forEach(function (x, j) {
        out.push(ln("muted", LX(x), LY(0), LX(x), LY(r[1][j])));
        out.push(ROWS[j][3] ? circle("body", LX(x), LY(r[1][j]), 2.4, "stroke-width:1") : circle("dot", LX(x), LY(r[1][j]), 2.4));
      });
      // the sum of the squares against the slope, as the still
      [0.65, 0.70, 0.75, 0.80, 0.85].forEach(function (x) {
        out.push(ln("grid", RX(x), YB, RX(x), YT), ln("tick", RX(x), YB, RX(x), YB + 4));
        out.push(tx("num", RX(x), YB + 15, t.num(x, 2)));
      });
      [0, 0.1, 0.2, 0.3].forEach(function (y) {
        out.push(ln("grid", RX0, RY(y), RX1, RY(y)), ln("tick", RX0 - 4, RY(y), RX0, RY(y)));
        out.push(tx("num", RX0 - 7, RY(y) + 3.5, y === 0 ? "0" : t.num(y, 1), "end"));
      });
      out.push(ln("axis", RX0, YB, RX1, YB), ln("axis", RX0, YB, RX0, YT));
      out.push(tx("lab", RX1, YB + 31, it("α"), "end"));
      out.push(tx("lab", RX0 + 4, YT - 10, it("S"), "start"));
      // the marks of the still and the ring of the reader. A name goes where the still has it, or else to the first
      // place clear of the curve, the dots, the ring and the names placed before it (boxes as 0.56 em a character)
      var ring = [RX(v.al), RY(m.S)], marks = [[2 / 3, "2/3", 0], [3 / 4, "3/4", 1], [B, en ? "fit" : "khớp", 2]];
      var dots = marks.map(function (p) { return [RX(p[0]), RY(fixed(p[0])[2]), 2.6]; }).concat([[ring[0], ring[1], 4.5]]);
      var curve = [];
      for (var k = 0; k <= 92; k++) { var a = 0.625 + 0.0025 * k; curve.push([RX(a), RY(fixed(a)[2])]); }
      out.push('<polyline class="path" style="stroke-width:1.4" points="' + curve.map(function (p) {
        return f(p[0]) + "," + f(p[1]);
      }).join(" ") + '"/>');
      var boxes = [];
      function box(x, y, s, anchor) {
        var w = 6.16 * s.length, x0 = anchor === "start" ? x : anchor === "end" ? x - w : x - w / 2;
        return [x0, y - 8.25, x0 + w, y + 2.42];
      }
      function cuts(b) {
        var i, d;
        for (i = 0; i < dots.length; i++) {
          d = dots[i];
          if (d[0] + d[2] > b[0] && d[0] - d[2] < b[2] && d[1] + d[2] > b[1] && d[1] - d[2] < b[3]) return true;
        }
        for (i = 1; i < curve.length; i++) if (seg(curve[i - 1], curve[i], b)) return true;
        for (i = 0; i < boxes.length; i++) {
          d = boxes[i];
          if (d[2] > b[0] && d[0] < b[2] && d[3] > b[1] && d[1] < b[3]) return true;
        }
        return b[0] < RX0 + 2 || b[2] > W - 2 || b[1] < YT - 2 || b[3] > YB - 2;
      }
      function seg(p, q, b) {
        var t0 = 0, t1 = 1, dx = q[0] - p[0], dy = q[1] - p[1];
        var pq = [[-dx, p[0] - b[0]], [dx, b[2] - p[0]], [-dy, p[1] - b[1]], [dy, b[3] - p[1]]];
        for (var i = 0; i < 4; i++) {
          var u = pq[i][0], w = pq[i][1];
          if (u === 0) { if (w < 0) return false; continue; }
          var r = w / u;
          if (u < 0) { if (r > t1) return false; if (r > t0) t0 = r; } else { if (r < t0) return false; if (r < t1) t1 = r; }
        }
        return true;
      }
      marks.forEach(function (p) {
        var d = dots[p[2]], x = d[0], y = d[1], c = p[2] === 2 ? "lab a" : "lab";
        out.push(circle(p[2] === 2 ? "dot-a" : "dot", x, y, 2.6));
        var spots = [[[x + 7, y + 4, "start"], [x, y - 8, "middle"], [x - 3, RY(SMIN + 0.025) - 3, "end"]][p[2]]];
        [8, 14, 20, 26].forEach(function (g) {
          spots.push([x + g, y + 4, "start"], [x - g, y + 4, "end"], [x, y - g, "middle"], [x + g, y - g, "start"],
            [x - g, y - g, "end"]);
        });
        var s0 = spots.filter(function (s) { return !cuts(box(s[0], s[1], p[1], s[2])); })[0] || spots[0];
        boxes.push(box(s0[0], s0[1], p[1], s0[2]));
        out.push(tx(c, s0[0], s0[1], p[1], s0[2]));
      });
      out.push(circle("path", ring[0], ring[1], 4.5, "stroke-width:1.4"));
      return out.join("");
    },
  };
})());
