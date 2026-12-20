/* E1, chapter 3, fig:gau-lines-count. The field lines of +2q at (-1, 0) and -q at (1, 0), with k = 1: 8 lines for each
   unit of charge, 16 from +2q, traced by RK4 steps along E/|E| as trace() and lines() of figs/E1/_e1_03.py do (r0 =
   0.13, h = 0.02, the box +-12). Each line is joined to the charge where it starts and, if it ends on -q, to -q, so
   that a closed curve that encloses a charge is crossed by every line of it. The grey dashed curves are S1 to S4 of
   the still picture, figs/E1/e1-03-lines-count.py, with their counts. The reader moves a circle, red; its count, out
   minus in, is 8 for each unit of the charge inside. At the start values it is S1. */
phbFigure("gauss-curve", (function () {
  var W = 424, H = 226, SC = 46, X0 = -4.6, Y1 = 2.45;
  var CH = [[2, -1, 0], [-1, 1, 0]], R0 = 0.13, HS = 0.02;
  var CURVES = [["1", -1, 0, 0.5, [], [-1, 0.5], "above left"], ["2", 1, 0, 0.42, [], [1, -0.42], "below right"],
    ["3", 0, 0, 2.25, [[0.12, 2, 0], [0.06, 3, 1]], [-1.9, -1.45], "below left"],
    ["4", -3.65, 0, 0.62, [[0.2, 2, 0.8]], [-3.65, 0.62], "above"]];
  var PATHS = null, STILL = null;

  function X(x) { return (x - X0) * SC; }
  function Y(y) { return (Y1 - y) * SC; }
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function unit(x, y) {
    var ex = 0, ey = 0;
    CH.forEach(function (c) {
      var dx = x - c[1], dy = y - c[2], d2 = dx * dx + dy * dy, k = c[0] / (d2 * Math.sqrt(d2));
      ex += k * dx; ey += k * dy;
    });
    var n = Math.hypot(ex, ey);
    return n === 0 ? null : [ex / n, ey / n];
  }
  // one field line from the start point along E, by RK4 in the arc length, as trace() of _e1_03.py
  function trace(x, y) {
    var pts = [[x, y]], n, k1, k2, k3, k4, hh, dmin, i, d;
    for (n = 0; n < 4000; n++) {
      dmin = Math.min.apply(null, CH.map(function (c) { return Math.hypot(x - c[1], y - c[2]); }));
      hh = HS * Math.max(1, dmin);
      k1 = unit(x, y); if (!k1) break;
      k2 = unit(x + 0.5 * hh * k1[0], y + 0.5 * hh * k1[1]); if (!k2) break;
      k3 = unit(x + 0.5 * hh * k2[0], y + 0.5 * hh * k2[1]); if (!k3) break;
      k4 = unit(x + hh * k3[0], y + hh * k3[1]); if (!k4) break;
      x += hh * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6;
      y += hh * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6;
      pts.push([x, y]);
      if (n > 2) {
        for (i = 0; i < CH.length; i++) {
          d = Math.hypot(x - CH[i][1], y - CH[i][2]);
          if (d < R0) { pts.push([CH[i][1], CH[i][2]]); return pts; }   // joined to the charge where it ends
        }
      }
      if (Math.abs(x) > 12 || Math.abs(y) > 12) return pts;
    }
    return pts;
  }
  function paths() {
    if (PATHS) return PATHS;
    PATHS = [];
    for (var j = 0; j < 16; j++) {
      var a = 2 * Math.PI * (j + 0.5) / 16, p = trace(-1 + R0 * Math.cos(a), R0 * Math.sin(a));
      p.unshift([-1, 0]);                                                   // joined to +2q, where it starts
      PATHS.push(p);
    }
    return PATHS;
  }
  // the radius of a closed curve r(a) = r (1 + sum of b cos(k a + phase)) round (cx, cy), as blob() of _e1_03.py
  function rad(cv, a) {
    var s = 1;
    cv[4].forEach(function (b) { s += b[0] * Math.cos(b[1] * a + b[2]); });
    return cv[3] * s;
  }
  // the lines that cross the curve outward and inward: a crossing is a change of the sign of |p - c| - r(a)
  function count(cv) {
    var nout = 0, nin = 0;
    paths().forEach(function (p) {
      var prev = null;
      p.forEach(function (q) {
        var dx = q[0] - cv[1], dy = q[1] - cv[2], g = Math.hypot(dx, dy) - rad(cv, Math.atan2(dy, dx));
        if (prev !== null && (prev < 0) !== (g < 0)) { if (g >= 0) nout++; else nin++; }
        prev = g;
      });
    });
    return [nout, nin];
  }
  function still() {
    if (!STILL) STILL = CURVES.map(count);
    return STILL;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = count(["", v.cx, v.cy, v.r, []]), q = 0, on = false;
      CH.forEach(function (ch) {
        var d = Math.hypot(ch[1] - v.cx, ch[2] - v.cy);
        if (d < v.r) q += ch[0];
        if (Math.abs(d - v.r) < 0.16) on = true;
      });
      return { cx: v.cx, cy: v.cy, r: v.r, nout: c[0], nin: c[1], net: c[0] - c[1], qenc: q,
        say: on ? "edge" : (q === 0 ? "none" : "count") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function poly(c, pts, closed, more) {
        return "<" + (closed ? "polygon" : "polyline") + ' class="' + c + '" points="' + pts.map(function (p) {
          return f(X(p[0])) + "," + f(Y(p[1]));
        }).join(" ") + '"' + (more || "") + "/>";
      }
      function inside(p) { return p[0] > -4.6 && p[0] < 4.6 && p[1] > -2.45 && p[1] < 2.45; }
      // the field lines, with a head at 0.35 of the length of the part inside the frame
      paths().forEach(function (p) {
        var keep = [p[0]], last = p[0], k, run = [], best = [], len, s, i;
        for (k = 1; k < p.length; k++) {
          if (k === p.length - 1 || Math.hypot(p[k][0] - last[0], p[k][1] - last[1]) > 0.04) { keep.push(p[k]); last = p[k]; }
          if (inside(p[k])) run.push(p[k]); else { if (run.length > best.length) best = run; run = []; }
        }
        if (run.length > best.length) best = run;
        out.push(poly("axis", keep));
        len = 0;
        for (k = 1; k < best.length; k++) len += Math.hypot(best[k][0] - best[k - 1][0], best[k][1] - best[k - 1][1]);
        s = 0;
        for (i = 1; i < best.length - 1; i++) {
          s += Math.hypot(best[i][0] - best[i - 1][0], best[i][1] - best[i - 1][1]);
          if (s >= 0.35 * len) break;
        }
        if (best.length > 2) {
          var a = best[i - 1], b = best[i + 1], d = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / d,
            uy = (b[1] - a[1]) / d, tip = [X(best[i][0]) + 3 * ux, Y(best[i][1]) - 3 * uy], h = 6, w = 2.6;
          out.push('<polygon class="fill-ink" points="' + f(tip[0]) + "," + f(tip[1]) + " " +
            f(tip[0] - h * ux - w * uy) + "," + f(tip[1] + h * uy - w * ux) + " " +
            f(tip[0] - h * ux + w * uy) + "," + f(tip[1] + h * uy + w * ux) + '"/>');
        }
      });
      // the curves of the still picture, grey, with their counts
      CURVES.forEach(function (cv, j) {
        var pts = [], k, a;
        for (k = 0; k < 120; k++) {
          a = 2 * Math.PI * k / 120;
          pts.push([cv[1] + rad(cv, a) * Math.cos(a), cv[2] + rad(cv, a) * Math.sin(a)]);
        }
        out.push(poly("alt", pts, true));
      });
      // the live circle
      var circ = [];
      for (var k = 0; k < 120; k++) {
        var a = 2 * Math.PI * k / 120;
        circ.push([v.cx + v.r * Math.cos(a), v.cy + v.r * Math.sin(a)]);
      }
      out.push(poly("path", circ, true, ' stroke-dasharray="5 3"'));
      // the charges
      out.push('<circle class="fill-a" cx="' + f(X(-1)) + '" cy="' + f(Y(0)) + '" r="7.4"/>');
      out.push('<path class="planet" d="M' + f(X(-1) - 4) + " " + f(Y(0)) + "h8M" + f(X(-1)) + " " + f(Y(0) - 4) + 'v8"/>');
      out.push('<circle class="body" cx="' + f(X(1)) + '" cy="' + f(Y(0)) + '" r="6.4"/>');
      out.push('<path class="line" d="M' + f(X(1) - 3.5) + " " + f(Y(0)) + 'h7"/>');
      out.push(tx("lab", X(-1) - 10, Y(0) + 18, "+2" + '<tspan class="it">q</tspan>', "end"));
      out.push(tx("lab", X(1) + 9, Y(0) - 10, "−" + '<tspan class="it">q</tspan>', "start"));
      // the names and counts of the grey curves, where the still picture has them
      var st = still();
      CURVES.forEach(function (cv, j) {
        var p = cv[5], pos = cv[6], c = st[j], x = X(p[0]), y = Y(p[1]), anc = "middle";
        if (pos.indexOf("left") >= 0) { x -= 3; anc = "end"; }
        if (pos.indexOf("right") >= 0) { x += 3; anc = "start"; }
        y += pos.indexOf("above") >= 0 ? -5 : 13;
        out.push(tx("lab", x, y, '<tspan class="it">S</tspan><tspan class="sub" dy="3">' + cv[0] +
          '</tspan><tspan dy="-3">: ' + c[0] + " − " + c[1] + " = " + String(c[0] - c[1]).replace("-", "−") + "</tspan>",
          anc));
      });
      // the count of the live circle, in the corner
      out.push('<line class="path" stroke-dasharray="5 3" x1="' + f(W - 92) + '" y1="13" x2="' + f(W - 74) + '" y2="13"/>');
      out.push(tx("lab a", W - 70, 17, m.nout + " − " + m.nin + " = " + String(m.net).replace("-", "−"), "start"));
      return out.join("");
    },
  };
})());
