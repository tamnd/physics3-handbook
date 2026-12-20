/* M1, chapter 2, fig:quadratic-drag-paths. A ball leaves the ground at 20 m/s and 45 degrees and moves under gravity and
   a quadratic drag, a = g - (g / vt^2) |v| v, so that vt is its terminal speed. RK4 with a step of 1 ms integrates the
   path to the ground, and the landing is put on y = 0 by a straight line between the last two steps, as drag_path in
   figs/M1/_m1_02.py does. The grey paths are the golf ball (vt = 32.4 m/s) and the table tennis ball (8.38 m/s) of
   the still picture, figs/M1/m1-02-quadratic-drag-paths.py, and the dashed path is the one in vacuum. */
phbFigure("quadratic-drag-paths", (function () {
  var G = 9.81, V0 = 20, TH = 45 * Math.PI / 180, DT = 1e-3;
  var W = 320, H = 150, L = 30, R = 302, B = 124, TOP = 12, XM = 44, YM = 11.5;
  var GOLF = Math.sqrt(2 * 45.93e-3 * G / (0.5 * 1.2 * Math.PI * 0.04267 * 0.04267 / 4));
  var TT = Math.sqrt(2 * 2.7e-3 * G / (0.5 * 1.2 * Math.PI * 0.04 * 0.04 / 4));

  // the path: points every 10 ms, the range, the time of flight and the top (the highest step)
  function flight(vt) {
    var k0 = G / (vt * vt), s = [0, 0, V0 * Math.cos(TH), V0 * Math.sin(TH)], t = 0, i = 0;
    var pts = [[0, 0]], top = [0, 0];
    function d(u) {
      var k = k0 * Math.sqrt(u[2] * u[2] + u[3] * u[3]);
      return [u[2], u[3], -k * u[2], -G - k * u[3]];
    }
    function add(u, w, h) { return [u[0] + h * w[0], u[1] + h * w[1], u[2] + h * w[2], u[3] + h * w[3]]; }
    for (;;) {
      var k1 = d(s), k2 = d(add(s, k1, DT / 2)), k3 = d(add(s, k2, DT / 2)), k4 = d(add(s, k3, DT));
      var n = [0, 1, 2, 3].map(function (j) { return s[j] + DT / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]); });
      t += DT;
      i += 1;
      if (n[1] < 0 && n[3] < 0) {
        var q = s[1] / (s[1] - n[1]), land = s[0] + q * (n[0] - s[0]);
        pts.push([land, 0]);
        return { pts: pts, range: land, time: t - DT + q * DT, top: top };
      }
      s = n;
      if (s[1] > top[1]) top = [s[0], s[1]];
      if (i % 10 === 0) pts.push([s[0], s[1]]);
    }
  }
  var PATHS = {};   // the paths met so far, by vt: the model and the drawing share one integration
  function path(vt) { return PATHS[vt] || (PATHS[vt] = flight(vt)); }
  var REF = [flight(GOLF), flight(TT)];
  var NAMES = {};   // the placed names for each slider value and language, so a drag back over a value is free

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return L + x / XM * (R - L); }
  function Y(y) { return B - y / YM * (B - TOP); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' + s +
      "</text>";
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(X(p[0])) + "," + f(Y(p[1])); })
      .join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = path(v.vt);
      return { vt: v.vt, R: p.range, H: p.top[1], frac: 100 * p.top[0] / p.range, T: p.time,
        say: "drag" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [10, 20, 30, 40].forEach(function (x) {
        out.push(ln("grid", X(x), B, X(x), TOP), tx("num", X(x), B + 13, String(x), "middle"));
      });
      [5, 10].forEach(function (y) {
        out.push(ln("grid", L, Y(y), R, Y(y)), tx("num", L - 5, Y(y) + 3.5, String(y), "end"));
      });
      out.push(ln("axis", L, B, R + 6, B), ln("axis", L, B, L, TOP - 4));
      out.push(tx("num", W - 2, B + 13, '<tspan class="it">x</tspan> (m)', "end"));
      out.push(tx("num", L + 6, TOP + 2, '<tspan class="it">y</tspan> (m)'));
      var vac = [];
      for (var i = 0; i <= 80; i++) {
        var s = 2 * V0 * Math.sin(TH) / G * i / 80;
        vac.push([V0 * Math.cos(TH) * s, V0 * Math.sin(TH) * s - G * s * s / 2]);
      }
      var p = path(m.vt);
      out.push(poly("alt", vac), poly("muted", REF[0].pts), poly("muted", REF[1].pts), poly("path", p.pts));
      out.push('<circle class="dot-a" cx="' + f(X(p.top[0])) + '" cy="' + f(Y(p.top[1])) + '" r="3"/>');
      // The names of the grey paths. The live path sweeps the space around them as vt changes, so each name goes at
      // the free place nearest its own path (a place that no path comes within 2 px of, and where no other path is
      // nearer), found on a grid of the pixels with summed areas; a long name that finds no place near its path is
      // shortened or broken in two lines.
      var key = t.lang + " " + m.vt;
      if (NAMES[key]) return out.concat(NAMES[key]).join("");
      var placed = [];
      var busy = new Uint8Array(W * H), sum = new Int32Array((W + 1) * (H + 1)), x0, y0;
      function mark(px, py, r) {
        for (var yy = Math.max(0, Math.floor(py - r)); yy <= Math.min(H - 1, py + r); yy++) {
          for (var xx = Math.max(0, Math.floor(px - r)); xx <= Math.min(W - 1, px + r); xx++) busy[yy * W + xx] = 1;
        }
      }
      function trace(ps, r) {
        for (var j = 1; j < ps.length; j++) {
          var ax = X(ps[j - 1][0]), ay = Y(ps[j - 1][1]), bx = X(ps[j][0]), by = Y(ps[j][1]);
          var n = Math.ceil(Math.max(Math.abs(bx - ax), Math.abs(by - ay))) + 1;
          for (var k = 0; k <= n; k++) mark(ax + (bx - ax) * k / n, ay + (by - ay) * k / n, r);
        }
      }
      function sums() {
        for (var yy = 0; yy < H; yy++) {
          for (var xx = 0, row = 0; xx < W; xx++) {
            row += busy[yy * W + xx];
            sum[(yy + 1) * (W + 1) + xx + 1] = sum[yy * (W + 1) + xx + 1] + row;
          }
        }
      }
      function free(b) {   // b = [x1, y1, x2, y2] in px, inside the plot
        if (b[0] < L + 3 || b[2] > W - 2 || b[1] < 1 || b[3] > B - 2) return false;
        var x1 = Math.floor(b[0]), y1 = Math.floor(b[1]), x2 = Math.ceil(b[2]), y2 = Math.ceil(b[3]), w = W + 1;
        return sum[y2 * w + x2] - sum[y1 * w + x2] - sum[y2 * w + x1] + sum[y1 * w + x1] === 0;
      }
      function pix(ps) { return ps.map(function (q) { return [X(q[0]), Y(q[1])]; }); }
      function dist(b, ps) {   // from a box to the nearest point of a path (in px, as an array of pixel points)
        var d = 1e9;
        for (var j = 0; j < ps.length; j++) {
          var dx = Math.max(b[0] - ps[j][0], 0, ps[j][0] - b[2]), dy = Math.max(b[1] - ps[j][1], 0, ps[j][1] - b[3]);
          d = Math.min(d, dx * dx + dy * dy);
        }
        return Math.sqrt(d);
      }
      [vac, REF[0].pts, REF[1].pts, p.pts, [p.top, p.top]].forEach(function (ps) { trace(ps, 2); });
      for (x0 = L; x0 < L + 40; x0++) for (y0 = TOP - 9; y0 < TOP + 4; y0++) mark(x0, y0, 0);   // y (m)
      sums();
      function width(s) {   // of a name in the 10 px labels: narrow letters, wide ones and the rest
        var w = 0;
        for (var j = 0; j < s.length; j++) w += " iltfjr".indexOf(s[j]) >= 0 ? 3 : "mw".indexOf(s[j]) >= 0 ? 9.5 : 5.8;
        return w;
      }
      // the free place for a name (a list of lines) nearest its path, and nearer it than the other paths (pass 0),
      // within near px of it if near is given; or (pass 1) the free place nearest the path
      function spot(lines, own, others, pass, near) {
        var best = null, bd = near || 1e9, b, d, h = 11 * (lines.length - 1), ws = lines.map(width);
        var w = Math.max.apply(null, ws);
        function clear() {   // each line in its own box, so a short line can sit where the path closes in
          return ws.every(function (wi, i) { return free([x0, y0 - 8 + 11 * i, x0 + wi, y0 + 2 + 11 * i]); });
        }
        for (y0 = 12; y0 + h <= B - 4; y0 += 2) {
          for (x0 = L + 4; x0 + w <= W - 2; x0 += 2) {
            b = [x0, y0 - 8, x0 + w, y0 + 2 + h];
            if (!clear() || (d = dist(b, own)) >= bd) continue;
            if (pass === 0 && !others.every(function (o) { return dist(b, o) > d; })) continue;
            bd = d; best = b;
          }
        }
        return best;
      }
      // a name: its first form that has a place close to its path (6 px, then 12 px), else its last form at the nearest free place
      function name(forms, own, others) {
        var best = null, s;
        for (var r = 6; r <= 12 && !best; r += 6) {
          for (var j = 0; j < forms.length && !best; j++) best = spot(s = [].concat(forms[j]), own, others, 0, r);
        }
        if (!best) best = spot(s, own, others, 0) || spot(s, own, others, 1);
        if (best) {
          placed.push(tx("num", best[0], best[1] + 8, s.map(function (line, i) {
            return i ? '<tspan x="' + f(best[0]) + '" dy="11">' + line + "</tspan>" : line;
          }).join("")));
          for (x0 = Math.floor(best[0]); x0 <= best[2]; x0++) for (y0 = Math.floor(best[1]); y0 <= best[3]; y0++) mark(x0, y0, 2);
          sums();
        }
      }
      // the live path counts as another path, so that a name never reads as the name of the live path
      var pv = pix(vac), pg = pix(REF[0].pts), pt = pix(REF[1].pts), pl = pix(p.pts);
      name([vi ? "chân không" : "vacuum"], pv, [pg, pt, pl]);
      name([vi ? "bóng golf" : "golf ball"], pg, [pv, pt, pl]);
      name(vi ? ["bóng bàn", ["bóng", "bàn"]] : ["table tennis ball", "table tennis", ["table", "tennis"]], pt, [pv, pg, pl]);
      NAMES[key] = placed;
      return out.concat(placed).join("");
    },
  };
})());
