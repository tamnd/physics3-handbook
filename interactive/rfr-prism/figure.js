/* E3, chapter 2, fig:rfr-deviation (eq:rfr-deviation). A glass prism, A = 60 degrees and n = 1.52, as in
   figs/E3/e3-02-prism.py and figs/E3/e3-02-deviation.py. The reader turns the prism: the incident ray stays
   horizontal and enters the left face at 0.6 of its length from the apex, and the prism turns about that point so
   that the ray meets the face at theta_1 from the normal. Then sin theta_1 = n sin theta_2, theta_3 = A - theta_2,
   sin theta_4 = n sin theta_3 and delta = theta_1 + theta_4 - A; the ray that leaves goes at delta below the
   horizontal. If theta_3 is more than the critical angle, asin(1/n) = 41.1 degrees, which happens for theta_1 below
   29.4 degrees, the light does not leave by the second face: it is totally reflected inside, drawn up to the next face.
   Right, the graph of the still picture with a ring at the angle of the reader. The least deviation, 38.9 degrees,
   is at theta_1 = (A + delta_min)/2 = 49.46 degrees, where theta_2 = theta_3 = A/2 and theta_4 = theta_1; the start,
   theta_1 = 49.5 degrees, is that point to the 0.1 degree of the slider. */
phbFigure("rfr-prism", (function () {
  var A = 60, N = 1.52, S = 116, EX = 110, EY = 100, W = 410, H = 200, R = Math.PI / 180;
  var GX0 = 250, GX1 = 388, GY0 = 168, GY1 = 22;                       // the graph: theta_1 20 to 90, delta 35 to 60
  var WORDS = {
    en: { least: "least deviation", noexit: "no exit" },
    vi: { least: "góc lệch cực tiểu", noexit: "không ló ra" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function u(a) { return [Math.cos(a * R), Math.sin(a * R)]; }
  function add(p, q, s) { return [p[0] + s * q[0], p[1] + s * q[1]]; }
  function rot(p, a) { var c = Math.cos(a * R), s = Math.sin(a * R); return [c * p[0] - s * p[1], s * p[0] + c * p[1]]; }
  function px(p) { return f(EX + p[0]); }
  function py(p) { return f(EY - p[1]); }
  function ln(c, p, q, extra) {
    return '<line class="' + c + '" x1="' + px(p) + '" y1="' + py(p) + '" x2="' + px(q) + '" y2="' + py(q) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function snell(t, n1, n2) { var s = n1 * Math.sin(t * R) / n2; return s <= 1 ? Math.asin(s) / R : null; }
  function deviation(t1) {
    var t2 = snell(t1, 1, N), t4 = snell(A - t2, N, 1);
    return t4 === null ? null : t1 + t4 - A;
  }
  var TC = Math.asin(1 / N) / R, T1EXIT = snell(A - TC, N, 1);
  var DMIN = 2 * Math.asin(N * Math.sin(A / 2 * R)) / R - A, T1MIN = (A + DMIN) / 2;
  // the point where the line p + s d meets the line through a and b: [s, the fraction from a to b]
  function hit(p, d, a, b) {
    var ex = b[0] - a[0], ey = b[1] - a[1], det = d[0] * -ey + ex * d[1];
    var rx = a[0] - p[0], ry = a[1] - p[1];
    return [(rx * -ey + ex * ry) / det, (d[0] * ry - d[1] * rx) / det];
  }
  // a ray from p to q with an arrowhead at the fraction at of the way
  function ray(p, q, at) {
    var dx = q[0] - p[0], dy = -(q[1] - p[1]), l = Math.sqrt(dx * dx + dy * dy);
    var out = ln("path", p, q, ' style="stroke-width:1.5px"');
    if (l < 14) return out;
    var ux = dx / l, uy = dy / l, cx = EX + p[0] + at * dx + 3.5 * ux, cy = EY - p[1] + at * dy + 3.5 * uy;
    var pts = [[cx, cy], [cx - 7 * ux - 3 * uy, cy - 7 * uy + 3 * ux], [cx - 7 * ux + 3 * uy, cy - 7 * uy - 3 * ux]];
    return out + '<polygon class="fill-a" points="' + pts.map(function (z) { return f(z[0]) + "," + f(z[1]); }).join(" ") +
      '"/>';
  }
  // the mark of the angle at v between the directions dp and dq (the smaller way round), with a label
  function mark(v, dp, dq, r, label) {
    var a = Math.atan2(dp[1], dp[0]), d = Math.atan2(dq[1], dq[0]) - a;
    while (d > Math.PI) d -= 2 * Math.PI;
    while (d < -Math.PI) d += 2 * Math.PI;
    if (Math.abs(d) < 4 * R) return "";
    var x0 = EX + v[0] + r * Math.cos(a), y0 = EY - v[1] - r * Math.sin(a);
    var x1 = EX + v[0] + r * Math.cos(a + d), y1 = EY - v[1] - r * Math.sin(a + d), c = a + d / 2;
    return '<path class="muted" d="M' + f(x0) + " " + f(y0) + " A" + r + " " + r + " 0 0 " + (d > 0 ? 0 : 1) + " " +
      f(x1) + " " + f(y1) + '"/>' + tx("lab", EX + v[0] + (r + 9) * Math.cos(c), EY - v[1] - (r + 9) * Math.sin(c) + 4, label);
  }
  function th(k) { return '<tspan class="it">θ</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function GX(x) { return GX0 + (GX1 - GX0) * (x - 20) / 70; }
  function GY(d) { return GY0 - (GY0 - GY1) * (d - 35) / 25; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var t1 = v.th, t2 = snell(t1, 1, N), t3 = A - t2, t4 = snell(t3, N, 1), dev = t4 === null ? null : t1 + t4 - A;
      var say = t4 === null ? "noexit" : Math.abs(t1 - T1MIN) <= 0.05 ? "least" : "other";
      return { th1: t1, th2: t2, th3: t3, th4: t4, dev: dev, tc: TC, t1exit: T1EXIT, dmin: DMIN, t1min: T1MIN, say: say };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, phi = A / 2 - v.th, E = [0, 0];
      var AP = rot(add([0, 0], u(60), 0.6 * S), phi), LF = add(AP, rot(u(240), phi), S), RT = add(AP, rot(u(300), phi), S);
      var NL = rot(u(150), phi), NR = rot(u(30), phi), DG = u(m.th2 - v.th);
      // the prism and the incident ray
      out.push('<clipPath id="rfr-prism-clip"><rect x="0" y="0" width="' + (GX0 - 30) + '" height="' + H + '"/></clipPath>');
      out.push('<g clip-path="url(#rfr-prism-clip)">');
      out.push('<polygon class="fill-soft" points="' + [AP, LF, RT].map(function (p) { return px(p) + "," + py(p); }).join(" ") + '"/>');
      out.push('<polygon class="line" style="fill:none" points="' + [AP, LF, RT].map(function (p) { return px(p) + "," + py(p); }).join(" ") + '"/>');
      out.push(mark(AP, rot(u(240), phi), rot(u(300), phi), 13, '<tspan class="it">A</tspan>'));
      out.push(ln("ref", add(E, NL, 34), add(E, NL, -34)));
      out.push(ray([-EX + 6, 0], E, 0.5));
      out.push(mark(E, [-1, 0], NL, 22, th(1)));
      var hx = hit(E, DG, AP, RT), X = add(E, DG, hx[0]);
      out.push(ray(E, X, 0.5));
      out.push(mark(E, DG, [-NL[0], -NL[1]], 15, th(2)));
      out.push(ln("ref", add(X, NR, 34), add(X, NR, -34)));
      out.push(mark(X, [-DG[0], -DG[1]], [-NR[0], -NR[1]], 15, th(3)));
      if (m.th4 !== null) {
        var DO = u(-m.dev), sK = X[1] / DO[1], K = add(X, DO, -sK);
        out.push(ray(X, add(X, DO, 90), 0.45));
        out.push(mark(X, NR, DO, 22, th(4)));
        out.push(ln("muted", E, add(K, [1, 0], 50), ' stroke-dasharray="1.5 2"'), ln("muted", X, K, ' stroke-dasharray="1.5 2"'));
        out.push(mark(K, [1, 0], DO, 30, '<tspan class="it">δ</tspan>'));
      } else {
        // total reflection at the second face, drawn up to the next face
        var dn = DG[0] * NR[0] + DG[1] * NR[1], DR = [DG[0] - 2 * dn * NR[0], DG[1] - 2 * dn * NR[1]], best = null;
        [[LF, RT], [AP, LF]].forEach(function (e) {
          var h = hit(X, DR, e[0], e[1]);
          if (h[0] > 1e-6 && h[1] >= -1e-9 && h[1] <= 1 + 1e-9 && (best === null || h[0] < best)) best = h[0];
        });
        if (best !== null) out.push(ray(X, add(X, DR, best), 0.5));
      }
      out.push("</g>");
      // the graph of the deviation
      out.push('<rect class="fill-grid" x="' + f(GX(20)) + '" y="' + f(GY1) + '" width="' + f(GX(T1EXIT) - GX(20)) +
        '" height="' + f(GY0 - GY1) + '"/>');
      out.push(ln("axis", [GX0 - EX, EY - GY0], [GX1 + 6 - EX, EY - GY0]), ln("axis", [GX0 - EX, EY - GY0], [GX0 - EX, EY - GY1 + 8]));
      for (k = 20; k <= 90; k += 10) out.push(ln("tick", [GX(k) - EX, EY - GY0], [GX(k) - EX, EY - GY0 - 3]),
        tx("num", GX(k), GY0 + 13, String(k)));
      for (k = 35; k <= 60; k += 5) out.push(ln("tick", [GX0 - 3 - EX, EY - GY(k)], [GX0 - EX, EY - GY(k)]),
        tx("num", GX0 - 5, GY(k) + 3.5, String(k), "end"));
      out.push(tx("lab", GX1 + 6, GY0 + 27, th(1) + " (°)", "end"), tx("lab", GX0 + 5, GY1 - 8, '<tspan class="it">δ</tspan> (°)', "start"));
      // the words stand upright in the grey band, which is narrower than the Vietnamese ones
      var BX = f((GX(20) + GX(T1EXIT)) / 2 + 3), BY = f(GY(47.5));
      out.push('<text class="num" x="' + BX + '" y="' + BY + '" text-anchor="middle" transform="rotate(-90 ' + BX + " " + BY + ')">' +
        w.noexit + "</text>");
      var pts = [];
      for (k = 0; k <= 400; k++) {
        var x = T1EXIT + 1e-6 + (90 - T1EXIT - 1e-6) * k / 400;
        pts.push(f(GX(x)) + "," + f(GY(deviation(x))));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push('<polyline class="line" stroke-dasharray="4 3" style="stroke-width:.8px;fill:none" points="' + f(GX(T1MIN)) +
        "," + f(GY0) + " " + f(GX(T1MIN)) + "," + f(GY(DMIN)) + " " + f(GX(20)) + "," + f(GY(DMIN)) + '"/>');
      out.push('<circle class="dot" cx="' + f(GX(T1MIN)) + '" cy="' + f(GY(DMIN)) + '" r="2.6"/>');
      out.push(tx("lab", GX(T1MIN) + 3, GY(DMIN) + 14, w.least, "start"));
      if (v.th >= 20) out.push(ln("ref", [GX(v.th) - EX, EY - GY0], [GX(v.th) - EX, EY - GY1]));
      if (m.dev !== null) out.push('<circle class="line" cx="' + f(GX(v.th)) + '" cy="' + f(GY(m.dev)) + '" r="5"/>');
      return out.join("");
    },
  };
})());
