/* E3, chapter 7, fig:ifr-two-beams. Two waves of the same frequency with the irradiances I_1 and I_2 and the
   phase difference delta add to
     I = I_1 + I_2 + 2 sqrt(I_1 I_2) cos delta,
   between I_max = (sqrt I_1 + sqrt I_2)^2 and I_min = (sqrt I_1 - sqrt I_2)^2, with the visibility
   V = (I_max - I_min) / (I_max + I_min) = 2 sqrt(I_1 I_2) / (I_1 + I_2).
   (a) The phasors tip to tail: E_1 of length sqrt I_1 along the axis, E_2 of length sqrt I_2 at the angle delta
   from it, and their sum E (accent), whose squared length is I. (b) I against delta from 0 to 720 degrees, with
   a dot at the reader's delta and dashed lines at I_max and I_min. At the start values, I_1 = 1, I_2 = 0.25 and
   delta = 60 degrees, I = 1.75, I_max = 2.25, I_min = 0.25 and V = 0.8, as the still picture e3-07-two-beam
   (b) has I_2 = I_1/4 and V = 0.8. */
phbFigure("ifr-two-beams", (function () {
  var W = 400, H = 250, R = Math.PI / 180;
  var S = 58, OX = 70, OY = 130;                        // the phasors: pixels per unit of amplitude, the origin
  var PX = [222, 366], PT = 40, PB = 196, YM = 4;       // the plot of (b)
  var WORDS = { en: { deg: "degrees" }, vi: { deg: "độ" } };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '">' +
      s + "</text>";
  }
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function it(a) { return '<tspan class="it">' + a + "</tspan>"; }
  function arrow(c, x1, y1, x2, y2) {   // a vector with a full head; nothing if it is too short to see
    var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy), hd = 8;
    if (L < 1) return "";
    var ux = dx / L, uy = dy / L, h = Math.min(hd, 0.6 * L), bx = x2 - h * ux, by = y2 - h * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 0.4 * h * uy) + "," + f(by + 0.4 * h * ux) + " " + f(bx + 0.4 * h * uy) + "," + f(by - 0.4 * h * ux) +
      '"/>';
  }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, Number(x) || 0)); }

  // a small placer for the names in (a): each name tries spots around its anchor and takes the one that keeps
  // clear of every drawn line and of the names already placed (boxes are estimates of the text, in pixels)
  function segDist(bx, s) {           // the least distance from the box bx = [x0, y0, x1, y1] to the segment s
    var n = Math.max(2, Math.ceil(Math.hypot(s[2] - s[0], s[3] - s[1]) / 2)), best = 1e9, i;
    for (i = 0; i <= n; i++) {
      var px = s[0] + (s[2] - s[0]) * i / n, py = s[1] + (s[3] - s[1]) * i / n;
      var dx = Math.max(bx[0] - px, 0, px - bx[2]), dy = Math.max(bx[1] - py, 0, py - bx[3]);
      best = Math.min(best, Math.sqrt(dx * dx + dy * dy));
    }
    return best;
  }
  function boxDist(a, b) {
    var dx = Math.max(a[0] - b[2], 0, b[0] - a[2]), dy = Math.max(a[1] - b[3], 0, b[1] - a[3]);
    return Math.sqrt(dx * dx + dy * dy);
  }
  // own: the indices in segs of the thing the name belongs to; a spot nearer to another line than to its own
  // thing is marked down, so that a name never reads as the name of its neighbour. wedge = [cx, cy, a1]: the
  // name of an angle instead stays inside the angle, between 0 and a1 counterclockwise about (cx, cy)
  function place(ax, ay, w, segs, boxes, own, wedge) {   // returns [x, y] of the text start and baseline
    var best = null, bs = -1e9, k, j, D = [9, 13, 17, 22, 28, 34];
    for (j = 0; j < D.length; j++) {
      for (k = 0; k < 24; k++) {
        var a = 2 * Math.PI * k / 24, cx = ax + D[j] * Math.cos(a), cy = ay - D[j] * Math.sin(a);
        var bx = [cx - w / 2, cy - 7, cx + w / 2, cy + 7];
        if (bx[0] < 4 || bx[2] > 200 || bx[1] < 22 || bx[3] > 246) continue;
        var c = 1e9, dOwn = 1e9, dOther = 1e9, i, g;
        for (i = 0; i < segs.length; i++) {
          g = segDist(bx, segs[i]); c = Math.min(c, g);
          if (own.indexOf(i) >= 0) dOwn = Math.min(dOwn, g); else dOther = Math.min(dOther, g);
        }
        for (i = 0; i < boxes.length; i++) c = Math.min(c, boxDist(bx, boxes[i]));
        var bad = own.length > 0 && dOther + 1 < dOwn;
        if (wedge) {
          var an = Math.atan2(-(cy - wedge[1]), cx - wedge[0]);
          if (an < 0) an += 2 * Math.PI;
          bad = an > wedge[2];
        }
        var sc = 10 * Math.min(c, 5) - D[j] - (bad ? 40 : 0);
        if (sc > bs) { bs = sc; best = bx; }
      }
    }
    if (!best) best = [ax - w / 2, ay - 7, ax + w / 2, ay + 7];
    boxes.push(best);
    return [best[0], best[3] - 3];
  }

  // (a) the phasors tip to tail and their sum
  function phasors(v, m, t) {
    var out = [], a = Math.sqrt(v.I1), b = Math.sqrt(v.I2), d = v.delta * R;
    var ax = OX + S * a, ay = OY, bx = ax + S * b * Math.cos(d), by = ay - S * b * Math.sin(d);
    var segs = [[OX, OY, ax, ay], [ax, ay, bx, by], [OX, OY, bx, by], [ax, ay, ax + 0.8 * S, ay]], boxes = [], p;
    out.push(tx("lab", 12, 14, "(a)"));
    out.push(ln("ref", ax, ay, ax + 0.8 * S, ay));
    // the angle delta at the tail of E_2, from the axis to E_2 (counterclockwise on the page)
    var dm = ((v.delta % 360) + 360) % 360, arc = dm > 1 && dm < 359 && b > 0.05, r = 15, i;
    if (arc) {
      var big = dm > 180 ? 1 : 0;
      out.push('<path class="muted" d="M' + f(ax + r) + "," + f(ay) + " A" + r + "," + r + " 0 " + big + " 0 " +
        f(ax + r * Math.cos(d)) + "," + f(ay - r * Math.sin(d)) + '"/>');
      for (i = 0; i < 12; i++) {
        var q0 = dm * R * i / 12, q1 = dm * R * (i + 1) / 12;
        segs.push([ax + r * Math.cos(q0), ay - r * Math.sin(q0), ax + r * Math.cos(q1), ay - r * Math.sin(q1)]);
      }
    }
    out.push(arrow("vel", OX, OY, ax, ay));
    out.push(arrow("vel", ax, ay, bx, by));
    out.push(arrow("force", OX, OY, bx, by));
    if (arc) {
      var h = dm * R / 2;
      p = place(ax + (r + 2) * Math.cos(h), ay - (r + 2) * Math.sin(h), 8, segs, boxes, [], [ax, ay, dm * R]);
      out.push(tx("lab", p[0], p[1], it("δ")));
    }
    if (b > 0.05) {
      p = place((ax + bx) / 2, (ay + by) / 2, 15, segs, boxes, [1]);
      out.push(tx("lab", p[0], p[1], sym("E", "2")));
    }
    if (a > 0.05) {
      p = place((OX + ax) / 2, OY, 15, segs, boxes, [0]);
      out.push(tx("lab", p[0], p[1], sym("E", "1")));
    }
    if (m.I > 0.01) {
      p = place((OX + bx) / 2, (OY + by) / 2, 9, segs, boxes, [2]);
      out.push(tx("lab a", p[0], p[1], it("E")));
    }
    return out.join("");
  }

  // (b) I against delta
  function plot(v, m, t, w) {
    var out = [], x0 = PX[0], x1 = PX[1], k, n = 240;
    function X(q) { return x0 + (x1 - x0) * q / 720; }
    function Y(y) { return PB - (PB - PT) * y / YM; }
    for (k = 0; k <= YM; k++) {
      if (k > 0) out.push(ln("grid", x0, Y(k), x1, Y(k)));
      out.push(tx("num", x0 - 4, Y(k) + 3.5, String(k), "end"));
    }
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT - 6));
    for (k = 0; k <= 720; k += 180) {
      out.push(ln("tick", X(k), PB, X(k), PB - 4), tx("num", X(k), PB + 13, String(k), "middle"));
    }
    out.push(tx("lab", (x0 + x1) / 2 - 22, PB + 30, it("δ") + " (" + w.deg + ")"));
    out.push(tx("lab", x0 - 30, 14, "(b) " + it("I")));
    var pts = [], s12 = 2 * Math.sqrt(v.I1 * v.I2);
    for (k = 0; k <= n; k++) {
      var q = 720 * k / n;
      pts.push(f(X(q)) + "," + f(Y(v.I1 + v.I2 + s12 * Math.cos(q * R))));
    }
    out.push(ln("ref", x0, Y(m.Imax), x1, Y(m.Imax)), ln("ref", x0, Y(m.Imin), x1, Y(m.Imin)));
    out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
    // the names of the two levels, kept above the axis (clear of the number 720) and apart from each other
    var yx = Y(m.Imax) + 4, yn = Math.min(Y(m.Imin) + 4, PB - 5);
    if (yn - yx >= 15) {
      out.push(tx("lab", x1 + 5, yx, sym("I", "max")));
      out.push(tx("lab", x1 + 5, yn, sym("I", "min")));
    }
    out.push('<circle class="dot-a" cx="' + f(X(v.delta)) + '" cy="' + f(Y(m.I)) + '" r="3"/>');
    return out.join("");
  }

  function inputs(v) {
    return { I1: clamp(v.I1, 0, 1), I2: clamp(v.I2, 0, 1), delta: clamp(v.delta, 0, 720) };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v0) {
      var v = inputs(v0), s = Math.sqrt(v.I1 * v.I2), c = Math.cos(v.delta * R);
      var I = Math.max(0, v.I1 + v.I2 + 2 * s * c);
      var Imax = Math.pow(Math.sqrt(v.I1) + Math.sqrt(v.I2), 2), Imin = Math.pow(Math.sqrt(v.I1) - Math.sqrt(v.I2), 2);
      var V = v.I1 + v.I2 > 0 ? 2 * s / (v.I1 + v.I2) : 0;
      var q = (1 + c) / 2;
      var say = q >= 0.95 ? "bright" : q <= 0.05 ? "dark" : "between";
      return { I: I, Imax: Imax, Imin: Imin, V: V, say: say };
    },
    draw: function (v0, m, t) {
      var w = WORDS[t.lang] || WORDS.en, v = inputs(v0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + phasors(v, m, t) +
        plot(v, m, t, w);
    },
  };
})());
