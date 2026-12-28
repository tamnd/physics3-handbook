/* S15, chapter 8, fig:cmo-firework (02-cmo-motion.md, ex:cmo-shell), the moving version of the still
   figs/S15/s15-08-firework.py. A shell is fired from flat ground at 20 m/s and 60 degrees, without air. At the time
   t_b that the reader sets it bursts into two equal parts, the burst of the text: part 1 stops and falls from rest,
   and part 2 flies on at twice the velocity of the shell at the burst, so the total momentum stays the same. A part
   that lands stays at rest on the ground. The centre of mass is the midpoint of the parts, eq:cmo-line. While both
   parts fly it keeps the parabola of the shell, eq:cmo-motion; from the first landing it leaves it, because the
   ground pushes on that part. A burst time within 0.005 s of the top counts as the top itself, so that the slider
   value 1.77 s is the burst of the text and both parts land together.
   The drawing: the parabola of the shell faint in the accent, the part of it that the centre of mass has followed
   solid, its path after the first landing dashed in the accent, the paths of the parts dashed grey, the parts as
   dots joined by a thin line with the centre of mass sign halfway, and the axes in metres. The scale is the same on
   both axes and fits the paths of the burst that is set. At the start (the burst at the top, 1.3 s later) it shows
   the middle time of the still: the parts at 17.7 m and 43.7 m, 6.9 m up, and the centre at 30.7 m on the
   parabola. */
phbFigure("cmo-firework", (function () {
  var G = 9.81, V0 = 20, DEG = Math.PI / 180, TOL = 1e-9, SNAP = 0.005;
  var VX = V0 * Math.cos(60 * DEG), VY = V0 * Math.sin(60 * DEG), TT = VY / G, TF = 2 * TT;
  var SW = 560, SH = 220, X0 = 40, XR = 512, XA = 522, YT = 24, GY = 186;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function pts(p) { return p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" "); }
  function pg(c, p, extra) { return '<polygon class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>"; }
  function pl(c, p, extra) { return p.length > 1 ? '<polyline class="' + c + '" points="' + pts(p) + '"' + (extra || "") + "/>" : ""; }
  function it(c, s) { return '<tspan class="' + c + ' it">' + s + "</tspan>"; }
  function cmMark(x, y, r) {
    var q = ' style="fill:var(--ink, #1a1a1a)"/>';
    return '<circle class="body" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '" style="stroke-width:1.2"/>' +
      '<path d="M ' + f(x) + " " + f(y) + " L " + f(x + r) + " " + f(y) + " A " + f(r) + " " + f(r) + " 0 0 0 " +
      f(x) + " " + f(y - r) + ' Z"' + q +
      '<path d="M ' + f(x) + " " + f(y) + " L " + f(x - r) + " " + f(y) + " A " + f(r) + " " + f(r) + " 0 0 0 " +
      f(x) + " " + f(y + r) + ' Z"' + q;
  }
  // the burst that the time t_b sets: the point, the vertical velocity there, the times of fall of the two parts
  // after the burst and the landing point of part 2
  function burst(tb) {
    var b = Math.abs(tb - TT) < SNAP ? TT : tb;
    var xb = VX * b, yb = VY * b - 0.5 * G * b * b, vb = VY - G * b;
    var T1 = Math.sqrt(2 * yb / G), T2 = (2 * vb + Math.sqrt(4 * vb * vb + 2 * G * yb)) / G;
    if (Math.abs(T1 - T2) < TOL) T2 = T1;
    return { b: b, xb: xb, yb: yb, vb: vb, T1: T1, T2: T2, L2: xb + 2 * VX * T2 };
  }
  // the parts, their velocities and how many have landed at the time t
  function at(s, t) {
    if (t < s.b) {
      var x = VX * t, y = VY * t - 0.5 * G * t * t, u = VY - G * t;
      return { x1: x, y1: y, x2: x, y2: y, u1: [VX, u], u2: [VX, u], n: -1 };
    }
    var c = t - s.b, o = { n: 0 };
    if (c >= s.T1) { o.x1 = s.xb; o.y1 = 0; o.u1 = [0, 0]; o.n += 1; }
    else { o.x1 = s.xb; o.y1 = s.yb - 0.5 * G * c * c; o.u1 = [0, -G * c]; }
    if (c >= s.T2) { o.x2 = s.L2; o.y2 = 0; o.u2 = [0, 0]; o.n += 1; }
    else { o.x2 = s.xb + 2 * VX * c; o.y2 = s.yb + 2 * s.vb * c - 0.5 * G * c * c; o.u2 = [2 * VX, 2 * s.vb - G * c]; }
    return o;
  }
  function cm(o) { return [(o.x1 + o.x2) / 2, (o.y1 + o.y2) / 2]; }
  function overlap(a, b) { return a[0] < b[2] && b[0] < a[2] && a[1] < b[3] && b[1] < a[3]; }

  return {
    view: "0 0 " + SW + " " + SH,
    model: function (v) {
      var s = burst(v.tb), o = at(s, v.t), c = cm(o), say;
      var vx = (o.u1[0] + o.u2[0]) / 2, vy = (o.u1[1] + o.u2[1]) / 2;
      if (o.n < 0) say = "before";
      else if (o.n === 0) say = "air";
      else if (o.n === 1) say = s.T1 < s.T2 ? "land1" : "land2";
      else say = s.T1 === s.T2 ? "together" : "down";
      return { t: v.t, tb: s.b, x1: o.x1, y1: o.y1, x2: o.x2, y2: o.y2, xcm: c[0], ycm: c[1],
        vcm: Math.sqrt(vx * vx + vy * vy), L2: s.L2, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + SW + '" height="' + SH + '"/>'];
      var s = burst(v.tb), i, n;
      var top2 = s.vb > 0 ? s.yb + 2 * s.vb * s.vb / G : s.yb;
      var xmax = Math.max(VX * TF, s.L2), ymax = Math.max(VY * VY / (2 * G), top2);
      var k = Math.min(9, (XR - X0 - 6) / xmax, (GY - YT) / ymax);
      function P(x, y) { return [X0 + k * x, GY - k * y]; }
      // the ground and the axes, with a tick step of 5, 10, 20 or 50 m that leaves 36 px between the ticks
      var step = [5, 10, 20, 50].filter(function (d) { return d * k >= 36; })[0] || 50;
      out.push('<rect class="ground" x="' + f(X0 - 6) + '" y="' + GY + '" width="' + f(XA - X0 + 6) + '" height="4"/>');
      out.push(ln("axis", X0 - 6, GY, XA, GY), pg("fill-ink head", [[XA + 6, GY], [XA, GY - 2.6], [XA, GY + 2.6]]));
      out.push(tx("num", XA + 10, GY + 4, it("num", "x") + '<tspan class="num"> (m)</tspan>', "start"));
      out.push(ln("axis", X0, GY + 4, X0, 12), pg("fill-ink head", [[X0, 6], [X0 - 2.6, 12], [X0 + 2.6, 12]]));
      out.push(tx("num", X0 + 8, 14, it("num", "y") + '<tspan class="num"> (m)</tspan>', "start"));
      out.push(tx("num", X0 - 5, GY + 14, "O", "end"));
      for (i = step; X0 + k * i <= XR; i += step) {
        out.push(ln("axis", X0 + k * i, GY, X0 + k * i, GY + 4), tx("num", X0 + k * i, GY + 15, t.num(i, 0)));
      }
      for (i = step; GY - k * i >= YT - 2; i += step) {
        out.push(ln("axis", X0 - 4, GY - k * i, X0, GY - k * i), tx("num", X0 - 6, GY - k * i + 3.5, t.num(i, 0), "end"));
      }
      // the parabola of the shell, faint, and the paths of the parts after the burst, dashed
      var para = [], path2 = [];
      for (i = 0; i <= 120; i++) para.push(P(VX * TF * i / 120, VY * TF * i / 120 - 0.5 * G * Math.pow(TF * i / 120, 2)));
      for (i = 0; i <= 100; i++) {
        var c2 = s.T2 * i / 100;
        path2.push(P(s.xb + 2 * VX * c2, s.yb + 2 * s.vb * c2 - 0.5 * G * c2 * c2));
      }
      var pb = P(s.xb, s.yb), path1 = [pb, P(s.xb, 0)];
      out.push(pl("path", para, ' style="fill:none;opacity:0.3"'));
      out.push(pl("alt", path1, ' style="fill:none"'), pl("alt", path2, ' style="fill:none"'));
      // the path of the centre of mass up to the time t: on the parabola up to the first landing, then dashed
      var t1 = s.b + Math.min(s.T1, s.T2), t2 = s.b + Math.max(s.T1, s.T2), solid = [], dash = [], tt;
      var te = Math.min(v.t, t1);
      n = Math.max(2, Math.ceil(60 * te / TT));
      for (i = 0; i <= n; i++) { tt = te * i / n; solid.push(P(VX * tt, VY * tt - 0.5 * G * tt * tt)); }
      if (v.t > t1 && t2 > t1) {
        te = Math.min(v.t, t2);
        n = Math.max(2, Math.ceil(80 * (te - t1) / TT));
        for (i = 0; i <= n; i++) { var q = cm(at(s, t1 + (te - t1) * i / n)); dash.push(P(q[0], q[1])); }
      }
      out.push(pl("path", solid, ' style="fill:none"'), pl("path", dash, ' style="fill:none;stroke-dasharray:5 3"'));
      // the burst point, and the place of its label: the first free place around it
      out.push('<circle class="body" cx="' + f(pb[0]) + '" cy="' + f(pb[1]) + '" r="2.4" style="stroke-width:1"/>');
      var word = t.lang === "vi" ? "nổ" : "burst", w = t.lang === "vi" ? 14 : 28;
      var cand = [[0, -8, "middle"], [-6, -6, "end"], [6, -6, "start"], [-8, 3.5, "end"], [8, 3.5, "start"],
        [6, 14, "start"], [-6, 14, "end"], [0, 16, "middle"]];
      if (s.b < TT) cand.unshift(cand.splice(1, 1)[0]);
      else if (s.b > TT) cand.unshift(cand.splice(2, 1)[0]);
      var near = para.concat(path2), yl = [X0 - 32, 0, X0 + 40, 18];
      for (i = 0; i <= 40; i++) near.push([pb[0], pb[1] + (GY - pb[1]) * i / 40]);
      var pick = cand[0];
      for (i = 0; i < cand.length; i++) {
        var a = cand[i], x = pb[0] + a[0], y = pb[1] + a[1];
        var x0 = a[2] === "end" ? x - w : a[2] === "start" ? x : x - w / 2, box = [x0 - 1.5, y - 9, x0 + w + 1.5, y + 3];
        if (box[0] < 2 || box[2] > SW - 2 || box[1] < 2 || box[3] > GY - 1 || box[0] < X0 + 2 || overlap(box, yl)) continue;
        if (near.some(function (p) { return p[0] > box[0] && p[0] < box[2] && p[1] > box[1] && p[1] < box[3]; })) continue;
        pick = a; break;
      }
      // the parts at the time t, joined by a thin line, and the centre of mass halfway between them
      var o = at(s, v.t), p1 = P(o.x1, o.y1), p2 = P(o.x2, o.y2), pc = P((o.x1 + o.x2) / 2, (o.y1 + o.y2) / 2);
      if (o.n >= 0) {
        out.push(ln("line", p1[0], p1[1], p2[0], p2[1], ' style="stroke-width:0.8"'));
        out.push('<circle class="dot" cx="' + f(p1[0]) + '" cy="' + f(p1[1]) + '" r="3.2"/>');
        out.push('<circle class="dot" cx="' + f(p2[0]) + '" cy="' + f(p2[1]) + '" r="3.2"/>');
      }
      out.push(cmMark(pc[0], pc[1], 5));
      // the label of the burst last, so that its halo keeps it clear of the moving line between the parts
      out.push(tx("lab", pb[0] + pick[0], pb[1] + pick[1], word, pick[2]));
      return out.join("");
    }
  };
})());
