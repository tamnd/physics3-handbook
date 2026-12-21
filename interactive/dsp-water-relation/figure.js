/* M2, chapter 10, fig:dsp-water-relation. Water waves, eq:dsp-water: omega^2 = (g k + gamma_s k^3/rho) tanh(k h),
   with g = 9.81 m/s^2, gamma_s = 0.0728 N/m and rho = 998 kg/m^3 (figs/M2/_m2_10b.py), on logarithmic axes:
   lg k from -4 to 4, lg omega from -3 to 4.5. The reader sets the depth h. Red: the curve for h. Dashed: deep water,
   tanh = 1 (from lg k = -2.6, as in the still). Dotted: the shallow line omega = sqrt(g h) k up to
   k = 20/h (as in the still; shorter for h < 10 m, down to k = 4/h at 0.1 m). Grey:
   the curve for h = 10 m of the still picture, figs/M2/m2-10-water-relation.py, which the red curve replaces at the
   start value. The dots mark k = 1/h on the red curve (and on the grey one) and k_c = 367 rad/m, lambda_c = 1.71 cm,
   where gravity and surface tension are equal. Each name tries a list of places next to its curve and takes the
   first place that no curve, line or other name reaches, near the curve first and then farther away. */
phbFigure("dsp-water-relation", (function () {
  var W = 340, H = 236, PX0 = 44, DX = 35, PYB = 200, DY = 24, XA = -4, XB = 4, YA = -3, YB = 4.5;
  var G = 9.81, GAM = 0.0728, RHO = 998, KC = Math.sqrt(RHO * G / GAM);

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x) { return PX0 + DX * (x - XA); }
  function Y(y) { return PYB - DY * (y - YA); }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function om(k, h) { return Math.sqrt((G * k + GAM * k * k * k / RHO) * (h === null ? 1 : Math.tanh(k * h))); }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + "</tspan>"; }
  // a curve y(x) in lg units from x1 to x2, cut to the box YA..YB; the points go to pts (for the names) too
  function curve(c, fn, x1, x2, n, pts, extra) {
    var segs = [], cur = [], px = null, py = null;
    function add(x, y) { cur.push(f(X(x)) + "," + f(Y(y))); pts.push([X(x), Y(y)]); }
    for (var i = 0; i <= n; i++) {
      var x = x1 + (x2 - x1) * i / n, y = fn(x), inside = y >= YA && y <= YB;
      if (i > 0) {
        var pin = py >= YA && py <= YB;
        if (pin !== inside) {
          var edge = (inside ? py : y) < YA ? YA : YB, xe = px + (x - px) * (edge - py) / (y - py);
          if (inside) { add(xe, edge); } else { add(xe, edge); segs.push(cur); cur = []; }
        }
      }
      if (inside) add(x, y);
      px = x; py = y;
    }
    segs.push(cur);
    return segs.filter(function (s) { return s.length > 1; }).map(function (s) {
      return '<polyline class="' + c + '"' + (extra || "") + ' points="' + s.join(" ") + '"/>';
    }).join("");
  }
  // the width of a name in px, from its letters (a sub or sup letter counts 0.7)
  function width(s, big) {
    var plain = s.replace(/<tspan class="su[bp]"[^>]*>([^<]*)<\/tspan>/g, function (a, b) { return "\u0001".repeat(b.length); });
    plain = plain.replace(/<[^>]+>/g, "");
    var n = 0;
    for (var i = 0; i < plain.length; i++) n += plain[i] === "\u0001" ? 0.7 : 1;
    return n * (big ? 5.9 : 5.4) + 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = Math.pow(10, v.e), vsh = Math.sqrt(G * h);
      return { h: h, vsh: vsh, kmh: 3.6 * vsh, kc: KC, lamc: 200 * Math.PI / KC,
        vmin: Math.pow(4 * G * GAM / RHO, 0.25), say: h >= 1000 ? "ocean" : "depth" };
    },
    draw: function (v, m, t) {
      var h = m.h, en = t.lang !== "vi", pts = [], boxes = [], k;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var xt = [[-4, "10" + sup("−4")], [-2, "10" + sup("−2")], [0, "1"], [2, "10" + sup("2")], [4, "10" + sup("4")]];
      xt.forEach(function (p) { out.push(ln("grid", X(p[0]), Y(YA), X(p[0]), Y(YB)), tx("num", X(p[0]), PYB + 14, p[1])); });
      [[-2, "10" + sup("−2")], [0, "1"], [2, "10" + sup("2")], [4, "10" + sup("4")]].forEach(function (p) {
        out.push(ln("grid", X(XA), Y(p[0]), X(XB), Y(p[0])), tx("num", PX0 - 4, Y(p[0]) + 3.5, p[1], "end"));
      });
      out.push(ln("axis", X(XA), Y(YA), X(XB), Y(YA)), ln("axis", X(XA), Y(YA), X(XA), Y(YB)));
      out.push(tx("lab", PX0 + 4, 12, it("ω") + " (rad/s)", "start"));
      out.push(tx("lab", W - 4, PYB + 30, it("k") + " (rad/m)", "end"));
      // the shallow line, the deep curve, the grey curve of 10 m and the red curve of h
      var xs = lg(1 / h) + 0.6 + 0.7 * Math.min(1, (v.e + 1) / 2);
      out.push(curve("muted", function (x) { return x + 0.5 * lg(G * h); }, XA, Math.min(XB, xs), 40, pts,
        ' stroke-dasharray="1.2 2.4" stroke-linecap="round"'));
      out.push(curve("alt", function (x) { return lg(om(Math.pow(10, x), null)); }, -2.6, XB, 200, pts));
      var grey = Math.abs(h - 10) > 1e-9;
      if (grey) out.push(curve("muted", function (x) { return lg(om(Math.pow(10, x), 10)); }, XA, XB, 400, pts));
      out.push(curve("path", function (x) { return lg(om(Math.pow(10, x), h)); }, XA, XB, 400, pts));
      // the dots at k = 1/h and at k_c
      function mark(c, x, y) {
        if (y < YA || y > YB) return;
        out.push('<circle class="' + c + '" cx="' + f(X(x)) + '" cy="' + f(Y(y)) + '" r="2.8"/>');
      }
      var xh = lg(1 / h), yh = lg(om(1 / h, h)), xc = lg(KC), yc = lg(om(KC, h));
      if (grey) mark("dot", -1, lg(om(0.1, 10)));
      mark("dot-a", xh, yh);
      mark("dot-a", xc, yc);
      // the names: each takes the first free place of its list
      function free(b) {
        if (b[0] < X(XA) + 2 || b[2] > X(XB) - 1 || b[1] < Y(YB) || b[3] > Y(YA) - 2) return false;
        for (var i = 0; i < pts.length; i++) {
          var p = pts[i];
          if (p[0] > b[0] - 2 && p[0] < b[2] + 2 && p[1] > b[1] - 2 && p[1] < b[3] + 2) return false;
        }
        return boxes.every(function (o) { return b[2] < o[0] - 4 || b[0] > o[2] + 4 || b[3] < o[1] - 4 || b[1] > o[3] + 4; });
      }
      function place(c, s, places) {
        var w = width(s, true);
        for (var i = 0; i < places.length; i++) {
          var p = places[i], x = p[0], y = p[1], a = p[2];
          if (!(y >= Y(YB) && y <= Y(YA))) continue;
          var bx = a === "start" ? x : a === "end" ? x - w : x - w / 2, b = [bx, y - 10, bx + w, y + 3];
          if (free(b)) { boxes.push(b); out.push(tx(c, x, y, s, a)); return; }
        }
      }
      // the places beside the points (x, fy(x)): below right, then above left (above left first if up)
      function around(xs, fy, dx, dy, up) {
        var r = [];
        xs.forEach(function (x) {
          var px = X(x), py = Y(fy(x)), a = [px + dx, py + dy + 9, "start"], b = [px - dx, py - dy, "end"];
          if (up) r.push(b, a); else r.push(a, b);
        });
        return r;
      }
      function deep(x) { return lg(om(Math.pow(10, x), null)); }
      function live(x) { return lg(om(Math.pow(10, x), h)); }
      var sh = [], cap = [], ds = [];
      for (k = -3.8; k <= Math.min(lg(0.3 / h), 3); k += 0.2) sh.push(k);
      for (k = Math.min(xs, XB) - 0.1; k >= -3.6; k -= 0.2) ds.push(k);
      for (k = 3.35; k >= 2.6; k -= 0.15) cap.push(k);
      function dot(x, y) {
        var r = [], px = X(x), py = Y(y);
        [[5, 5], [9, 10], [13, 15]].forEach(function (d) {
          r = r.concat(around([x], function () { return y; }, d[0], d[1]));
        });
        // above the dot, for a dot near the left side, then farther around it
        [14, 20, 26, 32].forEach(function (d) { r.push([Math.max(px - 10, X(XA) + 3), py - d, "start"]); });
        [[18, 21], [24, 28], [30, 36]].forEach(function (d) {
          r = r.concat(around([x], function () { return y; }, d[0], d[1]));
        });
        return r;
      }
      // the places of around, and then the same places farther from the curve
      function rings(xs, fy, up) {
        var r = [];
        [[4, 4], [6, 12], [8, 20], [10, 30]].forEach(function (d) { r = r.concat(around(xs, fy, d[0], d[1], up)); });
        return r;
      }
      place("lab", (en ? "gravity: " : "trọng lực: ") + it("ω") + " ∝ " + it("k") + sup("1/2"),
        rings([0.6, 0.2, 1.0, -0.2, 1.4, -0.6, 1.8], deep));
      place("lab", (en ? "capillary: " : "mao dẫn: ") + it("ω") + " ∝ " + it("k") + sup("3/2"),
        rings(cap, deep, true));
      place("lab a", it("λ") + "<tspan class=\"sub\" dy=\"3\">c</tspan><tspan dy=\"-3\"> = " + t.num(1.71, 2) + " cm</tspan>",
        dot(xc, yc));
      function side(r, a) { return r.filter(function (p) { return p[2] === a; }); }
      // above the end of the dotted line, on its right and then from the left side
      var xe = Math.min(XB, xs), tip = [], fs = function (x) { return x + 0.5 * lg(G * h); };
      for (k = 4; k <= 40; k += 6) tip.push([X(xe) + 3, Y(fs(xe)) - k, "start"]);
      for (k = 4; k <= 40; k += 6) tip.push([X(XA) + 3, Y(fs(xe)) - k, "start"]);
      place("lab", (en ? "shallow: " : "nước nông: ") + it("ω") + " ∝ " + it("k"),
        around(sh, live, 4, 4).concat(side(rings(ds, fs), "end"), tip, side(rings(ds, fs), "start"), rings(sh, live)));
      place("lab a", it("k") + " = 1/" + it("h"), dot(xh, yh));
      place("lab", en ? "deep" : "nước sâu", around([-2.2, -1.9, -1.6, -1.3, -1.0, -0.7, -0.4, -0.1, 0.2], deep, 6, 6, true)
        .concat(around([-2.2, -1.9, -1.6, -1.3, -1.0, -0.7, -0.4, -0.1, 0.2], deep, 9, 10, true)));
      if (grey) place("lab", it("h") + " = 10 m", dot(-1, lg(om(0.1, 10)))
        .concat(around([-2.5, -3, -2, -0.5, 0], function (x) { return lg(om(Math.pow(10, x), 10)); }, 4, 4)));
      return out.join("");
    },
  };
})());
